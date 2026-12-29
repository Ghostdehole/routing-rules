"""Check Signal's full-catalog alias without adding a router slot or changing raw GeoSite."""
from copy import deepcopy
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

from routing_rules.extensions import catalog, policy
from routing_rules.policy.app_endpoints import exact_hosts
from routing_rules.policy.slots import SERVICES, SLOTS, rule


PLATFORM = "PfSignal"
PACK = "im-signal"
WORLD = "PfDomainsWorld"
CAPTCHA = "signalcaptchas.org"
# Original geosite:signal from rules-202612290344-793bd214f2b6.
LEGACY = ("signal.art", "signal.group", "signal.link", "signal.me", "signal.org",
          "signal.tube", "signalusers.org", "whispersystems.org")


def router():
    """Use the real optional slot inventory and only the anchors needed by this fixture."""
    base = dict(options={"block_foreign_quic": False}, order=[], final="default", dns_final="remote")
    for key in ("PfAdsSafe", "PfBilibiliIntl", "hong-kong", "PfOverseasRegion", WORLD, "cn-ip"):
        part = "ranges" if key == "cn-ip" else "names"
        action = {"PfAdsSafe": "reject", "cn-ip": "direct"}.get(key, "default")
        row = rule(key, part, key + ".srs", action, base)
        base["order"].append(dict(row, priority=len(base["order"]) + 1))
    members = [dict(id=s["id"], files={"srs": s["id"] + ".srs"},
                    has_names=s["id"] != "cn-bgp-agreement", has_ranges=s["id"] == "cn-bgp-agreement",
                    outbound="inherit" if s["id"] in SERVICES else s["choices"][0]) for s in SLOTS]
    members.append(dict(id=PLATFORM, files={"srs": "PfSignal.srs"}, has_names=True, outbound="inherit"))
    return SimpleNamespace(base=base, strict=deepcopy(base), groups=members)


class SignalAliasTests(TestCase):
    def test_only_the_enriched_service_matches_the_pack(self):
        declaration = catalog.SERVICES[PACK]
        prior = {k: v for k, v in declaration.items() if k != "exact"}
        with patch.object(catalog, "dlc_lines", return_value=[[v] for v in LEGACY]):
            old, _ = catalog.service_terms(None, None, prior)
            current, _ = catalog.service_terms(None, None, declaration)
        self.assertEqual(old, {("domain_suffix", v) for v in LEGACY})
        self.assertEqual(exact_hosts(PLATFORM), {CAPTCHA})
        self.assertIn(CAPTCHA, exact_hosts(WORLD))
        self.assertEqual(current, old | {("domain", CAPTCHA)})
        self.assertEqual((len(old), len(current)), (8, 9))
        self.assertEqual({k for k, v in policy.ALIASES.items() if v == PACK}, {PLATFORM})
        self.assertNotIn("geosite-signal", policy.ALIASES)
        self.assertNotIn(WORLD, policy.ALIASES)

    def test_only_explicitly_conflicting_service_choices_fail(self):
        program = dict(optional_slots=[], order=[])
        for outbound in ("default", "hy2"):
            picked = {PACK: outbound}
            other = "hy2" if outbound == "default" else "default"
            for slots in ({}, {PLATFORM: outbound}, {WORLD: other}, {WORLD: other, PLATFORM: outbound}):
                self.assertEqual(policy.slot_overrides(program, {}, picked, slots), program)
            for conflicting in (other, "direct", "reject"):
                with self.assertRaisesRegex(ValueError, "Conflicting choices for PfSignal and im-signal"):
                    policy.slot_overrides(program, {}, picked, {PLATFORM: conflicting, WORLD: outbound})

    @patch.object(policy, "ORDER", [PACK])
    def test_pack_checks_the_already_selected_full_catalog_route(self):
        group = dict(part="names", policy="proxy", choices=["default", "hy2"],
                     shards=[dict(id="im-signal-001", part="names", files={"srs": {"path": "signal.srs"}})])
        for strict in (False, True):
            for outbound in ("default", "hy2", "direct", "reject"):
                core = router()
                active = core.strict if strict else core.base
                choice = rule(PLATFORM, "names", "PfSignal.srs", outbound, active)
                active["order"].append(dict(choice, priority=len(active["order"]) + 1))
                before = deepcopy(active)
                groups = {PACK: group}
                self.assertEqual(policy.render_program(core, groups, strict=strict)["order"], before["order"])
                for target in group["choices"]:
                    with self.subTest(strict=strict, outbound=outbound, target=target):
                        picked = {PACK: target}
                        # The other profile has no active Signal row and must still allow the pack.
                        policy.render_program(core, groups, picked, strict=not strict)
                        if target == outbound:
                            routed = policy.render_program(core, groups, picked, strict=strict)
                            self.assertEqual([(r["id"], r["outbound"]) for r in routed["order"]
                                              if r["id"] in ("im-signal-001", PLATFORM)],
                                             [("im-signal-001", target), (PLATFORM, target)])
                        else:
                            with self.assertRaisesRegex(ValueError, "Conflicting choices for PfSignal and im-signal"):
                                policy.render_program(core, groups, picked, strict=strict)
                self.assertEqual(active, before)

    def test_default_router_order_and_world_fallback_survive_explicit_overlay(self):
        core = router()
        original = deepcopy(core.base)
        self.assertIn(PACK, policy.ORDER)
        group = dict(part="names", policy="proxy", choices=["default", "hy2"],
                     shards=[dict(id="im-signal-001", part="names", files={"srs": {"path": "signal.srs"}})])
        with patch.object(policy, "ORDER", [PACK]):
            groups = {PACK: group}
            for strict in (False, True):
                base = policy.render_program(core, groups, strict=strict)
                self.assertEqual(base["order"], original["order"])
                self.assertEqual(len(base["optional_slots"]), 27)
                self.assertNotIn(PLATFORM, {s["id"] for s in base["optional_slots"]})
                routed = policy.render_program(core, groups, {PACK: "hy2"}, strict=strict)
                rows = routed["order"]
                self.assertEqual([r["id"] for r in rows if r["id"] != "im-signal-001"],
                                 [r["id"] for r in original["order"]])
                self.assertEqual([r["id"] for r in rows[:3]], ["PfAdsSafe", "im-signal-001", "PfBilibiliIntl"])
                self.assertEqual([(r["id"], r["outbound"], r["dns"]) for r in rows
                                  if r["id"] in ("im-signal-001", WORLD)],
                                 [("im-signal-001", "hy2", "remote"), (WORLD, "default", "remote")])
            with self.assertRaisesRegex(ValueError, "Unknown optional service"):
                policy.render_program(core, groups, slots={PLATFORM: "default"})
        self.assertEqual(core.base, original)
