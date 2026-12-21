from copy import deepcopy
from http.client import IncompleteRead
import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from routing_rules.education.federation import parse, refresh, validate
from routing_rules.education.rules import read, validate_fact
from routing_rules.education.supplements import (campus_facts, check_secondary, reviewed_campus_zones,
                                                 supplement, verify_affiliations)

ROOT = Path(__file__).resolve().parents[2]
DAY = "2026-12-12"
CODE = "1000000001"
OTHER = "1000000002"
ROSTER = [{"code": CODE, "name": "甲大学", "province": "甲省"},
          {"code": OTHER, "name": "乙大学", "province": "乙省"}]


class Directories(TestCase):
    def setUp(self):
        self.source = {"schema": 1, "sources": [{
            "category": "secondary", "source": "https://www.gx211.cn/gxmd/gx-bj.html",
            "sha256": "4" * 64, "checked": DAY, "entries": {CODE: ["甲大学", "www.alpha.edu.cn"]},
            "province": "甲省"}]}
        self.leads = {"source": "https://example.org/roster",
                      "schools": {CODE: {"name": "甲大学", "hosts": ["www.alpha.edu.cn", "another.edu.cn"]}}}

    def test_only_exact_unique_host_can_be_promoted(self):
        _, paired, skipped = supplement(self.source, ROSTER, self.leads)
        self.assertEqual(paired[CODE]["domain"], "www.alpha.edu.cn")
        self.assertEqual(skipped, 0)
        self.leads["schools"][OTHER] = {"name": "乙大学", "hosts": ["www.alpha.edu.cn"]}
        self.assertEqual(supplement(self.source, ROSTER, self.leads)[1:], ({}, 1))

    def test_changed_name_or_host_is_not_reused(self):
        for changed in ({"name": "同名新校"}, {"hosts": ["alpha.edu.cn"]}, {"hosts": ["other.edu.cn"]}):
            leads = deepcopy(self.leads)
            leads["schools"][CODE].update(changed)
            self.assertEqual(supplement(self.source, ROSTER, leads)[1:], ({}, 1))

    def test_invalid_directory_identity_or_host(self):
        for change in ({"province": "乙省"}, {"sha256": "abc"}, {"source": "https://other.example.org/"},
                       {"entries": {OTHER: ["甲大学", "www.alpha.edu.cn"]}},
                       {"entries": {CODE: ["甲大学", "zs.alpha.edu.cn"]}},
                       {"entries": {CODE: ["甲大学", "www.alpha.net"]}},
                       {"entries": {CODE: ["甲大学", "alpha.edu.cn", "www.alpha.edu.cn"]}}):
            data = deepcopy(self.source)
            data["sources"][0].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                supplement(data, ROSTER, self.leads)
        _, refs, _ = supplement(self.source, ROSTER, self.leads)
        with self.assertRaises(ValueError):
            check_secondary(dict(refs[CODE], record="https://www.gx211.cn.other.net/gxmd/gx-ah.html"))

    def test_service_cannot_cross_schools(self):
        rows = [{"code": CODE, "services": {"official": {"evidence": [{"domain": "www.alpha.edu.cn"}]}}}]
        facts = {CODE: {"library": [{"source": "https://dir.edu.cn/", "domain": "lib.beta.edu.cn"}]}}
        with self.assertRaises(ValueError):
            verify_affiliations(rows, facts)
        facts[CODE]["library"][0]["domain"] = "lib.alpha.edu.cn"
        verify_affiliations(rows, facts)
        for duplicate in ("www.alpha.edu.cn", "college.alpha.edu.cn"):
            other = {"code": OTHER, "services": {"official": {"evidence": [{"domain": duplicate}]}}}
            with self.subTest(duplicate=duplicate), self.assertRaises(ValueError):
                verify_affiliations(rows + [other], facts)
        with self.assertRaises(ValueError):
            validate_fact("library", {"source": "https://dir.edu.cn/", "domain_suffix": "alpha.edu.cn",
                                      "checked": DAY}, set())

    def test_institution_cannot_claim_another_host(self):
        self.source["sources"][0].update(category="institution", source="https://other.edu.cn/")
        with self.assertRaises(ValueError):
            supplement(self.source, ROSTER, self.leads)


