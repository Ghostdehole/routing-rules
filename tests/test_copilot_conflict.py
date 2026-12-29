"""Copilot shares service endpoints with its pack but remains an active core group."""
from copy import deepcopy
from unittest import TestCase
from unittest.mock import patch

from routing_rules.extensions import policy
from routing_rules.policy.slots import rule
from tests.test_signal_alias import router


CORE = "PfGithubCopilot"
PACK = "ai-copilot"
SHARD = "ai-copilot-001"
GROUPS = {PACK: dict(part="names", policy="proxy", choices=["default", "hy2"],
                     shards=[dict(id=SHARD, part="names", files={"srs": {"path": "copilot.srs"}})])}


def with_choice(strict, outbound, key=CORE, part="names"):
    core = router()
    program = core.strict if strict else core.base
    program["options"]["block_foreign_quic"] = strict
    row = rule(key, part, key + ".srs", outbound, program)
    program["order"].append(dict(row, priority=len(program["order"]) + 1))
    return core


@patch.object(policy, "ORDER", [PACK])
class CopilotConflictTests(TestCase):
    def test_default_allows_either_pack_exit_and_same_override_survives(self):
        self.assertNotIn(CORE, policy.ALIASES)
        self.assertNotIn(PACK, policy.ALIASES.values())
        for strict in (False, True):
            for outbound, target in (("default", "default"), ("default", "hy2"), ("hy2", "hy2")):
                with self.subTest(strict=strict, outbound=outbound, target=target):
                    core = with_choice(strict, outbound)
                    before = deepcopy(core)
                    result = policy.render_program(core, GROUPS, {PACK: target}, strict=strict)
                    self.assertEqual([(r["id"], r["outbound"], r["dns"], r.get("reject_udp443", False))
                                      for r in result["order"] if r["id"] in (CORE, SHARD)],
                                     [(SHARD, target, "remote", strict), (CORE, outbound, "remote", strict)])
                    self.assertEqual(len(result["optional_slots"]), 27)
                    self.assertNotIn(CORE, {r["id"] for r in result["optional_slots"]})
                    self.assertEqual(core, before)

    def test_conflicts_are_rejected_only_when_both_name_rules_are_active(self):
        for strict in (False, True):
            for outbound, target in (("hy2", "default"), ("direct", "hy2"), ("reject", "default")):
                with self.subTest(strict=strict, outbound=outbound, target=target):
                    core = with_choice(strict, outbound)
                    before = deepcopy(core)
                    active = core.strict if strict else core.base
                    self.assertEqual(policy.render_program(core, GROUPS, strict=strict)["order"], active["order"])
                    policy.render_program(core, GROUPS, {PACK: target}, strict=not strict)
                    with self.assertRaisesRegex(ValueError, "Conflicting choices for PfGithubCopilot and ai-copilot"):
                        policy.render_program(core, GROUPS, {PACK: target}, strict=strict)
                    self.assertEqual(core, before)
        for key, part in (("PfGithub", "names"), ("PfMicrosoftCopilot", "names"), (CORE, "ranges")):
            policy.render_program(with_choice(False, "hy2", key, part), GROUPS, {PACK: "default"})

    @patch.object(policy, "PRESETS", {"test": [PACK]})
    def test_explicit_pack_selection_can_resolve_a_preset_conflict(self):
        core = with_choice(False, "hy2")
        with self.assertRaisesRegex(ValueError, "PfGithubCopilot and ai-copilot"):
            policy.render_program(core, GROUPS, presets=("test",))
        policy.render_program(core, GROUPS, {PACK: "hy2"}, presets=("test",))
        with self.assertRaisesRegex(ValueError, "Forbidden outbound"):
            policy.render_program(with_choice(False, "default"), GROUPS, {PACK: "direct"})
