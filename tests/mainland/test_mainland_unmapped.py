import json
from pathlib import Path
import tempfile
import unittest

from tests.wire_fixtures import field, varint
from routing_rules.mainland.compare import compare_groups
from routing_rules.mainland.unmapped import breakdown, replay_literals


def srs(**rule):
    return {"version": 1, "rules": [rule]}


class UnmappedCoverage(unittest.TestCase):
    def test_witnesses_are_deduplicated_and_regexes_never_probed(self):
        class Engine:
            def choose(self, host, ads=True):
                if ads and host == "test.invalid":
                    return "PfAdsSafe", "reject"
                return "Default", "default"

        documents = {"one": srs(domain="test.invalid", domain_keyword="plain"),
                     "two": srs(domain_suffix=["test.invalid", ".test.invalid"], domain_keyword="plain")}
        result = replay_literals(documents, list(documents), Engine())
        self.assertEqual(result["distinct_witnesses"], 2)
        self.assertEqual(result["opaque_expressions"], 1)
        self.assertEqual(result["first_match_changed"], 1)
        self.assertEqual(result["ads_on"], {"reject": 1, "default": 1})
        self.assertEqual(result["ads_off"], {"default": 2})

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        entries = [(2, "example"), (3, "exact.invalid"), (3, "apex.invalid"),
                   (1, "^never$"), (0, "opaque")]
        record = field(1, b"BASE") + b"".join(
            field(2, b"\x08" + varint(kind) + field(2, value.encode())) for kind, value in entries)
        (self.base / "geosite.dat").write_bytes(field(1, record))
        (self.base / "geoip.dat").write_bytes(b"")
        self.ads = self.base / "ads.json"
        self.ads.write_text(json.dumps(srs(domain_suffix=[".example", ".pair.invalid"],
                                            domain=["pair.invalid", "only-ads.invalid"],
                                            domain_regex="^never$")), encoding="utf-8")

    def test_parent_and_ads_are_independent_and_patterns_remain_inconclusive(self):
        name = "geosite-base@ads.srs"
        docs = {
            name: srs(domain=["example", "EXAMPLE", "child.example", "notexample",
                              "only-ads.invalid", "exact.invalid"],
                      domain_suffix=[".example", "apex.invalid", "pair.invalid"],
                      domain_regex="^never$", domain_keyword="opaque"),
            "geosite-base.srs": srs(domain="example"),
            "geoip-aa.srs": srs(ip_cidr="192.0.2.1/32"),
        }
        groups = compare_groups(self.base, docs)
        self.assertEqual(breakdown(self.base, docs, groups), {
            name: {"total": 10, "parent_available": True, "parent_proven": 4, "ads_proven": 4,
                   "both_proven": 2, "opaque": 2, "inconclusive": 4}})

    def test_missing_parent_and_standalone_ip_never_imply_literal_coverage(self):
        name = "geosite-no-parent@cn.srs"
        docs = {name: srs(domain="child.example")}
        groups = compare_groups(self.base, docs)
        row = breakdown(self.base, docs, groups)[name]
        self.assertFalse(row["parent_available"])
        self.assertEqual((row["parent_proven"], row["ads_proven"], row["inconclusive"]), (0, 1, 0))
        self.ads.write_text(json.dumps(srs(ip_cidr=["192.0.2.0/24"])), encoding="utf-8")
        self.assertEqual(breakdown(self.base, docs, groups)[name]["inconclusive"], 1)

    def test_mixed_ads_conditions_and_inconsistent_counts_are_rejected(self):
        name = "geosite-base@ads.srs"
        docs = {name: srs(domain="child.example")}
        groups = compare_groups(self.base, docs)
        groups[name]["official"] = 2
        with self.assertRaises(ValueError):
            breakdown(self.base, docs, groups)
        groups[name]["official"] = 1
        rule = srs(domain=["child.example"], ip_cidr=["192.0.2.0/24"])
        self.ads.write_text(json.dumps(rule), encoding="utf-8")
        with self.assertRaises(ValueError):
            breakdown(self.base, docs, groups)
