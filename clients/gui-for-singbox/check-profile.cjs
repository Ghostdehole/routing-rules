// Local audit. The supplied JSON is data only. Never upload a generated profile.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const source = fs.readFileSync(path.join(__dirname, "on-generate.js"), "utf8");
const labels = JSON.parse(source.match(/const labels = (\{[\s\S]*?\n  \});/)[1]);
const plan = JSON.parse(source.match(/const plan = (\[[\s\S]*?\n  \]);/)[1]);
const catalog = JSON.parse(source.match(/const catalog = (\[[\s\S]*?\n  \]);/)[1]);
const alias = { PfSteamStore: "PfSteam", PfSteamCommunity: "PfSteam", PfAppleIntelligence: "PfApple" };
const root = "https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/";
const fail = msg => { throw new Error(msg); };
const check = (ok, msg) => { if (!ok) fail(msg); };

const compact = { labels, plan, source, alias, catalog };
const full = require("./full.cjs").expand(compact);
const shield = require("./protection.cjs").protection();

const references = (rule, prefix) => (Array.isArray(rule.rule_set) ? rule.rule_set : [rule.rule_set])
  .some(tag => tag?.startsWith(prefix)) || rule.rules?.some(child => references(child, prefix));

// A final server is only consulted if no earlier rule resolved the query.
// Check unconditional address routes without changing scoped user exceptions.
function checkDNSFallback(rows, remote) {
  const fields = ["action", "server", "query_type", "clash_mode", "invert", "disable_cache", "client_subnet"];
  const pending = new Set(["A", "AAAA"]);
  for (const row of rows) {
    if (row.action !== "route" || !Object.keys(row).every(k => fields.includes(k))) continue;
    const types = [row.query_type ?? []].flat().map(t => String(t).trim().toUpperCase());
    for (const name of pending) {
      const address = !types.length || types.includes(name) || types.includes(name === "A" ? "1" : "28");
      const applies = address && (!row.clash_mode || row.clash_mode === "rule");
      if (applies === !!row.invert) continue;
      check(row.server === remote, "普通 A 或 AAAA 查询会绕过最终 DNS");
      pending.delete(name);
    }
    if (!pending.size) break;
  }
}

function inspectProtection(config, snapshot, now = Date.now()) {
  const all = config.route.rule_set.filter(s => s.tag.startsWith("rrfilter."));
  const map = new Map();
  const base = root.slice(0, -"feeds/".length);
  let edition;
  for (const s of all) {
    check(s.url?.startsWith(base) && s.type === "remote" && s.format === "binary"
      && s.update_interval === "1d", "防护需要远程二进制规则集");
    const [rev,, file] = s.url.slice(base.length).split("/");
    const id = file?.slice(0, -4);
    edition ||= rev;
    const valid = /^extensions-\d{12}-[a-f0-9]{12}-[a-f0-9]{16}$/.test(rev);
    check(edition === rev && (valid || rev === "extensions") && !map.has(id)
      && s.url === shield.url(id, rev) && s.tag === shield.tag(id) + (valid ? "." + rev.slice(-16) : ""),
      "防护批次、标签或地址不一致");
    map.set(id, s.tag);
  }
  const shards = group => {
    const rows = [...map.keys()].filter(id => id.startsWith(group + "-"));
    check(rows.length <= 32 && rows.every((id, i) => id === group + "-" + String(i + 1).padStart(3, "0")),
      "防护分片不连续");
    return rows;
  };
  const [combo, phishing, pro, light] = shield.groups.map(shards);
  const selected = { ads: combo.length ? combo : [...pro, ...light], phishing, guards: shield.guards };
  check((combo.length ? !pro.length && !light.length : pro.length && light.length)
    && map.size === shield.ids(selected).length && shield.guards.every(k => map.has(k)),
    "防护有缺项、重复或未同时加载两份白名单");
  if (snapshot !== undefined) {
    check(edition === (snapshot?.tag || "extensions") &&
      JSON.stringify(selected) === JSON.stringify(shield.selection(snapshot, now)), "有效期或分片与当前索引不一致");
  }
  const rows = shield.conditions(selected, id => map.get(id));
  const equal = require("node:util").isDeepStrictEqual;
  function strip(src, dns) {
    const remove = new Set();
    for (const condition of rows) {
      const tag = "rr." + shield.anchor(condition) + ".names";
      const anchor = src.findIndex(r => r.rule_set?.[0] === tag);
      check(anchor > 0, "缺少防护策略锚点");
      const wanted = dns ? { ...condition, action: "predefined", rcode: "NXDOMAIN" } : { ...condition, action: "reject" };
      check(equal(src[anchor - 1], wanted), "仿冒保护与广告例外条件或优先级不一致");
      remove.add(anchor - 1);
    }
    const rest = src.filter((_, i) => !remove.has(i));
    check(!rest.some(r => references(r, "rrfilter.")), "存在额外的防护规则引用");
    return rest;
  }
  return { rules: strip(config.route.rules, false), dns: strip(config.dns.rules, true),
    count: map.size, extra: rows.length, balanced: !!combo.length, phishing: !!phishing.length };
}