class CampusSources(TestCase):
    def setUp(self):
        self.item = {"name": "甲大学", "source": "https://www.alpha.edu.cn/", "sha256": "a" * 64,
                     "checked": DAY, "services": {"library": ["lib.alpha.edu.cn"],
                                                  "authentication": True, "vpn": True}}
        self.source = {"schema": 1, "schools": {CODE: self.item}}

    def test_public_roles_and_unique_campus_scope(self):
        approvals = {(CODE, "alpha.edu.cn")}
        observed = {CODE: {"www.alpha.edu.cn"}}
        self.assertEqual(campus_facts(self.source, ROSTER, observed)[1], 1)
        facts, pending = campus_facts(self.source, ROSTER, observed, reviewed=approvals)
        self.assertEqual(pending, 0)
        self.assertEqual(facts[CODE]["official"][1]["domain_suffix"], "alpha.edu.cn")
        for key in ("authentication", "vpn"):
            scoped = facts[CODE][key][0]
            self.assertEqual(scoped["covered_by"], "alpha.edu.cn")
            self.assertNotIn("domain", scoped)
        narrow, pending = campus_facts(self.source, ROSTER, {OTHER: {"college.alpha.edu.cn"}},
                                       reviewed=approvals)
        self.assertEqual(pending, 1)
        self.assertEqual(set(narrow[CODE]), {"official", "library"})
        self.assertEqual(len(narrow[CODE]["official"]), 1)
        self.assertEqual(narrow[CODE]["library"][0]["domain"], "lib.alpha.edu.cn")

    def test_dropping_a_shared_candidate_never_grants_the_suffix(self):
        folder = ROOT / "universities"
        roster = read(folder / "roster.json")
        snapshot = read(folder / "campus-references.json")
        approved = reviewed_campus_zones(folder, roster)
        self.assertNotIn(("4112010065", "tjnu.edu.cn"), approved)
        observed = {"4112010065": {"www.tjnu.edu.cn"}, "4112013896": {"jgxy.tjnu.edu.cn"}}
        before = campus_facts(snapshot, roster, observed, reviewed=approved)
        del observed["4112013896"]
        after = campus_facts(snapshot, roster, observed, reviewed=approved)
        self.assertEqual(before, after)
        school = after[0]["4112010065"]
        self.assertNotIn("vpn", school)
        self.assertFalse(any("domain_suffix" in f for f in school["official"]))
        self.assertEqual(school["official"][0]["domain"], "www.tjnu.edu.cn")

    def test_new_conflict_stays_narrow_after_the_daily_claim_disappears(self):
        folder = ROOT / "universities"
        roster = read(folder / "roster.json")
        snapshot = read(folder / "campus-references.json")
        approved = reviewed_campus_zones(folder, roster)
        accepted, _ = campus_facts(snapshot, roster, {}, reviewed=approved)
        code, zone = next((code, f["domain_suffix"]) for code, facts in accepted.items()
                          for f in facts["official"] if "domain_suffix" in f)
        school = next(row for row in roster if row["code"] == code)
        def report(facts):
            official = {"evidence":facts[code]["official"]}
            return {"schema":1, "schools":[{**school, "services":{"official":official}}]}
        original = reviewed_campus_zones(folder, roster, previous=report(accepted))
        self.assertEqual(original, {(code, zone)})
        narrowed, _ = campus_facts(snapshot, roster, {OTHER: {"new." + zone}}, reviewed=original)
        later = reviewed_campus_zones(folder, roster, previous=report(narrowed))
        self.assertNotIn((code, zone), later)
        after, _ = campus_facts(snapshot, roster, {}, reviewed=later)
        self.assertEqual(after[code], narrowed[code])

    def test_does_not_import_external_hosts_private_paths_or_unlisted_services(self):
        for field, replacement in [
            ("name", "乙大学"), ("source", "https://www.alpha.edu.cn/?secret=ignored"),
            ("source", "https://www.alpha.edu.cn/other/"), ("services", {"vpn": "address"}),
            ("services", {"newtype": True}), ("services", {"teaching": ["lib.other.edu.cn"]}),
            ("services", {"library": ["login.alpha.edu.cn"]}),
            ("services", {"learning": ["edu.alpha.edu.cn", "edu.alpha.edu.cn"]}),
        ]:
            snapshot = deepcopy(self.source)
            snapshot["schools"][CODE][field] = replacement
            with self.subTest(field=field, replacement=replacement), self.assertRaises(ValueError):
                campus_facts(snapshot, ROSTER, {})


