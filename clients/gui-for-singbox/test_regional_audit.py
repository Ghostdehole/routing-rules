"""Check that new region/brand collisions surface even without a ledger change."""
import re
import unittest

from domain_replay import first_hits
from regional_audit import compact_profile, compare, overlap_hosts
from routing_rules.policy.regional import CHILD
from test_reviewed_desktop import data, names, profile


class RegionalCollisionTests(unittest.TestCase):
    def test_nested_scopes_both_ways_and_no_partial_label_matches(self):
        sets = {"b": data("brand.test", "service.cn.test", "notcn.test",
                          exact=["exact.cn.test", "child.apex.test"]),
                "d": data("domestic.brand.test", "cn.test", exact=["one.brand.test", "apex.test"])}
        self.assertEqual(overlap_hosts(sets, {"b"}, {"d"}), {
            "domestic.brand.test", CHILD + "domestic.brand.test", "one.brand.test",
            "service.cn.test", CHILD + "service.cn.test", "exact.cn.test"})

    def test_same_root_does_not_turn_an_exact_hit_into_a_subtree(self):
        sets = {"b": data("apex.test"), "d": data(exact=["apex.test"])}
        self.assertEqual(overlap_hosts(sets, {"b"}, {"d"}), {"apex.test"})
        sets["d"]["r"].add(re.compile(r"^[a-z-]+\.apex\.test$"))
        self.assertEqual(overlap_hosts(sets, {"b"}, {"d"}), {"apex.test", CHILD + "apex.test"})

    def test_new_direction_drift_is_not_ignored(self):
        def expected(_):
            return "domestic", "direct"
        compare({"a.test"}, lambda _: ("local", "direct"), expected)
        with self.assertRaisesRegex(ValueError, "a.test"):
            compare({"a.test"}, lambda _: ("brand", "proxy"), expected)

    def test_reference_preserves_guards_and_uses_catalog_order(self):
        cfg = profile()
        for section in ("route", "dns"):
            for name in ("PfAdsSafe", "fallback"):
                target = {"outbound": "direct"} if section == "route" else {"server": "Local-DNS"}
                cfg[section]["rules"].append(dict(action="route", clash_mode="rule",
                                                  rule_set=[names(name)], **target))
        plan = [[key, "names", "direct", "unused"] for key in ("PfAdsSafe", "folded", "fallback")]
        subset = compact_profile(cfg, plan, {"folded.names": ["fallback.names"]})
        sets = {"balanced-combined-001": data("tracker.test"), "ad-guard-cn": data(),
                "ad-guard-world": data(), "PfAdsSafe": data(), "fallback": data("test")}
        hit = first_hits(subset, sets)
        self.assertEqual(hit("tracker.test"), ("balanced-combined-001", "reject"))
        self.assertEqual(hit("normal.test"), ("fallback", "direct"))
        self.assertEqual(hit("not.testx"), ("Final", "proxy"))


if __name__ == "__main__":
    unittest.main()
