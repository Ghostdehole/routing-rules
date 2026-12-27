"""Check representative platform, education, advertising, source and format boundaries."""
import argparse
from collections import defaultdict
import json
import subprocess
from pathlib import Path
from routing_rules.checks.record_identity import verified_rows
from routing_rules.checks.selector_identity import SelectorAudit
from routing_rules.clients.feeds import FORMATS, SHARED_TYPES, UNIVERSITY_REPORTS, curated_rows, read, verified_release
from routing_rules.delivery.feeds_publish import verify
from routing_rules.clients.feeds_gov import snapshot
from routing_rules.mainland.policy import Replay
from routing_rules.clients.feeds_egern import FIELDS, egern_regex
from routing_rules.clients.feeds_mihomo import mihomo_regex
from routing_rules.clients.feeds_quantumult import qx_context, qx_terms


def check_gov(bulk, clients, group, index, canonical=None):
    ledger = read(bulk / "gov-direct-provenance.json")
    if canonical:
        choose = Replay(canonical).choose
    else:
        # Offline inspection without canonical binaries can still check the
        # reviewed directory, exact host boundaries and recorded decisions.
        recorded = {row["host"]: row for row in ledger["records"] + ledger["excluded"]}

        def choose(host, ads):
            return recorded[host]["with_ads" if ads else "without_ads"]

    rules, expected = snapshot(index["canonical_tag"], choose)
    if (ledger != expected or group["outbound"] != "direct" or group["program"] != "routing"
            or "rank" in group or "position" in group
            or index["counts"]["gov_direct_hosts"] != len(expected["records"])
            or read(bulk / "provenance.json")["inputs"]["gov-direct.json"] !=
                {"provenance_file": "gov-direct-provenance.json"}
            or read(bulk / "gov-direct.json") != rules
            or read(clients / group["files"]["sing-box"]) != rules):
        raise ValueError("Public service feed differs from reviewed direct windows")
    return rules["rules"][0]["domain"]


def check_education(clients, bulk, groups, records, canonical=None):
    """Tie all exported education matchers back to both the release and bulk data."""
    if canonical:
        for report in UNIVERSITY_REPORTS:
            if (bulk / report).read_bytes() != (canonical / report).read_bytes():
                raise ValueError("Export changed the university report: " + report)
    for name, pairs in records.items():
        group = groups[name]
        files = group["files"]
        expected = curated_rows(read(clients / files["sing-box"]))
        if (group["outbound"] != "direct" or group["program"] != "routing"
                or not expected or len(pairs) != len(expected) or set(pairs) != expected):
            raise ValueError("Incomplete or duplicated education export: " + name)
        if canonical and (curated_rows(read(canonical / (name + ".json"))) != expected or
                          (clients / files["srs"]).read_bytes() != (canonical / (name + ".srs")).read_bytes()):
            raise ValueError("Education export differs from the canonical release: " + name)


def check_records(bulk, counts, canonical=None, *, audit=None):
    """Verify attribution and totals while retaining only values needed by the other audits."""
    normalized_gov = []
    education = {"education-direct": [], "cn-supplement": []}
    for data, count, unique_key in (("domains.jsonl.gz", "domain_records", "unique_domain_matchers"),
                                    ("ips.jsonl.gz", "ip_records", "unique_ip_prefixes")):
        unique, actual = defaultdict(set), 0
        for row in verified_rows(bulk / data, canonical):
            if audit is not None:
                audit.observe(row)
            if row["group"] == "gov-direct" or row["source"] == "gov-direct.json":
                if (data != "domains.jsonl.gz" or row["source"] != "gov-direct.json"
                        or row["group"] != "gov-direct" or row["kind"] != "domain"):
                    raise ValueError("Unexpected public service matcher")
                normalized_gov.append(row["value"])
            if row["group"] in education or row["source"] in ("education-direct.json", "cn-supplement.json"):
                if (row["group"] not in education or row["source"] != row["group"] + ".json"
                        or (data == "ips.jsonl.gz") != (row["kind"] in ("ipv4", "ipv6"))):
                    raise ValueError("Misattributed education record")
                education[row["group"]].append((row["kind"], row["value"]))
            unique[row["kind"]].add(row["value"])
            actual += 1
        distinct = sum(map(len, unique.values()))
        if (type(counts[count]) is not int or type(counts[unique_key]) is not int
                or actual != counts[count] or distinct != counts[unique_key]):
            raise ValueError("Normalized data count mismatch: " + data)
    return normalized_gov, education


