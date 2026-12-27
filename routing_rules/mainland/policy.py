"""Replay public domain samples offline. No DNS resolution or router access."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from functools import lru_cache
import json
import re
import subprocess
from urllib.parse import urlsplit

from routing_rules.clients.feeds import KINDS, curated_rows, domain_tag, read
from routing_rules.core.geo import tags
from routing_rules.core.regex_compat import python_regex
from routing_rules.mainland.directory import service_source

GOVERNMENT_FILES = ("windows.json", "services.json", "hypotheses.json", "industry.json", "cities.json")


def government_samples(folder):
    windows, services, hypotheses, industry, cities = (read(folder / f) for f in GOVERNMENT_FILES)
    return windows, hypotheses, list(samples(windows, services, industry, cities))


def hostname(value):
    if not isinstance(value, str) or not value:
        raise ValueError("Missing host")
    ascii_name = value.removesuffix(".").encode("idna").decode("ascii").lower()
    if (len(ascii_name) > 253 or "." not in ascii_name
            or any(not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
                   for label in ascii_name.split(".")) or ascii_name.split(".")[-1].isdigit()):
        raise ValueError("Expected DNS name")
    return ascii_name


def samples(windows, services, industry=None, cities=None):
    ids = set()
    datasets = [(windows, "windows"), (services, "services")]
    if industry is not None:
        datasets.append((industry, "industry"))
    for data, name in datasets:
        date.fromisoformat(data["as_of"])
        items = data["services" if name == "industry" else name]
        if not items:
            raise ValueError("Empty evidence directory")
        for row in items:
            if (not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", row["id"]) or row["id"] in ids
                    or not row["name"] or row["scope"] not in ("service", "portal", "unknown")
                    or not row["sources"] or len(row["sources"]) != len(set(row["sources"]))):
                raise ValueError("Invalid record in " + name)
            ids.add(row["id"])
            if name == "windows" and row["kind"] not in ("department", "region"):
                raise ValueError("Unknown window category")
            if name == "windows" and row["scope"] == "service":
                service_source(data, row)
            if (name == "windows" and row["scope"] == "portal"
                    and row["sources"][0] in {"department-list", "national"}):
                raise ValueError("A department roster does not establish a portal host")
            if name != "windows" and not row["sector"]:
                raise ValueError("Missing service sector")
            urls = [data["sources"][key] for key in row["sources"]]
            for url in urls:
                parsed = urlsplit(url)
                if parsed.scheme != "https" or not parsed.hostname or parsed.netloc != parsed.hostname:
                    raise ValueError("Invalid evidence URL")
            host = row["host"]
            if (host is None) != (row["scope"] == "unknown"):
                raise ValueError("Service host and evidence scope disagree")
            if host is not None and hostname(host) != host:
                raise ValueError("Host must be canonical ASCII")
            yield {**row, "directory": name, "as_of": data["as_of"], "citations": urls}
    if cities is not None:
        date.fromisoformat(cities["as_of"])
        if not cities["records"]:
            raise ValueError("Empty municipal directory")
        for row in cities["records"]:
            url = urlsplit(row["url"])
            host = hostname(url.hostname)
            key = "city-" + host.replace(".", "-")
            if (url.scheme != "https" or url.netloc != host or not host.endswith(".gov.cn")
                    or not row["city"].strip() or not row["sector"].strip() or key in ids):
                raise ValueError("Invalid municipal portal")
            ids.add(key)
            yield {"id": key, "name": row["city"] + row["sector"], "sector": row["sector"],
                   "city": row["city"], "host": host, "scope": "portal", "directory": "cities",
                   "as_of": cities["as_of"], "sources": [key], "citations": [row["url"]]}


class DomainSet:
    """Match canonical GeoSite terms in the same order-independent way as check.py."""
    def __init__(self, entries):
        self.exact, self.suffix, self.patterns, self.keywords = set(), set(), [], []
        self.children = set()
        for kind, val in entries:
            if not isinstance(val, str) or not val:
                raise ValueError("Empty or invalid domain expression")
            if kind == "domain":
                self.exact.add(val.lower())
            elif kind == "domain_suffix":
                # sing-box uses a leading dot to exclude the suffix apex.
                if val.startswith("."):
                    if val == "." or val.startswith(".."):
                        raise ValueError("Invalid strict domain suffix")
                    self.children.add(val[1:].lower())
                else:
                    self.suffix.add(val.lower())
            elif kind == "domain_regex":
                # The query name is already canonical. Preserve the expression's
                # own case and flags, including \S and an explicit (?i).
                self.patterns.append(python_regex(val))
            elif kind == "domain_keyword":
                self.keywords.append(val.lower())
            else:
                raise ValueError("Unsupported expression: " + kind)

    def matches(self, host, suffixes):
        return (host in self.exact or not self.suffix.isdisjoint(suffixes)
                or (self.children and any(s != host and s in self.children for s in suffixes))
                or any(term in host for term in self.keywords)
                or any(regex.search(host) for regex in self.patterns))


def suffixes(host):
    parts = host.split(".")
    return {".".join(parts[i:]) for i in range(len(parts))}


class Replay:
    def __init__(self, canonical):
        data = tags((canonical / "geosite.dat").read_bytes())

        @lru_cache(None)
        def group(spec):
            tag, _, attr = spec.partition("@")
            entries = domain_tag(data[tag])
            return DomainSet(pair for pair, attrs in entries.items()
                             if not attr or any(json.loads(a)["key"].lower() == attr for a in attrs))

        ads = DomainSet((kind, value) for kind, value in curated_rows(read(canonical / "ads.json"))
                        if kind in KINDS)
        self.rows = []
        self.country = group("cn")
        for row in read(canonical / "policy.json"):
            terms, groups = set(), []
            for expr in row["domains"]:
                kind, value = expr.split(":", 1)
                if kind == "geosite":
                    groups.append(group(value))
                elif expr == "rule-set:local:/usr/share/routing-rules/current/ads.srs":
                    groups.append(ads)
                else:
                    terms.add(({"domain": "domain_suffix", "full": "domain", "regexp": "domain_regex"}[kind], value))
            if terms:
                groups.append(DomainSet(terms))
            self.rows.append((row["id"], row["outbound"], groups))

    def choose(self, host, ads=True):
        labels = suffixes(host)
        for rid, outbound, groups in self.rows:
            if not ads and rid == "PfAdsSafe":
                continue
            if any(g.matches(host, labels) for g in groups):
                return rid, outbound
        return "Default", "default"


def srs_match(binary, rule, host):
    p = subprocess.run([str(binary), "--disable-color", "rule-set", "match", "-f", "binary",
                        str(rule), host], capture_output=True, timeout=15)
    msg = (p.stdout + p.stderr).decode("utf8", "replace").lower()
    if "not match" in msg or "no rule matched" in msg or (p.returncode == 0 and not msg.strip()):
        return False
    if p.returncode == 0 and "match rules." in msg:
        return True
    raise ValueError("Unexpected result from sing-box")


# Check against fixed user-facing business distinctions. Default is selectable;
# an unmatched domain remains subject to subsequent IP rules on the device.
CASES = {
    "www.gov.cn.example.invalid": "Default",
    "www.12306.cn.example.invalid": "Default",
    "sample.政务": "direct",
    "www.nyu.edu": "Default",
    "shanghai.nyu.edu": "PfDomesticRegion",
    "shanghai.nyu.edu.example.invalid": "Default",
    "www.chaoxing.com": "PfEducationChaoxing",
    "www.taobao.com": "direct",
    "www.deepseek.com": "PfDomesticRegion",
    "login.partner.microsoftonline.cn": "PfDomesticRegion",
    "www.google.cn": "PfDomesticRegion",
    "WX.QQ.COM.": "PfWechat",
    "stun.weixin.qq.com": "PfWechat",
    "connectivitycheck.gstatic.com": "PfGoogleConnectivity",
    "connectivitycheck.android.com": "PfGoogleConnectivity",
    "copilot.microsoft.com": "PfMicrosoftCopilot",
    "www.tiktok.com": "PfTiktok",
    "avatars.githubusercontent.com": "PfGithub",
    "chatgpt.com": "PfOpenai",
    "youtube.com": "PfYoutube",
    "cdn-ali.content.steamchina.com": "PfSteamDownloadCn",
    "cache1-lax1.steamcontent.com": "PfSteamDownloadWorld",
    "store.steampowered.com": "PfSteam",
    "adnxs.com": "PfAdsSafe",
    "adnxs.com.example.invalid": "Default",
    "doevt.top": "PfLocalDirect",
    "mrkllm.top": "PfLocalDirect",
}


def expected_action(rule):
    if rule in {"direct", "PfDomesticRegion", "PfLocalDirect", "PfSteamDownloadCn", "PfEducationChaoxing", "PfWechat"}:
        return "direct"
    return {"PfYoutube": "hy2", "PfAdsSafe": "reject"}.get(rule, "default")


def business_checks(engine):
    checks = []
    for name, expected in CASES.items():
        host = hostname(name)
        rule, action = engine.choose(host)
        checks.append({"host": host, "expected": expected, "rule": rule,
                       "expected_action": expected_action(expected), "action": action,
                       "ok": action == expected_action(expected) and (expected == "direct" or rule == expected)})
    return checks


def replay(engine, subjects, official_srs, binary, extra):
    checks = business_checks(engine)
    hosts = sorted({s["host"] for s in subjects if s["host"]} | {r["host"] for r in checks})
    with ThreadPoolExecutor(4) as pool:
        official = dict(zip(hosts, pool.map(lambda h: srs_match(binary, official_srs, h), hosts)))
    for row in checks:
        row["official_cn"] = official[row["host"]]
    rows = []
    for source in subjects:
        h = source["host"]
        row = {**source, "dedicated_ipv4": "unverified", "dedicated_ipv6": "unverified",
               "end_to_end": "untested"}
        if h:
            rule, action = engine.choose(h)
            no_ad_rule, no_ad_action = engine.choose(h, ads=False)
            row.update(rule=rule, action=action, without_ads={"rule": no_ad_rule, "action": no_ad_action},
                       canonical_cn=engine.country.matches(h, suffixes(h)), official_cn=official[h],
                       felixonmars=extra[h], status="covered" if action == no_ad_action == "direct" else "review")
        else:
            row.update(status="unknown", rule=None, action=None)
        rows.append(row)
    return rows, checks


def summarize(rows):
    def count(part):
        items = list(part)
        hosts = {r["host"] for r in items if r["host"]}
        uncovered = {r["host"] for r in items if r["host"] and r["status"] != "covered"}
        return {"records": len(items), "distinct_hosts": len(hosts),
                "covered_hosts": len(hosts - uncovered), "uncovered_hosts": sorted(uncovered),
                "unknown_ids": sorted(r["id"] for r in items if not r["host"]),
                "direct": sum(r["status"] == "covered" for r in items),
                "review": sum(r["status"] == "review" for r in items),
                "unknown": sum(r["status"] == "unknown" for r in items),
                "scope": dict(Counter(r["scope"] for r in items))}
    result = {"all": count(rows), "public": count(r for r in rows if r["directory"] != "cities")}
    for group in ("department", "region", "services", "industry", "cities"):
        result[group] = count(r for r in rows if r.get("kind", r["directory"]) == group)
    services = [r for r in rows if r["directory"] in ("services","industry")]
    result["sectors"] = {s: count(r for r in services if r["sector"] == s)
                         for s in sorted({r["sector"] for r in services})}
    return result


def public_summary(sections):
    """Keep record counts separate from the union of cited hostnames."""
    all_hosts = sections["all"]
    missing = "、".join(all_hosts["uncovered_hosts"])
    unknown = "、".join(all_hosts["unknown_ids"])
    gaps = (f"未覆盖的主机有 {missing}。" if missing else "未覆盖主机 0 个。")
    gaps += (f"主机未知的记录有 {unknown}。" if unknown else "主机未知的记录 0 条。")
    return (f"政务、公共服务及行业样本 {sections['public']['distinct_hosts']} 个主机，"
            f"单列城市样本 {sections['cities']['distinct_hosts']} 个主机。"
            f"合并去重后 {all_hosts['distinct_hosts']} 个，回放通过 {all_hosts['covered_hosts']} 个。"
            f"{gaps}"
            "只统计目录列明的主机。通用后缀命中不代表已逐站核实或完成在线业务。")


def test_proposals(rows, proposals):
    """Simulate only an otherwise-unmatched domain. Never override existing choices."""
    by_id = {r["id"]: r for r in rows}
    outcomes = []
    if proposals["schema"] != 1:
        raise ValueError("Unknown hypothesis schema")
    for case in proposals["cases"]:
        row = by_id[case["id"]]
        host = hostname(case["host"])
        if (host != row["host"] or case["proposed_scope"] != "exact"
                or not set(case["evidence"]).issubset(row["sources"])
                or len(set(case["evidence"])) < 2):
            raise ValueError("Hypothesis lacks reviewed host-specific citations")
        exact = DomainSet([("domain", host)])
        negatives = ["child." + host, host.partition(".")[2], host + ".example.invalid", "fake" + host]
        if (not exact.matches(host, suffixes(host)) or
                any(exact.matches(h, suffixes(h)) for h in negatives)):
            raise ValueError("Hypothesis escaped DNS boundaries")
        outcomes.append({"host": host, "source_id": case["id"], "baseline": row["action"],
                         "hypothetical": "direct" if row["rule"] == "Default" else row["action"],
                         "negative_tests": len(negatives), "rule": row["rule"]})
    return outcomes
