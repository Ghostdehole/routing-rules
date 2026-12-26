"""Replay rule-mode TCP/443 domain lookups against decoded, locally verified SRS."""
import json
from collections import Counter
from pathlib import Path
import sys

POLICIES = Path(__file__).resolve().parents[2] / "policies"
sys.path.insert(0, str(POLICIES.parent))
from routing_rules.checks.public_services import accept, load_cases


def verify_services_matrix(verdict):
    cases = load_cases()
    directions = Counter()
    for case in cases:
        owner, direction = verdict(case["host"])
        accept(case, "desktop", owner, direction)
        directions[direction] += 1
    print(f"Public services: {len(cases)} native SRS first hits on both planes, {dict(directions)}", flush=True)
    return {"hosts": len(cases), "directions": dict(directions)}


def first_hits(config, decoded):
    """Keep actual row order, logical exceptions and selector defaults on both planes."""
    out = {o["tag"]: o for o in config["outbounds"]}
    dns_type = {"Local-DNS": "direct", "Remote-DNS": "proxy"}

    def route_type(tag):
        seen = set()
        while True:
            if tag in seen:
                raise ValueError(f"Selector cycle in the generated test profile at {tag}")
            seen.add(tag)
            dest = out[tag]
            if dest["type"] != "selector":
                return {"direct": "direct", "block": "reject"}.get(dest["type"], "proxy")
            tag = dest.get("default") or dest["outbounds"][0]

    final = {"route": route_type(config["route"]["final"]), "dns": dns_type[config["dns"]["final"]]}
    if final != {"route": "proxy", "dns": "proxy"}:
        raise ValueError(f"Unexpected fallback for unknown hosts in the test profile: {final}")

    def selected(tag):
        if tag.startswith("rrfilter.") or (tag.startswith("rr.") and tag.endswith(".names")):
            key = tag.split(".")[1]
            return key, decoded[key]
        return None

    def compile_row(row):
        if row.get("type") == "logical":
            assert row["mode"] == "and" and not row.get("invert")
            include, exclude = row["rules"]
            assert exclude["invert"] and not include.get("invert")
            return ([selected(t) for t in include["rule_set"]], [selected(t) for t in exclude["rule_set"]])
        entries = [item for t in row.get("rule_set", []) if (item := selected(t))]
        if entries:
            assert not row.get("invert") and row.get("clash_mode") == "rule"
        return entries, []

    programs = {}
    for section in ("route", "dns"):
        rows = []
        for row in config[section]["rules"]:
            included, excluded = compile_row(row)
            if not included:
                continue
            if section == "dns":
                if row["action"] == "predefined":
                    assert row["rcode"] == "NXDOMAIN"
                    direction = "reject"
                else:
                    assert row["action"] == "route"
                    direction = dns_type[row["server"]]
            elif row["action"] == "reject":
                direction = "reject"
            else:
                assert row["action"] == "route"
                direction = route_type(row["outbound"])
            rows.append((included, excluded, direction))
        programs[section] = rows

    def verdict(host):
        parts = host.split(".")
        suffixes = {".".join(parts[i:]) for i in range(len(parts))}
        def match(data):
            return (host in data["d"] or not data["s"].isdisjoint(suffixes)
                    or any(rx.search(host) for rx in data["r"]))
        def resolve(section):
            for included, excluded, direction in programs[section]:
                owner = next((key for key, data in included if match(data)), None)
                if owner and not any(match(data) for _, data in excluded):
                    return owner, direction
            return "Final", final[section]
        route, dns = resolve("route"), resolve("dns")
        if route != dns:
            raise ValueError(f"{host} first-hit mismatch: route {route}, DNS {dns}")
        return route
    return verdict


def bilibili():
    table = json.loads((POLICIES / "bilibili-ads.json").read_bytes())
    blocked = {item["host"] for item in table["hosts"]}
    required = {"cm.bilibili.com", "dataflow.biliapi.com", "apm-misaka.biliapi.net"}
    assert required <= blocked
    allowed = set(table["mixed_use"]) | {
        "www.bilibili.com", "passport.bilibili.com", "pay.bilibili.com",
        "video.cm.bilibili.com", "s1.hdslb.com",
    }
    return blocked, allowed


def verify_domestic(verdict, decoded):
    ads = decoded["ads-cn-extra"]
    denied, allowed = bilibili()
    assert denied <= ads["d"] and ads["s"] and not ads["r"], "Review domestic SRS changes"
    counts = Counter()
    for host in sorted(ads["d"] | ads["s"]):
        for name in ([host, "rr-witness." + host] if host in ads["s"] else [host]):
            key, direction = verdict(name)
            assert direction == "reject", (name, key, direction)
            counts["slot" if key == "ads-cn-extra" else "earlier"] += 1
    for host in sorted(allowed):
        assert verdict(host)[1] == "direct", host
    for host in sorted(denied):
        assert verdict(host + ".example.invalid") == ("Final", "proxy"), host
    print(f"Domestic protection: {len(ads['d'])} exact, {len(ads['s'])} suffix, "
          f"{sum(counts.values())} route + DNS denials ({counts['slot']} at slot), "
          f"{len(allowed)} ordinary hosts and {len(denied)} boundary checks", flush=True)
    return {"exact": len(ads["d"]), "suffix": len(ads["s"]), "blocked_probes": sum(counts.values()),
            "earlier": counts["earlier"], "own_slot": counts["slot"],
            "ordinary": len(allowed), "boundary": len(denied)}