def check(out, compiler, canonical=None):
    clients, bulk = out / "clients", out / "data"
    verify(clients, ("index.json",))
    verify(bulk)
    index = read(clients / "index.json")
    catalog = read(clients / "catalog.json")
    groups = {g["id"]: g for g in catalog["groups"]}
    if (len(groups) != len(catalog["groups"]) or len(groups) != index["counts"]["client_groups"]
            or catalog["canonical_tag"] != index["canonical_tag"]):
        raise ValueError("Incomplete client catalog")
    if canonical:
        if verified_release(canonical)[0] != index["canonical_tag"]:
            raise ValueError("Requested canonical catalog differs from the exported snapshot")
        for row in read(canonical / "policy.json") + read(canonical / "catalog.json"):
            group = groups[row["id"]]
            for field in ("label", "rank", "position", "outbound", "aliases"):
                if row[field] != group.get(field):
                    raise ValueError(f"Client catalog lost {field}: {row['id']}")
    if read(bulk / "provenance.json")["canonical_tag"] != index["canonical_tag"]:
        raise ValueError("Incorrect provenance")
    gov_hosts = check_gov(bulk, clients, groups["gov-direct"], index, canonical)
    coverage = read(clients / index["coverage"])
    if coverage["canonical_tag"] != index["canonical_tag"]:
        raise ValueError("Format coverage refers to another release")
    absent = {g["id"]: g for g in coverage["missing_groups"]}
    for fmt, totals in coverage["formats"].items():
        missing = {key for key, g in groups.items() if fmt not in g["files"]}
        reported = {key for key, gap in absent.items() if fmt in gap["absent"]}
        if missing != reported or totals != {"available": len(groups) - len(missing), "total": len(groups)}:
            raise ValueError("Format coverage and catalog disagree: " + fmt)
    for key, member in {
        "PfLocalDirect": ("domain_suffix", "doevt.top"),
        "PfEducationBistu": ("ipv4", "211.82.96.101/32"),
        "PfEducationChaoxing": ("domain_suffix", "chaoxing.com"),
        "PfYoutube": ("domain_suffix", "youtube.com"),
        "PfTiktok": ("domain_suffix", "tiktok.com"),
        "PfSteamDownloadCn": ("domain", "alibaba.cdn.steampipe.steamcontent.com"),
        "PfSteamDownloadWorld": ("domain_suffix", "steamcontent.com")
    }.items():
        rules = curated_rows(read(clients / groups[key]["files"]["sing-box"]))
        if member not in rules:
            raise ValueError("Missing selector reference: " + key)
    for g in groups.values():
        files = g["files"]
        rules = curated_rows(read(clients / files["sing-box"]))
        if len(rules) != g["matchers"]:
            raise ValueError("Client count mismatch: " + g["id"])
        if (clients / files["srs"]).read_bytes()[:3] != b"SRS":
            raise ValueError("Missing binary rule set: " + g["id"])
        xr = read(clients / files["v2ray-routing"])["routing"]["rules"]
        prefix = {"full": "domain", "domain": "domain_suffix", "keyword": "domain_keyword", "regexp": "domain_regex"}
        decoded = set()
        for route in xr:
            if set(route) not in ({"type", "domain", "outboundTag"}, {"type", "ip", "outboundTag"}):
                raise ValueError("Xray rule would combine domain and IP")
            for val in route.get("domain", []):
                kind, value = val.split(":", 1)
                decoded.add((prefix[kind], value))
            for val in route.get("ip", []):
                decoded.add(("ipv6" if ":" in val else "ipv4", val))
        if decoded != rules:
            raise ValueError("Xray fragment mismatch: " + g["id"])
        egern_rules = {(FIELDS[k], egern_regex(v) if k == "domain_regex" else v) for k, v in rules}
        supported = all(v is not None for _, v in egern_rules)
        if supported != ("egern" in files):
            raise ValueError("Incomplete Egern export: " + g["id"])
        if supported:
            imported, field = set(), None
            for line in (clients / files["egern"]).read_text(encoding="utf-8").splitlines():
                if line.endswith(":") and not line.startswith(" "):
                    field = line[:-1]
                elif field and line.startswith("  - "):
                    imported.add((field, json.loads(line[4:])))
                else:
                    raise ValueError("Malformed Egern group: " + g["id"])
            if imported != egern_rules:
                raise ValueError("Egern matcher mismatch: " + g["id"])
        target_mihomo, target_qx, target_shared = set(), set(), set()
        missing_mihomo, missing_qx, missing_shared = False, False, False
        policy = {"direct": "direct", "reject": "reject"}.get(g["outbound"], "proxy")
        context = qx_context(rules)
        blockers = set()
        for k, v in rules:
            if k == "domain_regex":
                encoded = mihomo_regex(v)
                if encoded is None:
                    missing_mihomo = True
                    blockers.add(("mihomo", k, v))
                else:
                    target_mihomo.add("DOMAIN-REGEX," + encoded)
            elif any(c in v for c in ",\r\n"):
                missing_mihomo = True
                blockers.add(("mihomo", k, v))
            else:
                target_mihomo.add(FORMATS[k][0] + "," + v)
            parts = qx_terms(k, v, context)
            if parts is None:
                missing_qx = True
                blockers.add(("quantumult-x", k, v))
            else:
                target_qx.update(f"{qk},{qv},{policy}" for qk, qv in parts)
            if k in FORMATS and not any(c in v for c in ",\r\n"):
                target_shared.add(FORMATS[k][0] + "," + v)
            elif parts is not None and all(qk in SHARED_TYPES for qk, _ in parts):
                target_shared.update(SHARED_TYPES[qk] + "," + qv for qk, qv in parts)
            else:
                missing_shared = True
                blockers.add(("classical", k, v))
        gap = absent.get(g["id"])
        advertised = {(fmt, b["kind"], b["value"]) for b in gap["blockers"] for fmt in b["formats"]} if gap else set()
        if blockers != advertised:
            raise ValueError("Format report does not list the exact blocking matchers: " + g["id"])
        for fmt, wanted, missing in (("mihomo", target_mihomo, missing_mihomo), ("quantumult-x", target_qx, missing_qx)):
            if (fmt in files) == missing:
                raise ValueError(f"Partial {fmt} group: {g['id']}")
            if not missing and set((clients / files[fmt]).read_text(encoding="utf-8").splitlines()) != wanted:
                raise ValueError(f"Mismatched {fmt} group: {g['id']}")
        if ("classical" in files) == missing_shared or ("classical-yaml" in files) == missing_shared:
            raise ValueError("Partial shared classical group: " + g["id"])
        if not missing_shared:
            classical = (clients / files["classical"]).read_text(encoding="utf-8").splitlines()
            if set(classical) != target_shared:
                raise ValueError("Classical text semantic mismatch")
            payload = (clients / files["classical-yaml"]).read_text(encoding="utf-8").splitlines()
            if payload[0] != "payload:" or [json.loads(line.removeprefix("  - ")) for line in payload[1:]] != classical:
                raise ValueError("YAML payload differs from classical text")
        if "adguard-domains" in files:
            dns = (clients / files["adguard-domains"]).read_text(encoding="utf-8").splitlines()
            if set(dns) != {v if k == "domain" else "||" + v + "^" for k, v in rules if k in ("domain", "domain_suffix")}:
                raise ValueError("AdGuard DNS filter mismatch")
        if g["program"] == "advertising" and g["outbound"] != "reject":
            raise ValueError("Advertising program mixed with routing")
    audit = SelectorAudit(canonical) if canonical else None
    normalized_gov, education = check_records(bulk, index["counts"], canonical, audit=audit)
    if audit:
        print("Verified every selector (groups, memberships):", audit.verify(clients, bulk, groups))
    if canonical is not None:
        print(f"Verified {index['counts']['domain_records']} domain records and "
              f"{index['counts']['ip_records']} IP records against their source groups")
    if normalized_gov != gov_hosts:
        raise ValueError("Normalized public service records differ from the feed")
    university_cases = ()
    if "universities" in read(bulk / "canonical-manifest.json"):
        if (index.get("university_viewer") != index["data"] + "universities-coverage.html"
                or not (bulk / "universities-coverage.html").is_file()):
            raise ValueError("Missing university viewer or invalid release link")
        check_education(clients, bulk, groups, education, canonical)
        university_cases = (("education-direct","shanghai.nyu.edu",True),
                            ("education-direct","www.nyu.edu",False),
                            ("PfDomesticRegion","shanghai.nyu.edu",True))
    for group, value, expected in (
        ("PfSteamDownloadCn", "alibaba.cdn.steampipe.steamcontent.com", True),
        ("PfSteamDownloadCn", "x.alibaba.cdn.steampipe.steamcontent.com", False),
        ("PfSteamDownloadWorld", "cache.steamcontent.com", True),
        ("gov-direct", gov_hosts[0], True), ("gov-direct", gov_hosts[-1], True),
        ("gov-direct", "child." + gov_hosts[0], False), ("gov-direct", "gjzwfw.gov.cn", False),
        ("gov-direct", gov_hosts[0] + ".example.invalid", False), ("gov-direct", "www.nca.gov.cn", False),
        ("PfYoutube", "www.youtube.com", True), ("PfYoutube", "youtube.com.example.invalid", False),
        ("education-direct", "211.82.96.101", True), ("education-direct", "211.82.96.102", False),
        ("education-direct", "api.chaoxing.com", True), ("ads", "inc.bistu.edu.cn", False),
        ("cn-ip", "223.5.5.5", True), ("cn-ip", "2400:3200::1", True), *university_cases):
        target = clients / groups[group]["files"]["srs"]
        result = subprocess.run([compiler, "--disable-color", "rule-set", "match", "-f", "binary", target, value],
                                capture_output=True, text=True)
        msg = (result.stderr + result.stdout).strip().lower()
        if result.returncode == 0 and "match rules." in msg and "not match" not in msg:
            matched = True
        elif (result.returncode == 0 and not msg) or "not match" in msg or "no rule matched" in msg:
            matched = False
        else:
            raise RuntimeError("Unexpected sing-box match result: " + msg)
        if expected != matched:
            raise ValueError(f"Compiled {group} returned {matched} for {value}")
    print("Client catalogs, match methods, rollback artifacts and normalized records checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--sing-box", default="sing-box")
    parser.add_argument("--canonical", type=Path)
    args = parser.parse_args()
    check(args.output, args.sing_box, args.canonical)
