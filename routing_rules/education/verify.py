"""Audit published evidence, both compiled education assets and the ordered default policy offline."""
from collections import Counter, defaultdict
from ipaddress import ip_network
from pathlib import Path
import subprocess
import tempfile

from routing_rules.clients.feeds import KINDS, curated_rows, domain_tag, read
from routing_rules.core.address_space import AddressSpace as Space
from routing_rules.core.geo import cidrs, tags
from routing_rules.mainland.education import _homepages
from routing_rules.mainland.policy import suffixes
from routing_rules.education.crosscheck import classify
from routing_rules.education.directory import valid_host, validate_source
from routing_rules.education.education_assets import merge_direct_rules
from routing_rules.education.federation import validate as validate_federation
from routing_rules.education.public_directories import directory_facts
from routing_rules.education.ror import RECORD, validate_snapshot
from routing_rules.education.roster import validate as validate_roster
from routing_rules.education.rules import LABELS, name_key, validate_fact
from routing_rules.education.supplements import (campus_facts, load_supplement, reviewed_campus_zones,
                                                 verify_affiliations)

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


def education_terms(folder, hosts, zones, networks):
    """Reconstruct exactly the authorized union, independent of candidate-only leads."""
    policy = read(ROSTER_RECORD.parents[1] / "policies/education.json")
    site = tags((folder / "geosite.dat").read_bytes())
    rules = [{"domain": list(hosts)}, {"domain_suffix": list(zones)},
             {"ip_cidr": [str(net) for net in networks]}]
    for group in policy["groups"].values():
        rules.extend({k: group[k]} for k in (*KINDS, "ip_cidr") if group.get(k))
        for tag in group["geosite"]:
            rules.extend({kind: [value]} for kind, value in domain_tag(site[tag]))
    return curated_rows({"rules": merge_direct_rules(rules)})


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
    # cn-supplement additionally contains non-education rules. The dedicated
    # education asset must not silently widen an exact host to a whole zone.
    if name == "education-direct" and pairs != education_terms(folder, hosts, zones, networks):
        raise ValueError("education-direct: matchers differ from reviewed evidence and policy")


def report_leads(folder, report):
    """Recover the full reviewed revision when available, including identity conflicts."""
    source = report["homepage_directory"]
    validate_source(source)
    pinned = read(folder / "homepage-leads.json")
    if source["source"] != pinned["source"]:
        # A newer release only publishes the leads associated with matched names.
        matched = {s["code"]: {"name": s["name"], "hosts": s["homepage_leads"]}
                   for s in report["schools"] if s.get("homepage_leads")}
        return {**source, "schools": matched}, False
    if source["sha256"] != pinned["sha256"]:
        raise ValueError("Reviewed homepage directory digest mismatch")
    mismatched = 0
    for row in report["schools"]:
        item = pinned["schools"].get(row["code"])
        renamed = item is not None and name_key(item["name"]) != name_key(row["name"])
        mismatched += renamed
        if (item["hosts"] if item and not renamed else []) != row.get("homepage_leads", []):
            raise ValueError("Homepage leads disagree with the reviewed directory")
    if mismatched != report["counts"].get("directory_name_mismatches", 0):
        raise ValueError("Incorrect university name mismatch count")
    return pinned, True


