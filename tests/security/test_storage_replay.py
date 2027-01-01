"""Offline first-hit tests for the reviewed GitHub Actions storage accounts."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
from unittest import TestCase
from unittest.mock import patch

from routing_rules.checks import public_services as services
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy import github_actions
from routing_rules.policy.replay import Matcher


def account(number):
    return f"productionresultssa{number}.blob.core.windows.net"


# Independent of the implementation's HOSTS, WITNESSES and SERVICE_PROFILES.
ACCOUNTS = {account(i) for i in (*range(20), *range(30, 50), *range(100, 200))}
EDGES = {account(i) for i in (0, 19, 30, 49, 100, 199)}
CORE = ("baseline", "strict", "preset")
PACKED = ("balanced", "balanced-cn", "balanced-strict", "heavy-strict")
SHARD = "dev-github-001"


def route(key, outbound="default", dns="remote"):
    return {"id": key, "part": "names", "outbound": outbound, "dns": dns, "file": key + ".srs"}


class StorageReplay(TestCase):
    def setUp(self):
        self.groups = {"dev-github": {"shards": [{"id": SHARD, "part": "names"}]}}
        self.matcher = Matcher(Path(), [])
        for key in ("PfGithub", SHARD):
            self.matcher.cache[key, "names"] = DomainSet(("domain", h) for h in ACCOUNTS)
        self.matcher.cache["PfMicrosoft", "names"] = DomainSet([("domain_suffix", "windows.net")])
        self.core = {"order": [route("PfGithub"), route("PfMicrosoft")],
                     "options": {}, "dns_final": "remote", "final": "default"}
        self.packed = {**self.core, "order": [route(SHARD, "hy2"), *self.core["order"]]}

    def test_all_140_accounts_checked_on_both_planes_in_each_profile(self):
        self.assertEqual(len(ACCOUNTS), 140)
        for profile in CORE + PACKED:
            program = self.packed if profile in PACKED else self.core
            with self.subTest(profile=profile), patch.object(
                    self.matcher, "evaluate", wraps=self.matcher.evaluate) as evaluate:
                services.check_storage(self.matcher, program, profile, self.groups)
                self.assertCountEqual(
                    [(call.kwargs["host"], call.kwargs.get("dns", False)) for call in evaluate.call_args_list],
                    [(host, dns) for host in ACCOUNTS for dns in (False, True)])

    def test_same_size_substitution_cannot_hide_a_missing_non_witness(self):
        for profile, key, program in (("baseline", "PfGithub", self.core), ("balanced", SHARD, self.packed)):
            exact = self.matcher.dataset(key, "names").exact
            for missing, extra in ((7, 20), (38, 29), (127, 50), (198, 99)):
                with self.subTest(profile=profile, missing=missing):
                    exact.remove(account(missing))
                    exact.add(account(extra))
                    self.assertEqual(len(exact), 140)
                    # Still a proxy via Microsoft or the core, but the selected owner was lost.
                    with self.assertRaisesRegex(ValueError, re.escape(account(missing))):
                        services.check_storage(self.matcher, program, profile, self.groups)
                    exact.remove(account(extra))
                    exact.add(account(missing))

    def test_shared_tenants_and_children_stay_out_of_the_projection(self):
        pattern = github_actions.DLC_REGEX.partition(":")[2]
        kinds = {0: "domain_keyword", 1: "domain_regex", 2: "domain_suffix", 3: "domain"}
        terms = github_actions.project({(1, pattern)}, lambda entries: [
            (kinds[kind], host) for kind, host in entries])
        github_actions.validate_projection(terms)
        for key in ("PfGithub", SHARD):
            self.matcher.cache[key, "names"] = DomainSet(terms)
        neighbors = {account(i) for i in range(201)} - ACCOUNTS
        neighbors.update((account("01"), "other.blob.core.windows.net", "blob.core.windows.net"))
        neighbors.update("child." + name for name in ACCOUNTS)
        for profile, program in (("strict", self.core), ("heavy-strict", self.packed)):
            services.check_storage(self.matcher, program, profile, self.groups)
            for host in neighbors:
                with self.subTest(profile=profile, host=host):
                    self.assertEqual(services.first_hit(self.matcher, program, profile, host),
                                     ("PfMicrosoft", "proxy"))

    def test_wrong_proxy_owner_and_wrong_profile_both_fail(self):
        for profile, program in (("baseline", self.packed), ("balanced-cn", self.core),
                                 ("strict", {"order": []})):
            with self.subTest(profile=profile), self.assertRaisesRegex(ValueError, "first matched"):
                services.check_storage(self.matcher, program, profile, self.groups)
        for key in ("PfAzure", "PfMicrosoft", "dev-github-002"):
            self.matcher.cache[key, "names"] = DomainSet([("domain", account(153))])
            program = {"order": [route(key), *self.packed["order"]]}
            with self.subTest(owner=key), self.assertRaisesRegex(ValueError, re.escape(account(153))):
                services.check_storage(self.matcher, program, "balanced-strict", self.groups)

    def test_wrong_action_and_inconsistent_dns_fail_even_for_correct_owner(self):
        for action, dns in (("direct", "adg"), ("reject", "reject"), ("hy2", "adg")):
            program = {"order": [route("PfGithub", action, dns)]}
            with self.subTest(action=action), self.assertRaises(ValueError):
                services.check_storage(self.matcher, program, "preset", self.groups)

    def test_wrong_dns_owner_is_not_hidden_by_identical_remote_resolution(self):
        evaluate = self.matcher.evaluate

        def different_owner(program, *, host, dns=False):
            if dns and host == account(142):
                return "PfMicrosoft", "remote"
            return evaluate(program, host=host, dns=dns)

        with patch.object(self.matcher, "evaluate", side_effect=different_owner):
            with self.assertRaisesRegex(ValueError, "disagrees with DNS"):
                services.check_storage(self.matcher, self.core, "baseline", self.groups)

    def test_extension_requires_one_registered_name_shard(self):
        part = self.groups["dev-github"]["shards"][0]
        for shards in ([], [part, part], [dict(part, id="dev-github-002")], [dict(part, part="ranges")]):
            groups = {"dev-github": {"shards": shards}}
            with self.subTest(shards=shards), self.assertRaisesRegex(ValueError, "extension layout"):
                services.check_storage(self.matcher, self.packed, "balanced", groups)
        for groups in ({}, {"dev-github": {}}):
            with self.subTest(groups=groups), self.assertRaises((KeyError, ValueError)):
                services.check_storage(self.matcher, self.packed, "balanced", groups)

    def test_audit_requires_each_boundary_witness_with_the_meta_source(self):
        cases = services.load_cases()
        expected = {"scope": "endpoint", "expect": "proxy", "evidence": "https://api.github.com/meta"}
        self.assertEqual(github_actions.WITNESSES, EDGES)
        self.assertTrue(EDGES <= {c["host"] for c in cases if all(c[k] == v for k, v in expected.items())})
        for host in sorted(EDGES):
            rest = [c for c in cases if c["host"] != host]
            for change in (None, {"scope": "origin"}, {"expect": "observe"},
                           {"evidence": "https://api.github.com/other"}):
                altered = rest if change is None else rest + [dict(expected, host=host, **change)]
                with self.subTest(host=host, change=change), patch.object(services, "load_cases", return_value=altered):
                    with self.assertRaisesRegex(ValueError, "GitHub Meta service witnesses"):
                        services.audit(None, None, {})

    def test_audit_reaches_storage_check_for_a_non_witness_in_the_last_profile(self):
        # The ordinary public cases would not catch a same-direction Azure takeover here.
        host = account(153)
        self.assertNotIn(host, EDGES)
        self.matcher.cache["PfAzure", "names"] = DomainSet([("domain", host)])
        # Run the independent regional OSS gate in this reduced audit fixture too.
        self.matcher.cache["PfAlibabaIntl", "names"] = DomainSet([
            ("domain_suffix", "cn-hongkong.oss.aliyuncs.com"),
            ("domain_suffix", "eu-central-1.oss.aliyuncs.com"),
        ])
        for program in (self.core, self.packed):
            program["order"].append(route("PfAlibabaIntl"))
        matrix = {name: self.core for name in CORE if name != "preset"}
        matrix.update(dict.fromkeys(PACKED, self.packed))
        matrix["heavy-strict"] = {**self.packed, "order": [route("PfAzure"), *self.packed["order"]]}
        with (patch("routing_rules.extensions.testing.matcher_for", return_value=self.matcher),
              patch("routing_rules.extensions.testing.profiles", return_value=matrix.items()),
              patch("routing_rules.extensions.policy.render_program", return_value=self.core),
              patch.object(services, "replay", return_value=Counter()),
              patch.object(services, "check_app_profile"),
              patch.object(services, "check_public_web"),
              patch.object(services, "check_reviewed_entries"),
              patch.object(services, "check_late_entries"),
              patch.object(services, "check_address_precedence"),
              patch("routing_rules.checks.network_services.check_transports"),
              redirect_stdout(StringIO())):
            with self.assertRaisesRegex(ValueError, "heavy-strict storage " + re.escape(host)):
                services.audit(None, None, self.groups)
