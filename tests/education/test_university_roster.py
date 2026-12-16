"""Regression tests for publication changes and fallback to the reviewed snapshot."""
import io
import json
import unittest
from contextlib import redirect_stdout
from hashlib import sha256
from unittest.mock import patch
from urllib.error import HTTPError, URLError

import routing_rules.education.roster as roster
from routing_rules.education.http import PublisherRedirects
from urllib.request import Request


class RosterTests(unittest.TestCase):
    def test_publisher_http_downgrade_is_refused_before_contact(self):
        url = "https://www.moe.gov.cn/roster/"
        handler = PublisherRedirects({"www.moe.gov.cn"})
        with self.assertRaises(URLError):
            handler.redirect_request(Request(url), None, 302, "", {}, url.replace("https:", "http:"))
        with self.assertRaises(ValueError):
            handler.redirect_request(Request(url), None, 302, "", {}, "https://other.example/roster/")

    def setUp(self):
        self.source = json.loads((roster.ROOT / "roster-source.json").read_text(encoding="utf-8"))
        self.rows = json.loads((roster.ROOT / "roster.json").read_text(encoding="utf-8"))
        self.page = '<a href="./202606/t20260618_1441074.html"><b>全国高等学校名单</b></a>'.encode()

    def test_verified_snapshot_fails_closed_on_replacement(self):
        roster.validate(self.rows, self.source)
        self.rows[0]["name"] += "changed"
        with self.assertRaisesRegex(ValueError, "digest"):
            roster.validate(self.rows, self.source)

    def test_new_issue_and_stale_index_require_review(self):
        roster.check_index(self.page, self.source)
        with self.assertRaisesRegex(ValueError, "index differs"):
            roster.check_index(self.page.replace(b"_1441074", b"_9999999"), self.source)
        for year in (b"2027", b"2025"):
            with self.assertRaisesRegex(ValueError, "index differs"):
                roster.check_index(self.page.replace(b"20260618", year + b"0618"), self.source)

    def test_official_https_alternate_handles_downgrade_and_temporary_denial(self):
        documents = self.source["documents"]
        success = {self.source["index_alternate"]: self.page}
        for doc in documents.values():
            doc["checked_copies"] = [{"sha256": sha256(b"known").hexdigest()}]
            success[doc["alternate"]] = b"known"
        calls = []

        def recover(url):
            calls.append(url)
            if url in success:
                return success[url]
            if url == self.source["index"]:
                raise URLError("plaintext redirect refused")
            raise HTTPError(url, 403, "denied", None, None)

        report = io.StringIO()
        with redirect_stdout(report):
            roster.verify_remote(self.source, strict=True, fetch=recover)
        self.assertNotIn("::warning::", report.getvalue())
        self.assertEqual(len(calls), 6)
        self.assertTrue(all(url.startswith("https://") for url in calls))
        self.assertTrue(all(url in report.getvalue() for url in success))

    def test_refuse_unapproved_paths_and_mismatching_alternate(self):
        first = self.source["documents"]["adult"]["url"]
        for url in ("https://example.org/records.xls", first.replace("https:", "http:"),
                    self.source["documents"]["regular"]["alternate"], first + "?copy=1"):
            with self.subTest(url=url), self.assertRaisesRegex(ValueError, "Unexpected ministry URL"):
                roster.official_download("adult", (first, url), lambda endpoint: self.fail("unexpected request"))
        def stale(url):
            if url == self.source["index"]:
                return self.page.replace(b"20260618", b"20270618")
            if url == self.source["index_alternate"]:
                self.fail("must not hide a changed index")
            raise URLError("down")
        with self.assertRaisesRegex(ValueError, "index differs"):
            roster.verify_remote(self.source, fetch=stale)

    def test_transport_failure_reuses_snapshot_but_does_not_mask_bad_data(self):
        def unavailable(url):
            raise URLError("temporary")

        report = io.StringIO()
        with redirect_stdout(report):
            roster.verify_remote(self.source, fetch=unavailable)
        self.assertIn("::warning::", report.getvalue())
        with self.assertRaises(RuntimeError):
            roster.verify_remote(self.source, strict=True, fetch=unavailable)

        def missing(url):
            if url == self.source["documents"]["adult"]["url"]:
                raise HTTPError(url, 404, "Gone", None, None)
            return unavailable(url)

        with self.assertRaisesRegex(ValueError, "404"):
            roster.verify_remote(self.source, fetch=missing)

    def test_container_bytes_can_change_without_logical_change(self):
        documents = self.source["documents"]
        adult_records = [row for row in self.rows if row["type"] == "adult"]
        documents["regular"]["checked_copies"] = [{"sha256": sha256(b"known").hexdigest()}]
        responses = {
            self.source["index"]: self.page, documents["adult"]["url"]: b"newly packaged",
            documents["regular"]["url"]: b"known",
        }
        with patch.object(roster, "parse_xls", return_value=adult_records), redirect_stdout(io.StringIO()):
            roster.verify_remote(self.source, fetch=responses.__getitem__)
        with (patch.object(roster, "parse_xls", return_value=adult_records[:-1]),
              redirect_stdout(io.StringIO()), self.assertRaisesRegex(ValueError, "rows differ")):
            roster.verify_remote(self.source, fetch=responses.__getitem__)


if __name__ == "__main__":
    unittest.main()
