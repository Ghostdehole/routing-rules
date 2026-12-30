"""Compare the compact policy with the generated desktop's additional brands offline."""
from collections import Counter
import json

from domain_replay import FirstHitMismatch, binding_only, first_hits, matches, suffixes
from pattern_examples import witnesses
from routing_rules.policy import regional
from routing_rules.checks.regional_profiles import balanced_hosts, load_protection
from routing_rules.checks.public_services import shard


def overlap_hosts(decoded, brands, domestic, *, children=None, regex_probes=None):
    """Keep literal coverage separate from bounded positive probes shared with all_names."""
    def union(keys):
        merged = {k: set() for k in ("d", "s", "r")}
        for key in keys:
            for kind, terms in decoded[key].items():
                merged[kind].update(terms)
        return merged

    left, right = union(brands), union(domestic)
    result = set()
    for src, other in ((left, right), (right, left)):
        for name in src["d"] | {s for s in src["s"] if not s.startswith(".")}:
            if matches(name, other):
                result.add(name)
        for suffix in src["s"]:
            child = regional.CHILD + suffix.removeprefix(".")
            if len(child) <= 253 and matches(child, other):
                result.add(child)
                if children is not None:
                    children.add(child)
    if regex_probes is not None:
        # Two patterns can intersect without either side listing the matching name.
        for pattern in left["r"] | right["r"]:
            for host in witnesses(pattern):
                if host not in result and matches(host, left) and matches(host, right):
                    regex_probes.add(host)
    return result


def compact_profile(config, plan, folded):
    """Use catalog order without optional brands. Preserve the actual preset's defense layers."""
    stock = [k for k, part, _, _ in plan if part == "names" and k + ".names" not in folded]
    profile = dict(config)
    for section in ("route", "dns"):
        slots = {}
        defenses = []
        for row in config[section]["rules"]:
            tag = row.get("rule_set", [""])[0]
            if row.get("type") == "logical" or tag.startswith("rrfilter.") or tag == "rr.ads-cn-extra.names":
                defenses.append(row)
            elif tag.startswith("rr.") and tag.endswith(".names"):
                key = tag.split(".")[1]
                if key in slots:
                    raise ValueError(f"Duplicate {section} binding at {key}")
                slots[key] = row
        ordered = [slots[key] for key in stock]
        at = stock.index("PfAdsSafe")
        ordered[at:at] = defenses
        profile[section] = dict(config[section], rules=ordered)
    return profile


def compare(hosts, actual, reference, *, emit=False, decoded=None, children=(), regex_probes=(), groups=None):
    """Emit one JSON record per conflicting witness. Never print labels, configs or URLs."""
    def planes(host, lookup):
        try:
            hit = lookup(host)
            return hit, hit
        except FirstHitMismatch as split:
            return split.route, split.dns

    def record(route, dns):
        return {side: {"group": key, "direction": direction}
                for side, (key, direction) in (("route", route), ("dns", dns))}

    count, standalone = 0, []
    for host in sorted(hosts):
        route, dns = planes(host, actual)
        base_route, base_dns = planes(host, reference)
        if route == dns and base_route == base_dns and route[1] == base_route[1]:
            continue
        if count == 0:
            first = host
        count += 1
        probe, root = "apex", host
        if host in children:
            probe, root = "child", host.removeprefix(regional.CHILD)
        elif host in regex_probes:
            probe, root = "regex", None  # A generated example cannot establish a suffix.
        terms = suffixes(host)
        row = {"event": "regional_conflict", "host": host, "probe": probe, "root": root,
               "desktop": record(route, dns), "compact": record(base_route, base_dns),
               "matches": {group: sorted(k for k in keys if matches(host, decoded[k], terms))
                           for group, keys in (groups or {}).items()}}
        line = json.dumps(row, separators=(",", ":"))
        if not emit:
            standalone.append(line)  # Standalone negative tests must not look like release failures.
        else:
            print(line, flush=True)
    if count:
        detail = "\n" + "\n".join(standalone) if standalone else " See regional_conflict records."
        raise ValueError(f"Review {count} desktop / compact differences, first at {first!r}.{detail}")


