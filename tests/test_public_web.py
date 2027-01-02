"""Public evidence is not an allowlist. Test both planes and deliberately broken projections."""
import ipaddress
import unittest
from copy import deepcopy
from pathlib import Path

from routing_rules.checks.public_services import check_public_web, first_hit, load_cases
from routing_rules.core.address_space import AddressSpace
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy import public_web as web
from routing_rules.policy.adapter import selector_hosts
from routing_rules.policy.protected_services import overseas_terms, protected_hosts, terms
from routing_rules.policy.replay import Matcher
from routing_rules.security.ad_guards import regions
from routing_rules.security.guard_evidence import endpoint_region, load


def route(owner, direct=False):
    return dict(id=owner, part="names", outbound="direct" if direct else "default",
                dns="adg" if direct else "remote")


class PublicSites(unittest.TestCase):
    def setUp(self):
        self.doc = load("policies/public-web.json")
        self.matcher = Matcher(Path(), [])
        self.rows = []
        for row in self.doc["services"]:
            self.rows.append(route(row["id"], row["outbound"] == "direct"))
            self.matcher.cache[row["id"], "names"] = DomainSet(terms(row))
        parent = "PfOverseasRegion"
        self.rows.append(route(parent))
        self.matcher.cache[parent, "names"] = DomainSet(
            [("domain_suffix", name) for name in ("citics.com.hk", "csci.hk", "cncbinternational.com",
                                                  "bochk.com", "hk.chinamobile.com", "cmi.chinamobile.com")])
        self.program = dict(order=self.rows, final="default")

    def hit(self, host):
        return first_hit(self.matcher, self.program, "fixture", host)

    def test_exact_portal_does_not_hide_an_entire_catalog_suffix(self):
        class Catalog:
            def entries(self, name):
                assert name == 'boc'
                return {'!cn': {(2, 'bochk.com')}, '': {(3, 'other.example')}}

        examples = selector_hosts(['geosite:boc@!cn'], Catalog())
        self.assertEqual(set(examples), {'www.bochk.com', 'bochk.com', 'rr-witness.bochk.com'})
        self.assertEqual(self.hit('www.bochk.com'), ('PfHkFinanceWeb', 'direct'))
        self.assertEqual(self.hit('bochk.com'), ('PfOverseasRegion', 'proxy'))
        self.assertTrue(any(self.hit(h)[1] == 'proxy' for h in examples))
        self.assertEqual(selector_hosts(['full:www.bochk.com'], None), ['www.bochk.com'])
        self.assertEqual(selector_hosts(['domain:bochk.com'], None), examples)
        self.matcher.cache['PfHkFinanceWeb', 'names'] = DomainSet([('domain_suffix', 'bochk.com')])
        self.assertFalse(any(self.hit(h)[1] == 'proxy' for h in examples))

    def test_reviewed_web_boundaries_and_owner(self):
        web.check_cases(load_cases())
        check_public_web(self.matcher, self.program, "fixture")
        for name in ("citics.com.hk", "www.citics.com.hk", "rr.probe.citics.com.hk"):
            self.assertEqual(self.hit(name), ("PfCiticsHk", "direct"))
        for name in ("notcitics.com.hk", "citics.com.hk.example.invalid", "citics.com", "www.citicbank.com"):
            self.assertNotEqual(self.hit(name)[0], "PfCiticsHk")
        for host in ("login.bochk.com", "csci.hk", "cncbinternational.com", "protocol.verification.hk.chinamobile.com",
                     "omniapi.hk.chinamobile.com", "speedtest.hk.chinamobile.com"):
            self.assertEqual(self.hit(host), ("PfOverseasRegion", "proxy"))
        for host, (key, expected) in web.OWNERS.items():
            self.assertEqual(self.hit(host), (key, expected))
            if key != "PfCiticsHk":
                self.assertNotEqual(self.hit("child." + host)[0], key)
        self.assertTrue(protected_hosts().isdisjoint(web.OWNERS))

    def test_bank_homepages_do_not_change_authentication_or_shared_global_sites(self):
        # Public homepages in the HKMA register, not registrable domains.
        for base in ("bankcomm.com.hk", "chbank.com", "chiyubank.com", "citibank.com.hk",
                     "dahsing.com", "fubonbank.com.hk", "hkbea.com", "icbcasia.com", "ncb.com.hk",
                     "publicbank.com.hk", "shacombank.com.hk"):
            self.assertEqual(self.hit("www." + base), ("PfHkFinanceWeb", "direct"))
            for prefix in ("", "login.", "secure.", "mobile.", "api.", "cdn.", "www.www."):
                self.assertNotEqual(self.hit(prefix + base)[0], "PfHkFinanceWeb")
        self.assertEqual(self.hit("webtrade.citics.com.hk"), ("PfCiticsHk", "direct"))
        for host in ("www.sc.com", "www.ocbc.com", "secure.fundsupermart.com"):
            self.assertEqual(self.hit(host), ("PfFinanceWeb", "proxy"))
            self.assertNotIn(("domain", host), overseas_terms())
        for host in ("sc.com", "login.sc.com", "www.sc.com.hk", "www.hk.bankcomm.com",
                     "www.asia.ccb.com", "ocbc.com", "www.ocbc.com.hk", "login.ocbc.com", "www.antbank.hk",
                     "fundsupermart.com", "www.fundsupermart.com", "secure.fundsupermart.com.example.invalid",
                     "fsm.global", "www.fsm.global"):
            self.assertNotIn(self.hit(host)[0], ("PfHkFinanceWeb", "PfFinanceWeb"))

    def test_previous_web_matrix_must_match_its_own_witnesses(self):
        web.require_current()
        self.assertTrue(web.finance_expanded())
        doc = deepcopy(self.doc)
        row = next(r for r in doc["services"] if r["id"] == "PfFinanceWeb")
        row["host"].remove("www.ocbc.com")
        row["host"].remove("secure.fundsupermart.com")
        row["sources"].remove("https://www.ocbc.com/")
        older = web.validate(doc)
        current = load_cases()
        previous = [r for r in current if r["host"] != "secure.fundsupermart.com"]
        self.assertFalse(web.finance_expanded(older))
        with self.assertRaises(ValueError):
            web.require_current(older)
        self.assertTrue(web.check_cases(previous, older))
        for cases, snapshot in ((current, older), (previous, web.SERVICES),
                                ([r for r in previous if r["host"] != "www.ocbc.com"], older)):
            with self.assertRaises(ValueError):
                web.check_cases(cases, snapshot)

        # The pre-SC snapshot also predates the eleven additional HK bank origins.
        row["host"].remove("www.sc.com")
        row["sources"].remove("https://www.sc.com/")
        with self.assertRaises(ValueError):
            web.validate(doc)
        hk = next(r for r in doc["services"] if r["id"] == "PfHkFinanceWeb")
        original = ["www.bochk.com", "www.cmbi.com.hk", "www.cmbwinglungbank.com",
                    "www.cncbinternational.com", "www.csci.hk", "www.hsbc.com.hk"]
        removed = set(hk["host"]) - set(original) | {"www.sc.com"}
        hk["host"] = original
        hk["sources"] = ["https://" + host + "/" for host in original]
        earliest = web.validate(doc)
        self.assertTrue(web.check_cases([r for r in previous if r["host"] not in removed], earliest))
        with self.assertRaisesRegex(ValueError, "www.sc.com"):
            web.check_cases(previous, earliest)

    def test_finance_migration_is_atomic_and_asset_source_is_pinned(self):
        for host in ("www.ocbc.com", "secure.fundsupermart.com", "www.sc.com"):
            doc = deepcopy(self.doc)
            row = next(r for r in doc["services"] if r["id"] == "PfFinanceWeb")
            row["host"].remove(host)
            if host.startswith("www."):
                row["sources"].remove("https://" + host + "/")
            with self.subTest(missing=host), self.assertRaises(ValueError):
                web.validate(doc)
        cases = load_cases()
        for host, change in (("secure.fundsupermart.com", {"scope": "origin"}),
                             ("secure.fundsupermart.com", {"evidence": "https://www.ocbc.com/"}),
                             ("secure.fundsupermart.com", {"evidence": "https://secure.fundsupermart.com/"}),
                             ("secure.fundsupermart.com", {"expect": "direct"}),
                             ("www.ocbc.com", {"scope": "endpoint"})):
            with self.subTest(host=host, change=change), self.assertRaises(ValueError):
                web.check_cases([{**r, **change} if r["host"] == host else r for r in cases])

    def test_no_unreviewed_scope_or_ip(self):
        for patch in (dict(suffix=["hk"]), dict(host=["com.hk"]), dict(ip=["1.1.1.1"]),
                      dict(outbound="default"), dict(sources=["https://example.invalid/"])):
            doc = deepcopy(self.doc)
            doc["services"][0].update(patch)
            with self.assertRaises(ValueError):
                web.validate(doc)
        for key, name in (("PfHkMobileWeb", "hk.chinamobile.com"),
                          ("PfFutuWeb", "dedog-report.futunn.com"), ("PfHkFinanceWeb", "login.bochk.com")):
            doc = deepcopy(self.doc)
            row = next(r for r in doc["services"] if r["id"] == key)
            row["host"] = sorted([*row["host"], name])
            with self.assertRaises(ValueError):
                web.validate(doc)

    def test_static_hosts_must_reference_their_own_site(self):
        cases = deepcopy(load_cases())
        next(r for r in cases if r["host"] == "c.mql5.com")["evidence"] = "https://www.ifastgb.com/"
        with self.assertRaisesRegex(ValueError, "c.mql5.com"):
            web.check_cases(cases)
        for key, sites in web.RESOURCES.items():
            for origin, assets in sites.items():
                for host in assets:
                    self.assertEqual(self.hit(host), (key, "proxy"))
                    self.assertEqual(self.hit(host), self.hit(origin))
                    self.assertNotEqual(self.hit("next." + host)[0], key)

    def test_route_dns_source_and_shadowing_regressions(self):
        cases = load_cases()
        with self.assertRaises(ValueError):
            web.check_cases([c for c in cases if c["host"] != "cdn.futustatic.com"])
        for kind in ("dns", "precedence", "address", "scheme"):
            bad = deepcopy(self.program)
            if kind == "dns":
                bad["order"][0]["dns"] = "remote"
            elif kind == "precedence":
                bad["order"].insert(0, bad["order"].pop())
            elif kind == "address":
                self.matcher.cache["ip", "ranges"] = AddressSpace([ipaddress.ip_network("93.184.216.0/24")])
                bad["order"].insert(0, dict(id="ip", part="ranges", outbound="default"))
            else:
                bad["order"][1]["outbound"] = "default"
                bad["order"][1]["dns"] = "remote"
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                check_public_web(self.matcher, bad, kind)

    def test_lufax_exception_cannot_silence_threat_intelligence(self):
        target = "www.lufax.com"
        evidence, = [r for r in load("policies/essential-endpoints.json")["evidence"]
                     if r["group"] == "lufax-public-site"]
        self.assertEqual(endpoint_region(evidence), "cn")
        self.assertEqual(evidence["hosts"], [target])
        with self.assertRaises(ValueError):
            endpoint_region({**evidence, "hosts": ["lufax.com"]})
        guard = self.matcher.cache["ad-guard-cn", "names"] = DomainSet(("domain", h) for h in regions()["cn"])
        self.assertIn(target, guard.exact)
        self.assertNotIn("lufax.com", guard.exact)
        self.matcher.cache["pro", "names"] = DomainSet([("domain_suffix", "lufax.com")])
        self.rows.insert(0, dict(id="pro", part="names", outbound="reject", dns="reject",
                                 exclude_ad_hosts=["ad-guard-cn"]))
        self.assertEqual(self.hit("child." + target), ("pro", "reject"))
        self.assertEqual(self.hit("lufax.com"), ("pro", "reject"))
        self.assertNotEqual(self.hit(target)[1], "reject")
        for layer in ("threat-mini-001", "phishing-active-001"):
            self.matcher.cache[layer, "names"] = DomainSet([("domain", target)])
            self.rows.insert(0, dict(id=layer, part="names", outbound="reject", dns="reject"))
            self.assertEqual(self.hit(target), (layer, "reject"))
