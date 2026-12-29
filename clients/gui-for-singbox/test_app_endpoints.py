"""Offline first-match regressions for the full desktop app selectors."""
from collections import Counter
import unittest
from unittest.mock import Mock, patch

from domain_replay import app_owners, first_hits, load_cases, verify_copilot, verify_ni, verify_services_matrix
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


def fixture(owners, *, direct=False, shadow=None, dns_only=False, parents=()):
    """Give each decoded set a real rule on each plane, including same-action collisions."""
    doc = {"outbounds": [dict(type="direct", tag="direct"), dict(type="socks", tag="proxy")],
           "route": dict(final="proxy", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
    decoded = {}
    for host, key in (*owners.items(), *parents):
        decoded.setdefault(key, data())["d"].add(host)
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
            order.insert(0, shadow[1])
        for key in order:
            local = direct or key in ("PfDomesticRegion", "PfDomainsCn")
            target = (dict(outbound="direct" if local else "proxy") if section == "route"
                      else dict(server="Local-DNS" if local else "Remote-DNS"))
            doc[section]["rules"].append(dict(action="route", clash_mode="rule", rule_set=[names(key)], **target))
    return first_hits(doc, decoded)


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
        auto = Mock(side_effect=fixture(self.owners))
        manual = Mock(side_effect=fixture(self.owners, direct=True))
        result = self.run_matrix(auto, manual, cases)
        self.assertEqual(result["hosts"], len(public))
        self.assertEqual(result["directions"], {"direct": len(DOMESTIC), "proxy": len(public - DOMESTIC)})
        self.assertEqual(result["selector_hits"], Counter(k for h, k in self.owners.items() if h not in DOMESTIC))
        self.assertCountEqual((call.args[0] for call in auto.call_args_list), public)
        self.assertCountEqual((call.args[0] for call in manual.call_args_list), public - DOMESTIC)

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
                               ("chatbox.run", "PfDomainsCn")):
            for dns_only in (False, True):
                broken = fixture(self.owners, shadow=(host, fallback), dns_only=dns_only)
                reason = "first-hit mismatch" if dns_only else "expected " + self.owners[host]
                with self.subTest(host=host, dns_only=dns_only), self.assertRaisesRegex(ValueError, reason):
                    self.run_matrix(broken, normal)
                if host not in DOMESTIC:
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
