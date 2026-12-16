from contextlib import redirect_stdout
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from routing_rules.education.directory import write_snapshot
from routing_rules.education.ror import corroborate, qualified_leads, refresh


class UniversityRor(unittest.TestCase):
    def setUp(self):
        self.school = {"code": "1234567890", "name": "甲大学"}
        self.host = "www.school.edu.cn"
        self.directory = {"schools": {self.school["code"]: {"name": "甲大学", "hosts": [self.host]}}}
        self.record = {"id": "https://ror.org/0abc12345", "status": "active", "types": "education",
                       "locations.geonames_details.country_code": "CN", "names.types.label": "en: A; zh: 甲大学",
                       "links.type.website": "https://" + self.host}

    def test_unique_exact_matching_with_boundaries(self):
        allowed = qualified_leads([self.school], self.directory)
        result = corroborate([self.record], allowed)
        self.assertEqual(result[self.school["code"]]["host"], self.host)
        for key, value in (("status", "inactive"), ("types", "healthcare"), ("names.types.label", "zh: 乙大学"),
                           ("locations.geonames_details.country_code","US"),
                           ("links.type.website","https://school.edu.cn"), ("links.type.website","https://nyu.edu")):
            with self.subTest(field=key, value=value):
                self.assertEqual(corroborate([{**self.record,key:value}], allowed), {})
        shared = {**self.record, "id": "https://ror.org/0zzz12345", "types": "company"}
        self.assertEqual(corroborate([self.record,shared], allowed), {})
        duplicate = {**self.record, "id": "https://ror.org/0zzz12345", "links.type.website":"https://else.edu.cn"}
        self.assertEqual(corroborate([self.record,duplicate], allowed), {})

    def test_offline_fallback_checks_current_lead(self):
        with TemporaryDirectory() as t:
            root = Path(t)
            (root/"universities").mkdir()
            write_snapshot(root/"universities/roster.json", [self.school])
            write_snapshot(root/".cache/university-directory.json", self.directory)
            old = {"version":"v2.16", "schools":{self.school["code"]:{"name":"甲大学","host":"other.edu.cn"}}}
            write_snapshot(root/"previous-universities.json", {"ror_directory": old})
            dst = root/".cache/out.json"
            report = io.StringIO()
            with patch("routing_rules.education.ror.fetch", side_effect=TimeoutError("temporary")), redirect_stdout(report):
                refresh(root, dst)
            warnings = [line for line in report.getvalue().splitlines() if line.startswith("::warning::")]
            self.assertEqual(warnings, [
                "::warning::ROR unavailable; using the last verified ROR snapshot with current matching leads."
            ])
            self.assertEqual(json.loads(dst.read_bytes())["schools"], {})
