"""Join the Ministry roster to sourced educational routing facts and coverage gaps."""
from collections import Counter, defaultdict
from datetime import date
import ipaddress
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

from routing_rules.education.education_assets import merge_direct_rules
from routing_rules.education.crosscheck import load_crosschecks
from routing_rules.education.directory import valid_host
from routing_rules.education.federation import load_membership
from routing_rules.education.roster import validate as validate_roster
from routing_rules.education.supplements import (campus_facts, load_supplement, reviewed_campus_zones,
                                                 verify_affiliations)

LABELS = {"official": "官网", "authentication": "统一认证", "teaching": "教务",
          "library": "图书馆", "vpn": "校园 VPN", "ipv4": "IPv4", "ipv6": "IPv6",
          "learning": "在线学习"}


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def name_key(name):
    return "".join(unicodedata.normalize("NFKC", name).split())


def validate_fact(category, fact, owned):
    if category not in LABELS:
        raise ValueError("Unknown university service")
    source = urlsplit(fact["source"])
    if (source.scheme not in ("https", "http") or not valid_host(source.hostname)
            or source.username is not None or source.password is not None):
        raise ValueError("Invalid university fact source")
    checked = date.fromisoformat(fact["checked"])
    if "published" in fact and date.fromisoformat(fact["published"]) > checked:
        raise ValueError("Source published after it was checked")
    if "sha256" in fact and not re.fullmatch("[0-9a-f]{64}", fact["sha256"]):
        raise ValueError("Invalid university source hash")
    types = set(fact) & {"domain", "domain_suffix", "covered_by", "cidr"}
    if len(types) != 1:
        raise ValueError("A fact must have exactly one match type")
    kind = types.pop()
    value = fact[kind]
    if category in ("ipv4", "ipv6"):
        if kind != "cidr":
            raise ValueError("Missing school address prefix")
        net = ipaddress.ip_network(value, strict=True)
        if (net.version != int(category[-1]) or not net.is_global or net.is_multicast
                or not net.broadcast_address.is_global or str(net) != value
                or net.prefixlen < (12 if net.version == 4 else 28)):
            raise ValueError(f"Non-public or noncanonical school prefix: {value}")
        return "ip_cidr", value
    if not valid_host(value) or kind == "cidr":
        raise ValueError(f"Invalid university host: {value}")
    if kind == "domain_suffix" and (category != "official" or not value.endswith(".edu.cn")):
        raise ValueError(f"Require exact hosts for shared or non-EDU namespaces: {value}")
    if category in ("authentication", "vpn"):
        if kind != "covered_by" or value not in owned:
            raise ValueError("Service needs a documented routing suffix for this school")
        return None
    if kind == "covered_by":
        raise ValueError("Use a sourced host for public educational services")
    return kind, value


