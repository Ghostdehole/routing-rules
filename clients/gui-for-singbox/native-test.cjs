"use strict";
// Run only with synthetic files. The upstream sources are pinned, fetched for tests
// and never included in the end-user template.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { createHash } = require("node:crypto");
const { stripTypeScriptTypes } = require("node:module");
const { spawnSync } = require("node:child_process");
const yaml = require("yaml");
const { inspect, full, compact } = require("./check-profile.cjs");
const { labels } = full;
const { expand, families } = require("./full.cjs");
const { resources, mergeLibrary, libraryText, asNative, audit, indexSeed, upgrade } = require("./native.cjs");
const { protection } = require("./protection.cjs");

const pins = {
  "constant/profile.ts": "6bcc5734b4d2bd315f2e703cf29ca95330c4055232e56153c8b4e1ac51a035f9",
  "enums/kernel.ts": "5e34e8c8e3db4692942a88a2d6ca7f008f327cd7b469076988e398341d5635a0",
  "utils/generator.ts": "6a9bf138c74bceec350a4070608dae48a543828838c63e9a5262e4b6cf76a55a"
};
const [src, work, baseline, current, compactBaseline, beforeExtra, beforeReview] = process.argv.slice(2);
function upstream(key, from) {
  const bytes = fs.readFileSync(path.join(from, path.basename(key)));
  assert.equal(createHash("sha256").update(bytes).digest("hex"), pins[key], key);
  return bytes.toString("utf8");
}

function adapter(from = src) {
  const enums = upstream("enums/kernel.ts", from);
  const p = upstream("constant/profile.ts", from);
  const g = upstream("utils/generator.ts", from);
  const code = [enums, p.slice(p.indexOf("const DefaultOutboundIds")),
    g.slice(g.indexOf("const _generateRule"), g.indexOf("export const generateConfigFile"))].join("\n");
  const js = stripTypeScriptTypes(code.replaceAll("export ", ""), { mode: "transform" });
  let seq = 0;
  const data = new Map();
  const ctx = {
    sampleID: () => "ID_" + (++seq), t: name => name,
    generateSecureKey: () => "local-fixture", DefaultTestURL: "https://example.invalid/",
    parse: yaml.parse, deepClone: structuredClone, deepAssign: Object.assign,
    createTextMatcher: (include, exclude) => value =>
      (!include || new RegExp(include).test(value)) && (!exclude || !new RegExp(exclude).test(value)),
    Branch: { Main: "main" }, useAppSettingsStore: () => ({ app: { kernel: { branch: "main" } } }),
    useSubscribesStore: () => ({ getSubscribeById: id => data.has(id) ? { path: id } : null }),
    useRulesetsStore: () => ({ getRulesetById: () => { throw Error("Unexpected local rule-set"); } }),
    ReadFile: async id => JSON.stringify(data.get(id)),
    window: { AsyncFunction: Object.getPrototypeOf(async function(){}).constructor }
  };
  const api = new Function(...Object.keys(ctx), js + `
    return { generateConfig, fresh: () => ({
      name: "基础配置", id: sampleID(), log: DefaultLog(), experimental: DefaultExperimental(),
      inbounds: DefaultInbounds(), outbounds: DefaultOutbounds(), dns: DefaultDns(), route: DefaultRoute(),
      mixin: DefaultMixin(), script: DefaultScript()
    }) };`)(...Object.values(ctx));
  return { ...api, data, createTextMatcher: ctx.createTextMatcher };
}

