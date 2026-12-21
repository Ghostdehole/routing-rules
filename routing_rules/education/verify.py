"""Audit published evidence, both compiled education assets and the ordered default policy offline."""
from collections import Counter, defaultdict
from ipaddress import ip_network
from pathlib import Path
import subprocess
import tempfile

from routing_rules.clients.feeds import curated_rows, read
from routing_rules.core.address_space import AddressSpace as Space
from routing_rules.core.geo import cidrs, tags
from routing_rules.mainland.education import _homepages
from routing_rules.mainland.policy import suffixes
from routing_rules.education.crosscheck import classify
from routing_rules.education.directory import valid_host
from routing_rules.education.federation import validate as validate_federation
from routing_rules.education.roster import validate as validate_roster
from routing_rules.education.rules import LABELS, name_key, validate_fact
from routing_rules.education.supplements import campus_facts, reviewed_campus_zones, verify_affiliations

ROSTER_RECORD = Path(__file__).resolve().parents[2] / "universities" / "roster-source.json"


def address_owners(facts):
    """Allow repeated citations, but require human review for cross-school address sharing."""
    unique, active = set(), []
    for code, net in sorted(facts, key=lambda item: (item[1].version, item[1], item[0])):
        active = [(owner, assigned) for owner, assigned in active
                  if assigned.version == net.version and assigned.broadcast_address >= net.network_address]
        if any(code != owner for owner, _ in active):
            raise ValueError("Overlapping public ranges attributed to different universities")
        active.append((code, net))
        unique.add(net)
    return unique


def check_ip_policy(networks, policy, geo):
    for label in ("cn", "us"):
        space = Space(cidrs(geo[label]))
        for net in networks:
            conflict = not space.contains(net) if label == "cn" else space.overlaps(net)
            if conflict:
                raise ValueError(f"Campus address disagrees with GeoIP {label}: {net}")
    # Model direct prefixes from earlier rules before checking any later provider rule.
    remaining = set(networks)
    direct = []
    covered = Space([])
    for row in policy:
        if not remaining:
            break
        if not row.get("ips"):
            continue
        ranges = []
        for expr in row["ips"]:
            if expr.startswith("geoip:"):
                ranges.extend(cidrs(geo[expr[6:].lower()]))
            else:
                ranges.append(ip_network(expr))
        if row["outbound"] == "direct":
            direct.extend(ranges)
            covered = Space(direct)
            remaining = {net for net in remaining if not covered.contains(net)}
        else:
            # A less specific non-direct range cannot undo an earlier direct match.
            # Inspect only still-unmatched intersections, including partial coverage.
            needs_check = Space(remaining)
            for prefix in ranges:
                if not needs_check.overlaps(prefix):
                    continue
                for net in remaining:
                    if net.version == prefix.version and net.overlaps(prefix):
                        intersection = net if net.subnet_of(prefix) else prefix
                        if not covered.contains(intersection):
                            raise ValueError(f"Non-direct policy overlaps an unconfirmed campus range: {row['id']}")
    if remaining:
        raise ValueError("Campus addresses missing from direct policy")


def verify_asset(folder, name, hosts, zones, networks, binary):
    pairs = curated_rows(read(folder / (name + ".json")))
    if binary:
        with tempfile.TemporaryDirectory() as tmp:
            decoded = Path(tmp) / "rules.json"
            subprocess.run([str(binary), "--disable-color", "rule-set", "decompile", "-o", str(decoded),
                            str(folder / (name + ".srs"))], check=True, timeout=60, capture_output=True)
            if curated_rows(read(decoded)) != pairs:
                raise ValueError(f"{name}: compiled artifact differs from its source")
    exact = {v for k, v in pairs if k == "domain"}
    declared = {v for k, v in pairs if k == "domain_suffix"}
    if not zones <= declared:
        raise ValueError(f"{name}: documented campus suffix missing")
    missed = [h for h in hosts if h not in exact and declared.isdisjoint(suffixes(h))]
    if missed:
        raise ValueError(f"{name}: missing educational host {sorted(missed)[0]}")
    addresses = Space(ip_network(v) for k, v in pairs if k in ("ipv4", "ipv6"))
    if any(not addresses.contains(net) for net in networks):
        raise ValueError(f"{name}: gap in a campus network")