def build_universities(root, dist):
    base = Path(root) / "universities"
    roster = read(base / "roster.json")
    roster_source = read(base / "roster-source.json")
    validate_roster(roster, roster_source)
    federation = load_membership(root, roster)
    evidence = read(base / "evidence.json")
    if evidence["schema"] != 1 or set(evidence["schools"]) - {r["code"] for r in roster}:
        raise ValueError("Evidence schema or Ministry school code mismatch")
    provinces = read(base / "provincial-websites.json")["schools"]
    if provinces.keys() - {r["code"] for r in roster}:
        raise ValueError("Unrecognized school in provincial education department directory")
    current_sources = Path(root) / ".cache/university-public-directories.json"
    sources = read(current_sources if current_sources.is_file() else base / "public-directories.json")
    if set(sources) != {"official", "library"}:
        raise ValueError("Unexpected set of primary school directories")
    directories = {kind: {name_key(n): {"domain": host, "source": src["source"], "checked": src["checked"]}
                          for n, host in src["entries"].items()} for kind, src in sources.items()}
    latest = Path(root) / ".cache/university-directory.json"
    leads = read(latest if latest.is_file() else base / "homepage-leads.json")
    if not re.fullmatch(r"[0-9a-f]{64}", leads["sha256"]) or leads["license"] != "MIT":
        raise ValueError("Missing homepage directory provenance")
    additions, secondary, pending = load_supplement(base, roster, leads)
    crosschecks, withheld, wikidata = load_crosschecks(Path(root), roster, leads)
    known = defaultdict(set)
    for code, lead in leads["schools"].items():
        known[code].update(lead["hosts"])
    for code, ref in crosschecks.items():
        known[code].add(ref["domain"])
    for row in roster:
        code, name = row["code"], name_key(row["name"])
        primary = list(evidence["schools"].get(code, {}).get("official", []))
        primary.extend(provinces.get(code, []))
        primary.extend(additions.get(code, {}).get("official", []))
        if name in directories["official"]:
            primary.append(directories["official"][name])
        known[code].update(f.get("domain") or f["domain_suffix"] for f in primary)
    prior = Path(root) / "previous-universities.json"
    approved = reviewed_campus_zones(base, roster, previous=read(prior) if prior.is_file() else None)
    campus, campus_pending = campus_facts(read(base / "campus-references.json"), roster, known, reviewed=approved)
    current_ror = Path(root) / ".cache/university-ror.json"
    ror = read(current_ror if current_ror.is_file() else base / "ror-websites.json")
    name_counts = Counter(name_key(r["name"]) for r in roster)
    verified = dict.fromkeys(LABELS, 0)
    totals = Counter()
    schools = []
    items = defaultdict(set)
    for school in roster:
        code, name = school["code"], name_key(school["name"])
        facts = {k: list(v) for k, v in evidence["schools"].get(code, {}).items()}
        if code in provinces:
            facts.setdefault("official", []).extend(provinces[code])
        for kind, records in additions.get(code, {}).items():
            facts.setdefault(kind, []).extend(records)
        for kind, records in campus.get(code, {}).items():
            category = facts.setdefault(kind, [])
            for fact in records:
                if fact not in category:
                    category.append(fact)
        if set(facts) - LABELS.keys():
            raise ValueError(f"Unexpected service in evidence for {code}")
        for kind, directory in directories.items():
            if name_counts[name] == 1 and name in directory:
                facts.setdefault(kind, []).append(directory[name])
        owned = {f["domain_suffix"] for f in facts.get("official", []) if "domain_suffix" in f}
        candidate = leads["schools"].get(code, {})
        matches_identity = name_key(candidate.get("name", "")) == name
        candidates = candidate.get("hosts", []) if matches_identity else []
        if candidate and not matches_identity:
            totals["directory_name_mismatches"] += 1
        if any(not valid_host(h) for h in candidates):
            raise ValueError(f"Invalid directory hostname for {code}")
        record = dict(school, services={})
        member = federation["schools"].get(code)
        if member:
            record["carsi_since"] = member["since"]
        for kind in LABELS:
            rows = facts.get(kind, [])
            state = "unverified"
            if rows:
                for fact in rows:
                    route = validate_fact(kind, fact, owned)
                    if route:
                        items[route[0]].add(route[1])
                verified[kind] += 1
                state = "documented"
            elif kind == "official" and candidates:
                state = "candidate_only"
                totals["candidate_only"] += 1
            record["services"][kind] = {"status": state}
            if rows:
                record["services"][kind]["evidence"] = rows
        if candidates:
            totals["with_directory_leads"] += 1
            record["homepage_leads"] = candidates
        registry = ror["schools"].get(code)
        official = record["services"]["official"]
        if registry and name_key(registry["name"]) == name and registry["host"] in candidates:
            host = registry["host"]
            if (not valid_host(host) or not host.endswith(".edu.cn")
                    or not re.fullmatch(r"https://ror\.org/[a-z0-9]{9}", registry["source"])):
                raise ValueError(f"Invalid corroborated university website: {code}")
            items["domain"].add(host)
            official["corroboration"] = {"domain": host, "record": registry["source"],
                                         "directory": leads["source"], "dataset": ror["source"]}
            totals["ror_matches"] += 1
        elif code in secondary and official["status"] == "candidate_only":
            official["corroboration"] = secondary[code]
            items["domain"].add(secondary[code]["domain"])
            totals["secondary_matches"] += 1
        elif code in crosschecks and official["status"] != "documented":
            official["corroboration"] = crosschecks[code]
            items["domain"].add(crosschecks[code]["domain"])
            totals["combined_matches"] += 1
        if "corroboration" in official:
            if official["status"] == "candidate_only":
                totals["candidate_only"] -= 1
            if official["status"] != "documented":
                official["status"] = "corroborated"
                totals["corroborated_only"] += 1
        elif official["status"] != "documented":
            record["homepage_review"] = (
                "withheld" if code in withheld else "name_mismatch" if candidate and not matches_identity
                else "insufficient_evidence" if candidates else "no_matching_lead")
        schools.append(record)
    verify_affiliations(schools, additions)
    rules = merge_direct_rules([{kind: sorted(values)} for kind, values in items.items()])
    homepages = verified["official"] + totals["corroborated_only"]
    required = tuple(k for k in LABELS if k != "learning")
    complete = sum(all(s["services"][k]["status"] in ("documented", "corroborated")
                       for k in required) for s in schools)
    claimants = defaultdict(set)
    for row in schools:
        for host in row.get("homepage_leads", []):
            claimants[host].add(row["code"])
    shared = {host: sorted(group) for host, group in sorted(claimants.items()) if len(group) > 1}
    stats = {"schools": len(schools), **verified, **dict(totals),
             "shared_lead_hosts": len(shared), "schools_with_shared_leads": len(set().union(*shared.values())),
             "routed_homepages": homepages, "pending_secondary": pending, "all_required": complete,
             "pending_crosschecks": len(withheld),
             "campus_references": len(campus), "shared_campus_zones": campus_pending,
             "carsi_members": len(federation["schools"])}
    report = {"schema": 1, "counts": stats, "roster_source": roster_source,
              "required_services": list(required), "federation_directory": federation, "wikidata_check": wikidata,
              "shared_homepage_leads": shared,
              "public_directories": sources, "ror_directory": ror,
              "homepage_directory": {k: v for k, v in leads.items() if k != "schools"},
              "status_meanings": {"documented": "Published evidence for this service or address; not a live connectivity test.",
                                  "corroborated": "Same exact host in multiple school directories. No wildcard.",
                                  "candidate_only": "Directory lead only; excluded from routing.", "unverified": "No verified evidence."},
              "schools": schools}
    (dist / "universities-coverage.json").write_text(
        json.dumps(report, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf8")
    summary = ["# 中国大陆高校分流覆盖", "", f"教育部名单共 {len(schools):,} 所。下表按学校计数，一所学校可出现在多个栏目。",
               "", "| 项目 | 有公开依据 | 待核验 |", "|---|---:|---:|"]
    supported = {**verified, "official": homepages}
    summary.extend(f"| {label} | {supported[k]} | {len(schools) - supported[k]} |" for k, label in LABELS.items())
    summary.extend(["", f"官网一手记录覆盖 {verified['official']:,} 所，另有 {totals['corroborated_only']:,} 所由目录交叉印证。"
                    f"仅有候选的 {totals['candidate_only']:,} 所不会据此添加规则，其余 {len(schools)-homepages-totals['candidate_only']:,} 所暂无匹配地址。",
                    f"同时具备官网、统一认证、教务、图书馆、校园 VPN 和双栈地址依据的有 {complete:,} 所。在线学习单独统计。",
                    f"候选目录有 {len(shared):,} 个相同主机对应不同学校，共涉及 {stats['schools_with_shared_leads']:,} 所。"
                    "逐校记录分别核验，重复候选见 JSON 中的 `shared_homepage_leads`。",
                    f"[CARSI 已上线名单]({federation['source']})与教育部名册精确匹配 {stats['carsi_members']:,} 所，"
                    f"名单核验于 {federation['checked']}。成员身份单独列出，不能证明校内统一认证或 VPN 由某校域承载。",
                    f"按教育部标识码关联官网目录，再用同省同名高校链接印证，精确主机唯一的佐证为 {totals['secondary_matches']:,} 所。"
                    f"未通过本期复核的记录为 {pending:,} 所。第三方目录可能引用同一来源，仅采用精确主机。",
                    f"另有 {totals['combined_matches']:,} 所通过多目录比对，{len(withheld):,} 所暂缓采用。"
                    f"其中使用 Wikidata 的条目复核于 {wikidata['checked']}。跨目录补录的非 .cn 主机要求至少三份目录一致。",
                    f"逐项复核 {len(campus):,} 个具名高校首页的公开导航。{campus_pending:,} 所共享校域或缺少独占依据，"
                    "这些首页中的认证或 VPN 链接不用于扩大后缀范围。",
                    "逐校代码、服务、引用、核验日期及公开地址见同一发行版的 `universities-coverage.json`。",
                    "已收录表示有公开来源。教务和图书馆指公开门户，统一认证和校园 VPN 按所属学校已确认的域名范围统计。"
                    "每个地址族只需有一条经核实的地址证据即计入该校，不能据此推断已涵盖其全部地址。实际出口仍由客户端规则顺序决定。",
                    "", "| 地区 | 学校 | 一手官网 | 目录印证 | 仅有候选 | 暂无候选 | 教务 | 图书馆 | 统一认证 | VPN | IPv4 | IPv6 |",
                    "|---|" + "---:|" * 11])
    by_province = defaultdict(Counter)
    for school in schools:
        by_province[school["province"]].update(["total", school["services"]["official"]["status"]])
        by_province[school["province"]].update(k for k, v in school["services"].items()
                                              if v["status"] == "documented")
    for province, data in sorted(by_province.items()):
        keys = ("total", "documented", "corroborated", "candidate_only", "unverified",
                "teaching", "library", "authentication", "vpn", "ipv4", "ipv6")
        summary.append(f"| {province} | " + " | ".join(str(data[k]) for k in keys) + " |")
    (dist / "universities-coverage.md").write_text("\n".join(summary) + "\n", encoding="utf8")
    return rules, stats
