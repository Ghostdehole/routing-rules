"""Check GitHub Actions storage at the service-to-filter boundary, entirely offline."""
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

from routing_rules.extensions import catalog, protection
from routing_rules.extensions.inputs import LOCK
from routing_rules.policy.github_actions import DLC_REGEX, HOSTS, LEGACY, ZONE


SPECS = {s["id"]: s for s in LOCK["blocklists"]}
ADDED = HOSTS - LEGACY
ADS = ("global-pro", "global-pro-plus", "cn-app-lite")
THREATS = ("threat-mini", "threat-medium", "fraud", "badware-hoster", "phishing-active")


def storage_guard():
    # Preserve the 38 unrelated DLC rows so normalization and size checks run.
    source = ["github.com", "github.io", *(f"site{i}.example.org" for i in range(36)), DLC_REGEX]
    terms = {("domain", h) for h in HOSTS}
    core = SimpleNamespace(dist=Path("."), rows=lambda key: terms if key == "PfGithub" else ())
    with (patch.object(catalog, "DECLARATIONS", [catalog.SERVICES["dev-github"]]),
          patch.object(Path, "read_text", return_value="\n".join(source))):
        services = catalog.service_sets(core, Path("."))
    # Leave the real service metadata and the entire Protect.add path intact.
    with (patch.object(protection, "game_keys", return_value=()),
          patch.object(protection, "SHARED", ()), patch.object(Path, "read_bytes", return_value=b"")):
        return protection.Protect(core, services, Path("."))


def parse(key, hosts, guard):
    spec = dict(SPECS[key], count=len(hosts))
    if key == "phishing-active":
        spec["exceptions"] = {"count": 1}
        return protection.active_phishing(spec, hosts, ["unrelated.example.org"], guard)
    return protection.parse_list(spec, [f"||{h}^" for h in hosts], guard)


class ActionsAdmission(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guard = storage_guard()

    def test_new_accounts_require_review_for_exact_and_suffix_ads(self):
        self.assertEqual(len(ADDED), 120)
        for key in ADS:
            for exact in (False, True):
                for host in sorted(ADDED):
                    with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                        protection.protected_indicator(SPECS[key], host, self.guard, Counter(), exact=exact)
            with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                parse(key, [min(ADDED), "other.example.org"], self.guard)

    def test_legacy_ads_still_protect_only_the_existing_scope(self):
        self.assertEqual(len(LEGACY), 20)
        for key in ADS:
            for host in LEGACY:
                self.assertTrue(protection.protected_indicator(SPECS[key], host, self.guard, Counter(), exact=True))
            rows, stats = parse(key, [*LEGACY, ZONE, "other.example.org"], self.guard)
            self.assertEqual(rows, {("domain_suffix", "other.example.org")})
            self.assertEqual(stats["protected_domain"], len(LEGACY) + 1)

    def test_independent_threats_stop_on_old_and_new_accounts(self):
        for key in THREATS:
            for host in sorted(HOSTS):
                with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                    parse(key, [host], self.guard)
            if key != "phishing-active":
                with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                    parse(key, [ZONE], self.guard)

    def test_children_and_unreviewed_azure_accounts_remain_filterable(self):
        neighbors = {f"child.{h}" for h in HOSTS} | {f"other.{ZONE}"}
        neighbors.update(f"productionresultssa{n}.{ZONE}" for n in ("00", 20, 29, 50, 99, 200))
        for key in ADS + THREATS:
            with self.subTest(key=key):
                rows, _ = parse(key, sorted(neighbors), self.guard)
                kind = "domain" if key == "phishing-active" else "domain_suffix"
                self.assertEqual(rows, {(kind, host) for host in neighbors})
