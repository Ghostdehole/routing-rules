"""A long-tail default must not bypass the compact first-hit policy."""
from copy import deepcopy
import unittest

from all_names import child_name, compare_defaults, index_names, reference
from first_hit import decode_domains
from test_reviewed_desktop import data, names


def example():
    plan = [[key, "names", action, f"{key}.srs"] for key, action in (
        ("PfWechat", "direct"), ("dns-public-cn", "reject"), ("dns-public-world", "reject"),
        ("PfAdsSafe", "reject"), ("PfDomesticRegion", "direct"), ("PfOther", "default"))]
    decoded = {
        "PfWechat": data("wechat.test"), "dns-public-cn": data("cn.dns.test"),
        "dns-public-world": data("world.dns.test"), "PfDomesticRegion": data("domestic.test"),
        "PfAdsSafe": data("ad.test"), "PfOther": data("world.test"),
        "PfOptional": data("extra.test"), "ads-cn-extra": data("extra.ad.test"),
        "phishing-active-001": data(exact=["fraud.test"]),
        "ad-guard-cn": data(exact=["fraud.test", "login.domestic.test"]),
        "ad-guard-world": data(exact=["store.test"]),
        "balanced-combined-001": data("login.domestic.test", "store.test", "wechat.test")}
    config = {"outbounds": [{"type": "socks", "tag": "proxy"}, {"type": "direct", "tag": "direct"}],
              "route": {"final": "proxy"}, "dns": {"final": "Remote-DNS"}}
    for section in ("route", "dns"):
        dns = section == "dns"
        deny = dict(action="predefined", rcode="NXDOMAIN") if dns else dict(action="reject")

        def route(key, action):
            target = dict(server="Local-DNS" if action == "direct" else "Remote-DNS") if dns else dict(outbound=action)
            return dict(clash_mode="rule", rule_set=[names(key)],
                        **(deny if action == "reject" else dict(action="route", **target)))

        config[section]["rules"] = [
            route("PfWechat", "direct"), route("dns-public-cn", "direct"), route("dns-public-world", "proxy"),
            dict(clash_mode="rule", rule_set=["rrfilter.phishing-active-001"], **deny),
            dict(type="logical", mode="and", rules=[
                dict(clash_mode="rule", rule_set=["rrfilter.balanced-combined-001"]),
                dict(rule_set=["rrfilter.ad-guard-cn", "rrfilter.ad-guard-world"], invert=True)], **deny),
            route("ads-cn-extra", "reject"), route("PfAdsSafe", "reject"), route("PfOptional", "proxy"),
            route("PfDomesticRegion", "direct"), route("PfOther", "proxy")]
    return config, decoded, plan


