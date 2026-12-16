import re
import unittest

from routing_rules.clients.feeds_mihomo import mihomo_regex


class Mihomo(unittest.TestCase):
    def test_membership_for_counted_ascii_labels(self):
        for atom, accepted, rejected in (("[a-z]", "a", "1"), ("[0-9]", "0", "a"), ("[1-9]", "2", "0")):
            for low in range(4):
                for high in range(max(1, low), 7):
                    pattern = rf"^x({atom}{{{low},{high}}})?\.example$"
                    new = mihomo_regex(pattern)
                    self.assertNotIn(",", new)
                    for width in range(9):
                        for mid in (accepted * width, rejected * width):
                            host = "x" + mid + ".example"
                            self.assertEqual(bool(re.fullmatch(pattern, host)), bool(re.fullmatch(new, host)))

    def test_dns_label_with_literal_final_hyphen(self):
        pattern = r"^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$"
        new = mihomo_regex(pattern)
        self.assertNotIn(",", new)
        for name in ("a", "a-b", "a-", "a" * 63, "a" * 64, "ab.c", "a9", "a_b"):
            self.assertEqual(bool(re.fullmatch(pattern, name)), bool(re.fullmatch(new, name)))

    def test_unknown_regex_and_separators_fail_closed(self):
        for pattern in (r"\[0-9]{1,3}", r"(ab){1,2}", r"[0-9]{3,}", r"[0-9]{1,999}",
                        r"abc,xyz", r"[[:alpha:]]{2,3}", "^abc\nxyz",
                        r"\Q[a-z]{1,4}\E", r"[a-z]{2,2}?", r"[a-z]{1,3}?"):
            self.assertIsNone(mihomo_regex(pattern))
        self.assertEqual(mihomo_regex(r"\.example$"), r"\.example$")
