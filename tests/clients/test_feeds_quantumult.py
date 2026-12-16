import re
import unittest

from routing_rules.clients.feeds_quantumult import qx_context, qx_gap_reason, qx_terms


class QuantumultHostRules(unittest.TestCase):
    def terms(self, expression, group=()):
        return qx_terms("domain_regex", expression, qx_context(group))

    def test_label_suffixes_preserve_root_and_deep_children(self):
        fixtures = {
            r"^(.+\.)*zh\.okaapps\.com$": {"zh.okaapps.com"},
            r"(^|\.)cav1(0[2-9]|1[0-9])\.com$": {f"cav{n}.com" for n in range(102, 120)},
            r"(^|\.)bilibili3(0[1-9]|1[0-2])\.xyz$": {f"bilibili{n}.xyz" for n in range(301, 313)},
        }
        for pattern, names in fixtures.items():
            self.assertEqual(self.terms(pattern), sorted(("HOST-SUFFIX", name) for name in names))
            for name in names:
                for host in (name, "a.b." + name, "x" + name, name + ".bad", "unrelated.test"):
                    wanted = re.search(pattern, host) is not None
                    self.assertEqual(wanted, any(host == n or host.endswith("." + n) for n in names))

    def test_optional_digit_and_shared_host_remain_exact(self):
        pattern = r"^hses[1-7]?\.akamaized\.net$"
        names = {f"hses{n}.akamaized.net" for n in ("", *range(1, 8))}
        self.assertEqual(self.terms(pattern), sorted(("HOST", n) for n in names))
        for host in ["hses8.akamaized.net", "sub.hses1.akamaized.net", "xhses1.akamaized.net",
                     "hses01.akamaized.net", *names]:
            self.assertEqual(bool(re.search(pattern, host)), host in names)

    def test_bounded_ascii_re2_digits_keywords_and_literals(self):
        self.assertEqual(len(self.terms(r"^cdn\d{2}\.foo$")), 100)
        self.assertEqual(self.terms(r"^f(ox|ox)\.io$"), [("HOST", "fox.io")])
        self.assertEqual(self.terms(r"(one|two)\.cd"), [("HOST-KEYWORD", "one.cd"), ("HOST-KEYWORD", "two.cd")])
        for expr in (r"^a|b$", r"^one", r"one$", r".+\.awsdns-[0-9][0-9]\.com$",
                     r"(^|\.)javdb\d+\.com$", r"(?i)^some\.host$", r"^(?i:some)\.host$",
                     r"^.*\.googlevideo\.com$", r"^a,foo$", "(", "", "^$"):
            self.assertIsNone(self.terms(expr), expr)

    def test_existing_same_group_coverage_only(self):
        pattern = r"^ewcdn[0-9]+\.nowe\.com$"
        self.assertEqual(self.terms(pattern, [("domain_suffix", "nowe.com")]), [])
        self.assertEqual(self.terms(pattern, [("domain_keyword", "cdn")]), [])
        for kind, value in [("domain_suffix", "ewcdn.nowe.com"), ("domain", "nowe.com"),
                            ("domain_suffix", "other.org"), ("domain_keyword", "ewcdn0"),
                            ("domain_suffix", "e.com")]:
            self.assertIsNone(self.terms(pattern, [(kind, value)]))
        self.assertIsNone(self.terms(r"^miss$|.+\.nowe\.com$", [("domain_suffix", "nowe.com")]))
        self.assertIsNone(self.terms(r".+xnowe\.com$", [("domain_suffix", "nowe.com")]))
        self.assertIsNone(self.terms(r"^.+\.(foo|nowe)\.com$", [("domain_keyword", "foo")]))

    def test_bounded_work_and_native_columns(self):
        expr = r"^speed\.(coe|open)\.ad\.[a-z]{2,6}\.prod\.hosts\.ooklaserver\.net$"
        self.assertIsNone(self.terms(expr))
        self.assertIn("exceeds", qx_gap_reason("domain_regex", expr))
        self.assertEqual(self.terms(expr, [("domain_suffix", "ooklaserver.net")]), [])
        self.assertIsNone(qx_terms("domain", "example.org,proxy"))
        self.assertIsNone(qx_terms("unsupported", "example.org"))
        self.assertEqual(qx_terms("ipv6", "2001:db8::1/128"), [("IP6-CIDR", "2001:db8::1/128")])


if __name__ == "__main__":
    unittest.main()
