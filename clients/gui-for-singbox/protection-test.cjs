"use strict";
// No network. Use the exact released index, a fake clock and the GUI's
// HttpGet response shape to exercise expiry and malformed refreshes.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");
const { protection } = require("./protection.cjs");
const { inspect } = require("./check-profile.cjs");

function verifyCLI(profile, seed, spec, work) {
  const file = path.join(work, "test-generated.json");
  const index = path.join(work, "extensions.json");
  const run = (...args) => spawnSync(process.execPath, [path.join(__dirname, "check-profile.cjs"),
    ...args, file, "37"], { encoding: "utf8", timeout: 20000 });
  const report = inspect(profile, 37, spec, seed);
  fs.writeFileSync(file, JSON.stringify(profile));
  assert.equal(run("--index", index).status, 0);
  assert.match(run().stderr, /仅检查静态结构/);
  // An exported JSON has no shared objects between route and DNS rules.
  const altered = JSON.parse(JSON.stringify(profile));
  const prefix = report.balanced ? "rrfilter.balanced-combined-" : "rrfilter.global-pro-";
  const last = altered.route.rule_set.filter(s => s.tag.startsWith(prefix)).at(-1);
  altered.route.rule_set = altered.route.rule_set.filter(s => s !== last);
  for (const section of [altered.route, altered.dns]) {
    const guarded = section.rules.find(r => r.rules?.[0]?.rule_set?.includes(last.tag)).rules[0];
    guarded.rule_set = guarded.rule_set.filter(t => t !== last.tag);
  }
  fs.writeFileSync(file, JSON.stringify(altered));
  const missing = run("--index", index);
  assert.equal(missing.status, 1);
  assert.match(missing.stderr, /分片|防护/);
  const bad = structuredClone(profile);
  bad.dns.rules.push({ action: "route", rule_set: [last.tag], server: "Local-DNS" });
  assert.throws(() => inspect(bad, 37, spec, seed), /额外的防护/);
  const changed = structuredClone(profile);
  changed.route.rule_set.find(s => s.tag === last.tag).url = "https://example.invalid/wrong.srs";
  assert.throws(() => inspect(changed, 37, spec, seed), /防护/);
  for (const section of ["route", "dns"]) {
    const drift = structuredClone(profile);
    const list = drift[section].rules;
    const i = list.findIndex(r => r.rule_set?.[0] === "rr.ads-cn-extra.names");
    assert(i > 0 && list[i - 1].type === "logical" && list[i - 1].rules[1].invert);
    assert.equal(list[i + 1].rule_set[0], "rr.PfAdsSafe.names");
    assert.equal(list[i].action, section === "route" ? "reject" : "predefined");
    if (section === "dns") assert.equal(list[i].rcode, "NXDOMAIN");
    for (const changed of section === "route" ? [{ port: 25 }, { method: "drop" }] : [{ query_type: "AAAA" }]) {
      const narrowed = structuredClone(profile);
      Object.assign(narrowed[section].rules[i], changed);
      assert.throws(() => inspect(narrowed, 37, spec, seed), /条件/);
    }
    list.splice(i, 1);
    assert.throws(() => inspect(drift, 37, spec, seed), /防护/);
  }
  if (report.phishing) {
    for (const section of ["route", "dns"]) {
      const collision = structuredClone(profile);
      const list = collision[section].rules;
      const i = list.findIndex(r => r.rule_set?.[0]?.startsWith("rrfilter.phishing-active-"));
      assert.equal(list[i + 1].rule_set[0], "rr.PfTaboola.names");
      [list[i], list[i + 1]] = [list[i + 1], list[i]];
      assert.throws(() => inspect(collision, 37, spec, seed), /优先级/);
    }
  }
}

