"use strict";
// Supplied only to the isolated generators. Synthetic hits exercise overlapping
// services independently of the current upstream domain lists.
const assert = require("node:assert/strict");
const gates = ["reviewed-world-specific", "reviewed-cn"];
const tag = id => "rr." + id + ".names";
const revised = name => name + " 〔1〕";

function checkHit(config, hits, expected, resolver) {
  const matches = new Set(hits.map(tag));
  const match = r => {
    if (r.type === "logical") return r.mode === "and" && r.rules.every(match);
    return !!r.rule_set?.some(t => matches.has(t)) !== !!r.invert;
  };
  const route = config.route.rules.find(match);
  const dns = config.dns.rules.find(match);
  assert.equal(route?.outbound ?? route?.action, expected, hits.join("/"));
  assert.equal(dns?.server ?? dns?.rcode, resolver, hits.join("/"));
}

async function exerciseRegional(model, normal, profile, generate, node, group) {
  const { labels, regionalPlatforms: ids } = model;
  if (!ids.length) {
    assert(!model.plan.some(([id]) => id.startsWith("reviewed-")));
    return undefined;
  }
  const expected = new Set(ids);
  assert.equal(expected.size, ids.length);
  assert(!["PfTaboola", "PfWechat", "PfEducationBistu", "PfAdsSafe", "PfDomesticRegion",
    "PfDomainsCn", "PfGoogle", "PfSteamCommunity"].some(k => expected.has(k)));
  const plugins = globalThis.Plugins;
  const storage = Object.getOwnPropertyDescriptor(globalThis, "localStorage");
  const prefs = { revision: 1, choices: {} };
  const render = choices => {
    prefs.choices = Object.fromEntries(Object.entries(choices).map(([id, choice]) =>
      [id, { revision: 1, ...(typeof choice === "string" ? { kind: choice } : choice) }]));
    return generate();
  };
  const local = "Local-DNS", remote = "Remote-DNS";
  const preferred = normal.dns.servers.find(s => s.tag === remote).detour;
  try {
    globalThis.Plugins = { useProfilesStore: () => ({ profiles: [profile], currentProfile: profile }) };
    Object.defineProperty(globalThis, "localStorage", { configurable: true, value: {
      getItem: key => key === "routing-rules/gui-platforms/" + profile.id ? JSON.stringify(prefs) : null
    } });
    const direct = ["reviewed-cn", "PfWebex", "PfCisco"];
    const specific = [...gates, "PfMiniso"];
    checkHit(normal, direct, "direct", local);
    checkHit(normal, specific, preferred, remote);
    const mixed = await render({
      PfCisco: "reject", PfMiniso: { kind: "node", node }, PfAcer: { kind: "group", node: group },
      PfKaspersky: "direct", PfOptQihooBrowser: "reject"
    });
    checkHit(mixed, direct, "direct", local); // Automatic Webex still beats the selected Cisco parent.
    checkHit(mixed, ["reviewed-cn", "PfCisco"], revised(labels.PfCisco), "NXDOMAIN");
    checkHit(mixed, specific, revised(labels.PfMiniso), remote);
    checkHit(mixed, [...gates, "PfKaspersky"], revised(labels.PfKaspersky), local);
    checkHit(mixed, ["reviewed-cn", "PfAcer"], revised(labels.PfAcer), remote);
    checkHit(mixed, ["PfWebex", "PfCisco"], labels.PfWebex, remote);
    for (const guard of ["ads-cn-extra", "PfOptQihooBrowser", "firefox-canary"]) {
      checkHit(mixed, [guard, ...specific], "reject", "NXDOMAIN");
    }
    for (const [id, target] of [["PfMiniso", node], ["PfAcer", group], ["PfCisco", "block"]]) {
      assert.equal(mixed.outbounds.find(o => o.tag === revised(labels[id])).default, target);
    }
    const off = await render({ PfWebex: "off", PfCisco: "reject" });
    checkHit(off, direct, revised(labels.PfCisco), "NXDOMAIN");
    assert(!JSON.stringify(off).includes(tag("PfWebex")));
    const child = await render({ PfWebex: "default", PfCisco: "reject" });
    checkHit(child, direct, revised(labels.PfWebex), remote);
    // Removing the saved entry restores both the automatic split and the original cache key.
    assert.deepEqual(await render({}), normal);
    const manual = await render(Object.fromEntries(ids.map(id => [id, "default"])));
    assert.deepEqual(manual.route.rule_set, normal.route.rule_set);
    assert.equal(manual.outbounds.length, normal.outbounds.length);
    for (const section of ["route", "dns"]) {
      const rows = manual[section].rules;
      for (const gate of gates) {
        const end = rows.findIndex(r => r.rule_set?.[0] === tag(gate));
        assert(end > ids.length);
        const before = rows.slice(end - ids.length, end);
        for (const [i, id] of ids.entries()) {
          const dispatch = section === "route" ? { outbound: revised(labels[id]) } : { server: remote };
          assert.deepEqual(before[i], { type: "logical", mode: "and", rules: [
            { clash_mode: "rule", rule_set: [tag(id)] }, { rule_set: [tag(gate)] }
          ], action: "route", ...dispatch });
        }
      }
    }
    return manual;
  } finally {
    if (plugins === undefined) delete globalThis.Plugins;
    else globalThis.Plugins = plugins;
    if (storage) Object.defineProperty(globalThis, "localStorage", storage);
    else delete globalThis.localStorage;
  }
}

module.exports = { exerciseRegional };
