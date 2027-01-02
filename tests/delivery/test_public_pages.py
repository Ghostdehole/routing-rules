"""Separate offline domain witnesses from URLs suitable for a manual browser check."""
from copy import deepcopy
from unittest import TestCase
from urllib.parse import urlsplit

from routing_rules.checks.public_pages import load_pages, validate_pages
from routing_rules.checks.public_services import load_cases
from routing_rules.checks.route_dns_consistency import validate_web_cases
from routing_rules.clients.feeds import read
from routing_rules.core.sources import ROOT
from routing_rules.policy import public_web


class PublicPages(TestCase):
    def test_real_business_paths_and_dns_only_examples(self):
        targets = {row["id"]: row["url"] for row in load_pages()}
        self.assertEqual(targets["citics-wealth"], "https://wealth.citics.com/wm/wmct/index.html")
        self.assertEqual(targets["ocbc"], "https://www.ocbc.com/group/gateway")
        self.assertEqual(targets["ctexcel-hk"], "https://www.ctexcel.com.hk/index")
        self.assertEqual(targets["unicom-hk"], "https://www.chinaunicom.com.hk/tc/global/home.php")
        self.assertEqual(targets["grid-service"], "https://www.95598.cn/osgweb/")
        self.assertEqual(targets["hibit"], "https://www.hibitsoft.ir/")
        self.assertTrue({"ifast", "sf-express", "chaoxing", "cainiao", "china-mobile", "unionpay",
                         "bank-of-china", "bochk", "douyin", "broadcasting", "citics-hk"} <= targets.keys())
        probes = {urlsplit(url).hostname for url in targets.values()}
        cases = {row["host"]: row for row in load_cases()}
        for base in ("95516.com", "ahitv.com", "cainiao.com.cn", "chinamobile.com", "douyinvod.com",
                     "sf.cn", "sgcc.com.cn", "xuexi365.com", "chinaunicom.com.hk", "ctexcel.com.hk"):
            host = base if base.endswith(".com.hk") else "www." + base
            self.assertNotIn(host, probes)
            self.assertEqual(cases[host]["scope"], base)
            self.assertEqual(cases[host]["expect"], "proxy" if host == base else "direct")
        self.assertNotIn("www.bocgroup.com", probes)
        self.assertEqual(cases["wealth.citics.com"]["evidence"], targets["citics-wealth"])

    def test_page_list_does_not_accept_secrets_unknown_hosts_or_a_different_direction(self):
        rows = load_pages()
        cases = load_cases()
        for patch in ({"url": "http://www.ocbc.com/"}, {"url": "https://www.ocbc.com/?code=example"},
                      {"url": "https://someone@www.ocbc.com/"}, {"url": "https://www.ocbc.com/#code"},
                      {"url": "https://www.ocbc.com:8080/"}, {"url": "https://www.ocbc.com/../a"},
                      {"url": "https://www.ocbc.com.evil.invalid/"}, {"expect": "proxy"},
                      {"url": rows[1]["url"]}, {"id": rows[1]["id"]}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                validate_pages({"scope": "manual-public-pages-only", "pages": [{**rows[0], **patch}, *rows[1:]]},
                               cases)

    def test_web_selectors_cannot_drift_or_expand_an_ad_exception(self):
        data = read(ROOT / "policies/route-dns-cases.json")
        validate_web_cases(data, public_web.SERVICES)
        for edit in ("missing", "wrong", "duplicate", "renamed", "extra", "ad", "older", "partial"):
            bad = deepcopy(data)
            rows = bad["route_only"]
            row = next(r for r in rows if r["group"] == "finance_web")
            if edit == "missing":
                rows.remove(row)
            elif edit == "wrong":
                row["owner"] = "PfOverseasRegion"
            elif edit == "duplicate":
                rows.append(deepcopy(row))
            elif edit == "renamed":
                row["group"] = "financial"
            elif edit == "extra":
                row["hosts"].append("internet.ocbc.com")
            elif edit == "ad":
                bad["cases"].append(rows.pop(rows.index(row)))
            elif edit == "older":
                row["hosts"] = [h for h in row["hosts"] if h not in public_web.FINANCE_PAIR]
            else:
                row["hosts"].remove(public_web.OCBC)
            with self.subTest(edit=edit), self.assertRaisesRegex(ValueError, "PfFinanceWeb"):
                validate_web_cases(bad, public_web.SERVICES)
