import json
import re
import unittest

from routing_rules.clients.feeds_egern import egern_regex, render_egern


class Egern(unittest.TestCase):
    def test_exact_suffix_keyword_and_both_address_families(self):
        entries = [
            ("domain", "cdn.example"), ("domain_suffix", "example.org"),
            ("domain_keyword", "on"), ("ipv4", "192.0.2.0/24"),
            ("ipv6", "2001:db8::/32"), ("domain", "cdn.example"),
        ]
        self.assertEqual(render_egern(entries), (
            'domain_set:\n  - "cdn.example"\n'
            'domain_suffix_set:\n  - "example.org"\n'
            'domain_keyword_set:\n  - "on"\n'
            'ip_cidr_set:\n  - "192.0.2.0/24"\n'
            'ip_cidr6_set:\n  - "2001:db8::/32"\n'))
        self.assertEqual(render_egern(entries), render_egern(reversed(entries)))

    def test_regex_stays_a_hostname_condition(self):
        pattern = r"(^|\.)cdn\d-[\w-]+\.example$"
        output = render_egern([("domain_regex", pattern)])
        field, item = output.splitlines()
        self.assertEqual(field, "domain_regex_set:")
        expanded = json.loads(item.removeprefix("  - "))
        self.assertEqual(expanded, r"(^|\.)cdn[0-9]-[A-Za-z0-9_-]+\.example$")
        for host in ("cdn4-x.example", "a.cdn5-ab_cd.example", "cdn١-a.example", "cdn4-é.example", "badcdn4-a.example", "cdn4-a.example.net"):
            self.assertEqual(bool(re.search(pattern, host, re.ASCII)), bool(re.search(expanded, host)))

    def test_unsupported_matcher_omits_the_entire_group(self):
        for item in (("domain_regex", r"(?i:example)"), ("domain_regex", r"\p{L}"), ("process", "abc")):
            self.assertIsNone(render_egern([("domain", "valid.example"), item]))
        self.assertIsNone(render_egern([]))

    def test_non_space_is_the_go_ascii_complement(self):
        expanded = egern_regex(r"^chatgpt-\S+\.example$")
        self.assertEqual(expanded, r"^chatgpt-[^\t\n\f\r ]+\.example$")
        for s in ("a", "1", "\v", "\u00A0"):
            self.assertTrue(re.search(expanded, "chatgpt-" + s + ".example"))
        for s in (" ", "\t", "\n", "\f", "\r"):
            self.assertFalse(re.search(expanded, "chatgpt-" + s + ".example"))
        self.assertIsNone(egern_regex(r"[\Sx]"))

    def test_strings_cannot_inject_yaml_structure(self):
        word = '# yes: [a] &b "测试"\n\u0085\u2028'
        field, item = render_egern([("domain_keyword", word)]).splitlines()
        self.assertEqual(field, "domain_keyword_set:")
        self.assertEqual(json.loads(item.removeprefix("  - ")), word)
        self.assertEqual(egern_regex(r"\.foo"), r"\.foo")