async function testProtection(x, profile, generate, spec, work, unseeded) {
  const shield = protection();
  const seed = shield.fromIndex(x);
  const [combo, phishing] = seed.windows.map(pair => pair.map(Date.parse));
  const active = Math.max(combo[0], phishing[0]);
  const clock = Date.now;
  const plugins = globalThis.Plugins;
  const storage = Object.getOwnPropertyDescriptor(globalThis, "localStorage");
  const cache = new Map();
  const memory = { getItem: k => cache.get(k), setItem: (k, v) => cache.set(k, v) };
  const refreshURL = "https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json";
  try {
    Object.defineProperty(globalThis, "localStorage", { configurable: true, value: memory });
    Date.now = () => active;
    const result = raw => ({ HttpGet: async (url, headers, opts) => {
      assert.equal(url, refreshURL);
      assert.deepEqual(headers, {});
      assert.deepEqual(opts, { Timeout: 5, Insecure: false, Redirect: false });
      return { status: 200, body: raw };
    } });
    assert.deepEqual(await shield.refresh(result(JSON.stringify(x)), null), seed);
    assert.equal(cache.size, 1);
    assert([...cache.values()][0].length < 650);
    const offline = { HttpGet: async () => { throw Error("offline"); } };
    assert.deepEqual(await shield.refresh(offline, null), seed);
    cache.clear();
    assert.deepEqual(await shield.refresh(result(x), null), seed);
    cache.clear();
    for (const damage of [
      y => { y.groups["phishing-active"].validity.expires_utc = "2099-01-01T00:00:00Z"; },
      y => { y.groups["balanced-combined"].shards.pop(); },
      y => { y.groups["balanced-combined"].ad_guard_for.push("phishing-active"); },
      y => { y.groups["balanced-combined"].ad_guards[0].files.srs.path = "../wrong.srs"; },
      y => { y.groups["cn-app-lite"].shards[0].files.srs.sha256 = "0".repeat(64); },
      y => { y.pinned = "https://example.invalid/"; }
    ]) {
      const edited = structuredClone(x);
      damage(edited);
      assert.equal(await shield.refresh(result(edited), null), null);
      assert.deepEqual(await shield.refresh(result(edited), seed), seed);
    }
    // Recalculate the public, unkeyed edition identifier so rejection of a
    // malformed policy cannot be attributed to a stale checksum.
    for (const damage of [
      (combo, [cn, world]) => {
        world.count = cn.count;
        for (const [format, file] of Object.entries(cn.files)) {
          world.files[format].sha256 = file.sha256;
          world.files[format].bytes = file.bytes;
        }
      },
      combo => { combo.ad_guard_for = combo.ad_guard_for.filter(k => k !== "global-pro-plus"); },
      (combo, guards, groups) => { delete groups["global-pro-plus"]; },
      combo => { combo.ad_guard_for.push("threat-mini"); },
      (combo, guards, groups) => { groups["global-pro"].ad_guard_for = combo.ad_guard_for; },
      (combo, guards, groups) => { groups["phishing-active"].ad_guards = guards; },
      (combo, guards) => { guards.reverse(); },
      (combo, guards) => { guards[0].action = "route"; },
      (combo, guards) => { delete guards[0].files.mrs; },
      (combo, guards) => { guards[1].files["sing-box"].path = "sing-box/ad-guard-cn.json"; },
      (combo, guards) => { guards[1].files.mrs.sha256 = guards[0].files.mrs.sha256; }
    ]) {
      const edited = structuredClone(x);
      const group = edited.groups["balanced-combined"];
      damage(group, group.ad_guards, edited.groups);
      const body = shield.bodyOf(JSON.stringify(edited), edited);
      const suffix = require("node:crypto").createHash("sha256").update(body).digest("hex").slice(0, 16);
      edited.tag = edited.tag.slice(0, -16) + suffix;
      edited.pinned = edited.pinned.replace(x.tag, edited.tag);
      assert.equal(shield.bodyOf(JSON.stringify(edited), edited), body);
      assert.throws(() => shield.fromIndex(edited));
      assert.deepEqual(await shield.refresh(result(edited), seed), seed);
      assert.equal(await shield.refresh(result(edited), null), null);
    }
    assert.equal(cache.size, 0);
    globalThis.Plugins = offline;
    for (const t of new Set([active, combo[1] - 1, combo[1], phishing[1] - 1, phishing[1], Math.min(combo[0], phishing[0]) - 1])) {
      Date.now = () => t;
      const config = await generate(profile);
      const info = inspect(config, 37, spec, seed, t);
      assert.equal(info.balanced, combo[0] <= t && t < combo[1]);
      assert.equal(info.phishing, phishing[0] <= t && t < phishing[1]);
      if (t === Math.max(combo[1], phishing[1])) {
        require("node:fs").writeFileSync(require("node:path").join(work, "native-expired.json"), JSON.stringify(config));
      }
    }
    Date.now = () => active;
    // Exercise the old, unseeded profile even when today's shard counts differ.
    const off = await generate(unseeded);
    const state = inspect(off, 37, spec, null);
    assert(!state.balanced && !state.phishing);
    globalThis.Plugins = result(x);
    const loaded = await generate(unseeded);
    assert.deepEqual(inspect(loaded, 37, spec, seed), inspect(await generate(profile), 37, spec, seed));
  } finally {
    Date.now = clock;
    if (plugins === undefined) delete globalThis.Plugins;
    else globalThis.Plugins = plugins;
    if (storage) Object.defineProperty(globalThis, "localStorage", storage);
    else delete globalThis.localStorage;
  }
  console.log("Protection: fixed-origin refresh, malformed input, cache reuse, independent expiry and fallback verified");
}
module.exports = { testProtection, verifyCLI };
