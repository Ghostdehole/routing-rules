"""Offline GitHub Copilot service witnesses and opt-in order against broad GitHub suffixes."""
from unittest import TestCase
from unittest.mock import patch

from routing_rules.checks import public_services as services
from routing_rules.extensions import catalog, policy
from routing_rules.mainland.policy import DomainSet
from tests import test_app_replay


SOURCE = "https://docs.github.com/en/copilot/reference/copilot-allowlist-reference"
WEBPUBSUB = {"production-copilot-host" + suffix + ".webpubsub.azure.com"
             for suffix in ("", "-austriaeast", "-centralus", "-centralus-02", "-eastasia", "-westus3")}
GITHUB = {"copilot-reports.github.com", "origin-tracker.githubusercontent.com"}


class CopilotServices(TestCase):
    def test_only_the_new_hosts_enter_the_public_matrix(self):
        published = {case["host"]: case for case in services.load_cases()}
        self.assertEqual(services.COPILOT, WEBPUBSUB | GITHUB)
        self.assertEqual(set(catalog.SERVICES["ai-copilot"]["exact"]), services.COPILOT)
        self.assertTrue(test_app_replay.COPILOT_UPSTREAM.isdisjoint(published))
        for host in WEBPUBSUB | GITHUB:
            self.assertEqual(published[host], dict(host=host, expect="proxy", scope="endpoint", evidence=SOURCE))
            self.assertEqual(services.APP_PACKS[host], ("ai-copilot", "PfGithubCopilot"))

    def setUp(self):
        # Reuse the complete app fixture so unrelated endpoints retain their original owners.
        fixture = test_app_replay.AppReplay()
        fixture.setUp()
        self.matcher, self.base = fixture.matcher, fixture.base
        self.groups = {}
        for name in ("dev-github", "ai-copilot"):
            part = dict(id=name + "-001", part="names", files={"srs": {"path": name + ".srs"}})
            self.groups[name] = dict(part="names", policy="proxy", choices=["default", "hy2"], shards=[part])
        self.matcher.cache["dev-github-001", "names"] = DomainSet(
            [("domain_suffix", "github.com"), ("domain_suffix", "githubusercontent.com")])

    def overlay(self, picks):
        # Keep the actual declaration order even when the user selects dev-github first.
        order = [name for name in policy.ORDER if name in self.groups]
        with patch.object(policy, "ORDER", order):
            return policy.overlay(self.base, self.groups, policy.choices_for(self.groups, picks))

    def test_independent_and_joint_extension_choices(self):
        for picks in ({"ai-copilot": "hy2"}, {"dev-github": "default", "ai-copilot": "hy2"}):
            program = self.overlay(picks)
            services.check_app_profile(self.matcher, program, "manual", self.groups, selected=picks)
            for host in test_app_replay.COPILOT:
                self.assertEqual(services.first_hit(self.matcher, program, "manual", host),
                                 ("ai-copilot-001", "proxy"))
            row = next(r for r in program["order"] if r["id"] == "ai-copilot-001")
            self.assertEqual((row["outbound"], row["dns"]), ("hy2", "remote"))
        dev = self.overlay({"dev-github": "hy2"})
        services.check_app_profile(self.matcher, dev, "dev", self.groups, selected={"dev-github": "hy2"})
        for host in test_app_replay.COPILOT:
            self.assertEqual(services.first_hit(self.matcher, dev, "dev", host), ("PfGithubCopilot", "proxy"))
        self.assertEqual(services.first_hit(self.matcher, dev, "dev", "github.com"), ("dev-github-001", "proxy"))

    def test_other_proxy_or_same_owner_suffix_cannot_replace_literal(self):
        picks = {"dev-github": "default", "ai-copilot": "hy2"}
        combined = self.overlay(picks)
        rows = combined["order"]
        a, b = (next(i for i, r in enumerate(rows) if r["id"] == key)
                for key in ("ai-copilot-001", "dev-github-001"))
        self.assertLess(a, b)
        rows[a], rows[b] = rows[b], rows[a]
        with self.assertRaisesRegex(ValueError, "first matched dev-github-001"):
            services.check_app_profile(self.matcher, combined, "manual", self.groups, selected=picks)
        for key, selected in (("PfGithubCopilot", {}), ("ai-copilot-001", picks)):
            dataset = self.matcher.dataset(key, "names")
            dataset.exact.remove("copilot-reports.github.com")
            dataset.suffix.add("github.com")
            with self.subTest(owner=key), self.assertRaisesRegex(ValueError, "missing exact entry"):
                services.check_app_profile(self.matcher, self.overlay(selected), "manual", self.groups,
                                           selected=selected)

    def test_joint_selection_requires_both_outbounds_and_both_dns_bindings(self):
        picks = {"dev-github": "default", "ai-copilot": "hy2"}
        for key, change in (("dev-github-001", None), ("dev-github-001", {"dns": "adg"}),
                            ("dev-github-001", {"outbound": "hy2"}), ("ai-copilot-001", {"outbound": "default"})):
            program = self.overlay(picks)
            row = next(r for r in program["order"] if r["id"] == key)
            if change is None:
                program["order"].remove(row)
            else:
                row.update(change)
            with self.subTest(key=key, change=change), self.assertRaisesRegex(ValueError, "pack order"):
                services.check_app_profile(self.matcher, program, "manual", self.groups, selected=picks)
