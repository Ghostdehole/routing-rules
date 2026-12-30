"""Offline diagnostic regressions for newly added optional groups."""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
import re
import unittest
from unittest.mock import patch

from domain_replay import first_hits
from pattern_examples import witnesses
from regional_audit import audit, compare
from routing_rules.policy.regional import CHILD
from test_all_names import example
from test_reviewed_desktop import data, names


class RegionalConflictTests(unittest.TestCase):
    def fixture(self):
        config, decoded, plan = example()
        decoded["PfBrand"] = decoded.pop("PfOptional")
        for section in ("route", "dns"):
            for rule in config[section]["rules"]:
                if rule.get("rule_set") == [names("PfOptional")]:
                    rule["rule_set"] = [names("PfBrand")]
        return config, decoded, plan

    def conflicts(self, config, decoded, plan, anchor, count):
        row = {"kind": "exact", "value": anchor, "desktop": "PfBrand", "router": "PfDomesticRegion",
               "target": "direct", "purpose": "fixture", "reason": "fixture", "confidence": "high",
               "sources": ["https://example.invalid/"]}
        spec = {"schema": 1, "basis": "rules-202601010000-000000000000", "decisions": [row], "boundaries": []}
        output = io.StringIO()
        before = deepcopy((config, decoded, plan))
        with patch("regional_audit.regional.load_policy", return_value=spec), redirect_stdout(output), \
                self.assertRaisesRegex(ValueError, f"Review {count} desktop / compact differences") as caught:
            audit(config, decoded, {"PfBrand": "PRIVATE_LABEL"}, plan, {}, first_hits(config, decoded),
                  lambda host: self.fail("A single reviewed host stopped the overlap scan"))
        self.assertEqual((config, decoded, plan), before)
        self.assertNotIn("PRIVATE", output.getvalue() + str(caught.exception))
        rows = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(len(rows), count)
        self.assertEqual([r["host"] for r in rows], sorted({r["host"] for r in rows}))
        self.assertEqual({r["event"] for r in rows}, {"regional_conflict"})
        return {r["host"]: r for r in rows}

    def test_all_conflicts_precede_ledger_assertions_without_widening_scopes(self):
        config, decoded, plan = self.fixture()
        roots = [f"brand{i}.domestic.test" for i in range(7)]
        literal = CHILD + "literal.domestic.test"
        blocked = "blocked.domestic.test"
        decoded["PfBrand"] = data(*roots, ".strict.domestic.test", exact=[literal, blocked])
        decoded["balanced-combined-001"]["d"].add(blocked)
        config["route"]["rule_set"] = [{"url": "https://example.invalid/PRIVATE_URL"}]
        config["outbounds"].append({"type": "direct", "tag": "PRIVATE_NODE"})
        rows = self.conflicts(config, decoded, plan, roots[0], 16)
        self.assertEqual(set(rows), set(roots) | {CHILD + root for root in roots}
                         | {literal, CHILD + "strict.domestic.test"})
        for host, item in rows.items():
            child = host != literal and host.startswith(CHILD)
            self.assertEqual(item["root"], host.removeprefix(CHILD) if child else host)
            self.assertEqual(item["probe"], "child" if child else "apex")
            self.assertEqual(item["matches"], {"brands": ["PfBrand"], "domestic": ["PfDomesticRegion"]})
            for plane in ("route", "dns"):
                self.assertEqual(item["desktop"][plane], {"group": "PfBrand", "direction": "proxy"})
                self.assertEqual(item["compact"][plane], {"group": "PfDomesticRegion", "direction": "direct"})

    def test_four_new_suffixes_outside_the_ledger_produce_eight_witnesses(self):
        config, decoded, plan = self.fixture()
        roots = [f"new{i}.domestic.test" for i in range(4)]
        decoded["PfBrand"] = data(*roots)
        rows = self.conflicts(config, decoded, plan, "other.domestic.test", 8)
        self.assertEqual({(r["root"], r["probe"]) for r in rows.values()},
                         {(root, kind) for root in roots for kind in ("apex", "child")})

    def test_standalone_checks_do_not_emit_false_release_events(self):
        hosts = {f"new{i}.test" for i in range(15)}
        output = io.StringIO()
        with redirect_stdout(output), self.assertRaisesRegex(ValueError, "Review 15") as caught:
            compare(hosts, lambda _: ("brand", "proxy"), lambda _: ("domestic", "direct"))
        self.assertEqual(output.getvalue(), "")
        self.assertEqual({json.loads(line)["host"] for line in str(caught.exception).splitlines()[1:]}, hosts)

    def test_pattern_intersections_without_literal_witnesses(self):
        config, decoded, plan = self.fixture()
        both = re.compile(r"^both[0-9]\.pattern\.test$")
        brand = re.compile(r"^api[0-9]\.domestic\.test$")
        domestic = re.compile(r"^edge[0-9]\.cdn\.test$")
        decoded["PfBrand"] = data("cdn.test")
        decoded["PfBrand"]["r"].update((both, brand, re.compile(r"^only\.brand\.test$")))
        decoded["PfDomesticRegion"]["r"].update((both, domestic, re.compile(r"^only\.local\.test$")))
        expected = {host for rx in (both, brand, domestic) for host in witnesses(rx)}
        rows = self.conflicts(config, decoded, plan, "other.domestic.test", len(expected))
        self.assertEqual(set(rows), expected)
        for item in rows.values():
            self.assertEqual((item["probe"], item["root"]), ("regex", None))
            self.assertEqual(item["matches"], {"brands": ["PfBrand"], "domestic": ["PfDomesticRegion"]})

    def test_pattern_examples_never_replace_a_literal_child_or_reviewed_name(self):
        config, decoded, plan = self.fixture()
        root, ledger = "brand.domestic.test", "reviewed.domestic.test"
        generated = CHILD + "pattern.domestic.test"
        decoded["PfBrand"] = data(root)
        decoded["PfBrand"]["r"].update(re.compile("^" + re.escape(host) + "$")
                                       for host in (root, CHILD + root, ledger, generated))
        rows = self.conflicts(config, decoded, plan, ledger, 4)
        self.assertEqual({h: (r["probe"], r["root"]) for h, r in rows.items()}, {
            root: ("apex", root), CHILD + root: ("child", root),
            ledger: ("apex", ledger), generated: ("regex", None)})

    def test_both_profiles_report_route_and_dns_splits_for_every_host(self):
        config, decoded, plan = self.fixture()
        anchor = "brand.domestic.test"
        decoded["PfBrand"] = data(anchor)
        for entry in config["dns"]["rules"]:
            if entry.get("rule_set") == [names("PfBrand")]:
                entry["server"] = "Local-DNS"
            if entry.get("rule_set") == [names("PfDomesticRegion")]:
                entry["server"] = "Remote-DNS"
        rows = self.conflicts(config, decoded, plan, anchor, 2)
        for item in rows.values():
            for profile, group, route, dns in (("desktop", "PfBrand", "proxy", "direct"),
                                                ("compact", "PfDomesticRegion", "direct", "proxy")):
                self.assertEqual(item[profile]["route"], {"group": group, "direction": route})
                self.assertEqual(item[profile]["dns"], {"group": group, "direction": dns})

    def test_same_direction_split_owners_still_fail_and_errors_propagate(self):
        config, decoded, plan = self.fixture()
        anchor = "brand.domestic.test"
        decoded["PfBrand"] = data(anchor)
        rules = config["dns"]["rules"]
        rules.remove(next(r for r in rules if r.get("rule_set") == [names("PfBrand")]))
        next(r for r in config["route"]["rules"] if r.get("rule_set") == [names("PfBrand")])["outbound"] = "direct"
        rows = self.conflicts(config, decoded, plan, anchor, 2)
        self.assertEqual(rows[anchor]["desktop"]["dns"], {"group": "PfDomesticRegion", "direction": "direct"})
        self.assertEqual(rows[anchor]["desktop"]["route"], {"group": "PfBrand", "direction": "direct"})

        def invalid(_):
            raise ValueError("unexpected fixture error")

        with self.assertRaisesRegex(ValueError, "unexpected fixture error"):
            compare({"other.test"}, invalid, invalid, emit=True, decoded=decoded)


if __name__ == "__main__":
    unittest.main()