// An independent platform can select any original group. A single invalid
// branch matters even if another branch leads to a working proxy node.
function inspectBaseGroups(out, groups, platforms) {
  const visiting = new Set(), done = new Set();
  function visit(tag) {
    if (done.has(tag)) return;
    const row = out.get(tag);
    check(row && !platforms.has(tag) && !visiting.has(tag), "基础出站有循环或失效引用");
    if (["selector", "urltest"].includes(row.type)) {
      check(Array.isArray(row.outbounds) && row.outbounds.length &&
        (!row.default || row.outbounds.includes(row.default)), "基础出站为空或默认成员失效");
      visiting.add(tag);
      row.outbounds.forEach(visit);
      visiting.delete(tag);
    }
    done.add(tag);
  }
  for (const group of groups) visit(group.tag);
}

function inspect(config, expectedNodes = 0, spec = compact, snapshot, now) {
  const { labels, alias, plan } = spec;
  const out = new Map(config.outbounds.map(o => [o.tag, o]));
  const names = Object.values(labels);
  const nameSet = new Set(names);
  const groups = config.outbounds.filter(o => ["selector", "urltest"].includes(o.type) && !nameSet.has(o.tag));
  const exposed = new Set(groups.flatMap(o => o.outbounds ?? []));
  const nodes = config.outbounds.filter(o => (!groups.length || exposed.has(o.tag))
    && typeof o.server === "string" && o.server.trim()
    && !["selector", "urltest", "block", "direct", "dns"].includes(o.type)).map(o => o.tag);
  check(out.size === config.outbounds.length, "出站标签重复");
  if (spec === full) inspectBaseGroups(out, groups, nameSet);
  check(nodes.length && (!expectedNodes || expectedNodes === nodes.length),
    "实际发现 " + nodes.length + " 个节点，请核对原始订阅");
  check(new Set(names).size === names.length, "平台标签重复");
  const dirs = {};
  for (const [id, , dir] of plan) if (labels[id]) dirs[id] = dir;
  const baseTags = spec === full ? [...groups.map(g => g.tag), ...config.outbounds.filter(o =>
    ["direct", "block"].includes(o.type)).map(o => o.tag)] : [];
  const preferred = out.get(labels.PfGoogle)?.default;
  check(preferred && !names.includes(preferred) && out.has(preferred)
    && !["direct", "block", "dns"].includes(out.get(preferred).type), "代理初始出口无效");
  for (const [id, tag] of Object.entries(labels)) {
    const group = out.get(tag);
    check(group?.type === "selector", id + " 缺少独立选择器");
    const members = new Set(group.outbounds);
    check(members.has(group.default) && members.size === group.outbounds.length
      && members.size === new Set([group.default, ...baseTags, ...nodes]).size
      && baseTags.every(t => members.has(t)) && nodes.every(t => members.has(t)),
      id + " 的候选节点不完整或混入了其他组");
    const kind = {direct: "direct", reject: "block"}[dirs[id]];
    check(kind ? out.get(group.default)?.type === kind : group.default === preferred, id + " 初始方向不符");
  }
  const sets = new Map(config.route.rule_set.map(s => [s.tag, s]));
  if (spec === full) {
    check([...sets.values()].every(s => s.type === "remote" && s.format === "binary"
      && /^https:\/\//.test(s.url)), "全量副本有非 HTTPS 远程二进制规则集");
    const managed = new Set([...sets.values()].filter(s => /^rr(filter)?\./.test(s.tag)).map(s => s.url));
    check([...sets.values()].filter(s => managed.has(s.url)).length === managed.size, "平台或防护远程规则集地址重复");
    check(config.outbounds.filter(o => nameSet.has(o.tag)).every((o, i) => o.tag === names[i]),
      "出站分类顺序不符");
  }
  const layer = spec === full ? inspectProtection(config, snapshot, now) : null;
  const rules = layer?.rules || config.route.rules;
  const dns = layer?.dns || config.dns.rules;
  const start = rules.findIndex(r => r.rule_set?.[0] === "rr.local-net.ranges");
  const dnsStart = dns.findIndex(r => r.rule_set?.[0] === "rr.PfWechat.names");
  const modes = ["direct", "global"];
  const prelude = rows => rows.every(r => modes.includes(r.clash_mode)
    ? !r.invert : ["sniff", "hijack-dns", "route-options"].includes(r.action))
    && (spec !== full || modes.every(mode => rows.some(r => r.clash_mode === mode && r.action === "route")));
  check(start >= 0 && dnsStart >= 0 && prelude(rules.slice(0, start))
    && prelude(dns.slice(0, dnsStart)), "平台规则缺失或先被其他规则匹配，请核对全局和直连模式");
  const servers = new Map(config.dns.servers.map(s => [s.tag, s]));
  const usedDNS = new Map();
  let hostCount = 0, srs = 0;
  const exactSet = (rule, tag) => rule?.rule_set?.length === 1 && rule.rule_set[0] === tag;
  // GUI emits invert: undefined and sometimes an explicit default reject
  // method. An additional port or query type would silently narrow the SRS.
  const exactFields = (row, match, target) => Object.keys(row).every(k =>
    ["action", "clash_mode", "invert", match, target].includes(k));
  for (const [index, [id, part, dir, value]] of plan.entries()) {
    const tag = "rr." + id + "." + part;
    const r = rules[start + index];
    const owner = labels[alias[id] || id];
    check(r?.clash_mode === "rule" && !r.invert, tag + " 模式错误");
    check(exactFields(r, part === "protocol" ? "protocol" : "rule_set", r.action === "reject" ? "method" : "outbound")
      && (r.method === undefined || r.method === "default"), tag + " 路由条件或拒绝方式不符");
    if (part === "protocol") {
      check(r.protocol === value && !r.rule_set, "STUN 协议规则错位");
    } else {
      const f = sets.get(tag);
      check(exactSet(r, tag) && f?.format === "binary" && f.type === "remote"
        && f.url === root + value && f.update_interval === "1d", tag + " 文件地址、格式或优先级错误");
      srs++;
    }
    if (owner) {
      check(r.action === "route" && r.outbound === owner, tag + " 没有绑定自己的平台出站");
    } else {
      check(dir === "reject" ? r.action === "reject" : r.action === "route"
        && (dir === "direct" ? out.get(r.outbound)?.type === "direct" : r.outbound === preferred),
        tag + " 基础策略方向错误");
    }
    if (part !== "names") continue;
    const d = dns[dnsStart + hostCount++];
    check(exactSet(d, tag) && d.clash_mode === "rule" && !d.invert
      && exactFields(d, "rule_set", dir === "reject" ? "rcode" : "server"), tag + " DNS 条件或优先级错误");
    if (dir === "reject") {
      check(d.action === "predefined" && d.rcode === "NXDOMAIN", tag + " DNS 未拦截");
    } else {
      const role = dir === "direct" ? "local" : "remote";
      check(d.action === "route" && servers.has(d.server) && (!usedDNS.has(role) || usedDNS.get(role) === d.server),
        tag + " DNS 方向不一致");
      usedDNS.set(role, d.server);
    }
  }
  check(sets.size === config.route.rule_set.length && [...sets.keys()].filter(t => t.startsWith("rr.")).length === srs,
    "重复或多余的规则集");
  for (const [rows, at, count] of [[rules, start, plan.length], [dns, dnsStart, hostCount]]) {
    check(!rows.some((row, i) => (i < at || i >= at + count) && references(row, "rr.")),
      "存在额外的平台规则引用");
  }
  if (spec === full) checkDNSFallback(dns.slice(dnsStart + hostCount), config.dns.final);
  const remote = servers.get(usedDNS.get("remote"));
  const seen = new Set();
  function throughProxy(tag) {
    if (nodes.includes(tag)) return true;
    const o = out.get(tag);
    if (!o || seen.has(tag) || !["selector", "urltest"].includes(o.type)) return false;
    seen.add(tag);
    return o.outbounds.some(throughProxy);
  }
  check(servers.size === config.dns.servers.length && remote && config.dns.final === remote.tag &&
    remote.tag !== usedDNS.get("local") && remote.server && ["tcp", "udp", "tls", "quic", "https", "h3"].includes(remote.type)
    && (spec !== full || (remote.tag === "Remote-DNS" && usedDNS.get("local") === "Local-DNS" && remote.detour === preferred))
    && throughProxy(remote.detour), "请核对未知域名的最终 DNS 及远程 DNS 的代理出口");
  return { platforms: names.length, nodesPerPlatform: nodes.length, binarySets: srs + (layer?.count || 0),
    routeRules: plan.length + (layer?.extra || 0), dnsRules: hostCount + (layer?.extra || 0),
    ...(layer && { protectionSets: layer.count, balanced: layer.balanced, phishing: layer.phishing }) };
}

module.exports = { inspect, inspectProtection, checkDNSFallback, ...compact, full, compact };
if (require.main === module) {
  try {
    const args = process.argv.slice(2);
    const spec = args[0] === "--compact" ? (args.shift(), compact) : full;
    const index = args[0] === "--index" ? args.splice(0, 2)[1] : undefined;
    const [file, count] = args;
    check(file && !file.startsWith("--") && args.length <= 2 && (!count || /^[1-9]\d*$/.test(count))
      && (!index || spec === full), "用法 node check-profile.cjs [--compact 或 --index 同批扩展索引] <生成的完整 JSON 路径> [预期节点数]");
    let seed;
    if (index) {
      try { seed = require("./native.cjs").indexSeed(index); }
      catch { fail("扩展索引无法读取、摘要不符或格式错误，请核对生成时使用的同批索引。"); }
    }
    let config;
    try { config = JSON.parse(fs.readFileSync(file, "utf8").replace(/^\uFEFF/, "")); }
    catch { fail("未能读取完整的 JSON。请检查本机文件和格式，不要上传配置。"); }
    const report = inspect(config, Number(count || 0), spec, seed);
    if (spec === full && !seed) console.warn("仅检查静态结构。未提供 --index，未核对防护批次、有效期和预期分片总数。");
    console.log(seed ? "静态结构、同批防护分片和有效期核对通过" : "静态结构通过", report);
  } catch (e) {
    console.error(e instanceof TypeError ? "缺少生成配置的必要字段" : e.message);
    process.exitCode = 1;
  }
}
