from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from routing_rules.education.directory import extract_host
from routing_rules.education.rules import build_universities, validate_fact

ROOT = Path(__file__).resolve().parents[2]


class UniversityRulesTests(unittest.TestCase):
    def test_roster_statuses_and_routing_are_consistent(self):
        with TemporaryDirectory() as tmp:
            rules, stats = build_universities(ROOT, Path(tmp))
            report = json.loads((Path(tmp) / "universities-coverage.json").read_bytes())
        rows = report["schools"]
        self.assertEqual(len(rows), len({r["code"] for r in rows}))
        self.assertEqual(len(rows), report["roster_source"]["total"])
        self.assertEqual(stats["schools"], len(rows))
        kinds = {k: set(values) for rule in rules for k, values in rule.items()}
        self.assertIn("shanghai.nyu.edu", kinds["domain"])
        self.assertFalse(any("www.nyu.edu" == s or "www.nyu.edu".endswith("." + s)
                             for s in kinds["domain_suffix"]))
        self.assertNotIn("www.nyu.edu", kinds["domain"])
        documented = Counter(k for row in rows for k, val in row["services"].items()
                             if val["status"] == "documented")
        for category, count in documented.items():
            self.assertEqual(stats[category], count)
        sourced = {v["domain"] for row in rows for service in row["services"].values()
                   for v in service.get("evidence", []) if "domain" in v}
        sourced.update(row["services"]["official"]["corroboration"]["domain"] for row in rows
                       if "corroboration" in row["services"]["official"])
        self.assertLessEqual(kinds["domain"], sourced)
        self.assertGreater(stats["candidate_only"], 0)

    def test_only_scoped_evidence_can_emit_routes(self):
        common = {"source": "https://www.bistu.edu.cn/", "checked": "2026-12-12"}
        for category, field, value in (("official", "domain_suffix", "edu.cn"),
                                      ("official", "domain_suffix", "nyu.edu"),
                                      ("official", "domain", "192.168.8.1"),
                                      ("vpn", "covered_by", "unknown.edu.cn"),
                                      ("ipv6", "cidr", "::/0"),
                                      ("ipv4", "cidr", "8.0.0.0/8")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_fact(category, {**common, field: value}, {"bistu.edu.cn"})
        self.assertIsNone(validate_fact("vpn", {**common, "covered_by": "bistu.edu.cn"}, {"bistu.edu.cn"}))
        self.assertIsNone(extract_host("https://school.example.org@127.0.0.1/"))


if __name__ == "__main__":
    unittest.main()
