"use strict";
// Same script boundary as GUI.for.SingBox v1.29.0. No real subscription or GUI files.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const { inspect, labels, plan, source } = require("./check-profile.cjs");
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const compile = code => new AsyncFunction("config", code + "; return await onGenerate(config)");
const generate = compile(source);
const ports = JSON.parse(fs.readFileSync(0, "utf8"));
const select = "🚀 节点选择";
function example(count) {
  const nodes = Array.from({ length: count }, (_, i) => ({
    tag: "测试节点 " + (i + 1), type: "socks", version: "5",
    server: "127.0.0.1", server_port: i === 1 ? ports.b : ports.a
  }));
  const group = (tag, ...outbounds) => ({ type: "selector", tag, outbounds });
  return {
    log: { level: "info" },
    experimental: {
      clash_api: { external_controller: "127.0.0.1:" + ports.control, secret: ports.secret, default_mode: "rule" },
      cache_file: { enabled: true, path: "cache.db", cache_id: "isolated-test" }
    },
    inbounds: [
      { type: "mixed", tag: "mixed-in", listen: "127.0.0.1", listen_port: ports.mixed },
      { type: "direct", tag: "test-dns", listen: "127.0.0.1", listen_port: ports.dns, network: "tcp" }
    ],
    outbounds: [
      group(select, ...nodes.map(n => n.tag)),
      group("🎯 全球直连", "direct", "block"), group("🛑 拦截", "block", "direct"),
      group("漏网之鱼", select, "🎯 全球直连"), group("GLOBAL", select, "🎯 全球直连"),
      ...nodes, { type: "direct", tag: "direct" }, { type: "block", tag: "block" }
    ],
    http_clients: [{ tag: select, detour: select }],
    route: {
      default_http_client: select, default_domain_resolver: { server: "Local-DNS" },
      rule_set: [{ type: "inline", tag: "original", rules: [{ domain: "www.youtube.com" }] }],
      rules: [
        { action: "sniff", timeout: "100ms" },
        { inbound: ["test-dns"], action: "hijack-dns" },
        { protocol: "dns", action: "hijack-dns" },
        { clash_mode: "direct", action: "route", outbound: "🎯 全球直连" },
        { clash_mode: "global", action: "route", outbound: "GLOBAL" },
        { rule_set: ["original"], action: "reject" }
      ],
      final: "漏网之鱼"
    },
    dns: {
      servers: [
        { type: "tcp", tag: "Local-DNS", server: "127.0.0.1", server_port: ports.local },
        { type: "tcp", tag: "Remote-DNS", server: "127.0.0.1", server_port: ports.remote, detour: select },
        { type: "fakeip", tag: "Fake-IP", inet4_range: "198.18.0.0/15" }
      ],
      rules: [
        { clash_mode: "direct", action: "route", server: "Local-DNS" },
        { clash_mode: "global", action: "route", server: "Remote-DNS" },
        { rule_set: ["original"], action: "route", server: "Local-DNS" }
      ],
      final: "Remote-DNS"
    }
  };
}

const catalog = JSON.parse(source.match(/const catalog = (\[[\s\S]*?\n  \]);/)[1]);
const withHost = new AsyncFunction("config", "globalThis", source + "; return await onGenerate(config)");

