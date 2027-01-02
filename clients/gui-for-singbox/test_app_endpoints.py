"""Offline first-match regressions for the full desktop app selectors."""
from collections import Counter
import re
import unittest
from unittest.mock import Mock, patch

from domain_replay import (app_owners, first_hits, load_cases, verify_copilot, verify_disabled_entries, verify_ni,
                           verify_late_entries, verify_reviewed_entries, verify_services_matrix)
from routing_rules.policy import app_endpoints
from test_reviewed_desktop import data, names


DOMESTIC = {"chatbox.run", "download-cdn.chatbox.run", "www.gzcbn.com"}
SIGNAL = "signalcaptchas.org"
TRIALS = {"trial.ap-southeast-1.maas.aliyuncs.com", "token-plan.ap-southeast-1.maas.aliyuncs.com",
          "trial.cn-hongkong.maas.aliyuncs.com"}
COPILOT = "PfGithubCopilot"
ADDED = {"copilot-reports.github.com", "origin-tracker.githubusercontent.com"} | {
    f"production-copilot-host{location}.webpubsub.azure.com"
    for location in ("", "-austriaeast", "-centralus", "-centralus-02", "-eastasia", "-westus3")}
RETAINED = {"production-copilot-host-westus.webpubsub.azure.com",
            "copilot-proxy.githubusercontent.com", "copilotprodattachments.blob.core.windows.net"}
WORLD = "PfDomainsWorld"
LATE = dict.fromkeys(("api.day.app", "backpack.app", "chatboxai.app", "docs.picsew.app",
                      "download.chatboxai.app", "scriptable.app", "web.chatboxai.app"), "PfGoogleRegistryTld")
LATE.update({"gethelp.amplitude.com": "PfAmplitude", "www.speedtest.net": "PfSpeedtest"})
PARENTS = {h: row["default"] for h, row in app_endpoints.witnesses() if "selector" in row}
PARENTS.update(dict.fromkeys(LATE, WORLD))


class RegionalUpdates(unittest.TestCase):
    def test_exact_service_cohort(self):
        key = "PfOverseasRegion"
        all_hosts = {"ni.com", "www.ni.com", "download.ni.com", "delta.ni.com",
                     "ftp.ni.com", "conduit.ni.com", "conduit-locator.ni.com"}
        current = {key: data(exact=all_hosts)}

        def full(h):
            self.assertIn(h, all_hosts)
            return key, "proxy"

        legacy = {key: data()}
        verify_ni(full, full, legacy, False)
        verify_ni(full, full, current, True)
        with self.assertRaises(ValueError):
            verify_ni(full, full, current, False)
        for host in sorted(all_hosts):
            def shadow(h):
                return ("Final", "proxy") if h == host else full(h)
            for decoded in (legacy, {key: data(exact=all_hosts - {host})},
                            {key: data(host, exact=all_hosts)}):
                with self.assertRaises(ValueError):
                    verify_ni(full, full, decoded, True)
            for auto, manual in ((full, shadow), (shadow, full)):
                with self.assertRaises(ValueError):
                    verify_ni(auto, manual, current, True)


def bindings(owners, parents):
    decoded = {}
    for host, key in (*owners.items(), *parents):
        decoded.setdefault(key, data())["d"].add(host)
    return decoded


