"""Join the Ministry roster to sourced educational routing facts and coverage gaps."""
from collections import Counter, defaultdict
from datetime import date
import ipaddress
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

from education_assets import merge_direct_rules
from university_directory import valid_host

LABELS = {"official": "官网", "authentication": "统一认证", "teaching": "教务",
          "library": "图书馆", "vpn": "校园 VPN", "ipv4": "IPv4", "ipv6": "IPv6",
          "learning": "在线学习"}


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def name_key(name):
    return "".join(unicodedata.normalize("NFKC", name).split())


def validate_fact(category, fact, owned):
    source = urlsplit(fact["source"])
    if source.scheme not in ("https", "http") or not valid_host(source.hostname) or source.username or source.password:
        raise ValueError("Invalid university fact source")
    date.fromisoformat(fact["checked"])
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
    if kind == "domain_suffix" and not value.endswith(".edu.cn"):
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
        if registry and name_key(registry["name"]) == name and registry["host"] in candidates:
            host = registry["host"]
            if (not valid_host(host) or not host.endswith(".edu.cn")
                    or not re.fullmatch(r"https://ror\.org/[a-z0-9]{9}", registry["source"])):
                raise ValueError(f"Invalid corroborated university website: {code}")
            items["domain"].add(host)
            official = record["services"]["official"]
            official["corroboration"] = {"domain": host, "record": registry["source"],
                                         "directory": leads["source"], "dataset": ror["source"]}
            if official["status"] == "candidate_only":
                totals["candidate_only"] -= 1
                official["status"] = "corroborated"
                totals["corroborated_only"] += 1
        schools.append(record)
    rules = merge_direct_rules([{kind: sorted(values)} for kind, values in items.items()])
    stats = {"schools": len(schools), **verified, **dict(totals)}
    report = {"schema": 1, "counts": stats, "roster_source": read(base / "roster-source.json"),
              "public_directories": sources, "ror_directory": ror,
              "homepage_directory": {k: v for k, v in leads.items() if k != "schools"},
              "status_meanings": {"documented": "Published evidence for this service or address; not a live connectivity test.",
                                  "corroborated": "Exact EDU.CN homepage corroborated by ROR and the named homepage directory.",
                                  "candidate_only": "Directory lead only; excluded from routing.", "unverified": "No verified evidence."},
              "schools": schools}
    (dist / "universities-coverage.json").write_text(
        json.dumps(report, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf8")
    summary = ["# 中国大陆高校分流覆盖", "", f"教育部名单共 {len(schools):,} 所。下表按学校计数，一所学校可出现在多个栏目。",
               "", "| 项目 | 有公开依据 | 待核验 |", "|---|---:|---:|"]
    summary.extend(f"| {label} | {verified[k]} | {len(schools) - verified[k]} |" for k, label in LABELS.items())
    summary.extend(["", f"官网缺少一手记录的学校中，{totals['corroborated_only']:,} 所由 ROR 和官网目录交叉印证，"
                    f"{totals['candidate_only']:,} 所仅有第三方候选。前者只收录精确的 .edu.cn 主机，后者仅供查考。",
                    "逐校代码、服务、引用、核验日期及公开地址见同一发行版的 `universities-coverage.json`。",
                    "已收录表示有公开来源。统一认证和校园 VPN 按所属学校已确认的域名范围统计。实际出口仍由客户端规则顺序决定。",
                    "", "| 地区 | 学校 | 一手官网 | 双源印证 | 仅有候选 |", "|---|---:|---:|---:|---:|"])
    by_province = defaultdict(Counter)
    for school in schools:
        by_province[school["province"]].update(["total", school["services"]["official"]["status"]])
    for province, data in sorted(by_province.items()):
        summary.append(f"| {province} | {data['total']} | {data['documented']} | {data['corroborated']} | {data['candidate_only']} |")
    (dist / "universities-coverage.md").write_text("\n".join(summary) + "\n", encoding="utf8")
    return rules, stats
