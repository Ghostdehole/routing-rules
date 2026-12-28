"use strict";
// Run after installing this template's locked yaml dependency. The optional
// argument is a local release index. No GUI, network, user profile or proxy.
const assert = require("node:assert/strict");
const { createHash } = require("node:crypto");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const yaml = require("yaml");
const { asNative, audit, indexSeed, prepare, resources, mergeLibrary, upgrade: upgradeProfile } = require("./native.cjs");
const { protection } = require("./protection.cjs");
const sha = s => createHash("sha256").update(s).digest("hex");
const read = (dir, file) => yaml.parse(fs.readFileSync(path.join(dir, file + ".yaml"), "utf8"));
const write = (dir, file, value) => fs.writeFileSync(path.join(dir, file + ".yaml"), JSON.stringify(value));
const slot = n => "global-pro-" + String(n).padStart(3, "0");
const find = (items, n) => items.find(r => r.url?.endsWith("/" + slot(n) + ".srs"));

function fixtureIndex(dir, count, combined = 9, phishingCount = 1) {
  const api = protection([combined, phishingCount, count, 1]);
  const part = id => {
    const files = {};
    for (const [type, ext] of [["sing-box", ".json"], ["srs", ".srs"], ["mrs", ".domain.mrs"]]) {
      files[type] = { path: (type === "mrs" ? "mrs/" : "sing-box/") + id + ext, bytes: 8, sha256: sha(id + ext) };
    }
    return { id, part: "names", count: 1, files };
  };
  const groups = { "global-pro-plus": {} };
  for (const name of api.groups) {
    const shards = api.library.filter(([id]) => id.startsWith(name + "-")).map(([id]) => part(id));
    groups[name] = { family: "filter", enabled: false, part: "names", policy: "reject",
      count: shards.length, srs_bytes: shards.length * 8, shards };
  }
  const combo = groups["balanced-combined"], phishing = groups["phishing-active"];
  combo.ad_guards = api.guards.map(part);
  combo.ad_guard_for = ["balanced-combined", "cn-app-lite", "global-pro", "global-pro-plus"];
  combo.validity = { source_utc: "2026-01-01T00:00:00Z", expires_utc: "2026-01-04T00:00:00Z",
    timestamp_basis: "upstream_last_modified", on_expiry: ["global-pro", "cn-app-lite"] };
  phishing.source = "pd/dns/content_active.txt";
  phishing.validity = { source_utc: "2026-01-01T00:00:00Z", expires_utc: "2026-01-03T00:00:00Z",
    timestamp_basis: "last_file_commit", on_expiry: [] };
  const revision = "202601010000-0123456789ab";
  const body = { schema: 1, scope: "sidecar", enabled: false, adg_filter_bytes: 0, shard_limit_bytes: 3145728,
    core: { canonical_tag: "rules-" + revision, client_checksums_sha256: sha("") }, groups };
  const tag = "extensions-" + revision + "-" + sha(JSON.stringify(body)).slice(0, 16);
  const pinned = "https://raw.githubusercontent.com/Ghostdehole/routing-rules/" + tag + "/";
  const file = path.join(dir, "index-" + [combined, phishingCount, count].join("-") + ".json");
  fs.writeFileSync(file, JSON.stringify({ tag, download: "extensions", pinned, ...body }));
  return file;
}

