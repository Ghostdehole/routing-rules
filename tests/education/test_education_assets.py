import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from routing_rules.education.education_assets import UNIVERSITY_REPORTS, merge_direct_rules
from routing_rules.clients.feeds import CANONICAL, digest, verified_release


class MergedEducation(unittest.TestCase):
    def test_cross_source_duplicates_and_disjunction(self):
        rules = [
            {"domain_suffix": ["school.example", "a.school.example"]},
            {"domain": ["school.example", "a.school.example", "other.example", "other.example"]},
            {"ip_cidr": ["192.0.2.8/31", "192.0.2.9/32", "2001:db8::1/128"]},
        ]
        self.assertEqual(merge_direct_rules(rules + rules), [
            {"domain": ["other.example"]}, {"domain_suffix": ["school.example"]},
            {"ip_cidr": ["192.0.2.8/31", "2001:db8::1/128"]},
        ])
        with self.assertRaises(ValueError):
            merge_direct_rules([{"domain": ["school.example"], "ip_cidr": ["192.0.2.1/32"]}])

    def test_all_school_reports_are_required(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            def stage(names, with_schools):
                manifest = {"upstream_geosite": "202612100000"}
                if with_schools:
                    manifest["universities"] = {"schools": 3196}
                (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
                for name in names - {"manifest.json", "SHA256SUMS"}:
                    (root / name).write_text(name, encoding="utf-8")
                (root / "SHA256SUMS").write_text("".join(
                    f"{digest(root / n)}  {n}\n" for n in sorted(names - {"SHA256SUMS"})
                ), encoding="utf-8")
            stage(CANONICAL - UNIVERSITY_REPORTS, False)
            with self.assertRaisesRegex(ValueError, "Incomplete canonical release"):
                verified_release(root)
            stage(CANONICAL - {"universities-coverage.md"}, True)
            with self.assertRaisesRegex(ValueError, "Incomplete canonical release"):
                verified_release(root)
            stage(CANONICAL, True)
            self.assertEqual(verified_release(root)[1]["universities"]["schools"], 3196)
            (root / "universities-coverage.json").write_text("different", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unexpected file or hash"):
                verified_release(root)
