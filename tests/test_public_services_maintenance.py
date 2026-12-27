"""Rejoin the complete school directory and check public evidence offline."""
import json
from ipaddress import ip_network
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch

from routing_rules.clients.feeds_gov import service_windows
from routing_rules.education.directory import extract_host
from routing_rules.education.rules import build_universities, read
from routing_rules.education import verify
from routing_rules.education.verify import audit_routes, inspect_evidence, verify_asset
from routing_rules.mainland.directory import _compare
from routing_rules.mainland.policy import samples


ROOT = Path(__file__).resolve().parents[1]


class UniversityEvidence(TestCase):
    @classmethod
    def setUpClass(cls):
        with TemporaryDirectory() as tmp:
            copytree(ROOT / "universities", Path(tmp) / "universities")
            build_universities(Path(tmp), Path(tmp))
            cls.data = (Path(tmp) / "universities-coverage.json").read_bytes()

    def test_exact_hosts_citations_and_prefixes_are_school_specific(self):
        for kind, field in (("official", "domain"), ("library", "domain"),
                            ("teaching", "source"), ("learning", "checked"),
                            ("ipv4", "cidr"), ("ipv6", "cidr")):
            report = json.loads(self.data)
            facts = [f for s in report["schools"] for f in s["services"][kind].get("evidence", [])
                     if field in f]
            fact = facts[0]
            if field == "checked":
                fact[field] = "2026-11-01"
            elif field == "source":
                fact[field] = "https://other.edu.cn/"
            else:
                fact[field] = next(f[field] for f in facts if f[field] != fact[field])
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                inspect_evidence(report)

    def test_altered_directory_sources_and_review_dates_are_rejected(self):
        for field in ("secondary", "homepage", "ror", "library", "official", "review", "withheld", "pending"):
            report = json.loads(self.data)
            if field == "secondary":
                ref = next(r for s in report["schools"]
                           if (r := s["services"]["official"].get("corroboration", {})).get("kind") == field)
                ref["sha256"] = "0" * 64
            elif field == "homepage":
                report["homepage_directory"]["sha256"] = "0" * 64
            elif field == "ror":
                report["ror_directory"]["license"] = "unknown"
            elif field == "library":
                report["public_directories"]["library"]["checked"] = "2026-01-01"
            elif field == "official":
                report["public_directories"]["official"]["entries"].clear()
            elif field == "pending":
                report["counts"]["pending_crosschecks"] += 1
            else:
                school = next(s for s in report["schools"] if s.get("homepage_review") == "name_mismatch")
                school["homepage_review"] = "withheld" if field == "withheld" else "no_matching_lead"
            with self.subTest(field=field), self.assertRaises(ValueError):
                inspect_evidence(report)

    def test_malformed_source_urls_cannot_cast_a_directory_vote(self):
        for value in ("https://www.a.edu.cn:bad/", "https://www.a.edu.cn:99999/",
                      "https://www.a.edu.cn:/", "https://www.a.edu.cn:0/", "https://www.a.\tedu.cn/",
                      "https://www.a.edu.cn\\path", "https://www.a.edu.cn/\r", None):
            with self.subTest(value=value):
                self.assertIsNone(extract_host(value))
        self.assertEqual(extract_host("https://WWW.A.EDU.CN.:443/path"), "www.a.edu.cn")

    def test_newer_directory_revision_can_replay_its_own_qualified_leads(self):
        report = json.loads(self.data)
        source = report["homepage_directory"]["source"]
        prefix, filename = source.rsplit("/", 2)[::2]
        updated = f"{prefix}/{'a' * 40}/{filename}"
        newer = json.loads(self.data.replace(source.encode(), updated.encode()))
        newer["homepage_directory"]["sha256"] = "b" * 64
        self.assertEqual(inspect_evidence(newer), inspect_evidence(report))


