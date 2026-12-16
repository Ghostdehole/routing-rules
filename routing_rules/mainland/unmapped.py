"""Literal coverage of unmapped GeoSite expressions, independent of routing or blocking."""
from collections import Counter
from functools import lru_cache
from pathlib import Path

from routing_rules.clients.feeds import KINDS, domain_tag, read
from routing_rules.core.geo import tags
from routing_rules.mainland.compare import _coverage, _domain_set, _rules


def _ads(document):
    """A standalone IP clause is irrelevant. A mixed clause cannot be flattened."""
    rules = document["rules"]
    literals = []
    for rule in rules:
        if set(rule) == {"ip_cidr"}:
            continue
        literals.append(rule)
    if not literals:
        return set()
    return _domain_set(_rules({**document, "rules": literals}, KINDS, singletons=True),
                       allow_dot=True)


def _proven(kind, value, matchers):
    # Callers exclude keywords and regexes, even when textually identical.
    return ((kind, value) in matchers
            or _coverage(kind, value, matchers) == "covered_by_suffix")


def breakdown(canonical: Path, docs: dict, groups: dict) -> dict:
    """Prove whole-expression containment in each set separately.

    Counts refer to distinct matchers within each file. They do not imply
    matching attribute labels, an active ad filter, or any effective outbound.
    """
    missing = sorted(name for name, group in groups.items()
                     if group["status"] == "unmapped" and name.startswith("geosite-"))
    if not missing:
        return {}
    site = tags((canonical / "geosite.dat").read_bytes())
    ads = _ads(read(canonical / "ads.json"))

    @lru_cache(maxsize=1)
    def base_matchers(tag):
        if tag not in site:
            return set()
        return _domain_set(domain_tag(site[tag]), allow_dot=False)

    result = {}
    for name in missing:
        tag = name.removeprefix("geosite-").removesuffix(".srs").partition("@")[0].lower()
        parent = base_matchers(tag)
        expressions = _domain_set(_rules(docs[name], KINDS, singletons=True), allow_dot=True)
        total = len(expressions)
        if total != groups[name]["official"]:
            raise ValueError("Unmapped group count changed: " + name)
        by_parent = by_ads = both = opaque = 0
        for kind, value in expressions:
            if kind not in ("domain", "domain_suffix"):
                opaque += 1
                continue
            p = _proven(kind, value, parent)
            a = _proven(kind, value, ads)
            by_parent += p
            by_ads += a
            both += p and a
        result[name] = {"total": total, "parent_available": tag in site,
                        "parent_proven": by_parent, "ads_proven": by_ads,
                        "both_proven": both, "opaque": opaque,
                        "inconclusive": total - by_parent - by_ads + both}
    return result


def replay_literals(docs, gaps, engine):
    """One offline witness per distinct literal; never request any matching endpoint."""
    witnesses = set()
    unknown = set()
    for name in gaps:
        for kind, value in _domain_set(_rules(docs[name], KINDS, singletons=True), allow_dot=True):
            if kind == "domain" or (kind == "domain_suffix" and not value.startswith(".")):
                witnesses.add(value)
            elif kind == "domain_suffix":
                witnesses.add("sample" + value)
            else:
                unknown.add((kind, value))
    with_ads, without_ads = Counter(), Counter()
    changed = 0
    for host in sorted(witnesses):
        rule, action = engine.choose(host)
        other_rule, other_action = engine.choose(host, ads=False)
        with_ads[action] += 1
        without_ads[other_action] += 1
        changed += (rule, action) != (other_rule, other_action)
    return {"distinct_witnesses": len(witnesses), "opaque_expressions": len(unknown),
            "ads_on": dict(with_ads), "ads_off": dict(without_ads), "first_match_changed": changed,
            "scope": "One representative per literal (suffix apex or one strict child), "
                     "deduplicated across groups. No assumptions about every subdomain or application."}