def inspect_evidence(report):
    """Rebuild the Ministry identity digest from the release, then validate each assertion."""
    rows = report["schools"]
    roster = [{k: row[k] for k in ("name", "code", "province", "type", "location", "level") if k in row}
              for row in rows]
    validate_roster(roster, report["roster_source"])
    # Do not let a self-consistent change to a release and its digest replace the reviewed list.
    validate_roster(roster, read(ROSTER_RECORD))
    verify_affiliations(rows, {})
    # Recompute the ceiling from reviewed files, independently of the report.
    # Exact public hosts need no suffix grant. A blanked-out live contender
    # must never be enough to turn a reviewed shared zone into a private one.
    folder = ROSTER_RECORD.parent
    manual = read(folder / "evidence.json")["schools"]
    observed = {row["code"]: set(row.get("homepage_leads", [])) for row in rows}
    for row in rows:
        official = row["services"]["official"]
        observed[row["code"]].update(f["domain"] for f in official.get("evidence", []) if "domain" in f)
        if "corroboration" in official:
            observed[row["code"]].add(official["corroboration"]["domain"])
    campus, _ = campus_facts(read(folder / "campus-references.json"), roster, observed,
                             reviewed=reviewed_campus_zones(folder, roster))
    combined = {}
    if "wikidata_check" in report:
        leads = {"source": report["homepage_directory"]["source"], "schools": {
            s["code"]: {"name": s["name"], "hosts": s["homepage_leads"]}
            for s in rows if s.get("homepage_leads")}}
        combined, _ = classify(read(ROSTER_RECORD.with_name("website-crosschecks.json")),
                               report["wikidata_check"], roster, leads)
    if "federation_directory" in report or "carsi_members" in report["counts"]:
        members = validate_federation(report["federation_directory"], roster)["schools"]
        if (len(members) != report["counts"]["carsi_members"] or
                any(s.get("carsi_since") != members.get(s["code"], {}).get("since") for s in rows)):
            raise ValueError("University federation membership mismatch")
    hosts, zones, allocations, references = defaultdict(set), set(), set(), set()
    required = set(LABELS) - {"learning"}
    documented = Counter()
    confirmations = Counter()
    complete = covered = candidate = leads = 0
    claimants = defaultdict(set)
    for row in rows:
        for host in row.get("homepage_leads", []):
            claimants[host].add(row["code"])
    shared = {h: sorted(codes) for h, codes in claimants.items() if len(codes) > 1}
    if ("shared_homepage_leads" in report or "shared_lead_hosts" in report["counts"]) and (
            report.get("shared_homepage_leads") != shared or report["counts"].get("shared_lead_hosts") != len(shared)
            or report["counts"].get("schools_with_shared_leads") != len(set().union(*shared.values()))):
        raise ValueError("Incorrect shared university homepage lead report")
    for row in rows:
        services = row["services"]
        if set(services) != set(LABELS):
            raise ValueError("Unexpected university service columns")
        official = services["official"]
        candidates = row.get("homepage_leads", [])
        if any(not valid_host(h) for h in candidates) or len(candidates) != len(set(candidates)):
            raise ValueError("Malformed homepage lead")
        leads += bool(candidates)
        active = _homepages(row, zones)
        if bool(active) != (official["status"] in ("documented", "corroborated")):
            raise ValueError("Inconsistent university homepage evidence")
        if not active and (bool(candidates) != (official["status"] == "candidate_only")):
            raise ValueError("Wrong candidate-only classification")
        if "corroboration" in official:
            ref = official["corroboration"]
            if not active or ("directory" in ref and ref["directory"] != report["homepage_directory"]["source"]):
                raise ValueError("Unexpected university confirmation dataset")
            source = ref.get("kind", "ror")
            if ref["domain"] in shared:
                raise ValueError("Shared homepage lead cannot independently corroborate a university")
            confirmations[source] += 1
            if source == "combined" and ref != combined.get(row["code"]):
                raise ValueError("Unreviewed university cross-check")
            if source == "ror":
                registry = report["ror_directory"]
                entry = registry["schools"].get(row["code"])
                if (not entry or name_key(entry["name"]) != name_key(row["name"])
                        or (entry["host"], entry["source"], registry["source"]) !=
                           (ref["domain"], ref["record"], ref["dataset"])):
                    raise ValueError("University website does not match the ROR record")
        hosts["official"].update(active)
        covered += bool(active)
        if not active:
            candidate += bool(candidates)
            hosts["candidate_only"].update(candidates)
        owned = {v["domain_suffix"] for v in official.get("evidence", []) if "domain_suffix" in v}
        for kind, service in services.items():
            facts = service.get("evidence", [])
            allowed = {"documented", "unverified"}
            if kind == "official":
                allowed.update({"corroborated", "candidate_only"})
            if service["status"] not in allowed:
                raise ValueError("Unsupported university service state")
            documented[kind] += service["status"] == "documented"
            if (service["status"] == "documented") != bool(facts):
                raise ValueError(f"Missing or mislabeled university evidence: {row['code']} {kind}")
            for fact in facts:
                route = validate_fact(kind, fact, owned)
                if ("domain_suffix" in fact or "covered_by" in fact) and (
                        fact not in manual.get(row["code"], {}).get(kind, []) and
                        fact not in campus.get(row["code"], {}).get(kind, [])):
                    raise ValueError("Unreviewed university suffix or scoped service: " + row["code"])
                if route is None:
                    references.add((row["code"], kind, fact["covered_by"]))
                elif route[0] == "ip_cidr":
                    allocations.add((row["code"], ip_network(route[1])))
                else:
                    hosts[kind].add(route[1])
        complete += all(services[k]["status"] in ("documented", "corroborated") for k in required)
    counts = report["counts"]
    if (counts["schools"] != len(rows) or any(counts[k] != documented[k] for k in LABELS)
            or ("wikidata_check" in report and
                any(counts.get(k + "_matches", 0) != confirmations[k] for k in ("ror", "secondary", "combined")))
            or counts.get("corroborated_only", 0) != covered - documented["official"]
            or counts.get("routed_homepages", covered) != covered
            or counts.get("all_required", complete) != complete or counts.get("candidate_only", 0) != candidate
            or counts["with_directory_leads"] != leads or set(report.get("required_services", required)) != required):
        raise ValueError("Inconsistent university coverage counts")
    return hosts, zones, address_owners(allocations), references, complete


