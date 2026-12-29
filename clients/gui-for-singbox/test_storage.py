"""Offline route and DNS checks for the reviewed GitHub Actions storage names."""
import re
import unittest
from unittest.mock import Mock, patch

from domain_replay import first_hits, load_cases, verify_storage
from routing_rules.policy.github_actions import HOSTS, LEGACY, WITNESSES


def account(number):
    return f"productionresultssa{number}.blob.core.windows.net"


def inventory(hosts):
    return {"PfGithub": {"d": set(hosts) | {"api.github.com"}, "s": {"github.com"}, "r": set()},
            "PfAzure": {"d": set(), "s": {"blob.core.windows.net"}, "r": set()}}


def profile(decoded, *, direct=False, shadow=None, dns_only=False):
    config = {"outbounds": [dict(type="direct", tag="direct"), dict(type="socks", tag="proxy")],
              "route": dict(final="proxy", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
    if shadow:
        decoded = dict(decoded, PfMicrosoft={"d": {shadow}, "s": set(), "r": set()})
    for plane in ("route", "dns"):
        order = ["PfGithub", "PfAzure"]
        if shadow and (plane == "dns" or not dns_only):
            order.insert(0, "PfMicrosoft")
        for key in order:
            local = direct and key == "PfGithub"
            target = (dict(outbound="direct" if local else "proxy") if plane == "route"
                      else dict(server="Local-DNS" if local else "Remote-DNS"))
            config[plane]["rules"].append(dict(clash_mode="rule", action="route",
                                               rule_set=[f"rr.{key}.names"], **target))
    return first_hits(config, decoded)


class StorageTests(unittest.TestCase):
    def test_legacy_uses_twenty_accounts_and_unpaired_profiles_skip_storage(self):
        decoded = inventory(LEGACY)
        auto = Mock(side_effect=profile(decoded))
        manual = Mock(side_effect=profile(decoded, direct=True))
        with patch("domain_replay.load_cases", return_value=[{"host": "api.github.com"}]):
            verify_storage(auto, manual, decoded)
        for lookup in (auto, manual):
            self.assertCountEqual([call.args[0] for call in lookup.call_args_list], LEGACY)
            lookup.reset_mock()
        with patch("domain_replay.load_cases") as load:
            verify_storage(auto, None, {})
            load.assert_not_called()
        auto.assert_not_called()
        manual.assert_not_called()

    def test_public_boundaries_and_all_exact_bindings_on_both_profiles(self):
        self.assertEqual(LEGACY, {account(i) for i in range(20)})
        expected = {account(i) for block in (range(20), range(30, 50), range(100, 200)) for i in block}
        self.assertEqual(HOSTS, expected)
        self.assertEqual(WITNESSES, {account(i) for i in (0, 19, 30, 49, 100, 199)})
        public = {c["host"]: c for c in load_cases() if c["host"] in expected}
        self.assertEqual(public.keys(), WITNESSES)
        for case in public.values():
            self.assertEqual((case["expect"], case["scope"], case["evidence"]),
                             ("proxy", "endpoint", "https://api.github.com/meta"))
        decoded = inventory(expected)
        auto = Mock(side_effect=profile(decoded))
        manual = Mock(side_effect=profile(decoded, direct=True))
        verify_storage(auto, manual, decoded)
        for lookup in (auto, manual):
            self.assertEqual(lookup.call_count, 140)
            self.assertCountEqual([call.args[0] for call in lookup.call_args_list], expected)

    def test_azure_neighbors_do_not_follow_the_github_choice(self):
        decoded = inventory(HOSTS)
        neighbors = {account(i) for i in (20, 29, 50, 99, 200, "019")}
        neighbors.update({"other.blob.core.windows.net", "child." + account(30), "not" + account(100)})
        for direct in (False, True):
            lookup = profile(decoded, direct=direct)
            self.assertEqual(lookup(account(30)), ("PfGithub", "direct" if direct else "proxy"))
            for neighbor in neighbors:
                with self.subTest(host=neighbor, direct=direct):
                    self.assertEqual(lookup(neighbor), ("PfAzure", "proxy"))
            self.assertEqual(lookup(account(100) + ".example.invalid"), ("Final", "proxy"))

    def test_new_names_or_any_public_witness_require_the_complete_batch(self):
        for hosts, samples in ((HOSTS, set()), (LEGACY | {account(117)}, set()),
                               (LEGACY, {account(0)}), (HOSTS, WITNESSES - {account(49)})):
            with self.subTest(count=len(hosts), samples=samples):
                with patch("domain_replay.load_cases", return_value=[{"host": h} for h in samples]):
                    with self.assertRaisesRegex(ValueError, "Incomplete public"):
                        verify_storage(Mock(), Mock(), inventory(hosts))
        for hosts in (LEGACY, HOSTS - {account(117)}, HOSTS - {account(117)} | {account(20)}):
            lookup = Mock(return_value=("PfGithub", "proxy"))
            with self.subTest(count=len(hosts)), self.assertRaisesRegex(ValueError, "Partial GitHub Actions"):
                verify_storage(lookup, lookup, inventory(hosts))
            lookup.assert_not_called()

    def test_extra_tenant_suffix_or_pattern_fails_even_when_all_reviewed_names_win(self):
        for field, term in (("d", account(20)), ("d", account(200)), ("d", account("019")),
                            ("s", account(30)), ("s", "blob.core.windows.net"), ("s", "windows.net"),
                            ("r", re.compile(r"^productionresultssa\d+\.blob\.core\.windows\.net$"))):
            decoded = inventory(HOSTS)
            decoded["PfGithub"][field].add(term)
            lookup = profile(decoded)
            with self.subTest(field=field, term=term), self.assertRaises(ValueError):
                verify_storage(lookup, lookup, decoded)

    def test_nonpublic_account_cannot_be_shadowed_on_route_or_dns(self):
        decoded = inventory(HOSTS)
        normal = profile(decoded)
        host = account(117)
        self.assertNotIn(host, WITNESSES)
        for dns_only in (False, True):
            wrong = profile(decoded, shadow=host, dns_only=dns_only)
            for auto, manual in ((normal, wrong), (wrong, normal)):
                with self.subTest(dns_only=dns_only, automatic=auto is wrong):
                    with self.assertRaisesRegex(ValueError, re.escape(host)):
                        verify_storage(auto, manual, decoded)
        with self.assertRaisesRegex(ValueError, "independent selector"):
            verify_storage(profile(decoded, direct=True), normal, decoded)
