"""Aggregate released university evidence and replay only public homepage names offline."""
import json
from pathlib import Path
import re

from routing_rules.education.directory import valid_host
from routing_rules.education.crosscheck import check_cross_reference
from routing_rules.education.rules import LABELS, validate_fact
from routing_rules.education.supplements import check_secondary


STATES = ("documented", "corroborated", "candidate_only", "unverified")


def _homepages(school, apexes):
    official = school["services"]["official"]
    state = official["status"]
    if state not in ("documented", "corroborated"):
        return set()
    hosts = set()
    if state == "documented":
        if not official.get("evidence"):
            raise ValueError("Documented homepage has no evidence")
        for fact in official["evidence"]:
            kind, host = validate_fact("official", fact, set())
            if kind == "domain_suffix":
                # Check only the declared apex. Do not generate subdomains.
                apexes.add(host)
            hosts.add(host)
    if state == "corroborated" or "corroboration" in official:
        ref = official.get("corroboration", {})
        host = ref.get("domain")
        if ref.get("kind") == "combined":
            check_cross_reference(school, ref)
            hosts.add(host)
            return hosts
        if not valid_host(host) or host not in school.get("homepage_leads", []) or not ref.get("directory"):
            raise ValueError("Invalid homepage corroboration")
        if ref.get("kind") == "secondary":
            check_secondary(ref)
        elif (ref.get("kind", "ror") != "ror" or not host.endswith(".edu.cn")
              or not re.fullmatch(r"https://ror\.org/[a-z0-9]{9}", ref.get("record", ""))
              or not ref.get("dataset")):
            raise ValueError("Invalid ROR homepage corroboration")
        hosts.add(host)
    return hosts


def overview(canonical: Path, engine) -> dict:
    """Counts only. No probing, inferring IP ownership, or replay of private services."""
    report = json.loads((canonical / "universities-coverage.json").read_bytes())
    if report.get("schema") != 1 or not report.get("schools"):
        raise ValueError("Missing or unsupported university coverage")
    statuses = {name: dict.fromkeys(STATES, 0) for name in LABELS}
    codes, apexes, by_school = set(), set(), []
    for row in report["schools"]:
        code = row["code"]
        if not re.fullmatch(r"[0-9]{10}", code) or code in codes or set(row["services"]) != set(LABELS):
            raise ValueError("Invalid or duplicate school, or incomplete service list")
        codes.add(code)
        for category, service in row["services"].items():
            state = service["status"]
            if (state not in STATES or
                    (category != "official" and state not in {"documented", "unverified"})):
                raise ValueError("Unexpected university evidence state")
            statuses[category][state] += 1
        hosts = _homepages(row, apexes)
        if hosts:
            by_school.append(hosts)

    counts = report["counts"]
    if (counts["schools"] != len(codes)
            or any(counts[k] != v["documented"] for k, v in statuses.items())
            or counts.get("candidate_only", 0) != statuses["official"]["candidate_only"]
            or counts.get("corroborated_only", 0) != statuses["official"]["corroborated"]):
        raise ValueError("University coverage disagrees with published totals")

    distinct = {h for group in by_school for h in group}
    direct = {h for h in sorted(distinct) if engine.choose(h)[1] == "direct"}
    return {
        "schools": len(codes),
        "services": statuses,
        "homepages": {
            "schools_checked": len(by_school),
            "schools_all_direct": sum(group <= direct for group in by_school),
            "distinct_hosts": len(distinct),
            "direct": len(direct),
            "review": len(distinct - direct),
            "suffix_apexes": len(apexes),
        },
    }
