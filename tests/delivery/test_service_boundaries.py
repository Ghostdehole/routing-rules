"""A regional correction must not become a trust decision."""
from copy import deepcopy
import re
import unittest

from routing_rules.clients.feeds import read
from routing_rules.checks.route_dns_consistency import CHECKS, check_owner, validate_cases
from routing_rules.core.sources import ROOT
from routing_rules.mainland.registry import service_hosts
from routing_rules.policy.protected_services import PRECEDENCE, as_passwall, overseas_terms
from routing_rules.security.guard_evidence import inventory


class ServiceBoundaries(unittest.TestCase):
    def test_critical_login_owners_are_reviewed_separately_from_ad_exceptions(self):
        policy = read(ROOT / "policies/route-dns-cases.json")
        protected = {h for row in policy["cases"] for h in row["hosts"]}
        owners = {h: r for r in policy["route_only"] if "owner" in r for h in r["hosts"]}
        self.assertFalse(protected.intersection(owners))
        for key, hosts in {
            "PfApple": ["account.apple.com", "idmsa.apple.com", "iforgot.apple.com", "gsa.apple.com"],
            "PfIcloud": ["setup.icloud.com", "www.icloud.com"],
            "apple-cn": ["appleid.cdn-apple.com", "www.apple.com.cn"],
            "PfGoogle": ["accounts.google.com"],
            "PfMicrosoft": ["login.microsoftonline.com", "login.live.com"],
            "PfOpenai": ["auth.openai.com"],
            "PfGithub": ["api.github.com"],
        }.items():
            for host in hosts:
                row = owners[host]
                self.assertEqual(row["owner"], key)
                self.assertEqual(row["direction"], "direct" if key == "apple-cn" else "proxy")
                check_owner(row, host, key, {key})
                for shadow in ("Final", "PfDomainsWorld", "unrelated-001"):
                    with self.assertRaisesRegex(ValueError, "first matched"):
                        check_owner(row, host, shadow, {key, shadow})

    def test_extension_can_own_its_login_only_when_selected(self):
        host = "auth.openai.com"
        row = next(c for c in CHECKS if host in c["hosts"])
        alt = row["extension_owner"]
        check_owner(row, host, alt, {alt, row["owner"]})
        for winner, active in [(alt, {row["owner"]}), (row["owner"], {alt, row["owner"]})]:
            with self.assertRaisesRegex(ValueError, "first matched"):
                check_owner(row, host, winner, active)
        changed = deepcopy(CHECKS)
        del next(c for c in changed if host in c["hosts"])["owner"]
        with self.assertRaisesRegex(ValueError, "first-match owner"):
            validate_cases(changed)

    def test_label_boundaries_and_authority(self):
        rows = PRECEDENCE["overseas_services"]
        terms = overseas_terms()
        expressions, addresses = as_passwall(terms)
        self.assertEqual(addresses, [])
        self.assertEqual([v for v in expressions if v.startswith("domain:")],
                         ["domain:voovmeeting.com"])
        def matches(host):
            return any(host == value or kind == "domain_suffix" and host.endswith("." + value)
                       for kind, value in terms)
        for host in ("conn.voovmeeting.com", "head.image.voovmeeting.com", "voovmeeting.com",
                     "www.alipayhk.com", "alipayhk.com", "bytesim.com", "www.bytesim.com"):
            self.assertTrue(matches(host), host)
            self.assertFalse(matches(host + ".example.invalid"), host)
        for host in ("www.alipay.com", "www.voovmeeting.com.invalid", "notvoovmeeting.com",
                     "meeting.tencent.com", "download.bytesim.com", "child.www.alipayhk.com"):
            self.assertFalse(matches(host), host)
        voov = next(row for row in rows if row["key"] == "voov-meeting")
        alipay = next(row for row in rows if row["key"] == "alipay-hk")
        for edit in ({"ip": ["8.8.8.8"]}, {"suffix": ["qq.com"]},
                     {"source": "http://meeting.tencent.com/"}, {"suffix": "voovmeeting.com"}):
            with self.assertRaises(ValueError):
                overseas_terms([{**voov, **edit}])
        with self.assertRaises(ValueError):
            overseas_terms(rows + [deepcopy(voov)])
        with self.assertRaises(ValueError):
            overseas_terms([{**alipay, "host": ["www.alipay.com"]}])

    def test_regional_sentinels_do_not_grant_trust(self):
        validate_cases(CHECKS)
        by_host = {h: r["direction"] for r in CHECKS for h in r["hosts"]}
        guards = inventory()
        self.assertEqual(guards["web.vip.miui.com"]["region"], "cn")
        self.assertEqual(by_host["web.vip.miui.com"], "direct")
        for neighbor in ("vip.miui.com", "img.web.vip.miui.com", "cm.bilibili.com"):
            self.assertNotIn(neighbor, guards)
        for host in ("www.alipayhk.com", "bytesim.com", "api.voovmeeting.com"):
            self.assertEqual(by_host[host], "proxy")
            self.assertNotIn(host, guards)
        domestic = service_hosts()
        for host in ("www.bfzks.com", "www.aiwhaler.com", "www.bluefoxforum.com", "www.lizhi.io"):
            self.assertIn(host, domestic)
            self.assertNotIn("test." + host, domestic)
            self.assertEqual(by_host[host], "direct")
            self.assertNotIn(host, guards)

    def test_media_direction_is_separate_from_ad_suffix(self):
        hosts = {"iproyal.com", "www.iproyal.com", "cms.iproyal.com", "cdn-apid.iproyal.com",
                 "docs.iproyal.com", "help.iproyal.com", "status.iproyal.com",
                 "trust.iproyal.com", "dashboard.iproyal.com"}
        terms = overseas_terms()
        governed = read(ROOT / "policies/route-dns-cases.json")["route_only"]
        targeted = next(r for r in governed if r["group"] == "international_web_media")
        self.assertEqual(targeted["direction"], "proxy")
        self.assertEqual(set(targeted["hosts"]), hosts)
        self.assertTrue({("domain", h) for h in hosts} <= terms)
        self.assertNotIn(("domain_suffix", "iproyal.com"), terms)
        self.assertNotIn(("domain", "child.cms.iproyal.com"), terms)
        self.assertNotIn(("domain", "child.cdn-apid.iproyal.com"), terms)
        self.assertNotIn(("domain", "notiproyal.com"), terms)

    def test_ni_exact_updates_before_address_fallback(self):
        # Keep this witness independent of the input manifest. An IP fallback
        # could choose the opposite route even when bare names looked correct.
        official = {"ni.com", "www.ni.com"}
        updates = {"conduit-locator.ni.com", "conduit.ni.com", "delta.ni.com",
                   "download.ni.com", "ftp.ni.com"}
        rows = {r["key"]: r for r in PRECEDENCE["overseas_services"]}
        checks = read(ROOT / "policies/route-dns-cases.json")["route_only"]
        targets = next(c for c in checks if c["group"] == "ni_software")
        self.assertEqual(targets["direction"], "proxy")
        self.assertEqual(set(targets["hosts"]), official | updates)
        self.assertEqual(set(rows["ni-web"]["host"]), official)
        self.assertEqual(set(rows["ni-software-update"]["host"]), updates)
        terms = overseas_terms()
        for name in official | updates:
            self.assertIn(("domain", name), terms)
            self.assertNotIn(("domain_suffix", name), terms)
        for neighbour in ["other.ni.com", "ni.scene7.com", "sub.download.ni.com",
                          "conduit.ni.com.example", "other.test"]:
            self.assertNotIn(("domain", neighbour), terms)
        for patch in ({"source": "https://www.ni.com/"},
                      {"source": "https://updates.example/"},
                      {"host": sorted(updates | {"other.ni.com"})},
                      {"host": sorted(updates - {"delta.ni.com"})},
                      {"host": ["ni.com"]}, {"ip": ["1.1.1.1"]}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                overseas_terms([dict(rows["ni-software-update"], **patch)])
        suffix = dict(rows["ni-software-update"])
        suffix["suffix"] = suffix.pop("host")
        with self.assertRaises(ValueError):
            overseas_terms([suffix])

    def test_meeting_and_update_checks_do_not_grant_ad_exceptions(self):
        policy = read(ROOT / "policies/route-dns-cases.json")
        expected = {"cn_meeting_services": (40, "direct"), "voov_web": (3, "proxy"),
                    "ni_software": (7, "proxy"), "desktop_update_sources": (4, "proxy")}
        groups = {r["group"]: r for r in policy["route_only"]}
        for name, (count, direction) in expected.items():
            check = groups[name]
            self.assertGreaterEqual(len(set(check["hosts"])), count)
            self.assertEqual(check["direction"], direction)
            self.assertFalse(any(r["group"] == name for r in policy["cases"]))
        self.assertTrue({"api-corp.tencentmeeting.cn", "cgi-corp.tencentmeeting.cn",
                         "biz.tencentmeeting.cn", "updatecdn.meeting.qq.com", "mp.weixin.qq.com"}
                        <= set(groups["cn_meeting_services"]["hosts"]))
        self.assertEqual(set(groups["voov_web"]["hosts"]),
                         {"ws.voovmeeting.com", "wsactivity.voovmeeting.com", "cdn.voovmeeting.com"})
        self.assertEqual(set(groups["desktop_update_sources"]["hosts"]),
                         {"aka.ms", "notepad-plus-plus.org", "www.qbittorrent.org", "qbittorrent.github.io"})
        # These route checks must not create a product-wide exception.
        self.assertNotIn("ni.com", {r.get("name") for r in read(ROOT / "policies/ad-suffixes.json")["domain_suffix"]})

    def test_precise_mainland_precedence(self):
        """Keep DNS and named routes aligned even when the IP fallback would work."""
        records = read(ROOT / "policies/mainland-services.json")["services"]
        cases = read(ROOT / "policies/route-dns-cases.json")["route_only"]
        exact = set(service_hosts())
        controls = set(inventory())
        documented = (ROOT / "docs/sources.md").read_text(encoding="utf8")
        urls = set(re.findall(r"\]\((https://[^)]+)\)", documented))
        group = next(r for r in cases if r["group"] == "cn_education_and_tools")
        self.assertEqual(group["direction"], "direct")
        expected = {
            "www.guishiyun.com", "yyai8.com", "www.yyai8.com", "epcdiy.org",
            "home.edgeless.top", "down.edgeless.top", "zfile.edgeless.top",
        }
        self.assertEqual(set(group["hosts"]), expected)
        for host in expected:
            with self.subTest(host=host):
                source = "https://" + host + "/"
                record = next(r for r in records if r["url"] == source)
                links = set(record["sources"])
                self.assertIn(source, links)
                self.assertGreaterEqual(len(links), 2)
                self.assertLessEqual(links, urls)
                self.assertIn(host, exact)
                self.assertNotIn(host, controls)
                self.assertNotIn("download." + host, exact)
                self.assertNotIn(host + ".invalid", exact)
        self.assertTrue({"guishiyun.com", "edgeless.top", "api.epcdiy.org"}.isdisjoint(exact))

    def test_source_links(self):
        doc = (ROOT / "docs/sources.md").read_text(encoding="utf8")
        urls = set(re.findall(r"\]\((https://[^)]+)\)", doc))
        for row in PRECEDENCE["overseas_services"]:
            self.assertIn(row["source"], urls)
        for row in read(ROOT / "policies/mainland-services.json")["services"]:
            if row["id"] in {"exam-bfzks", "aiwhaler", "bluefox-community", "lizhi-software"}:
                self.assertGreaterEqual(len(set(row["sources"])), 2)
                self.assertLessEqual(set(row["sources"]), urls)
        evidence = (ROOT / "docs/allowlist-sources.md").read_text(encoding="utf8")
        for row in CHECKS:
            if row.get('source'):
                self.assertIn(row['source'], evidence)
