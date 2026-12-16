import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from routing_rules.clients.feeds import UNIVERSITY_REPORTS
from routing_rules.checks.feeds_check import check_education


class EducationExports(TestCase):
    def test_cross_check_normalized_client_binary_and_report(self):
        with TemporaryDirectory() as tmp:
            canonical, clients, bulk = [Path(tmp) / child for child in ("canonical", "clients", "bulk")]
            for p in (canonical, clients, bulk):
                p.mkdir()
            for name in UNIVERSITY_REPORTS:
                for p in (canonical, bulk):
                    (p / name).write_bytes(b"same")
            group = "education-direct"
            files = {"sing-box": group + ".json", "srs": group + ".srs"}
            groups = {group: {"outbound": "direct", "program": "routing", "files": files}}
            rules = {"rules": [{"domain": ["www.example.edu.cn"]}, {"ip_cidr": ["2001:db8::/48"]}]}
            for p in (canonical, clients):
                (p / files["sing-box"]).write_text(json.dumps(rules))
                (p / files["srs"]).write_bytes(b"SRS same")
            pairs = [("domain", "www.example.edu.cn"), ("ipv6", "2001:db8::/48")]

            def validate(items):
                check_education(clients, bulk, groups, {group: items}, canonical)

            validate(pairs)
            for invalid in (pairs[1:], pairs + pairs[:1], pairs[:1] + [("ipv6", "2001:db8::/64")]):
                with self.assertRaisesRegex(ValueError, "Incomplete"):
                    validate(invalid)
            (clients / files["srs"]).write_bytes(b"SRS different")
            with self.assertRaisesRegex(ValueError, "canonical"):
                validate(pairs)
            (bulk / "universities-coverage.json").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "report"):
                validate(pairs)
