"""Keep the GitHub pack behind Copilot even when both proxy exits look alike."""
from copy import deepcopy
from itertools import product
from pathlib import Path
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

from routing_rules.extensions import catalog, policy
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy.app_endpoints import exact_hosts
from routing_rules.policy.replay import Matcher
from routing_rules.policy.routing import STRICT_OPTIONS, policy as compile_policy
from routing_rules.policy.slots import SERVICES, SLOTS
from tests.delivery.test_delivery import fixture


CORE, GITHUB, AZURE = "PfGithubCopilot", "PfGithub", "PfAzure"
DEV, AI = "dev-github", "ai-copilot"
DEV_RULE, AI_RULE = DEV + "-001", AI + "-001"
EXITS = ("default", "hy2", "direct", "reject")
PROXIES = ("default", "hy2")
OLD = {"copilot-proxy.githubusercontent.com", "production-copilot-host-westus.webpubsub.azure.com"}
HOSTS = exact_hosts(CORE) | OLD


def build_core(choice):
    groups, scenes, transports = fixture()
    # Supply the real routing compiler with the early service anchors and
    # three active platform groups, plus every inactive catalog slot.
    for key in ("PfBilibiliIntl", "PfOverseasRegion", CORE, GITHUB, AZURE):
        position = "before_proxyfront" if key in (CORE, GITHUB, AZURE) else "before_world"
        groups.append(dict(id=key, outbound="default", position=position, has_names=True,
                           files={"srs": key + ".srs"}))
    groups = [g for g in groups if g["id"] != "ads-cn-extra"]
    for slot in SLOTS:
        key = slot["id"]
        groups.append(dict(id=key, outbound="inherit" if key in SERVICES else slot["choices"][0],
                           has_names=key != "cn-bgp-agreement", has_ranges=key == "cn-bgp-agreement",
                           files={"srs": key + ".srs"}))

    def compile_profile(options):
        return compile_policy(groups, scenes, transports, options, overrides={CORE: choice})

    return SimpleNamespace(base=compile_profile({}), strict=compile_profile(STRICT_OPTIONS), groups=groups)


class DevGithubPriority(TestCase):
    def setUp(self):
        self.packs = {}
        for key in (DEV, AI):
            shard = dict(id=key + "-001", part="names", files={"srs": {"path": key + ".srs"}})
            self.packs[key] = dict(part="names", policy="proxy", choices=list(PROXIES), shards=[shard])
        order = [key for key in policy.ORDER if key in self.packs]
        self.enterContext(patch.object(policy, "ORDER", order))
        core = build_core("default")
        self.matcher = Matcher(Path(), core.groups)
        cache = self.matcher.cache
        for group in core.groups:
            cache[group["id"], "names"] = DomainSet(())
        for key in (GITHUB, DEV_RULE):
            cache[key, "names"] = DomainSet([("domain_suffix", "github.com"),
                                              ("domain_suffix", "githubusercontent.com")])
        cache[AZURE, "names"] = DomainSet([("domain_suffix", "azure.com")])
        cache[CORE, "names"] = DomainSet(("domain", h) for h in HOSTS)
        pack_hosts = set(catalog.SERVICES[AI]["exact"]) | OLD
        cache[AI_RULE, "names"] = DomainSet(("domain", h) for h in pack_hosts)

    def check_hit(self, result, host, owner, outbound, strict):
        route = "proxy" if outbound in PROXIES else outbound
        dns = {"proxy": "remote", "direct": "adg", "reject": "reject"}[route]
        udp = "reject" if strict and route == "proxy" else route
        self.assertEqual(self.matcher.evaluate(result, host=host), (owner, route), host)
        self.assertEqual(self.matcher.evaluate(result, host=host, dns=True), (owner, dns), host)
        self.assertEqual(self.matcher.evaluate(result, host=host, udp=True), (owner, udp), host)
        row, = [r for r in result["order"] if r["id"] == owner and r["part"] == "names"]
        self.assertEqual(row["outbound"], outbound, host)

    def test_dev_alone_and_with_copilot(self):
        self.assertEqual(len(HOSTS), 10)
        for strict, choice, dev, ai in product((False, True), EXITS, PROXIES, (None, *PROXIES)):
            with self.subTest(strict=strict, core=choice, github=dev, copilot=ai):
                core = build_core(choice)
                original = deepcopy(core)
                picks = {DEV: dev}
                if ai:
                    picks[AI] = ai
                if ai and choice not in ("default", ai):
                    with self.assertRaisesRegex(ValueError, "Conflicting choices for PfGithubCopilot and ai-copilot"):
                        policy.render_program(core, self.packs, picks, strict=strict)
                    self.assertEqual(core, original)
                    continue
                result = policy.render_program(core, self.packs, picks, strict=strict)
                self.assertEqual(core, original)
                names = [r["id"] for r in result["order"] if r["part"] == "names"]
                keys = (CORE, DEV_RULE, GITHUB, AZURE)
                self.assertEqual([k for k in names if k in (*keys, AI_RULE)],
                                 ([AI_RULE] if ai else []) + list(keys))
                for host in HOSTS:
                    self.check_hit(result, host, AI_RULE if ai else CORE, ai or choice, strict)
                    azure = host.endswith(".azure.com")
                    self.check_hit(result, "sub." + host, AZURE if azure else DEV_RULE,
                                   "default" if azure else dev, strict)
                self.check_hit(result, "api.github.com", DEV_RULE, dev, strict)
                self.check_hit(result, "other.webpubsub.azure.com", AZURE, "default", strict)

    def test_invalid_github_pack_or_missing_github_anchor_fails_closed(self):
        for strict in (False, True):
            core = build_core("reject")
            for unsupported in ("direct", "reject"):
                with self.subTest(strict=strict, github=unsupported), self.assertRaisesRegex(
                        ValueError, "Forbidden outbound"):
                    policy.render_program(core, self.packs, {DEV: unsupported}, strict=strict)
            program = core.strict if strict else core.base
            program["order"] = [r for r in program["order"] if r["id"] != GITHUB]
            with self.assertRaisesRegex(ValueError, "Missing insertion point"):
                policy.render_program(core, self.packs, {DEV: "default"}, strict=strict)
