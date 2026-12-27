"""Boundary checks for client projections of the same canonical conditions."""
from fnmatch import fnmatchcase
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from routing_rules.clients.feeds import client_group, format_coverage, read
from routing_rules.clients.feeds_egern import egern_regex
from routing_rules.clients.feeds_quantumult import qx_context, qx_gap_reason, qx_terms
from routing_rules.clients.native import split_matchers
from routing_rules.clients.portable import filtered_lists, index_pac
from routing_rules.clients.subscriptions import build_shared, surge_alternatives


class ExportBoundaries(unittest.TestCase):
    def test_go_literal_braces_never_expand_as_python_repeats(self):
        for count in ("{,2}", "{01}", "{00,2}", "{1,02}"):
            pattern = rf"^cdnx{count}\.example$"
            with self.subTest(count=count):
                self.assertTrue(re.search(pattern, "cdnx.example"))
                self.assertIsNone(qx_terms("domain_regex", pattern))
                self.assertIsNone(qx_terms("domain_regex", pattern,
                                           qx_context({("domain_suffix", "example")})))
                self.assertTrue(qx_gap_reason("domain_regex", pattern))
                self.assertIsNone(egern_regex(pattern))
        self.assertEqual(qx_terms("domain_regex", r"^cdnx{0,2}\.example$"),
                         [("HOST", f"cdn{x}.example") for x in ("", "x", "xx")])
        literal = r"^cdn[0{,2}]\.example$"
        self.assertEqual(egern_regex(literal), literal)

    def test_ambiguous_count_is_a_reported_gap_and_preserves_the_go_source(self):
        pattern = r"^cdnx{01}\.example$"
        with TemporaryDirectory() as folder:
            root = Path(folder)
            files = client_group(root, "Example", {("domain", "other.example"),
                                                    ("domain_regex", pattern)}, "direct")
            self.assertFalse({"egern", "quantumult-x", "classical", "classical-yaml"} & files.keys())
            self.assertIn("DOMAIN-REGEX," + pattern, (root / files["mihomo"]).read_text().splitlines())
            report = format_coverage(root, "fixture", [{"id": "Example", "files": files}])
            gap, = report["missing_groups"]
            self.assertEqual(set(gap["absent"]), {"classical", "quantumult-x"})
            self.assertEqual(gap["blockers"][0]["value"], pattern)
            self.assertTrue(gap["blockers"][0]["quantumult_x_reason"])

    def test_mihomo_never_splits_scalar_matchers_into_characters(self):
        for kind in ("domain", "domain_suffix", "domain_keyword", "domain_regex", "ip_cidr"):
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                split_matchers({"rules": [{kind: "a.example"}]})

    def test_surge_label_boundary_and_nonempty_wildcard(self):
        for pattern, base, tail in (
                (r"(^|\.)dualstack\.apiproxy-.+\.amazonaws\.com$", "dualstack.apiproxy-", ".amazonaws.com"),
                (r"(^|\.)dualstack\.ichnaea-web-.+\.amazonaws\.com$", "dualstack.ichnaea-web-", ".amazonaws.com"),
                (r"(^|\.)fiftymvapi\..+$", "fiftymvapi.", ""),
                (r"(^|\.)youyuapi\..+$", "youyuapi.", "")):
            with self.subTest(pattern=pattern):
                patterns, left = surge_alternatives([{"value": pattern}])
                self.assertEqual(left, [])
                self.assertEqual(len(patterns), 2)
                for prefix in ("", "x.", "a.b.", "x", "a.x"):
                    for middle in ("", "x", "a.b", "123-45"):
                        for suffix in ("", ".test"):
                            host = prefix + base + middle + tail + suffix
                            self.assertEqual(any(fnmatchcase(host, p) for p in patterns),
                                             re.search(pattern, host) is not None, host)
                self.assertIsNone(qx_terms("domain_regex", pattern))
        for unsupported in (r"(^|\.)dualstack\.apiproxy-[0-9]+\.amazonaws\.com$",
                            r"(^|\.)dualstack\.apiproxy-.+\.amazonaws\.com",
                            r"(^|\.)fiftymvapi\.[^.]+$"):
            row = {"value": unsupported}
            self.assertEqual(surge_alternatives([row]), ([], [row]))

    def test_surge_group_and_ordered_list_agree_without_widening_common_files(self):
        entries = {("domain", "real.example"),
                   ("domain_regex", r"(^|\.)dualstack\.apiproxy-.+\.amazonaws\.com$"),
                   ("domain_regex", r"(^|\.)dualstack\.ichnaea-web-.+\.amazonaws\.com$")}
        with TemporaryDirectory() as folder:
            root = Path(folder)
            group = {"id": "Video", "outbound": "default",
                     "files": client_group(root, "Video", entries, "default")}
            with patch("routing_rules.clients.subscriptions.compile_clients"):
                shared, records = build_shared(root, [group], None)
            detail, partial = records["Video"], []
            self.assertEqual((detail["surge_wildcards"], detail["surge_excluded"]), (4, []))
            self.assertEqual(read(root / "parity.json")["omitted_occurrences"], 2)
            classic, qx, _, surge = filtered_lists(root, group, "names", "PROXY", entries, partial)
            self.assertEqual(partial[0]["omitted"], {"classical": 2, "quantumult-x": 2})
            self.assertEqual((root / group["files"]["surge"]).read_bytes(), (root / surge).read_bytes())
            for path in (classic, qx, shared["Video"]["classical"], shared["Video"]["quantumult-x"]):
                self.assertEqual(len((root / path).read_text().splitlines()), 1)
                self.assertIn("real.example", (root / path).read_text())

    def test_pac_counts_first_winning_parent_instead_of_closest_parent(self):
        groups = {"early": {("domain_suffix", "example.test")},
                  "near": {("domain_suffix", "a.example.test")},
                  "exact": {("domain", "login.a.example.test")}}
        program = {"order": [{"id": key, "part": "names", "priority": index,
                              "outbound": "reject" if key == "early" else "direct"}
                             for index, key in enumerate(groups, 1)]}
        script, report = index_pac(program, groups.__getitem__)
        script += ('\nconsole.log(JSON.stringify(["LOGIN.a.example.test.", "badexample.test"]'
                   '.map(host => FindProxyForURL("", host))));')
        actual = subprocess.run(["node"], input=script, text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(actual.stdout), ["PROXY 127.0.0.1:9", "PROXY 127.0.0.1:7890"])
        self.assertEqual(report["earlier_parent"], {"opposite": 2})
