"""No network; fixtures reproduce the reviewed public navigation markup."""
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from urllib.error import URLError

import routing_rules.mainland.directory as directory

class NavigationTests(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[2]
        self.windows = json.loads((root / "government/windows.json").read_bytes())
        self.pages = {}
        for key, section in directory.SECTIONS.items():
            links = "".join(
                f'<li code=""><a target="_blank" href="http://{r["host"]}/">{r["name"]}</a></li>'
                for r in self.windows["windows"]
                if key in r["sources"] and r["scope"] == "service")
            self.pages[key] = (
                f'<div class="{section} fl"><ul>{links}</ul></div>'
                '<div class="nav_Apply_con_df nav_Apply_con_dfzq fl"><ul>'
                '<li><a href="https://other.example/extra">跨区域专区</a></li>'
                '</ul></div>').encode()

    def observed(self):
        with patch.object(directory, "_read", side_effect=self.pages.__getitem__):
            return directory.observe(self.windows)

    def test_matches_only_navigation_and_ignores_portal_candidates(self):
        r = self.observed()
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["baseline_as_of"], self.windows["as_of"])
        self.assertEqual(sum(s["observed"] for s in r["sources"].values()),
                         sum(w["scope"] == "service" for w in self.windows["windows"]))
        for source in r["sources"].values():
            self.assertEqual(source["unchanged"], source["expected"])

    def test_diffs_do_not_modify_snapshot(self):
        before = copy.deepcopy(self.windows)
        self.pages["department-nav"] = (
            self.pages["department-nav"].replace(b"mfa.gjzwfw", b"new.gjzwfw")
            .replace("教育部".encode(), "测试部门".encode()))
        result = self.observed()
        self.assertEqual(result["status"], "changed")
        d = result["sources"]["department-nav"]
        self.assertEqual(d["changed"]["外交部"]["to"], "new.gjzwfw.gov.cn")
        self.assertIn("教育部", d["removed"])
        self.assertIn("测试部门", d["added"])
        self.assertEqual(self.windows, before)

    def test_timeout_challenge_or_truncation_never_imply_deletion(self):
        original = self.pages["region-nav"]
        for page in (b"access challenge", original.split(b"</ul>")[0], b"\xff"):
            self.pages["region-nav"] = page
            r = self.observed()
            self.assertEqual(r["status"], "unavailable")
            self.assertEqual(r["sources"]["department-nav"]["status"], "ok")
            self.assertIsNone(r["sources"]["region-nav"]["observed"])
            self.assertFalse(r["sources"]["region-nav"]["removed"])
        with patch.object(directory, "_read", side_effect=TimeoutError("do-not-print")):
            result = directory.observe(self.windows)
            self.assertEqual(result["status"], "unavailable")
            self.assertNotIn("do-not-print", json.dumps(result))

    def test_network_destinations_are_fixed(self):
        self.windows["sources"]["region-nav"] = "https://other.example/"
        with patch.object(directory, "_read", side_effect=self.pages.__getitem__) as read:
            r = directory.observe(self.windows)
            self.assertEqual(r["status"], "unavailable")
            read.assert_called_once_with("department-nav")
        with self.assertRaises(URLError):
            directory.NoRedirect().redirect_request(None, None, 302, "", {}, "http://other.example")
        with patch.object(directory, "build_opener") as opener:
            response = opener.return_value.open.return_value.__enter__.return_value
            response.status = 200
            response.geturl.return_value = directory.PAGES["region-nav"]
            response.headers.get_content_type.return_value = "text/html"
            response.read.return_value = b"x" * (directory.LIMIT + 1)
            with self.assertRaises(ValueError):
                directory._read("region-nav")
            response.read.assert_called_once_with(directory.LIMIT + 1)

    def test_reject_credentials_ambiguous_hosts_and_nonhomepage_urls(self):
        for url in ("https://a.gjzwfw.gov.cn@other.example", "https://a.gjzwfw.gov.cn/path",
                    "http://user@a.gjzwfw.gov.cn", "http://a.gjzwfw.gov.cn.invalid/",
                    "https://a.gjzwfw.gov.cn/?token=abc", "//a.gjzwfw.gov.cn", None):
            with self.assertRaises(ValueError):
                directory._homepage(url)


if __name__ == "__main__":
    unittest.main()