async function copilotTest() {
  // A platform change must leave the control group and every other choice intact.
  const { compact, full } = require("./check-profile.cjs");
  for (const model of [compact, full]) {
    const base = example(3);
    base.outbounds.push({ type: "selector", tag: "Ctrl", outbounds: [...base.outbounds[0].outbounds] });
    base.dns.servers.find(s => s.tag === "Remote-DNS").detour = "Ctrl";
    const original = structuredClone(base);
    const code = model.source;
    const render = new AsyncFunction("config", "globalThis", code + "; return await onGenerate(config)");
    const profile = { id: "copilot", experimental: base.experimental, script: { code } };
    const run = choices => render(base, {
      Plugins: { useProfilesStore: () => ({ profiles: [profile], currentProfile: profile }) },
      localStorage: { getItem: key => key === "routing-rules/gui-platforms/copilot"
        ? JSON.stringify({ revision: 1, choices }) : null }
    });
    const auto = await run({});
    const chosen = await run({ PfGithubCopilot: { revision: 1, kind: "node", node: "测试节点 2" } });
    const label = model.labels.PfGithubCopilot;
    assert(label && label !== model.labels.PfGithub && label !== model.labels.PfMicrosoftCopilot);
    const slot = auto.outbounds.findIndex(o => o.tag === label);
    assert(slot >= base.outbounds.length);
    assert.equal(auto.outbounds[slot].default, "Ctrl");
    assert.equal(chosen.outbounds[slot].default, "测试节点 2");
    assert.equal(chosen.outbounds[slot].tag, label + " 〔1〕");
    // Compact selectors keep only the preferred exit and individual nodes.
    const expected = model === full ? auto.outbounds[slot].outbounds : base.outbounds[0].outbounds;
    assert.deepEqual(new Set(chosen.outbounds[slot].outbounds), new Set(expected));
    assert.deepEqual(auto.outbounds.slice(0, base.outbounds.length), base.outbounds);
    assert.deepEqual(chosen.outbounds.filter((_, i) => i !== slot), auto.outbounds.filter((_, i) => i !== slot));
    assert.deepEqual(chosen.route.rule_set, auto.route.rule_set);
    for (const config of [auto, chosen]) {
      for (const section of ["route", "dns"]) {
        const rows = config[section].rules;
        const at = id => rows.findIndex(r => r.rule_set?.[0] === "rr." + id + ".names");
        const own = at("PfGithubCopilot");
        assert(own >= 0 && own < at("PfGithub") && own < at("PfAzure"));
        assert.equal(rows[own].action, "route");
        if (section === "route") assert.equal(rows[own].outbound, config.outbounds[slot].tag);
        else assert.equal(rows[own].server, "Remote-DNS");
      }
    }
    assert.deepEqual(base, original);
  }
}

