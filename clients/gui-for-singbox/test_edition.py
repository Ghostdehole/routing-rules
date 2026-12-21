"""Exercise release drift without network access, subscriptions or a GUI."""
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

from edition import HERE, reconcile, stage


def service(label, rank):
    return dict(id="Pf" + label.capitalize(), label=label, rank=rank, domains=["geosite:" + label],
                ips=[], outbound="inherit", position="before_proxyfront", aliases=[])


class DesktopEditions(unittest.TestCase):
    def setUp(self):
        self.known = [["PfFirst", "first", "hong-kong"], ["PfLast", "last", "hong-kong"]]
        self.release = [service("first", 1), service("new", 2), service("last", 3)]

    def test_reject_removed_duplicate_unsafe_and_out_of_order(self):
        for rows in (self.release[1:], self.release * 2, self.release[::-1]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                reconcile([], self.known, [], rows)
        for change in (dict(id="PfOptNew"), dict(id="Pf../escape"), dict(ips=["192.0.2.1"]),
                       dict(domains=["geosite:first"]), dict(label="bad;name"), dict(private=True),
                       dict(outbound="reject"), dict(locked=True), dict(position="before_world"), dict(rank=1)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                reconcile([], self.known, [], [self.release[0], self.release[1] | change, self.release[2]])

    def test_rank_changes_cannot_cross_a_different_action(self):
        rows = [[k, "names", "default", k + ".srs"] for k in ("PfA", "PfB", "PfFixed", "PfC")]
        rows[2][2] = "direct"
        policy = [dict(id=k, outbound=action, rank=4-i) for i, (k, _, action, _) in enumerate(rows)]
        plan, _, _ = reconcile(rows, [], policy, [])
        self.assertEqual(plan, [rows[1], rows[0], rows[2], rows[3]])

    def test_next_service_has_its_own_remote_selector(self):
        code = (HERE / "on-generate.js").read_text(encoding="utf-8")
        rows = json.loads(re.search(r"const catalog = (\[.*?\n  \]);", code, re.DOTALL)[1])
        catalog = [dict(id=r[0], label=r[1], rank=i * 2) for i, r in enumerate(rows, 1)]
        catalog.insert(1, service("synthetic", 3))
        with tempfile.TemporaryDirectory() as base:
            dst, added = stage(Path(base) / "template", [], catalog)
            self.assertEqual(added, {"PfSynthetic": "synthetic"})
            subprocess.run(["node", "-e", """
              const assert = require("node:assert/strict");
              const {full} = require("./check-profile.cjs");
              assert.equal(full.labels.PfSynthetic, "新增平台 · synthetic");
              assert.deepEqual(full.plan.filter(r => r[0] === "PfSynthetic"),
                [["PfSynthetic", "names", "default", "sing-box/PfSynthetic.srs"]]);
              const registry = require("./native.cjs").resources().filter(r => r.url.endsWith("/PfSynthetic.srs"));
              assert.equal(registry.length, 1);
              assert.equal(registry[0].format, "binary");
            """], cwd=dst, check=True, timeout=15)


if __name__ == "__main__":
    unittest.main()
