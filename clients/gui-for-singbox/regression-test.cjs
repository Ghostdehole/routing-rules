"use strict";
// Synthetic profiles and the pinned 1.29.0 generator. No subscription files,
// listeners or GUI process. Exercise the identities behind the displayed tags.
const assert = require("node:assert/strict");
const path = require("node:path");
const { asNative, baseProfile, upgrade } = require("./native.cjs");
const { inspect, full } = require("./check-profile.cjs");

async function nativeRegressions({ adapter, initial, copy, seed, current, compactBaseline }) {
  const opts = { id: copy.id, cacheId: copy.experimental.cache_file.cache_id, seed };
  if (current) {
    const old = require(path.resolve(current, "native.cjs")).asNative(initial, opts);
    assert.equal(old.outbounds.length - initial.outbounds.length, 1161);
    assert.deepEqual(upgrade(old, seed), copy);
    assert.deepEqual(upgrade(require(path.resolve(current, "native.cjs")).asNative(initial,
      { ...opts, seed: null }), seed), copy);
  }
  if (compactBaseline) {
    const old = require(path.resolve(compactBaseline, "native.cjs")).asNative(initial, opts);
    assert.equal(old.outbounds.length - initial.outbounds.length, 95);
    assert.deepEqual(asNative(baseProfile(old), opts), copy);
    for (const change of [
      p => p.outbounds.at(-1).outbounds.push({ type: "Subscription", id: "other", tag: "other" }),
      p => p.outbounds.at(-1).exclude = "custom",
      p => p.route.rules.find(r => r.id.startsWith("ID_rr")).enable = false,
      p => p.dns.rules.find(r => r.id.startsWith("ID_rr")).server = "custom",
      p => p.route.rule_set[0].update_interval = "7d",
      p => p.outbounds.splice(-2, 2, ...p.outbounds.slice(-2).reverse())
    ]) {
      const test = structuredClone(old);
      change(test);
      assert.throws(() => baseProfile(test), /原生/);
    }
  }
  for (const [tag, i] of [["Category-Ads", 3], ["GeoIP-CN", 2]]) {
    const subject = structuredClone(initial);
    const custom = structuredClone(subject.outbounds[i]);
    custom.id = custom.tag = "custom";
    custom.outbounds.push({ type: "Built-in", id: subject.outbounds[0].id, tag: subject.outbounds[0].tag });
    subject.outbounds.push(custom);
    subject.route.rules.find(r => r.payload === tag).outbound = custom.id;
    assert.throws(() => asNative(subject, opts), /自定义的旧规则/);
    const edited = structuredClone(initial);
    edited.outbounds[i].outbounds.push(...custom.outbounds.slice(-1));
    assert.throws(() => asNative(edited, opts), /自定义的旧规则/);
    const customRule = structuredClone(initial);
    customRule.route.rules.find(r => r.payload === tag).strategy = "prefer_ipv4";
    assert.throws(() => asNative(customRule, opts), /自定义的旧规则/);
    const moved = structuredClone(initial);
    const list = moved.route.rules;
    list.push(...list.splice(list.findIndex(r => r.payload === tag), 1));
    assert.throws(() => asNative(moved, opts), /自定义的旧规则/);
  }
  for (const change of [
    p => p.dns.final = "Local-DNS",
    p => delete p.dns.final,
    p => p.dns.servers.find(s => s.tag === "Remote-DNS").detour = p.outbounds[2].id,
    p => p.dns.servers.find(s => s.tag === "Remote-DNS").type = "local"
  ]) {
    const bad = structuredClone(initial);
    change(bad);
    assert.throws(() => asNative(bad, opts), /最终 DNS/);
  }
  const { generateConfig, fresh, data, createTextMatcher } = adapter;
  const generate = p => generateConfig(p, { enablePluginProcessing: false });
  const badDNS = structuredClone(copy);
  badDNS.dns.final = "Local-DNS";
  data.set("demo", [{ type: "socks", tag: "demo", server: "127.0.0.1", server_port: 1090 }]);
  await assert.rejects(generate(badDNS), /最终 DNS/);
  const verified = await generate(copy);
  const rejectExport = (change, reason) => {
    const config = structuredClone(verified);
    change(config);
    assert.throws(() => inspect(config, 1, full, seed), reason);
  };
  for (const section of ["route", "dns"]) {
    for (const offset of [0, 1]) {
      const draft = structuredClone(initial);
      const rows = draft[section].rules;
      const inverted = { ...rows.find(r => r.payload === "direct"), id: "inverted", invert: true };
      rows.splice(rows.findIndex(r => r.type === "InsertionPoint") + offset, 0, inverted);
      assert.throws(() => asNative(draft, opts), /反选/);
      if (offset) {
        Object.assign(inverted, { type: "inline", payload: '{"clash_mode":"direct","invert":true}', invert: false });
        assert.throws(() => asNative(draft, opts), /反选/);
      }
    }
    rejectExport(c => {
      const rows = c[section].rules;
      rows.unshift({ ...rows.find(r => r.clash_mode === "direct"), invert: true });
    }, /平台规则/);
    rejectExport(c => c[section].rules = c[section].rules.filter(r => r.clash_mode !== "global"), /平台规则/);
  }
  for (const tag of [full.labels.PfGoogle, "missing", verified.outbounds[0].tag])
    rejectExport(c => c.outbounds[0].outbounds.push(tag), /循环或失效/);
  rejectExport(c => c.outbounds[1].outbounds = [], /基础出站为空/);
  rejectExport(c => c.route.rule_set.push({
    ...c.route.rule_set.find(r => r.tag === "rr.ads-cn-extra.names"), tag: "duplicate"
  }), /地址重复/);
  for (const section of ["route", "dns"])
    rejectExport(c => c[section].rules.push({ type: "logical", mode: "or", rules: [
      { rule_set: "rr.PfGoogle.names" }
    ] }), /额外的平台/);
  for (const [type, payload] of [["query_type", "A,AAAA"], ["query_type", "28"], ["clash_mode", "rule"],
                                ["inline", '{"query_type":["A"]}']]) {
    const original = structuredClone(initial);
    original.dns.rules.push({ enable: true, type, payload, action: "route", server: "Local-DNS" });
    assert.throws(() => asNative(original, opts), /绕过最终 DNS/);
  }
  const local = { action: "route", server: "Local-DNS" };
  rejectExport(c => c.dns.rules.push(local), /绕过最终 DNS/);
  rejectExport(c => c.dns.rules.push({ ...local, query_type: ["A", 28] }), /绕过最终 DNS/);
  const scoped = structuredClone(verified);
  scoped.dns.rules.push({ ...local, query_type: "A", domain: ["local.invalid"] }, { ...local, query_type: "TXT" });
  scoped.dns.rules.push({ ...local, query_type: ["A", "AAAA"], server: "Remote-DNS" }, local);
  inspect(scoped, 1, full, seed);

  const leaf = (tag, server_port) => ({ type: "socks", tag, server: "127.0.0.1", server_port });
  const sub = id => ({ type: "Subscription", id, tag: id });
  const a = sub("A"), b = sub("B");
  data.set("A", [leaf("same", 10101), leaf("filtered", 10103)]);
  data.set("B", [leaf("same", 10102), leaf("same · 同名 2", 10104)]);
  const savedGUI = globalThis.Plugins;
  const storage = Object.getOwnPropertyDescriptor(globalThis, "localStorage");
  let copyUnderTest;
  const getSubscribeById = id => ({ id, proxies: data.get(id).map(({ tag, type }, n) =>
    ({ tag, type, id: "node-" + n })) });
  try {
    Object.defineProperty(globalThis, "localStorage", { configurable: true, value: { getItem: () => null } });
    globalThis.Plugins = {
      createTextMatcher, useSubscribesStore: () => ({ getSubscribeById }),
      useProfilesStore: () => ({ currentProfile: copyUnderTest, profiles: [copyUnderTest] })
    };
    const cases = [
      [[a, b], [b], [10102, 10104]],
      [[a], [b], [10102, 10104]],
      [[a, b], [b, a], [10102, 10104, 10101]],
      [[b, a], [a], [10101]],
      [[a, b], [{ type: "B", id: "node-0", tag: "same" }], [10102]]
    ];
    for (const [select, speed, expected] of cases) {
      const p = fresh();
      p.outbounds[0].outbounds.push(...select);
      p.outbounds[1].outbounds.push(...speed);
      p.outbounds[0].exclude = p.outbounds[1].exclude = "^filtered$";
      copyUnderTest = asNative(p, opts);
      const g = await generate(copyUnderTest);
      inspect(g, 3, full, seed);
      const byTag = new Map(g.outbounds.map(o => [o.tag, o]));
      const ports = group => byTag.get(group).outbounds.map(name => byTag.get(name).server_port).filter(Boolean);
      assert.deepEqual(ports(p.outbounds[1].tag), expected);
      assert.deepEqual(ports(full.labels.PfGoogle).sort(), [10101, 10102, 10104]);
      assert.equal(byTag.get("same · 同名 2").server_port, 10104);
      assert(byTag.has("same · 同名 3"));
    }
    const updated = fresh();
    updated.outbounds[0].outbounds.push(a, b);
    updated.outbounds[1].outbounds.push(b);
    copyUnderTest = asNative(updated, opts);
    data.get("B")[0].tag = "renamed";
    const renamed = await generate(copyUnderTest);
    assert.equal(renamed.outbounds[1].outbounds[0], "renamed");
    assert.equal(renamed.outbounds.find(o => o.tag === "renamed").server_port, 10102);
    data.get("B")[0].tag = "same";
    globalThis.Plugins.useSubscribesStore = () => ({ getSubscribeById: id => {
      const item = getSubscribeById(id);
      item.proxies[0].tag = "stale";
      return item;
    } });
    await assert.rejects(generate(copyUnderTest), /同名节点/);
    delete globalThis.Plugins.useSubscribesStore;
    await assert.rejects(generate(copyUnderTest), /同名节点/);
  } finally {
    if (savedGUI === undefined) delete globalThis.Plugins;
    else globalThis.Plugins = savedGUI;
    if (storage) Object.defineProperty(globalThis, "localStorage", storage);
    else delete globalThis.localStorage;
  }
  console.log("Checked subscription identity, subsets, reversed order, renames, stock bindings, DNS and migration");
}

module.exports = { nativeRegressions };