async function directoryTest() {
  const config = example(7);
  const profile = { id: "copy", experimental: config.experimental, script: { code: source } };
  const other = { ...profile, id: "unrelated", script: { code: "" } };
  let settings = {};
  const host = {
    Plugins: { useProfilesStore: () => ({ profiles: [profile, other], currentProfile: profile }) },
    localStorage: { getItem: key => {
      assert.equal(key, "routing-rules/gui-platforms/copy");
      return JSON.stringify({ revision: 1, choices: settings });
    } }
  };
  const arrange = entries => {
    settings = Object.fromEntries(Object.entries(entries).map(([id, value]) =>
      [id, { revision: 1, ...(typeof value === "string" ? { kind: value } : value) }]));
    return withHost(config, host);
  };
  const route = (c, id) => c.route.rules.find(r => r.rule_set?.[0] === "rr." + id + ".names");
  const dns = (c, id) => c.dns.rules.find(r => r.rule_set?.[0] === "rr." + id + ".names");
  const group = (c, id) => c.outbounds.find(o => o.tag === route(c, id).outbound);
  // Only the reviewed parent/child families. Never promote late parents or
  // a tracker into an earlier slot to make its selector appear reachable.
  const before = require("./precedence.json").before;
  const parents = ["PfBilibiliIntl", "PfAlibabaIntl", "PfBytedanceIntl", "PfTvb", "PfVerisign"];
  const childrenOf = Object.fromEntries(parents.map(id => [id, before[id]]));
  assert.deepEqual(JSON.parse(source.match(/const compactChildren = (\{[\s\S]*?\n  \});/)[1]), childrenOf);
  const pick = (ids, value) => Object.fromEntries(ids.map(id => [id, value]));
  const allChildren = Object.values(childrenOf).flat();
  const enabled = pick(allChildren, "direct");
  const compactChildren = await arrange({ ...pick(parents, "default"), ...enabled });
  const baseOrder = await arrange({});
  const paired = await arrange({ ...pick(parents, "reject"), ...enabled });
  const single = await arrange(enabled);
  const disabled = await arrange({ ...pick(parents, "off"), ...enabled });
  const off = await arrange(pick(allChildren, "off"));
  const denied = await arrange({ ...pick(parents, "direct"), ...pick(allChildren, "reject") });
  const tagOrder = (cfg, section) => cfg[section].rules.map(r => r.rule_set?.[0]).filter(Boolean);
  for (const [parent, children] of Object.entries(childrenOf)) {
    for (const section of ["route", "dns"]) {
      assert.deepEqual(tagOrder(off, section), tagOrder(baseOrder, section));
      const family = [...children, parent].map(id => "rr." + id + ".names");
      for (const cfg of [paired, single, disabled]) {
        const tags = tagOrder(cfg, section);
        const wanted = cfg === disabled || (cfg === single && !labels[parent]) ? family.slice(0, -1) : family;
        assert.deepEqual(tags.filter(tag => family.includes(tag)), wanted);
        assert(tags.indexOf("rr.PfAdsSafe.names") < tags.indexOf(wanted[0]));
      }
    }
    for (const id of children) {
      assert.equal(group(paired, id).default, "direct");
      assert.equal(dns(paired, id).server, "Local-DNS");
      assert.equal(group(denied, id).default, "block");
      assert.equal(dns(denied, id).rcode, "NXDOMAIN");
      assert(denied.route.rules.indexOf(route(denied, id)) < denied.route.rules.indexOf(route(denied, parent)));
      assert(denied.dns.rules.indexOf(dns(denied, id)) < denied.dns.rules.indexOf(dns(denied, parent)));
    }
  }
  if (labels.PfCiticsHk) {
    const sites = await arrange({ PfCiticsHk: "default", PfHkFinanceWeb: "reject", PfFinanceWeb: "direct" });
    assert.equal(dns(sites, "PfCiticsHk").server, "Remote-DNS");
    assert.equal(dns(sites, "PfHkFinanceWeb").rcode, "NXDOMAIN");
    assert.equal(group(sites, "PfFinanceWeb").default, "direct");
    assert.equal(dns(sites, "PfFinanceWeb").server, "Local-DNS");
    assert.equal(dns(sites, "PfHkMobileWeb").server, "Local-DNS");
    assert.equal(dns(sites, "PfFutuWeb").server, "Remote-DNS");
    const chosen = await arrange({ PfFinanceWeb: { kind: "node", node: "测试节点 2" }, PfOverseasRegion: "direct" });
    assert.equal(group(chosen, "PfFinanceWeb").default, "测试节点 2");
    assert.equal(dns(chosen, "PfFinanceWeb").server, "Remote-DNS");
    assert.equal(dns(chosen, "PfOverseasRegion").server, "Local-DNS");
    const skipped = await arrange({ PfFinanceWeb: "off" });
    for (const section of ["route", "dns"]) {
      const tags = tagOrder(chosen, section);
      const at = tags.indexOf("rr.PfFinanceWeb.names");
      assert(tags.indexOf("rr.PfAdsSafe.names") < at && at < tags.indexOf("rr.PfOverseasRegion.names"));
      assert.deepEqual(tagOrder(skipped, section), tagOrder(baseOrder, section).filter(t => t !== "rr.PfFinanceWeb.names"));
    }
  }
  await assert.rejects(arrange({ PfWechat: "reject" }), /无效/);
  await assert.rejects(arrange({ PfFake: "default" }), /无效/);
  await assert.rejects(arrange({ PfOptQihooBrowser: "direct" }), /无效/);
  const custom = await arrange({
    PfSteamCommunity: { kind: "node", node: "测试节点 2" }, PfGoogleGmail: { kind: "node", node: "测试节点 2" },
    PfYoutubeMusic: { kind: "node", node: "测试节点 2" }, PfSignal: "direct", PfOptQihooBrowser: "reject",
    PfAppleUpdate: "direct", PfDropbox: "off", PfNetflix: "reject", PfSteamDownloadCn: "default",
    PfGithub: { kind: "node", node: "已删除的节点" }
  });
  assert.equal(route(custom, "PfDropbox"), undefined);
  assert.equal(dns(custom, "PfDropbox"), undefined);
  assert.equal(group(custom, "PfGithub").default, select);
  assert.equal(group(custom, "PfGoogleGmail").default, "测试节点 2");
  assert.equal(group(custom, "PfSteamCommunity").default, "测试节点 2");
  assert.equal(group(custom, "PfSteamStore").tag, labels.PfSteam);
  assert.equal(group(custom, "PfSignal").default, "direct");
  assert.equal(group(custom, "PfNetflix").default, "block");
  assert.equal(route(custom, "PfOptQihooBrowser").action, "reject");
  assert.equal(dns(custom, "PfGoogleGmail").server, "Remote-DNS");
  assert.equal(dns(custom, "PfSteamDownloadCn").server, "Remote-DNS");
  assert.equal(dns(custom, "PfSignal").server, "Local-DNS");
  assert.equal(dns(custom, "PfNetflix").rcode, "NXDOMAIN");
  assert.equal(dns(custom, "PfOptQihooBrowser").rcode, "NXDOMAIN");
  const full = await arrange(Object.fromEntries(catalog.map(([id,,anchor]) =>
    [id, anchor === "PfAdsSafe" ? "reject" : "default"])));
  const unique = new Set();
  for (const [id,,anchor] of catalog) {
    const rule = route(full, id);
    assert(rule && dns(full, id), id);
    if (anchor === "PfAdsSafe") {
      assert.equal(rule.action, "reject");
      assert.equal(dns(full, id).rcode, "NXDOMAIN");
    } else {
      const s = group(full, id);
      assert.equal(s.type, "selector");
      assert.deepEqual(s.outbounds, [select, ...config.outbounds[0].outbounds]);
      unique.add(s.tag);
    }
  }
  const services = catalog.filter(([, , anchor]) => anchor !== "PfAdsSafe").length;
  assert.equal(unique.size, services);
  assert.equal(full.outbounds.length - config.outbounds.length, Object.keys(labels).length + services);
  assert.notEqual(group(full, "PfMrbeast").tag, group(full, "PfYoutube").tag);
  for (const [a, b] of [["PfWechat", "PfEducationBistu"], ["PfEducationChaoxing", "PfOptAdGoogle"],
    ["PfOptAdGoogle", "PfAdsSafe"], ["PfGoogleGmail", "PfGoogle"], ["PfYoutubeMusic", "PfYoutube"],
    ["PfSteamCommunity", "PfSteam"], ["PfAppleUpdate", "PfApple"], ["PfSteamDownloadCn", "PfSteamDownloadWorld"]]) {
    assert(full.route.rules.indexOf(route(full, a)) < full.route.rules.indexOf(route(full, b)));
    assert(full.dns.rules.indexOf(dns(full, a)) < full.dns.rules.indexOf(dns(full, b)));
  }
  return { custom, full, compactChildren };
}

