"""First-hit regression only. These witnesses never feed routing or advertising lists."""
from collections import Counter
from hashlib import sha256

from routing_rules.checks.public_services import first_hit, shard
from routing_rules.checks.route_dns_consistency import check_ad_order
from routing_rules.clients.feeds import read
from routing_rules.clients.render_profile import verified_files
from routing_rules.mainland.policy import suffixes
from routing_rules.policy import regional
from routing_rules.security.ad_guards import require_guards


# The one sealed core that can be republished without the new policy.
LEGACY_FEED = "feeds-202612252203-5840c99e87ce-f39df78db48be4e7"
PROTECTED_PROFILES = {"preset", "balanced-cn"}
BALANCED_PROFILES = PROTECTED_PROFILES | {"balanced", "balanced-strict"}


def load_protection():
    doc = read(regional.ROOT / "policies/regional-protection.json")
    spec = regional.load_policy()
    if (not isinstance(doc, dict) or set(doc) != {"schema", "basis", "heavy_strict", "protected", "balanced_telemetry"}
            or type(doc["schema"]) is not int or doc["schema"] != 1 or doc["basis"] != spec["basis"]):
        raise ValueError("Invalid regional protection inventory")
    for key, count in (("heavy_strict", 22), ("protected", 19), ("balanced_telemetry", 2)):
        hosts = doc[key]
        if (not isinstance(hosts, list) or len(hosts) != count
                or not all(isinstance(h, str) and regional.HOST.fullmatch(h) for h in hosts)
                or hosts != sorted(set(hosts))):
            raise ValueError("Truncated or ambiguous regional protection list: " + key)
    roots = {r["value"] for r in regional.rows(spec) if r["kind"] == "suffix"}
    if (not roots.issuperset(doc["heavy_strict"])
            or not set(doc["balanced_telemetry"]) <= set(doc["heavy_strict"])
            or not all(h.startswith("collect.") and regional.witnesses(spec)[h] == "proxy"
                       for h in doc["balanced_telemetry"])
            or set(doc["protected"]) & regional.witnesses(spec).keys()
            or any(not roots.intersection(suffixes(h)) for h in doc["protected"])):
        raise ValueError("Unrelated regional protection witnesses")
    return doc


def balanced_hosts(protection=None):
    """Only reviewed names and their literal boundary probes, never a brand-wide exemption."""
    names = (load_protection() if protection is None else protection)["balanced_telemetry"]
    return frozenset(h for name in names for h in (name, regional.CHILD + name))


def telemetry_hits(matcher, groups, protection):
    """Require a scoped PRO term and its actual counterpart in the enabled combination."""
    guards = [matcher.dataset(part["id"], "names") for part in require_guards(groups)]
    active = {}
    for host in balanced_hosts(protection):
        root = host.removeprefix(regional.CHILD)
        labels = suffixes(host)
        if any(g.matches(host, labels) for g in guards):
            continue
        for layer in ("global-pro", "balanced-combined"):
            winners = []
            for part in groups[layer]["shards"]:
                dataset = matcher.dataset(part["id"], "names")
                if dataset.matches(host, labels):
                    # An approved term must not hide a second match in the same
                    # shard. Leading-dot suffixes only match below their apex.
                    if ((root not in dataset.suffix and host not in dataset.exact)
                            or not dataset.suffix.isdisjoint(labels - {root})
                            or not dataset.children.isdisjoint(labels - {host})
                            or any(term in host for term in dataset.keywords)
                            or any(rx.search(host) for rx in dataset.patterns)):
                        raise ValueError(f"Review broader advertising coverage at {host} in {part['id']}")
                    winners.append(part["id"])
            if layer == "global-pro":
                pro = bool(winners)
            elif winners:
                if not pro or len(winners) != 1:
                    raise ValueError("Review combined telemetry coverage at " + host)
                active[host] = winners[0]
            elif pro:
                raise ValueError("Lost combined PRO coverage at " + host)
    return active


def strict_hosts(protection=None):
    """Only these explicit apices and their literal regression children are eligible."""
    names = (load_protection() if protection is None else protection)["heavy_strict"]
    return frozenset(h for name in names for h in (name, regional.CHILD + name))


