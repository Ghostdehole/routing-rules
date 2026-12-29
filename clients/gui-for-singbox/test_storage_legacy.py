"""Regression checks for a push replaying the twenty-account GitHub release."""
import re
import unittest
from unittest.mock import patch

from domain_replay import verify_storage
from test_storage import account, inventory, profile


class LegacyStorageTests(unittest.TestCase):
    def setUp(self):
        old = [{"host": "github.com"}, {"host": "api.github.com"}]
        cases = patch("domain_replay.load_cases", return_value=old)
        cases.start()
        self.addCleanup(cases.stop)
        self.expected = {account(i) for i in range(20)}

    def test_missing_extra_and_same_size_substitution(self):
        for hosts in (set(), self.expected - {account(0)}, self.expected | {account(20)},
                      self.expected - {account(19)} | {account(20)},
                      self.expected - {account(19)} | {account("019")},
                      self.expected | {"child." + account(1)}):
            decoded = inventory(hosts)
            with self.subTest(hosts=hosts), self.assertRaisesRegex(ValueError, "legacy GitHub storage"):
                verify_storage(profile(decoded), profile(decoded, direct=True), decoded)

    def test_exact_accounts_cannot_hide_a_broad_match(self):
        for kind, value in (("s", "blob.core.windows.net"), ("s", ".core.windows.net"),
                            ("s", "windows.net"), ("s", account(0)), ("s", "." + account(19)),
                            ("r", re.compile(r"^productionresultssa\d+\.blob\.core\.windows\.net$"))):
            decoded = inventory(self.expected)
            decoded["PfGithub"][kind].add(value)
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "legacy GitHub storage"):
                verify_storage(profile(decoded), profile(decoded, direct=True), decoded)

    def test_automatic_and_manual_first_hits_include_dns(self):
        decoded = inventory(self.expected)
        auto = profile(decoded)
        manual = profile(decoded, direct=True)
        verify_storage(auto, manual, decoded)
        for host in (account(0), account(9), account(19)):
            for dns_only in (False, True):
                wrong = profile(decoded, shadow=host, dns_only=dns_only)
                for pair in ((wrong, manual), (auto, wrong)):
                    with self.subTest(host=host, dns_only=dns_only, automatic=pair[0] is wrong):
                        with self.assertRaisesRegex(ValueError, re.escape(host)):
                            verify_storage(*pair, decoded)
        with self.assertRaisesRegex(ValueError, "independent selector"):
            verify_storage(manual, manual, decoded)