def inspect_evidence(report):
    """Rebuild the Ministry identity digest from the release, then validate each assertion."""
    rows = report["schools"]
    roster = [{k: row[k] for k in ("name", "code", "province", "type", "location", "level") if k in row}
              for row in rows]
    validate_roster(roster, report["roster_source"])
    # Do not let a self-consistent change to a release and its digest replace the reviewed list.
    validate_roster(roster, read(ROSTER_RECORD))
    # Recompute the ceiling from reviewed files, independently of the report.
    # Exact public hosts need no suffix grant. A blanked-out live contender
    # must never be enough to turn a reviewed shared zone into a private one.
    folder = ROSTER_RECORD.parent
    manual = read(folder / "evidence.json")["schools"]
    provinces = read(folder / "provincial-websites.json")["schools"]
    directories = directory_facts(report["public_directories"], roster)
    directory, full_directory = report_leads(folder, report)
    validate_snapshot(report["ror_directory"])
    additions, secondary, pending = load_supplement(folder, roster, directory)
    verify_affiliations(rows, additions)
    observed = {row["code"]: set(row.get("homepage_leads", [])) for row in rows}
    for row in rows:
        official = row["services"]["official"]
        observed[row["code"]].update(f["domain"] for f in official.get("evidence", []) if "domain" in f)
        if "corroboration" in official:
            observed[row["code"]].add(official["corroboration"]["domain"])
    campus, _ = campus_facts(read(folder / "campus-references.json"), roster, observed,
                             reviewed=reviewed_campus_zones(folder, roster))
    combined, withheld = {}, set()
    if "wikidata_check" in report:
        combined, withheld = classify(read(ROSTER_RECORD.with_name("website-crosschecks.json")),
                                      report["wikidata_check"], roster, directory)
        if full_directory and (report["counts"].get("pending_secondary") != pending
                               or report["counts"].get("pending_crosschecks") != len(withheld)):
            raise ValueError("Inconsistent pending university directory counts")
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
        code = row["code"]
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
        if active:
            reasons = {None}
        elif code in withheld:
            reasons = {"withheld"}
        elif candidates:
            reasons = {"insufficient_evidence"}
        elif full_directory:
            reasons = {"name_mismatch" if code in directory["schools"] else "no_matching_lead"}
        else:
            reasons = {"name_mismatch", "no_matching_lead"}
        # Newer snapshots omit conflicting leads, so only the pinned revision
        # can independently reproduce every reason for withdrawing a listing.
        if not full_directory and not active and code in combined:
            reasons.add("withheld")
        if row.get("homepage_review") not in reasons:
            raise ValueError("Inconsistent university homepage review reason")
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
            if source == "secondary" and ref != secondary.get(row["code"]):
                raise ValueError("Unreviewed secondary university listing")
            if source == "ror":
                registry = report["ror_directory"]
                entry = registry["schools"].get(row["code"])
                if (not entry or not RECORD.fullmatch(ref["record"])
                        or name_key(entry["name"]) != name_key(row["name"])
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
            reviewed = [fact for source in (manual, additions, campus)
                        for fact in source.get(code, {}).get(kind, [])]
            if kind == "official":
                reviewed.extend(provinces.get(code, []))
            listed = directories.get(kind, {}).get(name_key(row["name"]))
            if listed:
                reviewed.append(listed)
            for fact in facts:
                route = validate_fact(kind, fact, owned)
                if fact not in reviewed:
                    if "domain_suffix" in fact or "covered_by" in fact:
                        raise ValueError("Unreviewed university suffix or scoped service: " + code)
                    raise ValueError(f"Unreviewed university evidence: {code} {kind}")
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
    off_route = {h for h in candidates if
                 tuple(engine.choose(h, ads=mode)[1] for mode in (True, False)) != ("direct", "direct")}
    affected = sum(s["services"]["official"]["status"] == "candidate_only"
                   and not off_route.isdisjoint(s.get("homepage_leads", [])) for s in report["schools"])
    return {"public_hosts": len(hosts), "public_hosts_by_service": {k: len(v) for k, v in services.items()},
            "with_and_without_ads": len(hosts) * 2, "campus_suffixes": len(zones),
            "scoped_references": len(refs), "all_required": complete, "compiled_assets": 2 if binary else 0,
            "ipv4_cidrs": sum(n.version == 4 for n in networks), "ipv6_cidrs": sum(n.version == 6 for n in networks),
            "candidate_hosts": len(candidates), "candidate_already_direct": len(candidates) - len(off_route),
            "candidate_also_official": len(candidates & services["official"]), "candidate_other_schools": affected,
            "candidate_other": len(off_route), "candidate_other_hosts": sorted(off_route)}
