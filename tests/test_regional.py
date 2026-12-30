"""Reviewed regional boundaries, without downloading data or touching a device."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from routing_rules.checks.route_dns_consistency import check_ad_order
from routing_rules.clients.feeds import client_group
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy import regional
from routing_rules.policy.replay import Matcher, check_regional_selections
from routing_rules.policy.routing import policy, STRICT_OPTIONS
from tests.delivery.test_delivery import fixture


def decision(host, target, kind="suffix", router="PfDomesticRegion"):
    return dict(value=host, kind=kind, router=router, desktop="PfVendor", target=target,
                purpose="Test host", reason="Reviewed service scope", confidence="high",
                sources=["https://vendor.example/documentation"])


def ledger():
    return dict(schema=1, basis="rules-202612252203-5840c99e87ce", decisions=[
        decision("world.example", "proxy"),
        decision("cn.world.example", "direct"),
        decision("china.example", "direct", router="shopping-cn"),
        decision("mail.china.example", "proxy", router="shopping-cn"),
        decision("ping.world.example", "proxy"),
    ], boundaries=[
        decision("ping.world.example", "direct", "exact"),
        decision("drivers.vendor.example", "direct", "exact"),
        decision("drivers.vendor.example", "proxy", router="PfDomainsCn"),
    ])


def catalog(root, spec):
    groups, scenes, transports = fixture()
    next(g for g in groups if g["id"] == "PfDomainsCn")["outbound"] = "direct"
    for key in ("PfVendor", "PfNvidia"):
        groups.append(dict(id=key, position="before_proxyfront", outbound="inherit",
                           has_names=True, files={"srs":key + ".srs"}))
    groups.append(dict(id="shopping-cn", outbound="direct", has_names=True, files={"srs":"shop.srs"}))
    scenes["shopping-cn"] = {"action":"direct"}
    mapped = regional.project(spec)
    scenes.update(regional.definitions(mapped))
    for key, entries in mapped.items():
        action = "default" if regional.GROUPS[key][0] == "proxy" else "direct"
        files = client_group(root, key, entries, action)
        files["srs"] = "sing-box/" + key + ".srs"
        groups.append(dict(id=key, program="routing", has_names=True, matchers=len(entries),
                           outbound=action, files=files))
    matcher = Matcher(root, groups)
    contents = {
        "PfVendor":{("domain_suffix", "example")},
        "PfNvidia":{("domain_suffix", "drivers.vendor.example")},
        "PfDomesticRegion":{("domain_suffix", "world.example"), ("domain", "drivers.vendor.example")},
        "shopping-cn":{("domain_suffix", "china.example")},
        "PfDomainsCn":{("domain_suffix", "drivers.vendor.example")},
    }
    for key in matcher.groups.keys() - mapped.keys():
        matcher.cache[key, "names"] = DomainSet(contents.get(key, ()))
    return (groups, scenes, transports), matcher


class RegionalPolicy(unittest.TestCase):
    def test_manual_brand_precedes_region_only_when_selected(self):
        with TemporaryDirectory() as tmp:
            args, matcher = catalog(Path(tmp), ledger())
            regions = {"hong-kong": "hk", "macao": "mo", "taiwan": "tw"}
            for key, suffix in regions.items():
                matcher.cache[key, "names"] = DomainSet([("domain_suffix", suffix)])
            matcher.cache["PfVendor", "names"] = DomainSet(
                [("domain_suffix", "brand." + suffix) for suffix in regions.values()])
            base = policy(*args)
            self.assertEqual(base, policy(*args, overrides={"PfVendor": "inherit"}))
            for choice, action, dns in (("direct", "direct", "adg"), ("reject", "reject", "reject"),
                                        ("default", "proxy", "remote"), ("hy2", "proxy", "remote")):
                selected = policy(*args, overrides={"PfVendor": choice})
                check_ad_order(selected["order"])
                self.assertEqual([r["outbound"] for r in selected["order"] if r["id"] == "PfVendor"],
                                 [choice])
                for region, suffix in regions.items():
                    for host in ("brand." + suffix, "edge.brand." + suffix):
                        self.assertEqual(matcher.evaluate(base, host=host), (region, "proxy"))
                        self.assertEqual(matcher.evaluate(base, host=host, dns=True), (region, "remote"))
                        self.assertEqual(matcher.evaluate(selected, host=host), ("PfVendor", action))
                        self.assertEqual(matcher.evaluate(selected, host=host, dns=True), ("PfVendor", dns))
                    self.assertEqual(matcher.evaluate(selected, host="notbrand." + suffix), (region, "proxy"))

    def test_explicit_region_keeps_its_priority_without_affecting_others(self):
        with TemporaryDirectory() as tmp:
            args, matcher = catalog(Path(tmp), ledger())
            for key, suffix in (("hong-kong", "hk"), ("taiwan", "tw")):
                matcher.cache[key, "names"] = DomainSet([("domain_suffix", suffix)])
            matcher.cache["PfVendor", "names"] = DomainSet(
                [("domain_suffix", "brand.tw"), ("domain_suffix", "brand.hk")])
            for choice, owner, action, dns in (("reject", "taiwan", "reject", "reject"),
                                                ("hy2", "taiwan", "proxy", "remote"),
                                                ("inherit", "PfVendor", "direct", "adg")):
                for picks in ([("taiwan", choice), ("PfVendor", "direct")],
                              [("PfVendor", "direct"), ("taiwan", choice)]):
                    p = policy(*args, overrides=dict(picks))
                    self.assertEqual(matcher.evaluate(p, host="brand.tw"), (owner, action))
                    self.assertEqual(matcher.evaluate(p, host="brand.tw", dns=True), (owner, dns))
                    self.assertEqual(matcher.evaluate(p, host="brand.hk"), ("PfVendor", "direct"))
                    self.assertEqual(sum(r["id"] == "taiwan" and r["part"] == "names"
                                         for r in p["order"]), int(choice != "inherit"))

    def test_manual_brand_respects_protection_and_late_services(self):
        with TemporaryDirectory() as tmp:
            args, matcher = catalog(Path(tmp), ledger())
            suffix = DomainSet([("domain_suffix", "example.tw")])
            matcher.cache["taiwan", "names"] = DomainSet([("domain_suffix", "tw")])
            for key in ("PfVendor", "PfNvidia"):
                matcher.cache[key, "names"] = suffix
            late = policy(*args, overrides={"PfNvidia": "reject"})
            host = "protected.example.tw"
            self.assertEqual(matcher.evaluate(late, host=host), ("taiwan", "proxy"))
            self.assertEqual(matcher.evaluate(late, host=host, dns=True), ("taiwan", "remote"))
            next(g for g in args[0] if g["id"] == "apple-cn")["outbound"] = "direct"
            selected = policy(*args, overrides={"PfVendor": "hy2"})
            for key, action, dns in (("PfWechat", "direct", "adg"), ("PfAdsSafe", "reject", "reject"),
                                     ("apple-cn", "direct", "adg")):
                matcher.cache[key, "names"] = suffix
                self.assertEqual(matcher.evaluate(selected, host=host), (key, action))
                self.assertEqual(matcher.evaluate(selected, host=host, dns=True), (key, dns))
                matcher.cache[key, "names"] = DomainSet([])

    def test_original_conflicts_cannot_be_replaced_with_equal_count(self):
        # Anchor the original identities only. New reviews append, and evidence,
        # confidence or target changes remain independent of list ordering.
        rows = regional.load_policy()["decisions"][:519]
        fields = ("kind", "value", "desktop", "router")
        keys = sorted("\t".join(row[field] for field in fields) + "\n" for row in rows)
        self.assertEqual(sha256("".join(keys).encode()).hexdigest(),
                         "205ed1ffb2fde2f93f9fbe75dd49c64bc496208c88f583844ceb78e7550c8b69")

    def test_published_ledger_retains_specificity(self):
        spec = regional.load_policy()
        projected = regional.project(spec)
        self.assertGreaterEqual(len(spec["decisions"]), 519)
        self.assertEqual(set(projected), set(regional.GROUPS))
        self.assertIn(("domain", "drivers.amd.com"), projected[regional.CN])
        self.assertNotIn(("domain", "drivers.amd.com"), projected[regional.SPECIFIC])
        self.assertIn(("domain_suffix", "drivers.amd.com"), projected[regional.LATE])
        self.assertIn(("domain", "ping.ubnt.com"), projected[regional.SPECIFIC])
        self.assertIn(("domain_suffix", "ping.ubnt.com"), projected[regional.WORLD])
        for host in ("www.visa.cn", "openapi.longbridge.cn", "openapi-quote.longbridge.cn",
                     "openapi-trade.longbridge.cn"):
            self.assertIn(("domain", host), projected[regional.SPECIFIC])
            self.assertNotIn(("domain_suffix", host), projected[regional.CN])
        self.assertIn(("domain_suffix", "visa.cn"), projected[regional.WORLD])
        self.assertIn(("domain", "dnl-09.geo.kaspersky.com"), projected[regional.WORLD_SPECIFIC])
        self.assertIn(("domain_suffix", "dnl-09.geo.kaspersky.com"), projected[regional.WORLD_SPECIFIC])
        self.assertIn(("domain_suffix", "nvgate16.nvidia.com"), projected[regional.LATE])
        self.assertEqual(len(regional.witnesses(spec)), len({r["value"] for r in regional.rows(spec)})
                         + sum(r["kind"] == "suffix" for r in regional.rows(spec)))

    def test_roborock_only_the_four_mainland_overlaps_are_automatic_direct(self):
        spec = regional.load_policy()
        direct = {"roborock.cn", "roborock.com", "rockrobo.cn", "rockrobo.com"}
        world = {"roborock.jp", "roborock.sg", "roborock.tw", "roborock.com.tw",
                 "roborock.com.ua", "roborock.com.ru", "rockrobo.net"}
        self.assertEqual({(row["kind"], row["value"], row["target"])
                          for row in regional.rows(spec) if row["desktop"] == "PfRoborock"},
                         {("suffix", host, "direct") for host in direct})
        auto = DomainSet(regional.project(spec)[regional.CN])
        witnesses = regional.witnesses(spec)
        for root in direct | world | {"notroborock.com", "rockrobo.cn.example"}:
            for name in (root, regional.CHILD + root):
                with self.subTest(name=name):
                    self.assertEqual(bool(auto.matches(name, regional.suffixes(name))), root in direct)
                    self.assertEqual(witnesses.get(name) == "direct", root in direct)

    def test_no_expansion_or_unreviewed_expressions(self):
        spec = ledger()
        for key, value in [("value", "https://host.example"), ("value", "*.example"),
                ("value", "192.0.2.1"), ("value", "com.cn"), ("value", "vendor.example."),
                ("kind", "regex"), ("target", "reject"), ("router", "PfAdsSafe"),
                ("desktop", "PfOptBlock"), ("reason", " "), ("purpose", ""),
                ("confidence", "unclear"), ("sources", []), ("sources", ["http://vendor.example"]),
                ("sources", ["https://user:pass@vendor.example/"]), ("allow", True)]:
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                bad = deepcopy(spec)
                bad["decisions"][0][key] = value
                regional.project(bad)
        spec["boundaries"].append(spec["decisions"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            regional.project(spec)

    def test_nonempty_buckets_and_nested_exceptions_are_order_independent(self):
        spec = ledger()
        projected, witnesses = regional.project(spec), regional.witnesses(spec)
        for key in ("decisions", "boundaries"):
            spec[key].reverse()
        self.assertEqual((regional.project(spec), regional.witnesses(spec)), (projected, witnesses))
        self.assertEqual(witnesses["ping.world.example"], "direct")
        self.assertEqual(witnesses["regional-test.ping.world.example"], "proxy")
        spec["boundaries"].append(decision("cn.mail.china.example", "direct"))
        with self.assertRaisesRegex(ValueError, "nested exception"):
            regional.project(spec)
        simple = dict(spec, decisions=[decision("one.example", "direct", "exact")], boundaries=[])
        self.assertEqual(regional.project(simple), {regional.CN:{("domain","one.example")}})
        self.assertEqual(regional.witnesses(simple), {"one.example":"direct"})

    def test_actual_route_dns_quic_selection_and_priorities(self):
        with TemporaryDirectory() as tmp:
            spec = ledger()
            args, matcher = catalog(Path(tmp), spec)
            selections = regional.check_catalog(matcher, args[1], spec)
            base = policy(*args)
            check_regional_selections(matcher, args[0], args[1], base, selections)
            strict = policy(*args, options=STRICT_OPTIONS)
            selected = policy(*args, overrides={"PfVendor":"hy2", "PfNvidia":"hy2"})
            late = policy(*args, overrides={"PfNvidia":"hy2"})
            for program in (base, strict, selected, late):
                check_ad_order(program["order"])
                self.assertNotIn(regional.CN, [r["id"] for r in program["order"]])
            for host, target in regional.witnesses(spec).items():
                owner, actual = matcher.evaluate(base, host=host)
                self.assertEqual(actual, target, host)
                self.assertEqual(matcher.evaluate(base, host=host, dns=True),
                                 (owner, "adg" if target == "direct" else "remote"))
                self.assertEqual(matcher.evaluate(strict, host=host, udp=True),
                                 (owner, "direct" if target == "direct" else "reject"))
                self.assertEqual(matcher.evaluate(selected, host=host), ("PfVendor", "proxy"))
            self.assertEqual(matcher.evaluate(base, host="drivers.vendor.example"), ("PfDomesticRegion", "direct"))
            self.assertEqual(matcher.evaluate(late, host="sub.drivers.vendor.example"), ("PfNvidia", "proxy"))
            for key in ("PfAdsSafe", "PfWechat"):
                matcher.cache[key, "names"] = DomainSet([("domain", "mail.china.example")])
                self.assertEqual(matcher.evaluate(selected, host="mail.china.example")[0], key)
            with self.assertRaisesRegex(ValueError, "overridden"):
                policy(*args, overrides={regional.WORLD:"direct"})
            matcher.cache["PfVendor", "names"] = DomainSet([])
            with self.assertRaisesRegex(ValueError, "obscures selected"):
                check_regional_selections(matcher, args[0], args[1], base, selections)

    def test_incomplete_or_drifted_catalog_and_late_shadow(self):
        with TemporaryDirectory() as tmp:
            spec = ledger()
            args, matcher = catalog(Path(tmp), spec)
            groups, scenes, _ = args
            for host in ("new.world.example", "example"):
                matcher.cache["PfNvidia", "names"] = DomainSet([("domain_suffix",host)])
                with self.assertRaisesRegex(ValueError, "shadows optional"):
                    regional.check_catalog(matcher, scenes, spec)
            corrupt = matcher.groups[regional.CN]
            corrupt["files"]["srs"] = "sing-box/PfAdsSafe.srs"
            with self.assertRaisesRegex(ValueError, "does not match"):
                regional.check_catalog(matcher, scenes, spec)
            groups.remove(corrupt)
            with self.assertRaisesRegex(ValueError, "corresponding data"):
                policy(*args)
            del scenes[regional.CN]
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                regional.check_catalog(Matcher(Path(tmp), groups), scenes, spec)

    def test_exact_sources_are_not_evidence_for_a_suffix(self):
        with TemporaryDirectory() as tmp:
            spec = ledger()
            args, matcher = catalog(Path(tmp), spec)
            for key in ("PfVendor", "PfDomesticRegion"):
                before = matcher.cache[key, "names"]
                matcher.cache[key, "names"] = DomainSet([("domain", "world.example")])
                with self.assertRaisesRegex(ValueError, "Unsubstantiated regional suffix"):
                    regional.check_catalog(matcher, args[1], spec)
                matcher.cache[key, "names"] = before
            matcher.cache["shopping-cn", "names"] = DomainSet([])
            with self.assertRaisesRegex(ValueError, "domestic source"):
                regional.check_catalog(matcher, args[1], spec)

    def test_equivalent_domestic_source_moves_preserve_the_review_and_first_hits(self):
        with TemporaryDirectory() as tmp:
            spec = ledger()
            spec["boundaries"].append(decision("one.vendor.example", "direct", "exact"))
            original = deepcopy(spec)
            args, matcher = catalog(Path(tmp), spec)
            base, strict = policy(*args), policy(*args, options=STRICT_OPTIONS)
            matcher.cache["PfDomesticRegion", "names"].exact.add("one.vendor.example")
            selections = regional.check_catalog(matcher, args[1], spec)
            self.assertEqual(matcher.evaluate(base, host="china.example"), ("shopping-cn", "direct"))
            # The early proxy parent changes domestic source. The direct
            # subtree and an exact-only host move to the later fallback.
            matcher.cache["PfDomesticRegion", "names"] = DomainSet([("domain", "drivers.vendor.example")])
            matcher.cache["shopping-cn", "names"] = DomainSet([("domain_suffix", "world.example")])
            matcher.cache["PfDomainsCn", "names"] = DomainSet([
                ("domain_suffix", "china.example"), ("domain_suffix", "drivers.vendor.example"),
                ("domain", "one.vendor.example")])
            self.assertEqual(regional.check_catalog(matcher, args[1], spec), selections)
            self.assertEqual(spec, original)
            self.assertEqual(policy(*args), base)
            self.assertEqual(matcher.evaluate(base, host="china.example"), ("PfDomainsCn", "direct"))
            self.assertEqual(matcher.evaluate(base, host="one.vendor.example"), ("PfDomainsCn", "direct"))
            check_regional_selections(matcher, args[0], args[1], base, selections)
            for host, target in regional.witnesses(spec).items():
                owner, route = matcher.evaluate(base, host=host)
                self.assertEqual(route, target, host)
                self.assertEqual(matcher.evaluate(base, host=host, dns=True),
                                 (owner, "adg" if target == "direct" else "remote"))
                self.assertEqual(matcher.evaluate(strict, host=host, udp=True),
                                 (owner, "direct" if target == "direct" else "reject"))

    def test_migration_cannot_replace_a_suffix_with_an_apex_pattern_or_proxy(self):
        with TemporaryDirectory() as tmp:
            spec = ledger()
            args, matcher = catalog(Path(tmp), spec)
            matcher.cache["shopping-cn", "names"] = DomainSet([])
            for kind in ("domain", "domain_keyword", "domain_regex", "domain_suffix"):
                with self.subTest(kind=kind):
                    matcher.cache["PfDomainsCn", "names"] = DomainSet([
                        ("domain_suffix", "drivers.vendor.example"), (kind, "china.example")])
                    if kind == "domain_suffix":
                        matcher.groups["PfDomainsCn"]["outbound"] = "default"
                    reason = "Unsubstantiated regional suffix" if kind == "domain" else "domestic source"
                    with self.assertRaisesRegex(ValueError, reason):
                        regional.check_catalog(matcher, args[1], spec)

    def test_old_program_and_unexpected_order(self):
        old = policy(*fixture())
        check_ad_order(old["order"])
        self.assertFalse({r["id"] for r in old["order"]} & regional.GROUPS.keys())
        with TemporaryDirectory() as tmp:
            args, _ = catalog(Path(tmp), ledger())
            order = policy(*args)["order"]
            i = next(i for i, r in enumerate(order) if r["id"] == regional.LATE)
            order[i-1], order[i] = order[i], order[i-1]
            with self.assertRaisesRegex(ValueError, "regional precedence"):
                check_ad_order(order)
