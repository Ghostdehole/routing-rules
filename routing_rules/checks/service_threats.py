"""Audit each security feed independently of PRO eligibility. No network lookups."""
import argparse
import hashlib
from pathlib import Path

from routing_rules.checks.public_services import first_hit
from routing_rules.clients.feeds import read
from routing_rules.extensions.overlap import read_sets
from routing_rules.security.ad_review import predicates

LAYERS = ("threat-mini", "threat-medium", "phishing-active")


def service_names(core):
    # Include the apex of every suffix, even when it could never qualify
    # for an exact advertising exception. Never invent or resolve subdomains.
    names, terms = set(), 0
    for group in core.groups:
        if (group["program"] != "routing" or group["outbound"] == "reject"
                or group["id"].startswith("PfOpt")):
            continue
        for rule in read(core.clients / group["files"]["sing-box"])["rules"]:
            for field in ("domain", "domain_suffix"):
                values = rule.get(field, [])
                if not isinstance(values, list) or not all(isinstance(h, str) and h for h in values):
                    raise ValueError("Malformed service names in " + group["id"])
                # The source DAT retains case. The matcher folds DNS names;
                # count source occurrences verbatim, but only one lookup per name.
                names.update(h.lower() for h in values)
                terms += len(values)
    return names, terms


def compare(layer, rows, names, review):
    if not rows or (layer == "phishing-active" and any(kind != "domain" for kind, _ in rows)):
        raise ValueError("Empty or broadened security layer " + layer)
    matches = predicates(rows)
    # Check the old, narrower report on its own denominator. Evidence may
    # contain hosts outside any service, so do not count them as services.
    evidence = set(review["evidence"])
    prior = evidence | {row["host"] for row in review["unverified"]}
    hits = {h for h in names if matches(h)}
    scoped = (hits & prior) | {h for h in prior - names if matches(h)}
    if sorted(scoped) != review["security_overlap"][layer]:
        raise ValueError("PRO-scoped security report disagrees for " + layer)
    if layer == "threat-mini" and sorted(scoped & evidence) != review["excluded_by_threat_mini"]:
        raise ValueError("Mini and advertising exceptions disagree")
    return hits, hits - prior


def replay(matcher, program, layer, winners, hosts):
    for host in sorted(hosts):
        owner, route = first_hit(matcher, program, layer, host)
        if owner not in winners or route != "reject":
            raise ValueError(f"{layer} expected its own rejection for {host}, got {owner}/{route}")


def audit(core, root, groups):
    from routing_rules.extensions.policy import render_program
    from routing_rules.extensions.testing import matcher_for

    review = read(root / "ad-review.json")
    names, terms = service_names(core)
    if not names or terms != review["checked_service_terms"] or set(review["security_overlap"]) != set(LAYERS):
        raise ValueError("Incomplete service or threat inventory")
    matcher = matcher_for(core, root, groups)
    checked, extra = set(), set()
    print(f"### 业务名称与独立威胁包 · {terms} 条完整域名或后缀记录，去重后 {len(names)} 个名称")
    print("逐包单独启用并核对路由和 DNS 首条拒绝。每个后缀只计其根名。重合本身不判定恶意或误拦。")
    print("\n|单独启用|业务命中|其中在广告复核范围外|命中名称 SHA-256|\n|---|---:|---:|---|")
    for layer in LAYERS:
        group = groups[layer]
        if group["family"] != "filter" or group["part"] != "names" or group["choices"] != ["reject"]:
            raise ValueError("Invalid security layer " + layer)
        # Recheck each digest and count before trusting membership.
        (_, _, rows), = read_sets(root, {layer: group})
        hits, unseen = compare(layer, rows, names, review)
        winners = {shard["id"] for shard in group["shards"]}
        if len(winners) != len(group["shards"]) or not winners:
            raise ValueError("Invalid security shard IDs " + layer)
        replay(matcher, render_program(core, groups, {layer: "reject"}), layer, winners, hits)
        checked.update(hits)
        extra.update(unseen)
        fingerprint = hashlib.sha256("".join(h + "\n" for h in sorted(hits)).encode()).hexdigest()
        print(f"|{layer}|{len(hits)}|{len(unseen)}|{fingerprint}|")
    print(f"\n三包合计涉及 {len(checked)} 个不同业务名称，其中 {len(extra)} 个在广告复核范围外。")


if __name__ == "__main__":
    from routing_rules.extensions.catalog import Core

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path)
    parser.add_argument("extensions", type=Path)
    args = parser.parse_args()
    audit(Core(args.core), args.extensions, read(args.extensions / "index.json")["groups"])
