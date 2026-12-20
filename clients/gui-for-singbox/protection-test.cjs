"use strict";
// No network. Use the exact released index, a fake clock and the GUI's
// HttpGet response shape to exercise expiry and malformed refreshes.
const assert = require("node:assert/strict");
const { protection } = require("./protection.cjs");
const { inspect } = require("./check-profile.cjs");

async function testProtection(x, profile, generate, spec, work) {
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
    const fresh = structuredClone(profile);
    fresh.script.code = spec.source;
    if (seed.counts.join(",") === "9,1,6,1") {
      const off = await generate(fresh);
      const state = inspect(off, 37, spec, null);
      assert(!state.balanced && !state.phishing);
      globalThis.Plugins = result(x);
      const loaded = await generate(fresh);
      assert.deepEqual(inspect(loaded, 37, spec, seed), inspect(await generate(profile), 37, spec, seed));
    }
  } finally {
    Date.now = clock;
    if (plugins === undefined) delete globalThis.Plugins;
    else globalThis.Plugins = plugins;
    if (storage) Object.defineProperty(globalThis, "localStorage", storage);
    else delete globalThis.localStorage;
  }
  console.log("Protection: fixed-origin refresh, malformed input, cache reuse, independent expiry and fallback verified");
}
module.exports = { testProtection };
