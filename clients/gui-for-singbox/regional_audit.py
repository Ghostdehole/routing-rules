"""Compare the compact policy with the generated desktop's additional brands offline."""
from collections import Counter

from domain_replay import first_hits
from routing_rules.policy import regional
from routing_rules.checks.regional_profiles import load_protection


def overlap_hosts(decoded, brands, domestic):
    """Witness literal intersections in either direction and test patterns against those names."""
    def union(keys):
        merged = {k: set() for k in ("d", "s", "r")}
        for key in keys:
            for kind, terms in decoded[key].items():
                merged[kind].update(terms)
        return merged

    def matches(name, data):
        parts = name.split(".")
        return (name in data["d"] or any(".".join(parts[i:]) in data["s"] for i in range(len(parts)))
                or any(rx.search(name) for rx in data["r"]))

    left, right = union(brands), union(domestic)
    result = set()
    for src, other in ((left, right), (right, left)):
        for name in src["d"] | src["s"]:
            if matches(name, other):
                result.add(name)
            if name in src["s"]:
                child = regional.CHILD + name
                if len(child) <= 253 and matches(child, other):
                    result.add(child)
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


def compare(hosts, actual, reference):
    differences = []
    for host in sorted(hosts):
        selected, baseline = actual(host), reference(host)
        if selected[1] != baseline[1]:
            differences.append((host, selected, baseline))
    if differences:
        raise ValueError(f"Review {len(differences)} desktop / compact differences: {differences[:12]}")


def audit(config, decoded, labels, plan, folded, verdict, manual):
    spec = regional.load_policy()
    targets = regional.witnesses(spec)
    overrides = {}
    for item in regional.rows(spec):
        host, key = item["value"], item["desktop"]
        if overrides.setdefault(host, key) != key:
            raise ValueError("Ambiguous platform at " + host)
        if item["kind"] == "suffix":
            overrides[regional.CHILD + host] = key

    compact = first_hits(compact_profile(config, plan, folded), decoded)
    # A single selector may win normally, sit behind the mainland rule, and
    # cover an overseas child of that rule. Exercise every observed path.
    samples = {}
    for host, goal in targets.items():
        original, chosen = verdict(host), manual(host)
        if original[1] != goal or chosen != (overrides[host], "proxy"):
            raise ValueError(f"Regional routing at {host}: auto {original}, manual {chosen}, "
                             f"expected {goal} / {overrides[host]}")
        samples.setdefault((chosen[0], original[0]), host)

    # Recompute on each release. New collisions need a review even with an unchanged ledger.
    brands = set(labels) - {row[0] for row in plan} - {"PfTaboola"}
    domestic = {k for k, part, action, _ in plan if part == "names" and action == "direct"
                and k + ".names" not in folded}
    candidates = overlap_hosts(decoded, brands, domestic)
    compare(candidates | targets.keys(), verdict, compact)
    # This host has no independently listed suffix. Its unreviewed children
    # should stay under the broader brand, even in the desktop projection.
    for check in (verdict, compact):
        if check(regional.CHILD + "www.visa.cn")[1] != "proxy":
            raise ValueError("Exact Visa CN exception expanded to unrelated descendants")
    # A brand selection may never reopen a currently blocked advertising/telemetry endpoint.
    blocked = 0
    for host in load_protection()["protected"]:
        protected = compact(host)
        if protected[1] == "reject":
            if verdict(host) != protected or manual(host) != protected:
                raise ValueError(f"Regional or manual rule bypassed protection at {host}: {protected}")
            blocked += 1

    result = {"decisions": len(spec["decisions"]), "boundaries": len(spec["boundaries"]),
              "automatic": dict(Counter(targets.values())), "manual": len(overrides),
              "overlap_hosts": len(candidates), "protected": blocked,
              "selectors": len({key for key, _ in samples}), "selector_paths": len(samples)}
    print("Regional first hits (route + DNS):", result, flush=True)
    return result, {(key, host) for (key, _), host in samples.items()}