def fixture(owners, *, direct=False, shadow=None, dns_only=False, parents=(), behind=False):
    """Give each decoded set a real rule on each plane, including same-action collisions."""
    doc = {"outbounds": [dict(type="direct", tag="direct"), dict(type="socks", tag="proxy")],
           "route": dict(final="proxy", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
    decoded = bindings(owners, parents)
    normal_order = list(decoded)
    if shadow:
        host, key = shadow
        decoded.setdefault(key, data())["d"].add(host)
        if key in normal_order:
            normal_order.remove(key)
            normal_order.append(key)
    for section in ("route", "dns"):
        order = normal_order.copy()
        if shadow and (section == "dns" or not dns_only):
            if shadow[1] in order:
                order.remove(shadow[1])
            order.insert(order.index(owners[host]) + 1 if behind else 0, shadow[1])
        for key in order:
            local = direct or key in ("PfDomesticRegion", "PfDomainsCn")
            target = (dict(outbound="direct" if local else "proxy") if section == "route"
                      else dict(server="Local-DNS" if local else "Remote-DNS"))
            doc[section]["rules"].append(dict(action="route", clash_mode="rule", rule_set=[names(key)], **target))
    return first_hits(doc, decoded)


class ReviewedRegionalEntries(unittest.TestCase):
    def setUp(self):
        from routing_rules.policy.protected_services import reviewed_entries

        self.key = "PfOverseasRegion"
        self.hosts = reviewed_entries()
        self.owners = dict.fromkeys(self.hosts, self.key)
        self.current = {self.key: data(exact=self.hosts)}
        self.auto = fixture(self.owners)
        self.manual = fixture(self.owners, direct=True)

    def test_all_exact_entries_keep_the_selected_exit_without_changing_report_counts(self):
        from routing_rules.policy.protected_services import FINANCE_ENTRIES, NETWORK_HOSTS
        self.assertEqual(len(self.hosts - NETWORK_HOSTS - FINANCE_ENTRIES), 54)
        self.assertTrue(NETWORK_HOSTS | FINANCE_ENTRIES <= self.hosts)
        self.assertTrue({"bank.za.group", "7-zip.org", "www.7-zip.org", "actionwait.altium.com",
                         "appregistry.live.altium.com", "vaultinstallation.live.altium.com"} <= self.hosts)
        self.assertTrue(self.hosts.isdisjoint(app_endpoints.exact_hosts()))
        auto, manual = Mock(side_effect=self.auto), Mock(side_effect=self.manual)
        verify_reviewed_entries(auto, manual, self.current, True)
        for lookup in (auto, manual):
            self.assertCountEqual([c.args[0] for c in lookup.call_args_list], self.hosts)
        owners = {h: row.get("selector", row["default"]) for h, row in app_endpoints.witnesses()}
        owners.update(dict.fromkeys(DOMESTIC, "PfDomesticRegion"))
        from routing_rules.policy.public_web import MOBILE, OCBC
        cases = [dict(c, expect="proxy") if c["host"] in MOBILE else c
                 for c in load_cases() if c["host"] in owners]
        # This reduced fixture deliberately replays the preceding public matrix.
        owners.update({h: owner for h, owner in self.owners.items() if h not in NETWORK_HOSTS | FINANCE_ENTRIES})
        owners[OCBC] = self.key
        owners.update(LATE)
        decoded = bindings(owners, PARENTS.items())
        with (patch("domain_replay.load_cases", return_value=cases),
              patch("domain_replay.verify_copilot"), patch("domain_replay.verify_ni")):
            auto = fixture(owners, parents=PARENTS.items())
            manual = fixture(owners, parents=PARENTS.items(), direct=True)
            expected = verify_services_matrix(auto, manual)
            self.assertEqual(verify_services_matrix(auto, manual, decoded=decoded), expected)
            missing = fixture(owners)
            with self.assertRaisesRegex(ValueError, "disabled"):
                verify_services_matrix(auto, missing, decoded=decoded)
            with self.assertRaisesRegex(ValueError, "exact reviewed regional"):
                verify_services_matrix(auto, manual, decoded={**decoded, self.key: data()})
            with self.assertRaisesRegex(ValueError, "exact world fallback"):
                verify_services_matrix(auto, manual, decoded={**decoded, WORLD: data()})

    def test_hk_bank_and_chart_witnesses_match_their_own_sealed_binary(self):
        from routing_rules.policy.protected_services import FINANCE_ENTRIES
        from routing_rules.checks.public_services import check_finance_cases
        current = load_cases()
        previous = [row for row in current if row["host"] not in FINANCE_ENTRIES]
        self.assertTrue(check_finance_cases(current))
        self.assertFalse(check_finance_cases(previous, allow_previous=True))
        old = {self.key: data(exact=self.hosts - FINANCE_ENTRIES)}
        verify_reviewed_entries(self.auto, self.manual, old, True, finance=False)
        with self.assertRaisesRegex(ValueError, "legacy binaries"):
            verify_reviewed_entries(self.auto, self.manual, self.current, True, finance=False)
        with self.assertRaisesRegex(ValueError, "exact reviewed regional"):
            verify_reviewed_entries(self.auto, self.manual, old, True)
        for host in FINANCE_ENTRIES:
            partial = [row for row in current if row["host"] != host]
            with self.subTest(host=host), self.assertRaisesRegex(ValueError, "public finance entry"):
                check_finance_cases(partial, allow_previous=True)

    def test_box_and_connection_tests_require_matching_matrix_and_binaries(self):
        from routing_rules.policy.protected_services import NETWORK_HOSTS
        old = {self.key: data(exact=self.hosts - NETWORK_HOSTS)}
        verify_reviewed_entries(self.auto, self.manual, old, True, network=False)
        with self.assertRaisesRegex(ValueError, "legacy binaries"):
            verify_reviewed_entries(self.auto, self.manual, self.current, True, network=False)
        with self.assertRaisesRegex(ValueError, "exact reviewed regional"):
            verify_reviewed_entries(self.auto, self.manual, old, True)

    def test_legacy_does_not_require_manual_hits_but_rejects_partial_adoption(self):
        no_lookup = Mock(side_effect=AssertionError("Unexpected legacy lookup"))
        verify_reviewed_entries(no_lookup, no_lookup, {self.key: data()}, False)
        for host in self.hosts:
            with self.subTest(host=host), self.assertRaisesRegex(ValueError, "legacy binaries"):
                verify_reviewed_entries(no_lookup, no_lookup, {self.key: data(exact={host})}, False)
            with self.subTest(missing=host), self.assertRaisesRegex(ValueError, "exact reviewed regional"):
                verify_reviewed_entries(self.auto, self.manual, {self.key: data(exact=self.hosts - {host})}, True)

    def test_shared_parent_child_and_regex_cannot_replace_or_expand_an_entry(self):
        host = "bank.za.group"
        for rules in (data("za.group", exact=self.hosts), data(host, exact=self.hosts),
                      data("." + host, exact=self.hosts), data(exact=self.hosts | {"rr-audit." + host}),
                      data(exact=self.hosts | {host + ".example.invalid"}),
                      dict(data(exact=self.hosts), r={re.compile("^" + re.escape(host) + "$")})):
            with self.assertRaises(ValueError):
                verify_reviewed_entries(self.auto, self.manual, {self.key: rules}, True)

    def test_shadowing_and_wrong_automatic_direction_fail_on_both_planes(self):
        with self.assertRaisesRegex(ValueError, "bypassed regional policy"):
            verify_reviewed_entries(self.manual, self.manual, self.current, True)
        for host in ("bank.za.group", "appregistry.live.altium.com"):
            for dns_only in (False, True):
                shadow = fixture(self.owners, shadow=(host, "PfDomainsWorld"), dns_only=dns_only)
                error = "first-hit mismatch" if dns_only else "bypassed regional policy"
                for auto, manual in ((shadow, self.manual), (self.auto, shadow)):
                    with self.subTest(host=host, dns_only=dns_only), self.assertRaisesRegex(ValueError, error):
                        verify_reviewed_entries(auto, manual, self.current, True)


class LateEntryTests(unittest.TestCase):
    def setUp(self):
        self.current = {WORLD: data(exact=LATE)}
        parents = list(dict.fromkeys(LATE, WORLD).items())
        self.auto = fixture(LATE, parents=parents)
        self.manual = fixture(LATE, direct=True, parents=parents)

    def test_world_entries_do_not_change_the_selected_desktop_exit(self):
        from routing_rules.policy.protected_services import late_entries

        self.assertEqual(late_entries(), LATE)
        self.assertTrue(LATE.keys().isdisjoint(app_endpoints.exact_hosts()))
        auto, manual = Mock(side_effect=self.auto), Mock(side_effect=self.manual)
        verify_late_entries(auto, manual, self.current, True)
        for lookup in (auto, manual):
            self.assertCountEqual([c.args[0] for c in lookup.call_args_list], LATE.keys())
        with self.assertRaisesRegex(ValueError, "bypassed"):
            verify_late_entries(self.manual, self.manual, self.current, True)

    def test_legacy_samples_do_not_enable_the_new_fallback(self):
        old = [{"host": "api.day.app", "scope": "origin", "expect": "proxy"}]
        manual = Mock(side_effect=AssertionError("Unexpected legacy manual lookup"))
        with (patch("domain_replay.load_cases", return_value=old),
              patch("domain_replay.verify_copilot"), patch("domain_replay.verify_ni"),
              patch("domain_replay.verify_reviewed_entries")):
            result = verify_services_matrix(self.auto, manual, decoded={WORLD: data()})
            self.assertEqual(result, {"hosts": 1, "directions": {"proxy": 1}, "selector_hits": {}})
            with self.assertRaisesRegex(ValueError, "legacy binaries"):
                verify_services_matrix(self.auto, manual, decoded={WORLD: data(exact={"api.day.app"})})

    def test_only_full_world_bindings_are_accepted(self):
        for host in LATE:
            for rules in (data(exact=LATE.keys() - {host}), data(host, exact=LATE),
                          data("." + host, exact=LATE), data(exact=LATE.keys() | {"rr-audit." + host}),
                          dict(data(exact=LATE), r={re.compile("^" + re.escape(host) + "$")})):
                with self.subTest(host=host), self.assertRaisesRegex(ValueError, "exact world fallback"):
                    verify_late_entries(self.auto, self.manual, {WORLD: rules}, True)

    def test_same_direction_and_dns_only_shadowing_still_fail(self):
        for host, selector in LATE.items():
            for dns_only in (False, True):
                shadow = fixture(LATE, shadow=(host, WORLD), dns_only=dns_only)
                reason = "first-hit mismatch" if dns_only else "bypassed " + selector
                for auto, manual in ((shadow, self.manual), (self.auto, shadow)):
                    with self.subTest(host=host, dns_only=dns_only), self.assertRaisesRegex(ValueError, reason):
                        verify_late_entries(auto, manual, self.current, True)


class DisabledEntryTests(unittest.TestCase):
    def setUp(self):
        self.owners = {h: r["selector"] for h, r in app_endpoints.witnesses() if "selector" in r}
        self.owners.update(LATE)
        self.decoded = bindings(self.owners, PARENTS.items())
        self.auto = fixture(self.owners, parents=PARENTS.items())
        self.manual = fixture(self.owners, parents=PARENTS.items(), direct=True)

    def test_only_the_disabled_child_yields_to_its_exact_parent(self):
        self.assertEqual((len(PARENTS.keys() - LATE.keys()), len(LATE)), (14, 9))
        verify_disabled_entries(self.auto, self.manual, self.decoded)
        with self.assertRaisesRegex(ValueError, "disabled"):
            verify_disabled_entries(self.manual, self.auto, self.decoded)
        for host, parent in PARENTS.items():
            child = self.owners[host]
            self.assertEqual(self.auto(host), (child, "proxy"))
            self.assertEqual(self.manual(host, disabled=child), (parent, "direct"))
            self.assertEqual(self.manual(host), (child, "direct"))
            wrong = {**self.decoded, parent: data(host, exact=self.decoded[parent]["d"] - {host})}
            with self.subTest(host=host), self.assertRaisesRegex(ValueError, "Missing exact fallback"):
                verify_disabled_entries(self.auto, self.manual, wrong)

    def test_hidden_same_direction_and_dns_only_collisions_fail_on_both_profiles(self):
        for host, child in self.owners.items():
            for dns_only in (False, True):
                broken = fixture(self.owners, parents=PARENTS.items(), shadow=(host, "PfOther"),
                                 behind=True, dns_only=dns_only)
                self.assertEqual(broken(host), (child, "proxy"))
                reason = "first-hit mismatch" if dns_only else f"With {child} disabled"
                for auto, manual in ((broken, self.manual), (self.auto, broken)):
                    with self.subTest(host=host, dns_only=dns_only), self.assertRaisesRegex(ValueError, reason):
                        verify_disabled_entries(auto, manual, self.decoded)


class AppEndpointTests(unittest.TestCase):
    def setUp(self):
        self.owners = {h: row.get("selector", row["default"]) for h, row in app_endpoints.witnesses()}
        self.owners.update(dict.fromkeys(DOMESTIC, "PfDomesticRegion"))
        self.cases = [dict(host=h, scope="endpoint", expect="direct" if h in DOMESTIC else "proxy")
                      for h in sorted(app_endpoints.exact_hosts() | DOMESTIC)]

    def run_matrix(self, auto, manual, cases=None):
        with patch("domain_replay.load_cases", return_value=self.cases if cases is None else cases):
            return verify_services_matrix(auto, manual)

    def test_current_public_cases_cover_every_exact_app_endpoint(self):
        wanted = set(app_endpoints.exact_hosts()) | DOMESTIC
        cases = [c for c in load_cases() if c["host"] in wanted]
        public = {c["host"] for c in cases}
        self.assertEqual(public, wanted)
        self.assertEqual(set(self.owners), public)
        for host in TRIALS:
            self.assertEqual(self.owners[host], "PfAliyunIntl")
        from routing_rules.policy.public_web import MOBILE
        self.owners.update(dict.fromkeys(MOBILE, "PfHkMobileWeb"))
        auto = Mock(side_effect=lambda h: (self.owners[h], "direct") if h in MOBILE else fixture(self.owners)(h))
        manual = Mock(side_effect=fixture(self.owners, direct=True))
        result = self.run_matrix(auto, manual, cases)
        self.assertEqual(result["hosts"], len(public))
        self.assertEqual(result["directions"], {"direct": len(DOMESTIC | MOBILE), "proxy": len(public - DOMESTIC - MOBILE)})
        self.assertEqual(result["selector_hits"], Counter(k for h, k in self.owners.items() if h not in DOMESTIC))
        self.assertCountEqual((call.args[0] for call in auto.call_args_list), public)
        self.assertCountEqual((call.args[0] for call in manual.call_args_list), public)

    def test_signal_verification_follows_the_selector_before_the_world_fallback(self):
        row, = (r for host, r in app_endpoints.witnesses() if host == SIGNAL)
        self.assertEqual((row["key"], row["exact"], row["default"], row["selector"]),
                         ("signal-verification", [SIGNAL], "PfDomainsWorld", "PfSignal"))
        parents = [(SIGNAL, "PfDomainsWorld")]
        auto = fixture(self.owners, parents=parents)
        manual = fixture(self.owners, direct=True, parents=parents)
        self.assertEqual(auto(SIGNAL), ("PfSignal", "proxy"))
        self.assertEqual(manual(SIGNAL), ("PfSignal", "direct"))
        self.assertEqual(self.run_matrix(auto, manual)["selector_hits"]["PfSignal"], 1)
        for host in ("child." + SIGNAL, "not" + SIGNAL, SIGNAL + ".example.invalid"):
            self.assertEqual(auto(host), ("Final", "proxy"))
            self.assertEqual(manual(host), ("Final", "proxy"))

    def test_legacy_origin_does_not_require_new_owner_or_manual_samples(self):
        old = [{"host": "ntfy.sh", "scope": "origin", "expect": "proxy"},
               {"host": "child.chatbox.run", "expect": "proxy"},
               {"host": "vpc.ap-southeast-1.maas.aliyuncs.com", "expect": "proxy"}]
        manual = Mock()
        result = self.run_matrix(lambda _: ("Final", "proxy"), manual, old)
        self.assertEqual(result["selector_hits"], {})
        manual.assert_not_called()

    def test_an_app_generation_without_copilot_cannot_downgrade_the_checks(self):
        cases = load_cases()
        previous = [c for c in cases if c["host"] not in ADDED]
        self.assertEqual(len(cases) - len(previous), 8)
        with self.assertRaisesRegex(ValueError, "Missing app witness"):
            app_owners(previous, {})
        for h in ADDED:
            with self.subTest(host=h), self.assertRaisesRegex(ValueError, "Missing app witness"):
                app_owners(previous + [dict(host=h, expect="proxy", scope="endpoint")], {})

    def test_partial_batch_or_downgraded_expectation_fails(self):
        normal = fixture(self.owners)
        stale = [dict(c, scope="origin") if c["host"] == "ntfy.sh" else c for c in self.cases]
        with self.assertRaisesRegex(ValueError, "ntfy.sh"):
            self.run_matrix(normal, normal, stale)
        for i, case in enumerate(self.cases):
            rest = self.cases[:i] + self.cases[i + 1:]
            for broken in (rest, rest + [dict(case, expect="observe")]):
                with self.subTest(case=case), self.assertRaisesRegex(ValueError, case["host"]):
                    self.run_matrix(normal, normal, broken)

    def test_missing_owner_witness_cannot_silently_limit_the_manual_check(self):
        normal = fixture(self.owners)
        partial = [(h, row) for h, row in app_endpoints.witnesses() if h != "gitforwindows.org"]
        with patch.object(app_endpoints, "witnesses", return_value=partial):
            with self.assertRaisesRegex(ValueError, "owner witnesses"):
                self.run_matrix(normal, normal)

    def test_parent_and_same_direction_fallback_do_not_count_as_selector_hits(self):
        normal = fixture(self.owners)
        for host, fallback in (("dashscope-intl.aliyuncs.com", "PfAlibabaIntl"),
                               ("trial.cn-hongkong.maas.aliyuncs.com", "PfDomainsWorld"),
                               ("omniapi.hk.chinamobile.com", "PfDomainsWorld"),
                               ("cp4.cloudflare.com", "PfApple"),
                               ("login.minecrafteduservices.com", "PfXbox"),
                               ("copilot-reports.github.com", "PfGithub"),
                               ("origin-tracker.githubusercontent.com", "PfGithubTelemetry"),
                               ("production-copilot-host.webpubsub.azure.com", "PfAzure"),
                               (SIGNAL, "PfDomainsWorld"),
                               ("gitforwindows.org", "PfDomainsWorld"),
                               ("www.gzcbn.com", "PfDomainsCn"),
                               ("download-cdn.chatbox.run", "PfDomainsCn"),
                               ("chatbox.run", "PfDomainsCn")):
            for dns_only in (False, True):
                broken = fixture(self.owners, shadow=(host, fallback), dns_only=dns_only)
                reason = "first-hit mismatch" if dns_only else "expected " + self.owners[host]
                with self.subTest(host=host, dns_only=dns_only), self.assertRaisesRegex(ValueError, reason):
                    self.run_matrix(broken, normal)
                with self.subTest(host=host, manual=True), self.assertRaisesRegex(ValueError, reason):
                    self.run_matrix(normal, broken)


class CopilotTests(unittest.TestCase):
    def setUp(self):
        self.cases = [c for c in load_cases() if c["host"] in ADDED]
        self.decoded = {COPILOT: data("githubcopilot.com", exact=ADDED | RETAINED),
                        "PfGithub": data("github.com", "githubusercontent.com"),
                        "PfAzure": data("azure.com", "blob.core.windows.net"),
                        "PfMicrosoftCopilot": data("copilot.microsoft.com")}

    def test_same_platform_keeps_its_prior_exact_names_and_shared_neighbors(self):
        rows = [row for row in app_endpoints.SERVICES if row["key"] == "github-copilot-service"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["default"], COPILOT)
        self.assertNotIn("selector", rows[0])
        self.assertEqual(set(rows[0]["exact"]), ADDED)
        self.assertEqual(len(ADDED), 8)
        self.assertEqual({c["host"] for c in self.cases}, ADDED)
        for case in self.cases:
            self.assertEqual((case["expect"], case["scope"], case["evidence"]),
                             ("proxy", "endpoint", rows[0]["source"]))
        doc = {"outbounds": [dict(type="socks", tag="Ctrl"), dict(type="direct", tag="direct")],
               "route": dict(final="Ctrl", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
        for key in self.decoded:
            row = dict(action="route", clash_mode="rule", rule_set=[names(key)])
            doc["route"]["rules"].append(dict(row, outbound="Ctrl"))
            doc["dns"]["rules"].append(dict(row, server="Remote-DNS"))
        auto = first_hits(doc, self.decoded)
        # A distinct action makes it visible if the parent consumes a child.
        doc["route"]["rules"][0]["outbound"] = "direct"
        doc["dns"]["rules"][0]["server"] = "Local-DNS"
        manual = first_hits(doc, self.decoded)
        verify_copilot(auto, manual, self.decoded, self.cases)
        for h in ADDED | RETAINED | {"api.githubcopilot.com"}:
            self.assertEqual(auto(h), (COPILOT, "proxy"))
            self.assertEqual(manual(h), (COPILOT, "direct"))
        for h in ADDED | RETAINED:
            for neighbor in ("child." + h, "not" + h, h + ".example.invalid"):
                self.assertEqual(auto(neighbor), manual(neighbor))
                self.assertNotEqual(manual(neighbor)[0], COPILOT)
        for host, key in (("raw.githubusercontent.com", "PfGithub"), ("github.com", "PfGithub"),
                          ("other.webpubsub.azure.com", "PfAzure"), ("tenant.blob.core.windows.net", "PfAzure"),
                          ("copilot.microsoft.com", "PfMicrosoftCopilot")):
            self.assertEqual(manual(host), (key, "proxy"))

    def test_reject_mixed_generations_scope_drift_and_selector_shadowing(self):
        valid = Mock(return_value=(COPILOT, "proxy"))
        prior = {COPILOT: data("githubcopilot.com", exact=RETAINED)}
        verify_copilot(valid, valid, prior, [])
        for rules, cases in ((prior, self.cases), (self.decoded, []), (self.decoded, self.cases[:-1])):
            with self.assertRaisesRegex(ValueError, "Mismatched"):
                verify_copilot(valid, valid, rules, cases)
        for host in ADDED | RETAINED:
            for invalid in (data("githubcopilot.com", exact=(ADDED | RETAINED) - {host}),
                            data("githubcopilot.com", host, exact=ADDED | RETAINED),
                            data("githubcopilot.com", "." + host, exact=ADDED | RETAINED)):
                with self.subTest(host=host), self.assertRaises(ValueError):
                    verify_copilot(valid, valid, {COPILOT: invalid}, self.cases)
        wrong = Mock(return_value=("PfGithub", "proxy"))
        for auto, manual in ((valid, wrong), (wrong, valid)):
            with self.assertRaisesRegex(ValueError, "independent selector"):
                verify_copilot(auto, manual, self.decoded, self.cases)