def telemetry_hits(decoded, protection):
    # Use the independently decoded binaries, never infer the expected
    # rejection from the template being verified. No other pack qualifies.
    hits = {}
    for host in balanced_hosts(protection):
        terms = suffixes(host)
        if any(matches(host, decoded[k], terms) for k in ("ad-guard-cn", "ad-guard-world")):
            continue
        root = host.removeprefix(regional.CHILD)
        unreviewed = terms - {root}
        for key, data in decoded.items():
            if not (shard(key, "balanced-combined") or shard(key, "global-pro")):
                continue
            # The same shard can contain both the reviewed host and a wider parent.
            if not data["s"].isdisjoint(unreviewed) or any(rx.search(host) for rx in data["r"]):
                raise ValueError(f"Review broader telemetry filter at {host} in {key}")
            if host in data["d"] or root in data["s"]:
                if host in hits:
                    raise ValueError(f"Review duplicate telemetry filter at {host} in {hits[host]} and {key}")
                hits[host] = key
    return hits


def audit(config, decoded, labels, plan, folded, verdict, manual, *, manual_config=None):
    spec = regional.load_policy()
    targets = regional.witnesses(spec)
    overrides = {}
    children = set()
    for item in regional.rows(spec):
        host, key = item["value"], item["desktop"]
        if overrides.setdefault(host, key) != key:
            raise ValueError("Ambiguous platform at " + host)
        if item["kind"] == "suffix":
            overrides[regional.CHILD + host] = key
            children.add(regional.CHILD + host)

    # Report all new conflicts before the per-host automatic and manual assertions.
    baseline = compact_profile(config, plan, folded)
    compact = first_hits(baseline, decoded)
    brands = set(labels) - {row[0] for row in plan} - {"PfTaboola"}
    domestic = {k for k, part, action, _ in plan if part == "names" and action == "direct"
                and k + ".names" not in folded}
    regex_probes = set()
    candidates = overlap_hosts(decoded, brands, domestic, children=children, regex_probes=regex_probes)
    regex_probes.difference_update(targets)
    compare(candidates | targets.keys() | regex_probes, verdict, compact, emit=True,
            decoded=decoded, children=children, regex_probes=regex_probes,
            groups={"brands": brands, "domestic": domestic})

    protection = load_protection()
    filtered = telemetry_hits(decoded, protection)
    if filtered:
        if manual_config is None or not filtered.keys() <= targets.keys():
            raise ValueError("Missing regional control for live advertising protection")
        plain = first_hits(binding_only(config), decoded)
        selected = first_hits(binding_only(manual_config), decoded)
    # A single selector may win normally, sit behind the mainland rule, and
    # cover an overseas child of that rule. Exercise every observed path.
    samples = {}
    actions = Counter()
    for host, goal in targets.items():
        original, chosen = verdict(host), manual(host)
        actions[original[1]] += 1
        if host in filtered:
            expected = (filtered[host], "reject")
            if original != expected or chosen != expected or compact(host) != expected:
                raise ValueError("Regional or manual rule bypassed telemetry protection at " + host)
            # Still prove the original binding, without sending a blocked name
            # through the successful TCP exit probes.
            original, chosen = plain(host), selected(host)
        if original[0] == "Final" or original[1] != goal or chosen != (overrides[host], "proxy"):
            raise ValueError(f"Regional routing at {host}: auto {original}, manual {chosen}, "
                             f"expected {goal} / {overrides[host]}")
        if host not in filtered:
            samples.setdefault((chosen[0], original[0]), host)

    # This host has no independently listed suffix. Its unreviewed children
    # should stay under the broader brand, even in the desktop projection.
    for check in (verdict, compact):
        if check(regional.CHILD + "www.visa.cn")[1] != "proxy":
            raise ValueError("Exact Visa CN exception expanded to unrelated descendants")
    # A brand selection may never reopen a currently blocked advertising/telemetry endpoint.
    blocked = 0
    for host in protection["protected"]:
        protected = compact(host)
        if protected[1] == "reject":
            if verdict(host) != protected or manual(host) != protected:
                raise ValueError(f"Regional or manual rule bypassed protection at {host}: {protected}")
            blocked += 1

    result = {"decisions": len(spec["decisions"]), "boundaries": len(spec["boundaries"]),
              "automatic": dict(actions), "manual": len(overrides) - len(filtered),
              "filtered_telemetry": len(filtered),
              "overlap_hosts": len(candidates), "protected": blocked,
              "selectors": len({key for key, _ in samples}), "selector_paths": len(samples)}
    print("Regional first hits (route + DNS):", result, flush=True)
    return result, {(key, host) for (key, _), host in samples.items()}