async function test() {
  for (const n of [1, 2, 66, 71]) {
    const raw = example(n);
    const original = structuredClone(raw);
    const got = await generate(raw);
    const info = inspect(got, n);
    assert.equal(info.platforms, Object.keys(labels).length);
    assert.deepEqual(raw, original);
    assert.deepEqual(await generate(raw), got);
    assert.deepEqual(got.outbounds.slice(0, raw.outbounds.length), raw.outbounds);
    assert.equal(got.outbounds.length - raw.outbounds.length, info.platforms);
    for (const k of ["inbounds", "http_clients", "experimental"]) assert.deepEqual(raw[k], got[k]);
    for (const k of ["dns", "route"]) {
      assert.equal(got[k].final, raw[k].final);
      assert.deepEqual(got[k].rules.filter(r => r.clash_mode !== "rule"), raw[k].rules);
    }
    assert.deepEqual(got.dns.servers, raw.dns.servers);
    assert.deepEqual(got.route.rule_set[0], raw.route.rule_set[0]);
    assert(!got.outbounds.some(o => /hy2/i.test(o.tag)));
    // Reprocessing the final JSON as a GUI profile must fail. GUI bindings
    // reference a real direct group, whereas finalized local-net uses the leaf.
    await assert.rejects(generate(got), /原生出站绑定 local-net/);
  }
  const filtered = example(4);
  filtered.outbounds[0].outbounds.pop();
  const respected = await generate(filtered);
  inspect(respected, 3);
  assert(respected.outbounds.some(o => o.tag === "测试节点 4"));
  assert(!respected.outbounds.find(o => o.tag === labels.PfGithub).outbounds.includes("测试节点 4"));
  const repeated = example(3);
  repeated.outbounds[6].tag = repeated.outbounds[5].tag;
  repeated.outbounds[0].outbounds[1] = repeated.outbounds[5].tag;
  repeated.outbounds.push({ type: "urltest", tag: "测速", outbounds: [...repeated.outbounds[0].outbounds] });
  const before = structuredClone(repeated);
  // A flattened group alone cannot tell a reversed order from a subset.
  await assert.rejects(generate(repeated), /同名节点/);
  const raw = { id: "dup", script: { code: source }, experimental: repeated.experimental,
    outbounds: repeated.outbounds.filter(o => ["selector", "urltest"].includes(o.type)).map(o => ({
      type: o.type, tag: o.tag, outbounds: [select, "测速"].includes(o.tag)
        ? [{ type: "Subscription", id: "A" }] : o.outbounds.map(tag => ({ type: "Built-in", tag }))
    })) };
  const proxies = repeated.outbounds.filter(o => o.type === "socks")
    .map(({ tag, type }, i) => ({ tag, type, id: "leaf" + i }));
  const normalized = await withHost(repeated, { Plugins: {
    useProfilesStore: () => ({ profiles: [raw], currentProfile: raw }),
    useSubscribesStore: () => ({ getSubscribeById: id => ({ id, proxies }) }),
    createTextMatcher: () => () => true
  }, localStorage: { getItem: () => null } });
  assert.deepEqual(repeated, before);
  inspect(normalized, 3);
  assert.equal(normalized.outbounds[5].tag, "测试节点 1");
  assert.equal(normalized.outbounds[6].tag, "测试节点 1 · 同名 2");
  assert.equal(normalized.outbounds[6].server_port, ports.b);
  for (const g of normalized.outbounds.filter(o => [select, "测速"].includes(o.tag)))
    assert.deepEqual(g.outbounds, ["测试节点 1", "测试节点 1 · 同名 2", "测试节点 3"]);
  const withHysteria = example(3);
  withHysteria.outbounds[5] = { type: "hysteria2", tag: "测试节点 1", server: "127.0.0.1", server_port: 12345 };
  withHysteria.outbounds.push({ type: "urltest", tag: "普通测速", outbounds: ["测试节点 1"] });
  inspect(await generate(withHysteria), 3); // An existing protocol stays a leaf, never an extra group.
  const bad = async (mutate, reason) => {
    const p = example(2);
    mutate(p);
    await assert.rejects(generate(p), reason);
  };
  await assert.rejects(generate(example(0)), /未读到节点/);
  await bad(p => p.outbounds.push(p.outbounds[0]), /重名/);
  await bad(p => p.outbounds.pop(), /block/);
  await bad(p => p.dns.servers.splice(1), /DNS/);
  await bad(p => p.dns.servers[1].detour = "direct", /proxyTag/);
  await bad(p => p.dns.final = "Local-DNS", /最终 DNS/);
  await bad(p => p.dns.servers[1].type = "local", /最终 DNS/);
  await bad(p => p.dns.rules.push({ server: "Fake-IP" }), /FakeIP/);
  await bad(p => p.outbounds.push({ type: "selector", tag: labels.PfSteam }), /平台名/);
  await bad(p => p.route.rule_set.push({ tag: "rr.PfWechat.names" }), /重名/);
  await bad(p => delete p.experimental, /Clash API/);
  await assert.rejects(compile(source.replace("expectedNodes = 0", "expectedNodes = 66"))(example(4)), /实际 4/);
  const config = await generate(example(66));
  const tamper = (change, reason) => {
    const c = structuredClone(config);
    change(c);
    assert.throws(() => inspect(c, 66), reason);
  };
  tamper(c => c.route.rules.filter(r => r.outbound === labels.PfGithub).forEach(r => r.outbound = select), /绑定/);
  tamper(c => c.outbounds.find(o => o.tag === labels.PfYoutube).outbounds.pop(), /候选/);
  tamper(c => c.dns.rules.find(d => d.rule_set?.includes("rr.PfYoutube.names")).server = "Local-DNS", /DNS/);
  tamper(c => c.dns.final = "Local-DNS", /最终 DNS/);
  tamper(c => c.dns.servers[1].detour = "🎯 全球直连", /代理出口/);
  tamper(c => c.route.rules.reverse(), /平台规则/);
  tamper(c => c.route.rule_set[1].url = "file:///tmp/test", /文件地址/);
  await copilotTest();
  const { custom, full, compactChildren } = await directoryTest();
  let candidate;
  if (process.argv[2] === "--candidate") {
    const model = require("./check-profile.cjs").full;
    const seed = require("./native.cjs").indexSeed(process.argv[3]);
    const fixture = example(4);
    fixture.route.rule_set = [];
    for (const section of [fixture.route, fixture.dns]) section.rules = section.rules.filter(r => !r.rule_set);
    const code = model.source.replace("const protectionSeed = null;", "const protectionSeed = " + JSON.stringify(seed) + ";");
    const render = compile(code);
    const output = await render(fixture);
    inspect(output, 4, model, seed);
    const profile = { id: "offline-candidate", experimental: fixture.experimental, script: { code } };
    const manual = await require("./regional-test.cjs").exerciseRegional(
      model, output, profile, () => render(fixture), "测试节点 2", select);
    candidate = { config: output, labels: model.labels, plan: model.plan, manual };
  }
  process.stdout.write(JSON.stringify({ config, custom, full, compactChildren, catalog, example: example(66), labels, plan, info: inspect(config, 66), candidate }));
}
test().catch(e => { console.error(e); process.exitCode = 1; });