function run(root) {
  const supplied = process.argv[2];
  const six = supplied && indexSeed(supplied).counts.join() === "9,1,6,1" ? supplied : fixtureIndex(root, 6);
  const seven = fixtureIndex(root, 7), seed6 = indexSeed(six), seed7 = indexSeed(seven);
  const local = resources(seed6), prior = resources(seed7);
  assert.throws(() => mergeLibrary([local[0], local[0]], seed6), /重复/);
  assert.throws(() => mergeLibrary([...local, { id: "shadow", path:
    ".\\DATA\\rulesets\\unused\\..\\" + path.basename(local[0].path) }], seed6), /重复/);
  const marker = { type: "InsertionPoint" };
  const modes = ["direct", "global"].map(payload => ({ payload, type: "clash_mode", action: "route",
    enable: true, outbound: payload === "direct" ? "d" : "proxy" }));
  const original = { id: "base", name: "base", script: { code: "const onGenerate = async (config) => { return config }" },
    experimental: { clash_api: { external_controller: "fixture" }, cache_file: { enabled: true, cache_id: "base" } },
    dns: { final: "remote", rules: [...modes, marker], servers: [{ id: "local", tag: "Local-DNS" },
      { id: "remote", tag: "Remote-DNS", type: "https", server: "example.invalid", detour: "proxy" }] },
    route: { rule_set: [], rules: [...modes, marker] },
    outbounds: [{ id: "proxy", tag: "P", type: "selector", outbounds: [{ type: "Subscription", id: "test" }] },
      { id: "d", tag: "D", type: "selector", outbounds: [{ type: "Built-in", id: "direct", tag: "direct" }] }] };
  const opts = { id: "fixture", cacheId: "independent" };
  const old = asNative(original, { ...opts, seed: seed7 });
  const current = asNative(original, { ...opts, seed: seed6 });
  const source = path.join(root, "source");
  fs.mkdirSync(source);
  const upgrade = (dir, name, index = six) => {
    const dest = path.join(root, name);
    return [dest, prepare(dir, dest, "2", { upgrade: true, index })];
  };
  // The previous full template embedded the two regional display names.
  // Only the exact pair is compatible. Never rename a user's library entries.
  const legacy = structuredClone(old);
  const partialName = old.script.code.replace("广告例外 · 分片 1", "广告例外 · 国内");
  legacy.script.code = partialName.replace("广告例外 · 分片 2", "广告例外 · 海外");
  assert.notEqual(partialName, old.script.code);
  assert.notEqual(legacy.script.code, partialName);
  const kept = structuredClone(prior);
  kept.find(r => r.name === "广告例外 · 分片 1").name = "广告例外 · 国内";
  kept.find(r => r.name === "广告例外 · 分片 2").name = "custom guard";
  write(source, "profiles", [original, legacy]);
  write(source, "rulesets", kept);
  assert.equal(audit(source).registered, prior.length);
  const [migrated] = upgrade(source, "legacy-guards", seven);
  assert.deepEqual(read(migrated, "profiles"), [original, old]);
  assert.deepEqual(read(migrated, "rulesets"), kept);
  assert.equal(audit(migrated).registered, prior.length);
  for (const code of [partialName, legacy.script.code + "\nthrow Error('must never run')"])
    assert.throws(() => upgradeProfile({ ...legacy, script: { ...legacy.script, code } }), /无法识别原有全量副本/);

  const retired = find(prior, 7);
  retired.updateTime = 1730000000000; // A completed binary download only changes this field.
  write(source, "profiles", [original, old]);
  write(source, "rulesets", prior);
  const cache = path.join(source, "rulesets", path.basename(retired.path));
  fs.mkdirSync(path.dirname(cache));
  fs.writeFileSync(cache, "cache sentinel");
  const [smaller, result] = upgrade(source, "smaller");
  assert.deepEqual(result.removedShards, [slot(7)]);
  assert.equal(result.libraryTotal, local.length);
  assert.deepEqual(read(smaller, "rulesets"), local);
  assert.deepEqual(read(smaller, "profiles"), [original, current]);
  assert.equal(audit(smaller).registered, local.length);
  assert.deepEqual(read(source, "rulesets"), prior);
  assert.equal(fs.readFileSync(cache, "utf8"), "cache sentinel");
  const [same, repeat] = upgrade(smaller, "same");
  assert.equal(repeat.removedShards, undefined);
  assert.deepEqual(read(same, "rulesets"), local);
  const [larger, grown] = upgrade(same, "larger", seven);
  assert.equal(grown.libraryTotal, prior.length);
  assert.deepEqual(find(read(larger, "rulesets"), 7), { ...retired, updateTime: 0 });
  assert.equal(audit(larger).registered, prior.length);
  const sums = path.join(root, "checksums");
  fs.writeFileSync(sums, "");
  assert.throws(() => audit(same, sums, seven), /防护分片不一致/);

  // A previous tool already upgraded the profile, leaving an orphan in the library.
  write(source, "profiles", [original, current]);
  assert.throws(() => audit(source), /旧防护分片.*global-pro-007/);
  const [fixed] = upgrade(source, "fixed");
  assert.deepEqual(read(fixed, "rulesets"), local);
  // A first install can't establish ownership of pre-existing rows. A second
  // pass on the resulting draft can authenticate its managed profile.
  fs.writeFileSync(path.join(source, "profiles.yaml"), yaml.stringify([original], { lineWidth: 0 }));
  const fresh = path.join(root, "new");
  const install = prepare(source, fresh, "1", { index: six });
  assert.equal(install.retainedShards[0].id, slot(7));
  const [cleaned] = upgrade(fresh, "cleaned");
  assert.equal(audit(cleaned).registered, local.length);

  const mixed = resources({ ...seed7, counts: [9, 1, 17, 1] });
  const peer = structuredClone(original);
  peer.route.rule_set = [{ type: "local", path: find(mixed, 7).id },
    { type: "remote", url: find(mixed, 8).url }];
  peer.dns.rules.push({ type: "inline", payload: JSON.stringify({ rule_set: [find(mixed, 9).id] }) });
  find(mixed, 10).name = "manual";
  find(mixed, 11).disabled = true;
  find(mixed, 12).path = "data/rulesets/other.srs"; // same managed ID, changed path
  find(mixed, 13).extra = true;
  mixed.push({ id: "alias", path: find(mixed, 14).path.toUpperCase().replaceAll("/", "\\") });
  mixed.push({ id: find(mixed, 15).id, path: "data/rulesets/different.srs" });
  const referenced = structuredClone(current);
  referenced.dns.rules.push({ type: "inline", enable: false, payload: JSON.stringify({ tag: "rrfilter." + slot(16) }) });
  write(source, "profiles", [peer, referenced]);
  write(source, "rulesets", mixed);
  const [shared, partial] = upgrade(source, "shared");
  assert.deepEqual(partial.removedShards, [slot(17)]);
  assert.deepEqual(partial.retainedShards.map(x => x.id), Array.from({ length: 10 }, (_, i) => slot(i + 7)));
  assert.deepEqual(read(shared, "rulesets"), mixed.filter(r => r !== find(mixed, 17)));
  assert.deepEqual(audit(shared).retainedShards, partial.retainedShards);
  const check = require("node:child_process").spawnSync(process.execPath,
    [path.join(__dirname, "native.cjs"), "--check", shared], { encoding: "utf8", timeout: 20000 });
  assert.equal(check.status, 0, check.stderr);
  assert.match(check.stderr, /已保留旧防护分片 global-pro-007/);
  assert(!check.stderr.includes("other.srs") && !check.stderr.includes(find(mixed, 7).id));

  for (const [name, change] of Object.entries({
    script: { script: { code: "throw Error('must never run')" } },
    partialScript: { script: { enabled: true } },
    invalidCode: { script: { code: 1 } },
    partialMixin: { mixin: { enabled: true } },
    mixin: { mixin: { config: "unknown" } }
  })) {
    write(source, "profiles", [{ ...original, ...change }, current]);
    write(source, "rulesets", prior);
    const [retained, notice] = upgrade(source, name);
    assert.match(notice.retainedShards[0].reason, /动态引用/);
    assert.deepEqual(read(retained, "rulesets"), prior);
    assert.deepEqual(audit(retained).retainedShards, notice.retainedShards);
  }

  // A two-digit shard name must not keep the similarly named single digit.
  // Keep genuine references by display name even when the ID is absent.
  const twenty = indexSeed(fixtureIndex(root, 20)), one = fixtureIndex(root, 1);
  const many = resources(twenty);
  write(source, "profiles", [original, asNative(original, { ...opts, seed: twenty })]);
  write(source, "rulesets", many);
  const [single, reduced] = upgrade(source, "single", one);
  assert.deepEqual(reduced.removedShards, Array.from({ length: 19 }, (_, i) => slot(i + 2)));
  assert.equal(reduced.retainedShards, undefined);
  assert.equal(audit(single).registered, resources(indexSeed(one)).length);
  write(source, "profiles", [{ ...original, note: find(many, 2).name }, current]);
  const [named, namedReport] = upgrade(source, "named", one);
  assert.deepEqual(namedReport.retainedShards.map(x => x.id), [slot(2)]);
  assert.deepEqual(audit(named).retainedShards, namedReport.retainedShards);

  // Both active families change size. The editor, route and DNS definitions
  // must agree with a fresh projection, even after a grow/shrink round trip.
  const changed = fixtureIndex(root, 6, 8, 2), changedSeed = indexSeed(changed);
  const narrower = asNative(original, { ...opts, seed: changedSeed });
  const [resized, activeReport] = upgrade(same, "resized", changed);
  assert.deepEqual(activeReport.removedShards, ["balanced-combined-009"]);
  assert.deepEqual(read(resized, "profiles"), [original, narrower]);
  assert.equal(audit(resized).registered, resources(changedSeed).length);
  const [restored, restoredReport] = upgrade(resized, "restored");
  assert.deepEqual(restoredReport.removedShards, ["phishing-active-002"]);
  assert.deepEqual(read(restored, "profiles"), [original, current]);
  assert.equal(audit(restored).registered, local.length);

  // A library entry cannot replace the profile-local definition. Check both
  // the live upgrade and an already broken draft, including nested payloads.
  const shard = current.route.rule_set.find(s => s.tag === "rrfilter.balanced-combined-009");
  for (const kind of ["route", "dns"]) for (const inline of [false, true]) {
    const name = kind + (inline ? "-inline" : "-gui");
    const custom = { ...current[kind].rules.find(r => r.type === "rule_set"), id: name,
      enable: true, type: inline ? "inline" : "rule_set", payload: inline ?
        JSON.stringify({ type: "logical", mode: "or", rules: [{ rule_set: [shard.tag] }] }) : shard.id };
    const withRule = profile => {
      const copy = structuredClone(profile);
      copy[kind].rules.push(custom);
      return copy;
    };
    write(source, "profiles", [original, withRule(current)]);
    write(source, "rulesets", local);
    assert.equal(audit(source).registered, local.length);
    assert.throws(() => upgrade(source, name, changed), /仍引用.*balanced-combined-009/);
    assert(!fs.existsSync(path.join(root, name)));
    write(source, "profiles", [original, withRule(narrower)]);
    write(source, "rulesets", [...resources(changedSeed), local.find(r => r.id === shard.id)]);
    assert.throws(() => audit(source), /仍引用.*balanced-combined-009/);
  }
  // A conflicting *required* ID must still fail before any draft is written.
  write(source, "profiles", [original, current]);
  write(source, "rulesets", [...local, { ...retired, path: "data/rulesets/own.srs" }]);
  assert.throws(() => upgrade(source, "conflict", seven), /修改或停用/);
  assert(!fs.existsSync(path.join(root, "conflict")));
  assert.equal(fs.readFileSync(cache, "utf8"), "cache sentinel");
  console.log("Verified protection library shrink, growth, preserved references and audit");
}

const temp = fs.realpathSync(os.tmpdir());
const root = fs.mkdtempSync(path.join(temp, "rr-library-"));
try {
  run(root);
} finally {
  assert.equal(fs.realpathSync(root), root);
  assert.equal(path.dirname(root), temp);
  assert(path.basename(root).startsWith("rr-library-"));
  fs.rmSync(root, { recursive: true, force: true });
}