class LibraryReplay(unittest.TestCase):
    def test_pro_prefix_is_not_a_license_to_activate_pro_plus(self):
        _, decoded, plan = example()
        keys = set(decoded) - {"balanced-combined-001"}
        extras = {"global-pro-plus-001", "global-pro-001-other", "phishing-active-001-old"}
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            reference(plan, keys | extras, {})
        active = {row[0] for row in reference(plan, keys | extras | {"global-pro-001"}, {})}
        self.assertFalse(active & extras)
        self.assertTrue({"global-pro-001", "phishing-active-001"} <= active)

    def test_distinct_owners_with_same_direction_and_exact_guard(self):
        config, decoded, plan = example()
        result = compare_defaults(config, decoded, plan, {})
        self.assertEqual(result["apex"], result["anchors"])
        self.assertEqual(result["child"], result["anchors"])
        self.assertEqual(result["direct"], 7)
        self.assertEqual(result["reject"], 7)
        self.assertEqual(result["direct"] + result["proxy"] + result["reject"], 2 * result["anchors"])

    def test_optional_brand_overrides_one_synthetic_child(self):
        config, decoded, plan = example()
        decoded["PfOptional"] = data(".domestic.test")
        with self.assertRaisesRegex(ValueError, "rr-audit.domestic.test"):
            compare_defaults(config, decoded, plan, {})

    def test_exact_and_regex_intersection(self):
        config, decoded, plan = example()
        decoded["PfOptional"] = decode_domains("brand", [{"domain_regex": [r"^login\.domestic\.test$"]}])
        with self.assertRaisesRegex(ValueError, "login.domestic.test"):
            compare_defaults(config, decoded, plan, {})

    def test_generated_regex_positive_and_occupied_child(self):
        config, decoded, plan = example()
        decoded["PfDomesticRegion"] = data("covered.test")
        decoded["PfWechat"]["d"].add("rr-audit.covered.test")
        decoded["PfOptional"] = data(".covered.test")
        with self.assertRaisesRegex(ValueError, "a.covered.test"):
            compare_defaults(config, decoded, plan, {})
        decoded["PfOptional"] = decode_domains("optional", [{"domain_regex": [r"^api[0-9]+\.covered\.test$"]}])
        with self.assertRaisesRegex(ValueError, r"api[0-9]+\.covered\.test"):
            compare_defaults(config, decoded, plan, {})
        decoded["PfOptional"] = decode_domains("optional", [{"domain_regex": [r"^api\d+\.other\.test$"]}])
        summary = compare_defaults(config, decoded, plan, {})
        self.assertEqual(summary["regex"], 1)
        self.assertGreater(summary["regex_probes"], 0)
        self.assertIsNone(child_name("a" * 252, set()))

    def test_unaccounted_inline_domain_cannot_pass_as_rule_set_coverage(self):
        config, decoded, plan = example()
        for section in ("route", "dns"):
            for field in ("domain", "domain_suffix", "domain_keyword", "domain_regex"):
                copy = deepcopy(config)
                copy[section]["rules"].append({field: ["www.test"], "action": "reject"})
                with self.assertRaisesRegex(ValueError, "inline domain"):
                    compare_defaults(copy, decoded, plan, {})

    def test_wrong_selector_shared_by_route_and_dns_is_not_a_pass(self):
        config, decoded, plan = example()
        config["route"]["rules"][0]["outbound"] = "proxy"
        config["dns"]["rules"][0]["server"] = "Remote-DNS"
        with self.assertRaisesRegex(ValueError, "wechat.test"):
            compare_defaults(config, decoded, plan, {})

    def test_dns_winner_and_guard_drift_fail_even_with_same_counts(self):
        config, decoded, plan = example()
        for edit in ("dns", "guard", "phish"):
            altered = deepcopy(config)
            if edit == "dns":
                altered["dns"]["rules"][1]["server"] = "Remote-DNS"
            elif edit == "guard":
                for side in ("dns", "route"):
                    altered[side]["rules"][4]["rules"][0]["rule_set"] = ["rrfilter.global-pro-001"]
                decoded["global-pro-001"] = data("different.test")
            else:
                for side in ("dns", "route"):
                    del altered[side]["rules"][3]
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                compare_defaults(altered, decoded, plan, {})

    def test_missing_or_repeated_compact_membership(self):
        config, decoded, plan = example()
        with self.assertRaisesRegex(ValueError, "repeated"):
            compare_defaults(config, decoded, plan + plan[:1], {})
        del decoded["PfOther"]
        for side in ("dns", "route"):
            config[side]["rules"].pop()
        with self.assertRaisesRegex(ValueError, "Missing compact"):
            compare_defaults(config, decoded, plan, {})
        comparison = compare_defaults(config, decoded, plan, {"PfOther.names": ["other.names"]})
        self.assertTrue(comparison["anchors"])

    def test_strict_suffix_has_no_apex_or_neighbour(self):
        terms = {"child": data(".example.test"), "parent": data("example.test"),
                 "exact": data(exact=["a.example.test"])}
        anchors, match, patterns = index_names(terms, {"child": 1, "parent": 2, "exact": 4})
        self.assertEqual((anchors, len(patterns)), ({"example.test", "a.example.test"}, 0))
        for domain, mask in (("a.example.test", 7), ("example.test", 2), ("b.a.example.test", 3),
                             ("unrelatedexample.test", 0), ("example.test.attacker.test", 0)):
            self.assertEqual(match(domain), mask, domain)
