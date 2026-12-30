"""Replay the published three- and five-addition desktop layouts without downloading code."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from edition import HERE, stage, table


# Only public data from desktop.json, protection-seed.json and the table positions.
# The generator is reconstructed from the reviewed local 1,161-selector baseline.
# The signed-off normalized full.source hashes are independent of the installer.
PUBLISHED = {
    122: {
        "release": "rules-202612290344-f772ea8ce857",
        "digest": "efeec1708b85d0af2c9b2ce44948f52c6a8d7306b280189074eaaa2e6c4aa53f",
        "before": [
            ("PfMediascopeRu", "mediascope-ru", "PfMedium"),
            ("PfV2ex", "v2ex", "PfUber"),
            ("PfYadro", "yadro", "PfWistia"),
        ],
        "seed": {
            "tag": "extensions-202612290344-f772ea8ce857-3740e0f5f5cd73cf",
            "counts": [9, 1, 7, 1],
            "windows": [["2026-12-29T07:42:00Z", "2027-01-01T07:42:00Z"],
                        ["2026-12-29T04:41:05Z", "2026-12-31T04:41:05Z"]],
        },
    },
    126: {
        "release": "rules-202612300323-31b9b34a5bbf",
        "digest": "669d7e2c7ea5a555458be66dee170980c29caa2dc70a9f9cb1342f057201dfe0",
        "before": [
            ("PfMediascopeRu", "mediascope-ru", "PfMedium"),
            ("PfSuno", "suno", "PfSurflite"),
            ("PfYadro", "yadro", "PfYcombinator"),
            ("PfV2ex", "v2ex", "PfUber"),
            ("PfRoborock", "roborock", "PfPixiv"),
        ],
        "seed": {
            "tag": "extensions-202612300323-31b9b34a5bbf-39958468b5f16675",
            "counts": [9, 1, 7, 1],
            "windows": [["2026-12-30T02:54:00Z", "2027-01-02T02:54:00Z"],
                        ["2026-12-30T00:50:55Z", "2027-01-01T00:50:55Z"]],
        },
    },
}


def _historical(root, number):
    spec = PUBLISHED[number]
    source = (HERE / "on-generate.js").read_text(encoding="utf-8")
    rows = [dict(id=row[0], label=row[1]) for row in json.loads(table(source, "catalog"))]
    for key, label, successor in spec["before"]:
        position = [r["id"] for r in rows].index(successor)
        rows.insert(position, dict(id=key, label=label, domains=["geosite:" + label], ips=[],
                                   aliases=[], position="before_proxyfront", outbound="inherit"))
    # In both editions Twitter follows Dropbox and Steam precedes GoogleGemini.
    names = ("PfBlizzard", "PfDropbox", "PfTwitter", "PfSteam", "PfGoogleGemini")
    policy = [dict(id=k, outbound="default", rank=i) for i, k in enumerate(names, 1)]
    directory = [dict(row, rank=i) for i, row in enumerate(rows, 100)]
    dest, added = stage(root / str(number), policy, directory)
    if dest.parent != root or list(added.items()) != [(k, name) for k, name, _ in spec["before"]]:
        raise ValueError(f"Unexpected daily additions for {spec['release']}")
    # Use the published fallback seed, even when that old protection period has ended.
    (dest / "protection-seed.json").write_text(json.dumps(spec["seed"]), encoding="utf-8")
    return dest


_REPLAY = r"""
"use strict";
const assert = require("node:assert/strict");
const { createHash } = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");
const { isDeepStrictEqual } = require("node:util");
const same = (a, b, why) => assert.ok(isDeepStrictEqual(a, b), why);
const [first, second, staged, drafts, index, details] = process.argv.slice(1);
const expected = JSON.parse(details);
const normalize = s => s.replaceAll("\r\n", "\n").trimEnd();
const hash = s => createHash("sha256").update(normalize(s)).digest("hex");
function load(dir, number) {
  const { full } = require(path.join(dir, "check-profile.cjs"));
  const digest = hash(full.source);
  if (number) {
    assert.equal(digest, expected[number].digest, expected[number].release);
    assert.equal(Object.keys(full.labels).length, 1161 + expected[number].before.length);
  }
  const seed = JSON.parse(fs.readFileSync(path.join(dir, "protection-seed.json"), "utf8"));
  return { full, digest, seed, native: require(path.join(dir, "native.cjs")) };
}
const old = load(first, 122), current = load(second, 126);
const sub = { type: "Subscription", id: "fixture-sub", tag: "fixture-sub" };
const base = {
  id: "base", name: "base", script: {code: ""},
  experimental: {clash_api: {external_controller: "127.0.0.1:1"},
    cache_file: {enabled: true, cache_id: "base-cache"}},
  outbounds: [
    {id: "select", tag: "select", type: "selector", outbounds: [sub]},
    {id: "local", tag: "local", type: "selector",
      outbounds: [{type: "Built-in", id: "direct", tag: "direct"}]}
  ],
  route: {rules: [], rule_set: []},
  dns: {rules: [], final: "Remote-DNS", servers: [
    {id: "Local-DNS", tag: "Local-DNS", type: "local"},
    {id: "Remote-DNS", tag: "Remote-DNS", type: "tls", server: "192.0.2.1", detour: "select"}
  ]}
};
for (const block of [base.route, base.dns]) {
  for (const payload of ["direct", "global"])
    block.rules.push({type: "clash_mode", enable: true, payload, action: "route", outbound: "local"});
  block.rules.push({type: "InsertionPoint"});
}
const opts = {id: "published-id", cacheId: "published-cache", name: "published fixture"};
const fresh = model => model.native.asNative(base, {...opts, seed: model.seed});
const result = {published: [old.digest, current.digest], checks: [], rejected: 0, audits: 0};
function flip(rows, a, b) {
  assert.ok(a >= 0 && b >= 0 && a !== b);
  [rows[a], rows[b]] = [rows[b], rows[a]];
}
function checkEdits(profile, target) {
  const edits = [
    p => { p.script.code += "\n// custom"; },
    p => { p.script.code = p.script.code.replace("split/PfWechat.names.srs", "changed.srs"); },
    p => { p.outbounds.at(-1).outbounds.find(x => x.type === "Subscription").id = "another"; },
    p => { p.route.rule_set[0].url += "?changed"; },
    p => { p.route.rules.find(r => r.type === "rule_set").outbound = "other"; },
    p => { p.dns.rules.find(r => r.type === "rule_set").server = "other"; },
    p => flip(p.outbounds, p.outbounds.length - 1, p.outbounds.length - 2),
    ...["route", "dns"].map(key => p => {
      const rows = p[key].rules;
      const i = rows.findIndex(r => r.type === "rule_set");
      flip(rows, i, i + 1);
    })
  ];
  for (const edit of edits) {
    const edited = structuredClone(profile);
    edit(edited);
    assert.ok(!isDeepStrictEqual(edited, profile));
    const snapshot = structuredClone(edited);
    assert.throws(() => target.native.upgrade(edited, target.seed), /无法识别|出站|规则|远程文件|绑定|优先级/);
    same(edited, snapshot, "rejected upgrade mutated the input");
    result.rejected++;
  }
}
function migrate(name, original, target) {
  const snapshot = structuredClone(original);
  const actual = target.native.upgrade(original, target.seed);
  same(original, snapshot, "upgrade mutated the input");
  const installed = fresh(target);
  const retained = new Set(original.outbounds.map(o => o.id));
  same(actual.outbounds.filter(o => retained.has(o.id)), original.outbounds, "old selector order or contents");
  same(actual.experimental, original.experimental, "cache settings");
  same(actual.route.rules, installed.route.rules, "route order and bindings");
  same(actual.dns, installed.dns, "DNS order");
  // A historical profile and a fresh install may differ only in this pair's display order.
  const labels = target.full.labels;
  const ids = Object.keys(labels);
  const y = "PfYadro", v = "PfV2ex";
  const pos = (p, id) => p.outbounds.findIndex(o => o.tag === labels[id]);
  for (const key of [v, y]) assert.ok(pos(original, key) >= 0 && pos(installed, key) >= 0);
  const swapped = (pos(original, v) < pos(original, y)) !== (pos(installed, v) < pos(installed, y));
  if (swapped) {
    flip(installed.outbounds, pos(installed, v), pos(installed, y));
    const files = installed.route.rule_set;
    const row = key => files.findIndex(r => r.tag === "rr." + key + ".names");
    flip(files, row(v), row(y));
    flip(ids, ids.indexOf(v), ids.indexOf(y));
    const ordered = Object.fromEntries(ids.map(id => [id, labels[id]]));
    const line = value => "  const labels = " + JSON.stringify(value) + ";";
    installed.script.code = installed.script.code.replace(line(labels), () => line(ordered));
  }
  same(actual, installed, "unexpected change beyond daily label display order");
  same(target.native.upgrade(actual, target.seed), actual, "repeated upgrade");
  const windows = structuredClone(original);
  windows.script.code = normalize(windows.script.code).replaceAll("\n", "\r\n") + "\r\n";
  same(target.native.upgrade(windows, target.seed), actual, "CRLF migration");
  checkEdits(original, target);
  result.checks.push({name, retained: retained.size - base.outbounds.length,
    selectors: actual.outbounds.length - base.outbounds.length, swapped});
  return actual;
}