def audit_routes(folder, engine, binary=None):
    report = read(folder / "universities-coverage.json")
    if read(folder / "manifest.json")["universities"] != report["counts"]:
        raise ValueError("Manifest disagrees with the university report")
    services, zones, networks, refs, complete = inspect_evidence(report)
    candidates = services.pop("candidate_only", set())
    hosts = set().union(*services.values())
    if not hosts or not networks:
        raise ValueError("Empty university checks")
    for name in ("education-direct", "cn-supplement"):
        verify_asset(folder, name, hosts, zones, networks, binary)
    check_ip_policy(networks, read(folder / "policy.json"), tags((folder / "geoip.dat").read_bytes()))
    for h in sorted(hosts):
        for ads in (True, False):
            rid, action = engine.choose(h, ads=ads)
            if action != "direct":
                raise ValueError(f"Public university host {h} routes to {rid}/{action}, ads={ads}")
    # Leads may happen to match unrelated rules. This does not qualify them for promotion.
    unresolved = sorted(h for h in candidates if
                        any(engine.choose(h, ads=mode)[1] != "direct" for mode in (True, False)))
    return {"public_hosts": len(hosts), "public_hosts_by_service": {k: len(v) for k, v in services.items()},
            "with_and_without_ads": len(hosts) * 2, "campus_suffixes": len(zones),
            "scoped_references": len(refs), "all_required": complete, "compiled_assets": 2 if binary else 0,
            "ipv4_cidrs": sum(n.version == 4 for n in networks), "ipv6_cidrs": sum(n.version == 6 for n in networks),
            "candidate_hosts": len(candidates), "candidate_already_direct": len(candidates) - len(unresolved),
            "candidate_other": len(unresolved), "candidate_other_hosts": unresolved}