class EducationAssets(TestCase):
    def test_exact_grants_cannot_be_widened_or_supplemented_by_candidates(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "policies").mkdir()
            (root / "policies/education.json").write_bytes(b'{"groups":{}}')
            (root / "geosite.dat").write_bytes(b"")
            asset = root / "education-direct.json"
            hosts = {"www.alpha.edu.cn"}
            exact = {"domain": sorted(hosts)}
            with patch.object(verify, "ROSTER_RECORD", root / "universities/roster-source.json"):
                asset.write_bytes(json.dumps({"rules": [exact]}).encode())
                verify_asset(root, "education-direct", hosts, set(), set(), None)
                for rules in ([{"domain_suffix": ["alpha.edu.cn"]}],
                              [exact, {"domain": ["candidate.edu.cn"]}],
                              [exact, {"ip_cidr": ["192.0.2.0/24"]}]):
                    asset.write_bytes(json.dumps({"rules": rules}).encode())
                    with self.subTest(rules=rules), self.assertRaisesRegex(ValueError, "reviewed evidence"):
                        verify_asset(root, "education-direct", hosts, set(), set(), None)

    def test_shared_candidate_and_other_school_homepage_do_not_collapse_school_counts(self):
        direct, unknown = "verified.edu.cn", "candidate.edu.cn"
        schools = [{"services": {"official": {"status": "candidate_only"}}, "homepage_leads": [h]}
                   for h in (direct, unknown, unknown)]
        report = {"counts": {}, "schools": schools}
        services = {"official": {direct}, "candidate_only": {direct, unknown}}
        evidence = services, set(), {ip_network("192.0.2.1/32")}, set(), 0
        engine = Mock()
        engine.choose.side_effect = lambda h, ads: ("Rule", "direct" if h == direct or not ads else "default")
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "geoip.dat").write_bytes(b"")
            with (patch.object(verify, "read", side_effect=[report, {"universities": {}}, []]),
                  patch.object(verify, "inspect_evidence", return_value=evidence),
                  patch.object(verify, "verify_asset"), patch.object(verify, "check_ip_policy")):
                result = audit_routes(root, engine)
        self.assertEqual(result["candidate_hosts"], 2)
        self.assertEqual(result["candidate_also_official"], 1)
        self.assertEqual(result["candidate_already_direct"], 1)
        self.assertEqual(result["candidate_other_hosts"], [unknown])
        self.assertEqual(result["candidate_other_schools"], 2)
        for mode in (True, False):
            engine.choose.assert_any_call(unknown, ads=mode)


class GovernmentEvidence(TestCase):
    def setUp(self):
        self.windows = read(ROOT / "government/windows.json")
        self.services = read(ROOT / "government/services.json")

    def test_unknown_entries_have_no_reportable_host(self):
        row = self.services["services"][0]
        row["scope"] = "unknown"
        with self.assertRaises(ValueError):
            list(samples(self.windows, self.services))
        row["host"] = None
        entries = list(samples(self.windows, self.services))
        self.assertIsNone(next(item for item in entries if item["id"] == row["id"])["host"])
        row["scope"] = "portal"
        with self.assertRaises(ValueError):
            list(samples(self.windows, self.services))

    def test_report_and_export_require_the_matching_navigation_first(self):
        row = next(w for w in self.windows["windows"] if w["scope"] == "service"
                   and "department-list" in w["sources"])
        for citations in (["department-list", "department-nav"], ["region-nav"],
                          ["department-nav", "region-nav"]):
            row["sources"] = citations
            with self.subTest(citations=citations):
                with self.assertRaises(ValueError):
                    list(service_windows(self.windows))
                with self.assertRaises(ValueError):
                    list(samples(self.windows, self.services))

    def test_department_name_alone_cannot_attest_a_portal(self):
        row = next(w for w in self.windows["windows"] if w["scope"] == "portal")
        for key in ("department-list", "national"):
            row["sources"] = [key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                list(samples(self.windows, self.services))

    def test_nested_cross_region_links_are_not_provincial_windows(self):
        expected = {r["name"]: r["host"] for r in self.windows["windows"] if r["kind"] == "region"}
        links = [f'<a href="https://{host}/">{name}</a>' for name, host in expected.items()]
        links.insert(1, '<div class="nav_Apply_con_df nav_Apply_con_dfzq"><div>'
                        '<a href="https://other.example/other">跨地区专区</a></div></div>')
        page = '<div class="nav_Apply_con_df">' + "".join(links) + '</div>'
        result = _compare("region-nav", page.encode(), expected)
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["observed"], len(expected))
