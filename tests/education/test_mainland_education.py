"""Synthetic university sources. No calls to school infrastructure."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, call

from routing_rules.mainland.education import LABELS, overview


def school(code, status, **evidence):
    services = {name: {"status": "unverified"} for name in LABELS}
    services["official"] = {"status": status, **evidence}
    return {"code": code, "services": services}


class UniversityObservation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        fact = {"source": "https://publisher.gov.cn/list", "checked": "2026-12-12"}
        ref = {"domain": "school.edu.cn", "record": "https://ror.org/000000000",
               "directory": "https://example.org/directory", "dataset": "https://example.org/roster"}
        documented = school("1000000001", "documented", evidence=[
            {**fact, "domain_suffix": "school.edu.cn"},
            {**fact, "domain": "home.school.edu.cn"}], corroboration=ref)
        documented["services"]["vpn"] = {"status": "documented", "evidence": [{"covered_by": "school.edu.cn"}]}
        documented["services"]["ipv4"] = {"status": "documented", "evidence": [{"cidr": "192.0.2.1/32"}]}
        second = school("1000000002", "corroborated", corroboration=ref)
        for row in (documented, second):
            row["homepage_leads"] = ["school.edu.cn", "other.edu.cn"]
        candidate = school("1000000003", "candidate_only")
        candidate["homepage_leads"] = ["lead.edu.cn"]
        counts = dict.fromkeys(LABELS, 0)
        counts.update(schools=4, official=1, vpn=1, ipv4=1, corroborated_only=1, candidate_only=1)
        self.report = {"schema": 1, "counts": counts, "schools": [
            documented, second, candidate, school("1000000004", "unverified")]}
        self.engine = Mock()
        self.engine.choose.side_effect = lambda host: (
            ("School", "direct") if host == "school.edu.cn" else ("Default", "default"))

    def run_report(self):
        (self.root / "universities-coverage.json").write_bytes(json.dumps(self.report).encode())
        return overview(self.root, self.engine)

    def test_replay_only_verified_homepages_and_return_counts(self):
        result = self.run_report()
        self.assertEqual(self.engine.choose.call_args_list, [call("home.school.edu.cn"), call("school.edu.cn")])
        self.assertEqual(result["schools"], 4)
        self.assertEqual(result["services"]["official"], {
            "documented": 1, "corroborated": 1, "candidate_only": 1, "unverified": 1})
        self.assertEqual(result["services"]["vpn"]["documented"], 1)
        self.assertEqual(result["homepages"], {
            "schools_checked": 2, "schools_all_direct": 1, "distinct_hosts": 2,
            "direct": 1, "review": 1, "suffix_apexes": 1})
        def check_counts(row):
            if isinstance(row, dict):
                for value in row.values():
                    check_counts(value)
            else:
                self.assertIs(type(row), int)
        check_counts(result)

    def test_bad_totals_do_not_lead_to_replay(self):
        self.report["counts"]["official"] = 2
        with self.assertRaises(ValueError):
            self.run_report()
        self.engine.choose.assert_not_called()

    def test_missing_corroboration_basis_rejected(self):
        self.report["schools"][1]["homepage_leads"] = ["other.edu.cn"]
        with self.assertRaises(ValueError):
            self.run_report()
        self.engine.choose.assert_not_called()

    def test_duplicate_code_rejected(self):
        self.report["schools"][1]["code"] = "1000000001"
        with self.assertRaises(ValueError):
            self.run_report()
        self.engine.choose.assert_not_called()


if __name__ == "__main__":
    unittest.main()