def checked_policy(core, matcher):
    """Only the sealed pre-review feed can omit the regional assets altogether."""
    index = read(core.clients / "index.json")
    clients = verified_files(core.clients, index["client_checksums_sha256"])
    bulk = verified_files(core.clients.parent / "data", index["data_checksums_sha256"])
    catalog = read(clients("catalog.json"))
    sources = read(bulk("scenario-sources.json"))
    if (catalog["canonical_tag"] != index["canonical_tag"] or catalog["groups"] != core.groups
            or read(clients("policy.json")) != core.base or read(clients("strict-policy.json")) != core.strict):
        raise ValueError("Regional audit received inconsistent core inputs")
    if not any(g["id"] in regional.GROUPS for g in core.groups):
        revision = sha256((index["client_checksums_sha256"] + index["data_checksums_sha256"]).encode()).hexdigest()[:16]
        expected = "feeds-" + index["canonical_tag"].removeprefix("rules-") + "-" + revision
        if expected == index["feed_tag"] == LEGACY_FEED:
            return None
        raise ValueError("Regional groups missing from an unrecognized core")
    spec = regional.load_policy()
    if sources["evidence"].get(regional.SOURCE) != spec:
        raise ValueError("Regional review evidence differs from the candidate")
    regional.check_catalog(matcher, sources["groups"], spec)
    for key in regional.project(spec):
        clients(f"sing-box/{key}.json")
        clients(f"sing-box/{key}.srs")
    return spec


def check_order(program, expected):
    check_ad_order(program["order"])
    active = [r for r in program["order"] if r["id"] in regional.GROUPS]
    if [r["id"] for r in active] != expected:
        raise ValueError("Incomplete or misplaced regional policy")
    for row in active:
        key = row["id"]
        action, dns = ("direct", "adg") if regional.GROUPS[key][0] == "direct" else ("default", "remote")
        if (row["part"] != "names" or (row["outbound"], row["dns"]) != (action, dns)
                or row["file"] != f"sing-box/{key}.srs"):
            raise ValueError("Unexpected regional route or DNS binding: " + key)


def replay(matcher, program, profile, targets, allowed, telemetry=None):
    counts = Counter()
    for host, expected in targets.items():
        owner, route = first_hit(matcher, program, profile, host)
        if profile == "heavy-strict" and host in allowed:
            if (owner, route) != (allowed[host], "reject") or not shard(owner, "global-pro-plus"):
                raise ValueError(f"{profile} {host} lost protection from {allowed[host]} to {owner}")
        elif profile in BALANCED_PROFILES and telemetry and host in telemetry:
            if (owner, route) != (telemetry[host], "reject") or not shard(owner, "balanced-combined"):
                raise ValueError(f"{profile} {host} lost PRO protection from {telemetry[host]} to {owner}")
        elif owner == "Final" or route != expected:
            raise ValueError(f"{profile} {host} matched {owner}={route}, expected regional {expected}")
        counts[route] += 1
    return counts


def current_protection(matcher, groups, hosts, *, heavy=False):
    """Derive today's effective deny set independently of the routing program."""
    guards = [matcher.dataset(p["id"], "names") for p in require_guards(groups)]
    filters = []
    layers = ("global-pro-plus",) if heavy else ("phishing-active", "balanced-combined")
    for layer in layers:
        for part in groups[layer]["shards"]:
            if part["part"] == "names":
                filters.append((part["id"], layer != "phishing-active"))
    if not heavy:
        filters.extend([("ads-cn-extra", False), ("PfAdsSafe", False)])
    active = {}
    for host in hosts:
        labels = suffixes(host)
        for key, guarded in filters:
            if (matcher.dataset(key, "names").matches(host, labels)
                    and not (guarded and any(g.matches(host, labels) for g in guards))):
                active[host] = key
                break
    return active


def check_protected(matcher, program, profile, hosts, active):
    for host in hosts:
        owner, route = first_hit(matcher, program, profile, host)
        if host in active and (owner, route) != (active[host], "reject"):
            raise ValueError(f"{profile} {host} lost protection from {active[host]} to {owner}")


def audit(core, groups, matcher, programs):
    spec = checked_policy(core, matcher)
    if spec is None:
        print(f"\n已核验旧版核心 {LEGACY_FEED}，该批次早于地区审查表。")
        return
    protection = load_protection()
    targets = regional.witnesses(spec)
    allowed = current_protection(matcher, groups, strict_hosts(protection), heavy=True)
    telemetry = telemetry_hits(matcher, groups, protection)
    protected = protection["protected"]
    active = current_protection(matcher, groups, protected)
    mapped = regional.project(spec)
    expected = [key for key in (*regional.EARLY, regional.LATE) if key in mapped]
    print(f"\n### 地区规则首次命中 · 每套方案 {len(targets)} 个主机，逐项核对路由和 DNS")
    print("\n|方案|直连|代理|本期已核实的拦截|本期保护子域|\n|---|---:|---:|---:|---:|")
    for name, program in programs.items():
        check_order(program, expected)
        counts = replay(matcher, program, name, targets, allowed, telemetry)
        status = "—"
        if name in PROTECTED_PROFILES:
            check_protected(matcher, program, name, protected, active)
            status = f"{len(active)}/{len(protected)}"
        print(f"|{name}|{counts['direct']}|{counts['proxy']}|{counts['reject']}|{status}|")