class Membership(TestCase):
    def setUp(self):
        self.row = {"name": "甲大学", "online": "2024-10-01", "status": "3",
                    "url": "https://never-contact.invalid/", "ignored": "discard"}
        self.body = lambda items: ("已上线\nvar IdPList1=" + json.dumps(items) +
                                   ";\nvar IdPList2=[]; unrelatedCode();").encode()
        self.old = parse(self.body([self.row]), ROSTER, "2026-12-11")

    def test_report_only_drops_pending_ambiguous_and_nonmembers(self):
        members = [self.row, dict(self.row, name="乙大学", status="1"), dict(self.row, name="校外机构")]
        actual = parse(self.body(members), ROSTER, DAY)
        self.assertEqual(actual["schools"], {CODE: {"name": "甲大学", "since": "2024-10-01"}})
        self.assertNotIn("never-contact", str(actual))
        self.assertNotIn("discard", str(actual))
        self.assertFalse(parse(self.body(members), ROSTER + [ROSTER[0]], DAY)["schools"])

    @patch("routing_rules.education.federation.print")
    def test_unavailable_malformed_or_conflicting_update_keeps_old_date(self, message):
        def offline():
            raise TimeoutError()
        def truncated():
            raise IncompleteRead(b"truncated")
        for fetch in (offline, truncated, lambda: b"Login", lambda: self.body([]),
                      lambda: self.body([self.row, self.row]), lambda: self.body([dict(self.row, online="2100-01-01")]),
                      lambda: self.body([dict(self.row, online="2021-01-01")])):
            self.assertIs(refresh(self.old, ROSTER, fetch, DAY), self.old)
        self.assertEqual(message.call_count, 7)
        self.assertIn("2026-12-11", message.call_args.args[0])
        updated = refresh(self.old, ROSTER, lambda: self.body([self.row]), DAY)
        self.assertEqual(updated["checked"], DAY)
        self.assertNotEqual(self.old["checked"], DAY)

    @patch("routing_rules.education.federation.print")
    def test_date_review_is_visible_without_disclosing_remote_text(self, message):
        corrected = self.body([dict(self.row, online="2024-10-02")])
        self.assertIs(refresh(self.old, ROSTER, lambda: corrected, DAY), self.old)
        line = message.call_args.args[0]
        self.assertIn("added=0, removed=0, dates_changed=1", line)
        self.assertNotIn("never-contact", line)
        self.assertNotIn(self.row["name"], line)
        reviewed = parse(corrected, ROSTER, DAY)
        self.assertEqual(refresh(reviewed, ROSTER, lambda: corrected, DAY), reviewed)
        self.assertEqual(message.call_count, 1)

        def failed():
            raise ValueError("::error::untrusted input")
        self.assertIs(refresh(reviewed, ROSTER, failed, DAY), reviewed)
        self.assertNotIn("untrusted", message.call_args.args[0])

    def test_snapshot_publishes_no_identity_endpoints(self):
        root = ROOT / "universities"
        valid = validate(read(root / "federation.json"), read(root / "roster.json"))
        self.assertGreater(len(valid["schools"]), 900)
        unsafe = deepcopy(self.old)
        unsafe["schools"][CODE]["url"] = "should-not-appear"
        with self.assertRaises(ValueError):
            validate(unsafe, ROSTER)