function checkDraft(label, origin, profile, target, indexFile) {
  // Only called by the desktop job, after npm ci. Input and output are synthetic.
  const yaml = require("yaml");
  const source = path.resolve(label + "-input"), output = path.resolve(label + "-output");
  fs.mkdirSync(source);
  const write = (name, value) => fs.writeFileSync(path.join(source, name + ".yaml"),
    yaml.stringify(value, {aliasDuplicateObjects: false, lineWidth: 0}), {flag: "wx"});
  write("profiles", [base, profile]);
  write("rulesets", origin.native.resources(origin.seed));
  const read = (directory, name) => yaml.parse(fs.readFileSync(path.join(directory, name + ".yaml"), "utf8"));
  const info = target.native.prepare(source, output, "2", {upgrade: true, index: indexFile || undefined});
  assert.equal(info.userSettingsChanged, false);
  assert.equal(info.profiles, 2);
  const seed = indexFile ? target.native.indexSeed(indexFile) : origin.seed;
  if (indexFile) same(seed, target.seed, "staged protection index");
  same(read(source, "profiles"), [base, profile], "source profiles changed");
  const expected = target.native.upgrade(profile, seed);
  same(read(output, "profiles"), [base, expected], "draft changed unrelated fields");
  const audit = target.native.audit(output);
  assert.equal(audit.platforms, Object.keys(target.full.labels).length);
  assert.equal(audit.downloaded, 0);
  assert.equal(audit.registered, target.native.resources(seed).length);
  assert.equal(audit.missing, audit.registered);
  result.audits++;
}
const a = fresh(old), b = fresh(current);
const via = migrate("122-126", a, current);
assert.equal(result.checks[0].swapped, true);
same(migrate("126-126", b, current), b, "published current template");
same(migrate("122-126-126", via, current), via, "upgraded display order");
if (drafts === "yes") {
  checkDraft("122-126", old, a, current);
  checkDraft("126-126", current, b, current);
}
if (staged) {
  const target = load(staged);
  result.staged = target.digest;
  for (const [name, source, previous] of [["122", old, a], ["126", current, b], ["via", current, via]]) {
    migrate(name + "-staged", previous, target);
    if (drafts === "yes") checkDraft(name + "-staged", source, previous, target, index);
  }
}
console.log(JSON.stringify(result));
"""


def verify_published_migrations(target=None, *, drafts=False, index=None):
    """Check the two signed-off layouts, optionally against a trusted local stage.

    The unittest path is dependency-free. The GUI job can also exercise YAML
    prepare/audit after npm ci, passing the same staged protection index.
    """
    if target is not None:
        target = Path(target).resolve()
        # Staging updates tables and the seed. Never load a downloaded installer.
        for name in ("native.cjs", "check-profile.cjs", "full.cjs", "protection.cjs"):
            if (target / name).read_bytes() != (HERE / name).read_bytes():
                raise ValueError(f"Untrusted staged generator {name}")
    if index is not None and not (target and drafts):
        raise ValueError("A protection index requires the staged draft check")
    env = os.environ.copy()
    if drafts:
        env["NODE_PATH"] = os.pathsep.join(filter(None, (str(HERE / "node_modules"), env.get("NODE_PATH"))))
    with tempfile.TemporaryDirectory(prefix="desktop-migrations-") as temp:
        root = Path(temp).resolve()
        first = _historical(root, 122)
        second = _historical(root, 126)
        args = ["node", "-e", _REPLAY, str(first), str(second), str(target or ""),
                "yes" if drafts else "no", str(Path(index).resolve()) if index else "", json.dumps(PUBLISHED)]
        return json.loads(subprocess.check_output(args, cwd=root, env=env, timeout=100 if drafts else 40))


class PublishedMigrations(unittest.TestCase):
    def test_published_desktop_migrations(self):
        report = verify_published_migrations()
        self.assertEqual([c["retained"] for c in report["checks"]], [1164, 1166, 1166])
        self.assertEqual([c["swapped"] for c in report["checks"]], [True, False, True])
        self.assertEqual(report["rejected"], 27)

    def test_next_release_moves_daily_slots_and_adds_services(self):
        # Render a different priority list, not just a different install seed.
        # The library and selectors follow display order. Route and DNS still
        # follow this edition's policy and never use display order as priority.
        source = (HERE / "on-generate.js").read_text(encoding="utf-8")
        rows = [dict(id=r[0], label=r[1]) for r in json.loads(table(source, "catalog"))]
        for key, label, _ in reversed(PUBLISHED[126]["before"] + [
                ("PfNewA", "new-a", None), ("PfNewB", "new-b", None)]):
            rows.append(dict(id=key, label=label, domains=["geosite:" + label], ips=[], aliases=[],
                             position="before_proxyfront", outbound="inherit"))
        with tempfile.TemporaryDirectory() as temp:
            target, _ = stage(Path(temp) / "future", [], [dict(r, rank=i) for i, r in enumerate(rows, 1)])
            display = json.loads((target / "families.json").read_bytes())["新增平台"]
            self.assertEqual(list(display), [k for k, _, _ in PUBLISHED[126]["before"]] + ["PfNewA", "PfNewB"])
            actual = json.loads(table((target / "on-generate.js").read_text(encoding="utf-8"), "catalog"))
            self.assertEqual([r[0] for r in actual[-7:]], list(reversed(display)))
            report = verify_published_migrations(target)
            self.assertEqual([r["selectors"] for r in report["checks"][-3:]], [1168] * 3)
            self.assertEqual(report["rejected"], 54)


if __name__ == "__main__":
    unittest.main()
