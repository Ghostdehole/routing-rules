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

    def test_exact_entries_preserve_local_and_shared_boundaries(self):
        from routing_rules.policy.protected_services import reviewed_entries
        hosts = reviewed_entries()
        # A public direction witness alone must never become an input rule.
        # These three additional installer roles are in the vendor guide.
        cases = {r["host"]: r["expect"] for r in read(ROOT / "policies/public-services.json")["cases"]}
        from routing_rules.policy.protected_services import FINANCE_ENTRIES, NETWORK_HOSTS
        self.assertEqual(len(hosts - NETWORK_HOSTS - FINANCE_ENTRIES), 54)
        self.assertTrue(hosts.isdisjoint({"www.ocbc.com", "secure.fundsupermart.com"}))
        self.assertTrue(NETWORK_HOSTS | FINANCE_ENTRIES <= hosts)
        self.assertEqual(hosts - cases.keys(), {"actionwait.altium.com", "appregistry.live.altium.com",
                                               "vaultinstallation.live.altium.com"})
        self.assertEqual({cases[h] for h in hosts & cases.keys()}, {"proxy"})
        self.assertTrue(hosts.isdisjoint(inventory()))
        self.assertTrue(hosts.isdisjoint({"auth.altium365.com.cn", "ntfy.sh", "www.cathaypacific.com",
                                        "www.dolby.com", "www.realtek.com", "www.daysmatter.com",
                                        "app.ether.fi", "www.ether.fi", "doc.juancloud.com",
                                        "www.adspower.net", "www.adspower.com"}))
        for row in PRECEDENCE["overseas_services"]:
            if not row["key"].startswith("entry-"):
                continue
            self.assertTrue(set(row["host"]) <= hosts)
            for edit in ({"source": "https://example.invalid/"}, {"host": ["child." + row["host"][0]]},
                         {"host": row["host"] + ["another.example"]}, {"suffix": row["host"]}):
                with self.assertRaises(ValueError):
                    overseas_terms([{**row, **edit}])
            with self.assertRaises(ValueError):
                overseas_terms([{k: v for k, v in row.items() if k != "host"} | {"suffix": row["host"]}])

    def test_finance_entry_evidence_and_quoted_assets_are_indivisible(self):
        from routing_rules.checks.public_services import check_finance_cases, load_cases
        from routing_rules.policy.protected_services import FINANCE_ENTRIES, reviewed_entries
        expected = {"www.fusionbank.com", "www.livibank.com", "www.pingandb.com",
                    "services1.aastocks.com", "webchart.aastocks.com"}
        self.assertEqual(expected, FINANCE_ENTRIES)
        self.assertTrue(expected <= reviewed_entries())
        blocked = {"aastocks.com", "login.aastocks.com", "www.aastocks.com", "www.paob.com.hk",
                   "login.fusionbank.com", "api.livibank.com", "app.pingandb.com"}
        self.assertTrue(blocked.isdisjoint(reviewed_entries()))
        cases = load_cases()
        self.assertTrue(check_finance_cases(cases))
        older = [row for row in cases if row["host"] not in expected]
        with self.assertRaises(ValueError):
            check_finance_cases(older)
        self.assertFalse(check_finance_cases(older, allow_previous=True))
        for host in expected:
            for patch in ({"expect": "direct"}, {"scope": "aastocks.com"}, {"evidence": "https://example.org/"}):
                rows = [{**r, **patch} if r["host"] == host else r for r in cases]
                with self.subTest(host=host, patch=patch), self.assertRaises(ValueError):
                    check_finance_cases(rows, allow_previous=True)

    def test_public_pages_and_resources_have_independent_witnesses(self):
        from routing_rules.checks.public_services import load_cases
        cases = {r["host"]: r for r in load_cases()}
        direct = {"mp.weixin.qq.com", "wealth.citics.com", "www.citics.com", "www.citicbank.com",
                  "www.bankcomm.com", "www.ccb.com", "www.chinamobileltd.com", "www.tesla.cn"}
        proxy = {"www.chinaunicom.com.hk", "www.sfc.hk", "www.hkex.com.hk", "www.paob.com.hk",
                 "www.ocbc.com.hk", "www.larksuite.com", "www.zoho.com", "www.playstation.com",
                 "www.nintendo.com", "openai.com", "huggingface.co", "www.anthropic.com"}
        for names, direction in ((direct, "direct"), (proxy, "proxy")):
            self.assertEqual({cases[h]["expect"] for h in names}, {direction})
        for host, origin in {"content.etnet.com.hk": "www.citics.com.hk/",
                             "assets.nintendo.com": "www.nintendo.com/us/",
                             "cms.iproyal.com": "iproyal.com/"}.items():
            self.assertEqual(cases[host], {"host": host, "evidence": "https://" + origin,
                                           "scope": "endpoint", "expect": "proxy"})

    def test_public_route_cannot_fall_back_to_address_or_widen(self):
        from unittest.mock import Mock
        from routing_rules.checks.public_services import check_reviewed_entries
        from routing_rules.mainland.policy import DomainSet
        from routing_rules.policy.protected_services import reviewed_entries
        owner = "PfOverseasRegion"
        matcher = Mock()
        names = DomainSet(("domain", h) for h in reviewed_entries())
        matcher.dataset.return_value = names

        def replay(program, host, dns=False):
            first = program[host] if host in program and (not dns or program[host] == "Final") else owner
            return first, "remote" if dns else "proxy"

        matcher.evaluate.side_effect = replay
        check_reviewed_entries(matcher, {}, "baseline")
        for host in ("www.ocbc.com", "secure.fundsupermart.com"):
            names.exact.add(host)
            with self.assertRaisesRegex(ValueError, "duplicate financial host"):
                check_reviewed_entries(matcher, {}, "baseline")
            names.exact.remove(host)
        for host in ("auth.altium.com", "account.t-mobile.com", "www.7-zip.org", "www.hibitsoft.ir",
                     "www.pingandb.com", "services1.aastocks.com", "webchart.aastocks.com"):
            for first in ("Final", "PfOther"):
                with self.assertRaises(ValueError):
                    check_reviewed_entries(matcher, {host: first}, "baseline")
            names.exact.remove(host)
            with self.assertRaises(ValueError):
                check_reviewed_entries(matcher, {}, "baseline")
            names.exact.add(host)
            names.suffix.add(host)
            with self.assertRaises(ValueError):
                check_reviewed_entries(matcher, {}, "baseline")
            names.suffix.remove(host)

    def test_late_entries_are_fallbacks_not_selector_overrides(self):
        from routing_rules.policy.protected_services import late_entries, bind_late_entries
        expected = dict.fromkeys(("api.day.app", "backpack.app", "chatboxai.app", "docs.picsew.app",
                                  "download.chatboxai.app", "scriptable.app", "web.chatboxai.app"),
                                 "PfGoogleRegistryTld")
        expected.update({"gethelp.amplitude.com": "PfAmplitude", "www.speedtest.net": "PfSpeedtest"})
        self.assertEqual(late_entries(), expected)
        source = {row["host"]: (row["evidence"], row["expect"]) for row in
                  read(ROOT / "policies/public-services.json")["cases"]}
        for row in PRECEDENCE["after_selectors"]:
            self.assertEqual(source[row["host"]], (row["source"], "proxy"))
        rows = [dict(id=key, rank=i, outbound="inherit", domains=[])
                for i, key in enumerate(sorted(set(expected.values())))]
        rows.append(dict(id="PfDomainsWorld", rank=10, outbound="default", domains=["full:signalcaptchas.org"]))
        baseline = deepcopy(rows)
        bind_late_entries(rows)
        self.assertEqual(baseline[:-1], rows[:-1])
        self.assertEqual(rows[-1]["domains"], ["full:signalcaptchas.org"] + sorted("full:" + h for h in expected))
        with self.assertRaises(ValueError):
            bind_late_entries(rows)
        for idx in range(3):
            trial = deepcopy(baseline)
            trial[idx]["rank"] = 100
            with self.assertRaises(ValueError):
                bind_late_entries(trial)
            self.assertEqual(trial[-1], baseline[-1])

    def test_public_fallback_still_checks_the_first_dns_hit(self):
        from unittest.mock import Mock
        from routing_rules.checks.public_services import check_late_entries
        from routing_rules.mainland.policy import DomainSet
        from routing_rules.policy.protected_services import late_entries

        matcher = Mock()
        matcher.dataset.return_value = DomainSet(("domain", h) for h in late_entries())

        def replay(program, host, dns=False):
            owner = program.get(host, "PfDomainsWorld")
            if not dns and owner == "dns-only":
                owner = "PfDomainsWorld"
            return owner, "remote" if dns else "proxy"

        matcher.evaluate.side_effect = replay
        check_late_entries(matcher, {}, "baseline")
        check_late_entries(matcher, {"www.speedtest.net": "speedtest-001"}, "balanced")
        for host in late_entries():
            for owner in ("Final", "dns-only", "PfOverseasRegion"):
                with self.assertRaises(ValueError):
                    check_late_entries(matcher, {host: owner}, "baseline")
        with self.assertRaises(ValueError):
            check_late_entries(matcher, {}, "balanced")

    def test_conflicting_mainland_addresses_cannot_shadow_named_entrances(self):
        from unittest.mock import Mock
        from routing_rules.checks.public_services import check_address_precedence, check_explicit, DEFERRED_NAMES
        from routing_rules.policy.protected_services import late_entries, reviewed_entries

        mandatory = reviewed_entries() | late_entries().keys()
        self.assertFalse(DEFERRED_NAMES & mandatory)
        self.assertEqual(len(DEFERRED_NAMES), 9)
        for h in DEFERRED_NAMES:
            check_explicit(dict(host=h, expect="proxy"), "baseline", "Final")
            with self.assertRaises(ValueError):
                check_explicit(dict(host="sub." + h, expect="proxy"), "baseline", "Final")
        check_explicit(dict(host="example.com", expect="observe"), "baseline", "Final")
        matcher = Mock()

        def verdict(program, host="", ip="", dns=False):
            if not host or (host, ip) in program:
                return "cn-ip", "direct"
            return "service", "remote" if dns else "proxy"

        matcher.evaluate.side_effect = verdict
        check_address_precedence(matcher, set(), "baseline", [])
        for h in ("auth.altium.com", "conduit.ni.com", "api.day.app"):
            for ip in ("223.5.5.6", "2400:3200::2"):
                with self.assertRaisesRegex(ValueError, "overrode service"):
                    check_address_precedence(matcher, {(h, ip)}, "baseline", [])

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