async function main() {
  const { generateConfig, fresh, data } = adapter();
  const platforms = Object.keys(compact.labels).length - full.protectedIds.length
    + compact.catalog.filter(([, , anchor]) => anchor !== "PfAdsSafe").length;
  const core = full.plan.filter(row => row[1] !== "protocol").length;
  const routes = full.plan.length + 2;
  const dns = full.plan.filter(row => row[1] === "names").length + 2;
  assert.equal(Object.keys(labels).length, platforms);
  assert.equal(labels.PfMrbeast, "在线视频 · MrBeast");
  assert.equal(full.controls.length, 168);
  const badFamilies = structuredClone(families);
  delete badFamilies["谷歌"].PfGoogleGmail;
  assert.throws(() => expand(compact, badFamilies), /分类缺少/);
  assert.throws(() => expand(compact, { ...families, 额外: { PfGoogle: "Google" } }), /重复/);
  assert.throws(() => expand(compact, { ...families, 额外: { PfWechat: "微信" } }), /固定/);
  const initial = fresh();
  const group = initial.outbounds[0];
  group.outbounds.push({ type: "Subscription", id: "demo", tag: "动态订阅" });
  group.exclude = "^仅提示";
  initial.outbounds[1].outbounds.push(...structuredClone(group.outbounds.slice(1)));
  initial.outbounds[1].exclude = group.exclude;
  const profile = yaml.stringify([initial], { lineWidth: 0 });
  const index = path.join(work, "extensions.json");
  const seed = indexSeed(index);
  const layer = protection(seed.counts);
  const registry = resources(seed);
  const selected = layer.ids(layer.initial).length;
  assert.equal(registry.length, core + layer.library.length);
  const cycle = structuredClone(initial);
  cycle.outbounds[0].outbounds.push({ id: cycle.outbounds.at(-1).id, type: "Built-in", tag: cycle.outbounds.at(-1).tag });
  assert.throws(() => asNative(cycle), /循环引用/);
  const wrong = structuredClone(initial);
  wrong.route.rule_set[0].type = "local";
  assert.throws(() => asNative(wrong), /二进制/);
  assert.deepEqual(require("./protection-seed.json"), seed);
  assert.deepEqual(yaml.parse(fs.readFileSync(path.join(__dirname, "rulesets.yaml"), "utf8")), registry);
  assert.deepEqual(yaml.parse(libraryText()), registry);
  assert.deepEqual(mergeLibrary(registry, seed), registry);
  assert.throws(() => mergeLibrary([{ ...registry[0], url: "https://example.invalid" }]), /停用/);
  const existing = { ...registry[0], name: "旧规则", id: "own", path: "data/rulesets/own.srs", url: "https://example.invalid/own.srs" };
  for (const field of ["id", "url", "path"]) {
    const conflict = { ...existing, [field]: registry[0][field] };
    assert.throws(() => mergeLibrary([registry[0], conflict], seed), /重复/);
  }
  const shared = structuredClone(initial);
  shared.route.rule_set.push({ ...shared.route.rule_set[0], id: "other", tag: "other", url: registry[0].url });
  assert.throws(() => asNative(shared), /重复地址/);
  const original = path.join(work, "fixture"), output = path.join(work, "draft");
  fs.mkdirSync(original);
  fs.writeFileSync(path.join(original, "profiles.yaml"), profile);
  fs.writeFileSync(path.join(original, "user.yaml"), yaml.stringify({ kernel: { profile: initial.id } }));
  fs.writeFileSync(path.join(original, "rulesets.yaml"), yaml.stringify([existing]));
  const cmd = (...args) => spawnSync(process.execPath, [path.join(__dirname, "native.cjs"), ...args], { encoding: "utf8" });
  const r = cmd("--index", index, original, output);
  assert.equal(r.status, 0, r.stderr);
  assert.notEqual(cmd(original, output).status, 0);
  assert.notEqual(cmd(original, path.join(original, "new")).status, 0);
  assert.equal(fs.readFileSync(path.join(original, "profiles.yaml"), "utf8"), profile);
  const saved = fs.readFileSync(path.join(output, "profiles.yaml"), "utf8");
  assert(saved.startsWith(profile));
  const [before, copy] = yaml.parse(saved);
  assert.deepEqual(before, initial);
  assert.notEqual(copy.id, initial.id);
  assert.notEqual(copy.experimental.cache_file.cache_id, initial.experimental.cache_file.cache_id);
  assert.deepEqual(asNative(initial, { id: copy.id, cacheId: copy.experimental.cache_file.cache_id }), copy);
  const lib = yaml.parse(fs.readFileSync(path.join(output, "rulesets.yaml"), "utf8"));
  assert.deepEqual(lib, [existing, ...registry]);
  assert.equal(cmd("--check", output).status, 0);
  assert.deepEqual(audit(output), { platforms, registered: registry.length, routeRules: routes, dnsRules: dns,
    remoteTotal: initial.route.rule_set.filter(s => s.type === "remote").length - 2 + core + selected,
    downloaded: 0, missing: registry.length, bytes: 0, sha256Verified: 0 });
  assert.deepEqual(upgrade(copy, seed), copy);
  await require("./regression-test.cjs").nativeRegressions({
    adapter: adapter(), initial, copy, seed, current, compactBaseline
  });
  const templateDigest = text => createHash("sha256").update(text.replaceAll("\r\n", "\n").trimEnd()).digest("hex");
  const fingerprints = { current: templateDigest(full.source) };
  if (beforeReview) {
    const prior = require(path.resolve(beforeReview, "native.cjs"));
    fingerprints.before_review = templateDigest(require(path.resolve(beforeReview, "check-profile.cjs")).full.source);
    const opts = { id: copy.id, cacheId: copy.experimental.cache_file.cache_id, seed };
    const old = prior.asNative(initial, opts);
    assert(old.route.rule_set.some(s => s.tag === "rr.ads-cn-extra.names"));
    assert(!old.route.rule_set.some(s => s.tag.startsWith("rr.reviewed-")));
    assert.deepEqual(upgrade(old, seed), copy);
    assert.deepEqual(upgrade(prior.asNative(initial, { ...opts, seed: null }), seed), copy);
    assert.deepEqual(mergeLibrary(prior.resources(seed), seed).map(r => r.id).sort(), registry.map(r => r.id).sort());
    for (const [original, replacement] of [
      ["rrfilter.", "wrong."], ["sing-box/PfAcer.srs", "sing-box/PfCisco.srs"],
      [labels.PfCisco, labels.PfAcer], ["const reserves = [[", "const reserves = [[0,"]
    ]) {
      const altered = structuredClone(old);
      altered.script.code = altered.script.code.replace(original, replacement);
      assert.notEqual(altered.script.code, old.script.code);
      assert.throws(() => upgrade(altered, seed), /无法识别/);
    }
  }
  if (beforeExtra) {
    const prior = require(path.resolve(beforeExtra, "native.cjs"));
    fingerprints.before_extra = templateDigest(require(path.resolve(beforeExtra, "check-profile.cjs")).full.source);
    const opts = { id: copy.id, cacheId: copy.experimental.cache_file.cache_id, seed };
    const old = prior.asNative(initial, opts);
    assert(!old.route.rule_set.some(s => s.tag === "rr.ads-cn-extra.names"));
    assert.deepEqual(upgrade(old, seed), copy);
    assert.deepEqual(upgrade(prior.asNative(initial, { ...opts, seed: null }), seed), copy);
    assert(copy.route.rule_set.some(s => s.tag === "rr.ads-cn-extra.names"));
    const altered = structuredClone(old);
    altered.script.code = altered.script.code.replace("rrfilter.", "wrong.");
    assert.throws(() => upgrade(altered, seed), /无法识别/);
  }
  if (current) fingerprints.pre_fix = templateDigest(require(path.resolve(current, "check-profile.cjs")).full.source);
  if (compactBaseline) fingerprints.compact = templateDigest(require(path.resolve(compactBaseline, "check-profile.cjs")).source);
  if (baseline) {
    // Use the real previous generator from the pinned source checkout, never a user's profile.
    const old = require(path.join(baseline, "native.cjs"));
    fingerprints.pre_mrbeast = templateDigest(require(path.resolve(baseline, "check-profile.cjs")).full.source);
    const opts = { id: copy.id, cacheId: copy.experimental.cache_file.cache_id, seed };
    const earlier = old.asNative(initial, opts);
    const retained = new Set(earlier.outbounds.map(o => o.id));
    assert(!earlier.outbounds.some(o => o.tag === labels.PfMrbeast));
    assert.deepEqual(copy.outbounds.filter(o => retained.has(o.id)), earlier.outbounds);
    assert.deepEqual(upgrade(earlier, seed), copy);
    assert.deepEqual(upgrade(old.asNative(initial, { ...opts, seed: null }), seed), copy);
    const invalid = structuredClone(earlier);
    invalid.script.code += "\n// customized";
    assert.throws(() => upgrade(invalid, seed), /无法识别/);
    const tampered = structuredClone(earlier);
    tampered.outbounds.at(-1).outbounds.pop();
    assert.throws(() => upgrade(tampered, seed), /出站缺失/);
    const prior = path.join(work, "prior"), updated = path.join(work, "updated");
    fs.mkdirSync(prior);
    fs.writeFileSync(path.join(prior, "profiles.yaml"), yaml.stringify([initial, earlier], { lineWidth: 0 }));
    fs.writeFileSync(path.join(prior, "rulesets.yaml"), old.libraryText());
    const migrated = cmd("--upgrade", "--index", index, prior, updated, "2");
    assert.equal(migrated.status, 0, migrated.stderr);
    assert.equal(cmd("--check", updated).status, 0);
    assert.deepEqual(yaml.parse(fs.readFileSync(path.join(updated, "profiles.yaml"), "utf8")), [initial, copy]);
    console.log("Verified upgrade from", retained.size - initial.outbounds.length, "to", platforms,
      "selectors, existing groups, subscription references, profile and cache IDs retained");
  }
  const mutated = structuredClone(copy);
  mutated.route.rules.find(r => r.payload === copy.route.rule_set[0].id).enable = false;
  assert.throws(() => upgrade(mutated, seed), /路由绑定/);
  const edited = structuredClone(initial);
  edited.route.rule_set.find(r => r.tag === "Category-Ads").url = "https://example.invalid/test.srs";
  assert.throws(() => asNative(edited), /自定义的旧规则/);
  const again = path.join(work, "upgraded");
  assert.equal(cmd("--upgrade", "--index", index, output, again, "2").status, 0);
  assert.deepEqual(yaml.parse(fs.readFileSync(path.join(again, "profiles.yaml"), "utf8")), [initial, copy]);
  const indexPath = path.join(output, "rulesets.yaml");
  const indexBefore = fs.readFileSync(indexPath);
  fs.writeFileSync(indexPath, yaml.stringify(lib.slice(1, -1)));
  assert.throws(() => audit(output), /规则库缺项/);
  fs.writeFileSync(indexPath, indexBefore);
  const missingDNS = structuredClone(copy);
  missingDNS.dns.rules.splice(missingDNS.dns.rules.findIndex(r => r.payload ===
    missingDNS.route.rule_set.find(s => s.tag === "rr.PfYoutube.names").id), 1);
  fs.writeFileSync(path.join(output, "profiles.yaml"), yaml.stringify([before, missingDNS]));
  assert.throws(() => audit(output), /DNS 绑定/);
  fs.writeFileSync(path.join(output, "profiles.yaml"), saved);
  const noSums = path.join(work, "test-sums");
  fs.writeFileSync(noSums, "");
  assert.throws(() => audit(output, noSums), /尚未下载/);
  const folder = path.join(output, "rulesets");
  fs.mkdirSync(folder);
  const invalid = path.join(folder, path.basename(registry[0].path));
  fs.writeFileSync(invalid, "<html>download failed</html>");
  assert.throws(() => audit(output), /SRS 标头/);
  fs.writeFileSync(invalid, "SRS!corrupted");
  assert.throws(() => audit(output, noSums), /批次不一致/);
  fs.unlinkSync(invalid);
  assert.throws(() => asNative(copy), /重复导入/);
  assert.equal(copy.outbounds.length - before.outbounds.length, platforms);
  assert.equal(copy.route.rules.length - before.route.rules.length, routes - 2);
  assert.equal(copy.dns.rules.length - before.dns.rules.length, dns);
  for (const r of registry) {
    const set = copy.route.rule_set.find(s => s.id === r.id);
    if (r.path.includes("/rrfilter.")) {
      if (!set) assert.match(r.path, /rrfilter\.(global-pro|cn-app-lite)-/);
      else for (const rows of [copy.route.rules, copy.dns.rules])
        assert(rows.some(rule => rule.type === "inline" && rule.enable && rule.payload.includes(set.tag)));
      continue;
    }
    assert(set.type === "remote" && set.format === "binary" && set.url === r.url && set.update_interval === "1d");
    assert(copy.route.rules.some(rule => rule.type === "rule_set" && rule.enable && rule.payload === set.id));
    assert.equal(copy.dns.rules.some(rule => rule.type === "rule_set" && rule.enable && rule.payload === set.id),
      set.tag.endsWith(".names"));
  }
  assert.equal(copy.route.rule_set.length, initial.route.rule_set.length - 2 + core + selected);
  const generate = (p, scripts = true) => generateConfig(p, { enablePluginProcessing: false, enableScriptProcessing: scripts });
  const baseTags = [...initial.outbounds.map(o => o.tag), "direct", "block"];
  for (const n of [1, 4, 37, 71]) {
    const members = Array.from({ length: n }, (_, i) =>
      ({ type: "socks", tag: "候选 " + i, server: "127.0.0.1", server_port: 1080 + i }));
    data.set("demo", [...members, { ...members[0], tag: "仅提示" }]);
    const start = performance.now();
    const raw = await generate(copy, false);
    for (const tag of Object.values(labels)) {
      const s = raw.outbounds.find(o => o.tag === tag);
      assert.equal(s.type, "selector");
      assert.deepEqual(new Set(s.outbounds.slice(0, baseTags.length)), new Set(baseTags));
      assert.deepEqual(s.outbounds.slice(baseTags.length), members.map(m => m.tag));
    }
    const generated = await generate(copy);
    console.log("native", n, "nodes, GUI generator with + without script (ms)", Math.round(performance.now() - start));
    const report = inspect(generated, n, full, seed);
    assert.equal(report.nodesPerPlatform, n);
    assert(!generated.route.rule_set.some(s => ["GeoIP-CN", "Category-Ads"].includes(s.tag)));
    const names = new Set(Object.values(labels));
    assert.equal(generated.outbounds.filter(o => names.has(o.tag)).length, platforms);
    assert(!full.protectedIds.some(id => labels[id]));
    if (n === 37) {
      const { testProtection, verifyCLI } = require("./protection-test.cjs");
      verifyCLI(generated, seed, full, work);
      await testProtection(JSON.parse(fs.readFileSync(index)), copy, generate, full, work, asNative(initial, { seed: null }));
      const manual = await require("./regional-test.cjs").exerciseRegional(
        full, generated, copy, () => generate(copy), "候选 2", initial.outbounds[1].tag);
      if (manual) fs.writeFileSync(path.join(work, "native-manual.json"), JSON.stringify(manual));
      const broken = structuredClone(generated);
      broken.dns.rules.find(r => r.type === "logical").rules[1].invert = false;
      assert.throws(() => inspect(broken, n, full, seed), /例外/);
      const dnsCopy = structuredClone(generated);
      dnsCopy.route.rules.find(r => r.rule_set?.[0] === "rr.dns-public-cn.names").outbound = group.tag;
      assert.throws(() => inspect(dnsCopy, n, full, seed), /基础策略/);
      const badCopy = structuredClone(generated);
      badCopy.route.rules.find(r => r.outbound === labels.PfGoogleGmail).outbound = labels.PfGoogle;
      assert.throws(() => inspect(badCopy, n, full), /绑定/);
      fs.writeFileSync(path.join(work, "native-labels.json"), JSON.stringify(labels));
      fs.writeFileSync(path.join(work, "native-plan.json"), JSON.stringify(full.plan));
    }
    for (const name of ["log", "inbounds", "experimental", "http_clients"])
      assert.deepEqual(generated[name], raw[name]);
    if (n === 37) fs.writeFileSync(path.join(work, "native.json"), JSON.stringify(generated));
  }
  const bad = async (change, rx) => {
    const broken = structuredClone(copy);
    change(broken);
    await assert.rejects(generate(broken), e => rx.test(String(e)));
  };
  await bad(p => p.route.rule_set.shift(), /远程规则集/);
  await bad(p => p.route.rule_set.splice(p.route.rule_set.findIndex(s => s.tag === "rrfilter.ad-guard-world"), 1), /防护清单/);
  await bad(p => p.route.rules.find(r => r.outbound === copy.outbounds.at(-1).id).outbound = group.id, /绑定/);
  const youtube = copy.route.rule_set.find(r => r.tag === "rr.PfYoutube.names");
  await bad(p => p.dns.rules.find(r => r.payload === youtube.id).enable = false, /匹配顺序/);
  const pref = { revision: 1, choices: {
    PfGoogleGmail: { revision: 1, kind: "node", node: "候选 2" },
    PfMrbeast: { revision: 1, kind: "node", node: "候选 3" },
    PfGoogleDrive: { revision: 1, kind: "group", node: initial.outbounds[1].tag },
    PfAppleMusic: { revision: 1, kind: "group", node: initial.outbounds[4].tag },
    PfYoutubeMusic: { revision: 1, kind: "direct" },
    PfSteamDownloadCn: { revision: 1, kind: "default" }, PfNetflix: { revision: 1, kind: "reject" },
    PfDropbox: { revision: 1, kind: "off" }, PfOptQihooBrowser: { revision: 1, kind: "reject" }
  } };
  globalThis.Plugins = { useProfilesStore: () => ({ profiles: [initial, copy], currentProfile: copy }) };
  Object.defineProperty(globalThis, "localStorage", { configurable: true, value: { getItem: () => JSON.stringify(pref) } });
  const custom = await generate(copy);
  const rule = id => custom.route.rules.find(r => r.rule_set?.[0] === "rr." + id + ".names");
  const server = id => custom.dns.rules.find(r => r.rule_set?.[0] === "rr." + id + ".names");
  assert.equal(custom.outbounds.find(o => o.tag === rule("PfGoogleGmail").outbound).default, "候选 2");
  assert.equal(rule("PfMrbeast").outbound, labels.PfMrbeast + " 〔1〕");
  assert.equal(custom.outbounds.find(o => o.tag === rule("PfYoutube").outbound).default, group.tag);
  for (const [name, target, resolver] of [
    ["PfMrbeast", "候选 3", "Remote-DNS"],
    ["PfGoogleDrive", initial.outbounds[1].tag, "Remote-DNS"],
    ["PfAppleMusic", initial.outbounds[4].tag, "Remote-DNS"],
    ["PfYoutubeMusic", "direct", "Local-DNS"],
    ["PfNetflix", "block", undefined]
  ]) {
    const selector = custom.outbounds.find(o => o.tag === rule(name).outbound);
    assert.equal(selector.default, target);
    assert.deepEqual(new Set(selector.outbounds), new Set([...baseTags,
      ...Array.from({ length: 71 }, (_, i) => "候选 " + i)]));
    assert.equal(server(name).server, resolver);
  }
  assert.equal(server("PfSteamDownloadCn").server, "Remote-DNS");
  assert.equal(server("PfNetflix").rcode, "NXDOMAIN");
  assert.equal(rule("PfDropbox"), undefined);
  assert.equal(rule("PfOptQihooBrowser").action, "reject");
  pref.choices.PfIeee = { revision: 1, kind: "off" };
  pref.choices.PfAdsSafe = { revision: 1, kind: "off" };
  pref.choices.PfTaboola = { revision: 1, kind: "direct" };
  const skip = await generate(copy);
  const present = id => r => r.rule_set?.includes("rr." + id + ".names");
  for (const rules of [skip.route.rules, skip.dns.rules]) {
    assert(!rules.some(present("PfIeee")) && rules.some(present("academic-ieee")));
    assert(!rules.some(present("PfAdsSafe")) && rules.some(r => r.type === "logical" && r.rules[1]?.invert));
    const manual = rules.findIndex(present("PfOptQihooBrowser"));
    const guarded = rules.findIndex(r => r.type === "logical" && r.rules[1]?.invert);
    assert(manual >= 0 && manual < guarded && rules.findIndex(present("ads-cn-extra")) === guarded + 1);
    const phishing = rules.findIndex(r => r.rule_set?.[0]?.startsWith("rrfilter.phishing-active-"));
    if (phishing >= 0) assert(manual < phishing && phishing < rules.findIndex(present("PfTaboola")));
  }
  pref.choices.PfTaboola.kind = "off";
  const disabledAds = await generate(copy);
  for (const key of ["route", "dns"]) {
    assert(!disabledAds[key].rules.some(present("PfTaboola")));
    assert(disabledAds[key].rules.some(present("ads-cn-extra")));
    assert.equal(disabledAds[key].rules.some(r => r.rule_set?.[0]?.startsWith("rrfilter.phishing-active-")),
      !!layer.selection(seed).phishing.length);
  }
  delete pref.choices.PfTaboola;
  delete pref.choices.PfIeee;
  delete pref.choices.PfAdsSafe;
  pref.choices.PfGoogleDrive.node = labels.PfGoogle;
  const safe = await generate(copy);
  assert.equal(safe.outbounds.find(o => o.tag === rule("PfGoogleDrive").outbound).default, group.tag);
  pref.choices.PfOptQihooBrowser = { revision: 1, kind: "group", node: group.tag };
  await assert.rejects(generate(copy), /无效的本机选择/);
  fs.writeFileSync(path.join(work, "native-custom.json"), JSON.stringify(custom));
  fs.writeFileSync(path.join(work, "template-digests.json"), JSON.stringify(fingerprints));
  console.log("GUI 1.29.0 native generator: subscriptions 1/4/37/71,", registry.length,
    "remote library entries,", platforms, "selectors, encrypted DNS, protection, upgrade and rollback boundaries verified");
}
module.exports = { adapter };
if (require.main === module) main().catch(e => { console.error(e); process.exitCode = 1; });
