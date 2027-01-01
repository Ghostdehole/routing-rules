"use strict";
// GUI.for.SingBox 1.29.0 stores the public HTTP library and the active remote
// definition separately. Both are derived from the same ordered policy here.
const { createHash, randomBytes } = require("node:crypto");
const { full, compact, checkDNSFallback } = require("./check-profile.cjs");
const { isDeepStrictEqual: equal } = require("node:util");
const { protection } = require("./protection.cjs");
const shield = protection();
// Edition staging replaces this public snapshot using the verified index.
// Explicit null still reproduces historical profiles with no install seed.
const bundledSeed = shield.validate(require("./protection-seed.json"));
const { labels, source } = full;
const feed = "https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/";
const groups = {
  "ads-cn-extra": "国内应用广告增强",
  "reviewed-cn": "已核实的中国站",
  "reviewed-world-specific": "中国站下的海外服务",
  "reviewed-cn-specific": "海外平台下的中国服务",
  "reviewed-world": "已核实的海外服务",
  "reviewed-world-late": "国内域名兜底前的海外服务",
  "local-net": "局域网与组网", "rtc-cn": "国内音视频连接", "education-direct": "教育直连",
  "firefox-canary": "Firefox 加密 DNS 检测", "dns-public-world": "海外公共 DNS",
  "dns-public-cn": "国内公共 DNS", "dot-doq": "加密 DNS · DoT 与 DoQ",
  "rtc-world": "海外音视频连接", "stun-turn-ports": "STUN 与 TURN",
  "gov-direct": "政务直连", "gov-city-cn": "城市政务", "gov-provinces-cn": "省级政务",
  "gov-social-cn": "政务与民生", "net-check-cn": "国内联网检测", "payment-cn": "国内支付",
  "microsoft-download-cn": "微软 · 大陆下载", "tesla-cn": "特斯拉中国", "apple-cn": "苹果 · 中国服务",
  "game-launch-cn": "游戏 · 国服启动与下载", "feishu-cn": "飞书", "game-mihoyo-cn": "游戏 · 米哈游国服",
  "game-tencent-cn": "游戏 · 腾讯国服", "game-netease-cn": "游戏 · 网易国服", "anticheat-cn": "游戏 · 国服反作弊",
  "hong-kong": "中国香港", "macao": "中国澳门", "taiwan": "中国台湾", "academic-ieee": "学术 · IEEE",
  "academic-global": "学术 · 国际资源", "ntp-cn": "国内时间同步", "httpdns-cn": "国内 HTTPDNS",
  "hospitals-cn": "医院与医疗", "bank-cn": "银行", "securities-cn": "金融与证券",
  "campus-cn": "高校与校园", "academic-cn": "学术 · 国内资源", "rail-cn": "铁路出行",
  "air-cn": "航空出行", "logistics-cn": "快递物流", "oss-cn": "阿里云 OSS",
  "cos-cn": "腾讯云 COS", "cdn-cn": "国内内容分发", "cloud-cn": "国内云服务",
  "storage-cn": "国内网盘", "mirrors-cn": "国内镜像", "ai-cn": "国内人工智能",
  "video-cn": "国内视频", "sport-cn": "国内体育", "shopping-cn": "国内电商",
  "home-cn": "智能家居", "auto-cn": "汽车与车机", "games-cn": "游戏 · 国内平台",
  "shopping-global": "海外电商", "payments-global": "跨境支付", "ai-global": "海外人工智能",
  "cn-supplement": "中国大陆补充", "non-mainland": "非大陆基础集", "cn-ip": "中国大陆",
  PfAppleIntelligence: "苹果 · Apple 智能", PfSteamStore: "游戏 · Steam 商店",
  PfSteamCommunity: "游戏 · Steam 社区"
};
const dimension = { names: "域名", ranges: "IP", transport: "端口" };

const ensure = (flag, msg) => { if (!flag) throw Error(msg); };
const distinct = fields => fields.every(x => x && typeof x === "string") && new Set(fields).size === fields.length;
const key = (id, part) => "rr." + id + "." + part;
const stable = tag => "ID_rr" + createHash("sha256").update(tag).digest("hex").slice(0, 12);
const maxSlots = shield.groups.map(() => 32);
const maxLayout = protection(maxSlots);
// Only these shards ever have native definitions. Standby library entries
// (PRO and cn-app-lite) may be referenced independently by other profiles.
const activeShards = maxLayout.ids(maxLayout.initial).map(id => {
  const tag = shield.tag(id);
  return { id, tag, key: stable(tag) };
});
function checkShardBindings(p, sets) {
  const bound = new Set(sets.map(s => s.id));
  const missing = new Map();
  for (const { id, tag, key } of activeShards) {
    if (bound.has(key)) continue;
    missing.set(key, id);
    missing.set(tag, id);
  }
  const check = value => {
    for (const item of [value].flat()) {
      if (typeof item !== "string") continue;
      for (const token of item.split(",")) {
        const id = missing.get(token.trim());
        if (id) throw Error("自定义路由或 DNS 仍引用已撤下的防护分片 " + id + "，请先核对绑定。");
      }
    }
  };
  const inspect = rule => {
    if (rule?.type === "rule_set") check(rule.payload);
    check(rule?.rule_set);
    if (Array.isArray(rule?.rules)) rule.rules.forEach(inspect);
  };
  for (const rule of [...p.route.rules, ...p.dns.rules]) {
    inspect(rule);
    if (rule.type === "inline") inspect(JSON.parse(rule.payload));
  }
}
function filterResources(counts) {
  return protection(counts).library.map(([id, name]) => {
    const tag = shield.tag(id);
    return { id: stable(tag), name, updateTime: 0, format: "binary", type: "Http",
      url: shield.url(id), count: 0, path: "data/rulesets/" + tag + ".srs", disabled: false };
  });
}
function resources(seed = bundledSeed, previous = false, model = full) {
  const { labels, plan } = model;
  const items = plan.filter(row => row[1] !== "protocol").map(([id, part, , file]) => {
    const tag = key(id, part);
    const title = labels[id] || compact.labels[id] || groups[id];
    ensure(title && dimension[part] && /^(split|network|sing-box)\/[A-Za-z0-9_.-]+\.srs$/.test(file), tag);
    return { id: stable(tag), name: title + " · " + dimension[part], updateTime: 0,
      format: "binary", type: "Http", url: feed + file, count: 0,
      path: "data/rulesets/" + tag + ".srs", disabled: false };
  });
  if (!previous) items.push(...filterResources(seed?.counts));
  for (const k of ["id", "name", "path", "url"]) ensure(distinct(items.map(x => x[k].toLowerCase())), "重复字段 " + k);
  // Sort the library by family only. Never sort route or DNS rules here.
  const rank = new Map(Object.keys(labels).map((id, index) => [id, index]));
  const weight = item => {
    const id = item.path.split(".")[1];
    return rank.get(model.alias?.[id] || id) ?? Number.MAX_SAFE_INTEGER;
  };
  return items.sort((a, b) => weight(a) - weight(b));
}

function guiCondition(row) {
  const match = row.type === "inline" ? JSON.parse(row.payload)
    : { [row.type]: row.type === "query_type" ? row.payload.split(",") : row.payload };
  return { ...match, invert: row.invert || match.invert };
}

function insertAtMarker(list, addition) {
  const at = list.findIndex(row => row.type === "InsertionPoint");
  const leading = list.slice(0, at).filter(row => row.enable);
  const modes = ["direct", "global"];
  const modeRule = r => r.type === "clash_mode" && modes.includes(r.payload);
  const prelude = r => modeRule(r) || ["sniff", "hijack-dns", "route-options"].includes(r.action);
  ensure(at >= 0 && modes.every(mode => leading.some(r => modeRule(r) && r.payload === mode
    && r.action === "route" && !r.invert)) && leading.every(prelude),
    "请使用保留全局、直连和插入点的 GUI 基础配置。");
  // GUI removes insertion points. The script keeps the whole leading block
  // of mode rules, including any immediately after the original marker.
  for (const r of list) {
    if (!r.enable || r.type === "InsertionPoint") continue;
    const condition = guiCondition(r);
    if (!prelude(r) && !modes.includes(condition.clash_mode)) break;
    ensure(!modes.includes(condition.clash_mode) || !condition.invert,
      "反选的全局或直连模式会抢先匹配平台规则，请核对基础配置。");
  }
  return [...list.slice(0, at + 1), ...addition, ...list.slice(at + 1)];
}

// Existing groups are valid choices only if their entire dependency graph
// terminates in the base configuration. Never add a sibling platform as a member.
function baseChoices(outbounds) {
  const groups = outbounds.filter(o => ["selector", "urltest"].includes(o.type));
  const byId = new Map(groups.map(o => [o.id, o]));
  const done = new Set(), visiting = new Set();
  const check = group => {
    if (done.has(group.id)) return;
    ensure(!visiting.has(group.id), "原始出站存在循环引用，请先修正基础配置。");
    visiting.add(group.id);
    ensure(group.outbounds?.length, "原始出站有空组，请先补齐引用。");
    for (const ref of group.outbounds) {
      if (ref.type !== "Built-in") continue;
      if (["direct", "block"].includes(ref.id)) {
        ensure(ref.tag === ref.id, "原始直连或拦截引用不符。");
        continue;
      }
      const nested = byId.get(ref.id);
      ensure(nested && nested.tag === ref.tag, "原始组引用失效或名称不一致。");
      check(nested);
    }
    visiting.delete(group.id);
    done.add(group.id);
  };
  groups.forEach(check);
  return [...groups.map(({ id, tag }) => ({ id, tag })),
    { id: "direct", tag: "direct" }, { id: "block", tag: "block" }];
}

// Fold only untouched stock fallbacks. A user-defined route with the same
// name, a different URL, or another reference must never be removed.
function foldStock(p) {
  const stock = [
    ["Category-Ads", "geosite/category-ads-all", "block"],
    ["GeoIP-CN", "geoip/cn", "direct"]
  ];
  for (const [tag, file, first] of stock) {
    const url = "https://testingcf.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@sing/geo/" + file + ".srs";
    const row = p.route.rule_set.find(s => s.tag === tag);
    if (!row) continue;
    const refs = [...p.route.rules, ...p.dns.rules].filter(r => r.payload?.includes(row.id));
    const rule = refs[0];
    const outbound = "outbound-" + first;
    const index = p.route.rules.indexOf(rule);
    const [before, after] = tag === "Category-Ads" ? ["quic", "GeoSite-Private"] : ["GeoIP-Private", "GeoLocation-!CN"];
    const group = p.outbounds.find(o => o.id === outbound);
    const members = [first, first === "block" ? "direct" : "block"]
      .map(id => ({ id, type: "Built-in", tag: id }));
    // The title is localized and the GUI assigns an individual rule ID.
    // Everything else must match the stock 1.29.0 objects, including the target.
    ensure(refs.length === 1 && index > 0 && rule.id && group?.tag &&
      p.route.rules[index - 1].payload === before && p.route.rules[index + 1]?.payload === after &&
      equal(row, { id: tag, type: "remote", tag, format: "binary", url, http_client: "",
        update_interval: "", rules: "", path: "" }) &&
      equal(rule, { id: rule.id, type: "rule_set", enable: true, payload: tag, invert: false,
        action: "route", outbound, sniffer: [], strategy: "default", server: "" }) &&
      equal(group, { id: outbound, tag: group.tag, type: "selector", outbounds: members,
        interrupt_exist_connections: true, url: "", interval: "3m", tolerance: 150, include: "", exclude: "",
        icon: "", hidden: false }), "遇到自定义的旧规则，不能自动合并 " + tag);
    p.route.rule_set = p.route.rule_set.filter(s => s !== row);
    p.route.rules = p.route.rules.filter(r => r !== rule);
  }
}
const normalize = code => code.replaceAll("\r\n", "\n").trimEnd();
// protection.toString() embeds the library's display names. Rebuild the
// exact prior pair on the trusted template only, never rewrite user code.
function matchesTemplate(template, expected) {
  const current = normalize(expected);
  return template === current || template === current.replace(
    '[guards[0], "广告例外 · 分片 1"], [guards[1], "广告例外 · 分片 2"]',
    '[guards[0], "广告例外 · 国内"], [guards[1], "广告例外 · 海外"]');
}
// A daily addition moved across another addition when its upstream size fell.
// Only these two published display orders are interchangeable. Rebuild the
// labels from trusted data. No route, DNS row, group member or tag is sorted.
function alternateDisplay(model) {
  const keys = Object.keys(model.labels);
  const a = keys.indexOf("PfYadro"), b = keys.indexOf("PfV2ex");
  if (a < 0 || b < 0 || !["PfMediascopeRu", "PfSuno", "PfRoborock", keys[a], keys[b]]
    .every(id => model.labels[id]?.startsWith("新增平台 · "))) return null;
  [keys[a], keys[b]] = [keys[b], keys[a]];
  const labels = Object.fromEntries(keys.map(id => [id, model.labels[id]]));
  const line = data => "  const labels = " + JSON.stringify(data) + ";";
  const source = model.source.replace(line(model.labels), () => line(labels));
  ensure(source !== model.source, "无法还原原有平台显示顺序。");
  return { ...model, labels, source };
}
function matchingLayout(template, model) {
  if (matchesTemplate(template, model.source)) return model;
  const other = alternateDisplay(model);
  return other && matchesTemplate(template, other.source) ? other : null;
}
const profileSource = (seed, script) => normalize(script).replace("const protectionSeed = null;",
  "const protectionSeed = " + JSON.stringify(seed ? shield.validate(seed) : null) + ";");
function snapshot(code) {
  const text = normalize(code);
  const match = text.match(/^  const protectionSeed = (null|\{[^\n]+\});$/m);
  ensure(match && match[1].length < 650, "未识别的桌面防护脚本。");
  const data = JSON.parse(match[1]);
  ensure(match[1] === JSON.stringify(data === null ? null : shield.validate(data)), "防护批次格式错误。");
  return { data, template: text.replace(match[0], "  const protectionSeed = null;") };
}
function currentProfile(code) {
  const { data, template } = snapshot(code);
  const model = matchingLayout(template, full);
  ensure(model, "副本脚本与检查工具不是同一份模板。");
  return { seed: data, model };
}
function indexSeed(input) {
  const raw = require("node:fs").readFileSync(input, "utf8").trimEnd();
  const index = JSON.parse(raw);
  const seed = shield.fromIndex(index);
  const body = shield.bodyOf(raw, index);
  ensure(createHash("sha256").update(body).digest("hex").slice(0, 16) === seed.tag.slice(-16),
    "扩展索引的内容与批次不一致。");
  return seed;
}
const protectionId = (kind, i) => stable(kind + "/rrfilter." + ["phishing", "guarded"][i]);

// Only prepare a new object. No reads from subscriptions, writes to the GUI, or core launches.
function asNative(original, opts = {}) {
  return project(original, { ...opts, seed: opts.seed === undefined ? bundledSeed : opts.seed }, false);
}
function project(original, opts, previous, model = full) {
  const { labels, plan } = model;
  const p = structuredClone(original);
  ensure(p.experimental?.clash_api?.external_controller && p.experimental.cache_file
    && p.route?.rule_set && p.dns?.servers && Array.isArray(p.outbounds), "缺少 GUI 配置字段");
  ensure(!p.route.rule_set.some(s => s.tag.startsWith("rr.") || s.tag.startsWith("rrfilter.")) &&
    !p.outbounds.some(o => Object.values(labels).includes(o.tag)), "该配置已包含平台，请勿重复导入");
  ensure(p.route.rule_set.every(s => s.type === "remote" && s.format === "binary" &&
    /^https:\/\//.test(s.url)), "基础配置包含非 HTTPS 远程二进制规则，请选择其他基础配置。");
  if (!previous) foldStock(p);
  const local = p.dns.servers.find(s => s.tag === "Local-DNS");
  const remote = p.dns.servers.find(s => s.tag === "Remote-DNS");
  const preferred = p.outbounds.find(o => o.id === remote?.detour);
  const direct = p.outbounds.find(o => o.id === p.route.rules.find(r =>
    r.enable && r.type === "clash_mode" && r.payload === "direct")?.outbound);
  ensure(local && remote && preferred && direct && direct.outbounds[0]?.id === "direct",
    "请检查本地和远程 DNS、远程 DNS 代理组、直连组。");
  const options = baseChoices(p.outbounds);
  const proxyGroups = new Set();
  function hasSubscription(group) {
    if (!group || proxyGroups.has(group.id) || !["selector", "urltest"].includes(group.type)) return false;
    proxyGroups.add(group.id);
    return group.outbounds.some(ref => ref.type === "Built-in"
      ? hasSubscription(p.outbounds.find(o => o.id === ref.id)) : !!(ref.type && ref.id));
  }
  ensure(remote.id && remote.id !== local.id && p.dns.final === remote.id && remote.server &&
    ["tcp", "udp", "tls", "quic", "https", "h3"].includes(remote.type) && hasSubscription(preferred),
    "未知域名必须由 Remote-DNS 经现有代理组解析。请核对最终 DNS、服务器与代理组，原配置未改动。");
  const inputs = new Map();
  const filters = new Set();
  for (const group of p.outbounds) {
    for (const ref of group.outbounds || []) {
      if (ref.type === "Built-in") continue;
      filters.add(JSON.stringify([group.include || "", group.exclude || ""]));
      const k = ref.type === "Subscription" ? ref.id : ref.type + "/" + ref.tag;
      inputs.set(k, ref);
    }
  }
  ensure(inputs.size && filters.size === 1, "请统一引用订阅的组的筛选条件，或使用单脚本方式。");
  const [include, exclude] = JSON.parse([...filters][0]);
  const subscriptions = [...inputs.values()].filter(x => x.type === "Subscription" ||
    ![...inputs.values()].some(y => y.type === "Subscription" && y.id === x.type));
  const defaults = Object.fromEntries(plan.map(([id,,dir]) => [id, dir]));
  const nativeSelectors = Object.entries(labels).map(([id, tag]) => {
    const first = defaults[id] === "direct" ? { id: "direct", tag: "direct" }
      : defaults[id] === "reject" ? { id: "block", tag: "block" }
      : { id: preferred.id, tag: preferred.tag };
    return { id: stable(id), tag, type: "selector",
        outbounds: [...[first, ...(model.compact95 ? [] : options.filter(o => o.id !== first.id))].map(o => ({ type: "Built-in", ...o })),
        ...structuredClone(subscriptions)],
      interrupt_exist_connections: false, url: "", interval: "3m", tolerance: 150, include, exclude, icon: "", hidden: false };
  });
  p.outbounds.push(...nativeSelectors);
  ensure(distinct(p.outbounds.map(o => o.id)) && distinct(p.outbounds.map(o => o.tag)), "出站重名");
  const layout = protection(opts.seed?.counts);
  const active = new Set(layout.ids(layout.initial).map(id => layout.url(id)));
  const lib = resources(opts.seed, previous, model).filter(r => r.url.startsWith(feed) || active.has(r.url));
  const sets = lib.map(r => ({ id: r.id, tag: r.path.slice("data/rulesets/".length, -4), type: "remote",
    format: r.format, url: r.url, http_client: "", update_interval: "1d", rules: "", path: "" }));
  // Keeping a library item cannot restore a missing profile-local rule set.
  // Both upgrade and audit rebuild the profile through this path.
  if (!previous) checkShardBindings(p, sets);
  const managedURLs = new Set(sets.map(s => s.url));
  ensure(!p.route.rule_set.some(s => managedURLs.has(s.url)), "原配置已引用相同的远程规则集，请先核对重复地址。");
  p.route.rule_set = [...sets, ...p.route.rule_set];
  ensure(distinct(p.route.rule_set.map(s => s.id)) && distinct(p.route.rule_set.map(s => s.tag)), "规则集标签或 ID 重复");
  const routes = [], dns = [];
  const adBoundary = plan.some(([id]) => id === "ads-cn-extra") ? "ads-cn-extra" : "PfAdsSafe";
  for (const [id, part, dir, file] of plan) {
    if (!previous && part === "names" && (id === "PfTaboola" || id === adBoundary)) {
      for (const [i, match] of layout.conditions(layout.initial).entries()) {
        if (id !== (model.legacyProtection || match.type === "logical" ? adBoundary : layout.anchor(match))) continue;
        const common = { type: "inline", enable: true, payload: JSON.stringify(match), invert: false };
        routes.push({ ...common, id: protectionId("route", i), action: "reject", outbound: "default",
          sniffer: [], strategy: "default", server: "" });
        dns.push({ ...common, id: protectionId("dns", i), action: "predefined", server: '{"rcode":"NXDOMAIN"}',
          match_response: "", tag: "", disable_cache: false, client_subnet: "" });
      }
    }
    const tag = key(id, part);
    const owner = model.alias?.[id] || id;
    const reject = dir === "reject" && !labels[owner];
    const dest = labels[owner] ? stable(owner) : dir === "direct" ? direct.id : preferred.id;
    const rule = { type: part === "protocol" ? "protocol" : "rule_set", enable: true,
      payload: part === "protocol" ? file : stable(tag), invert: false };
    routes.push({ ...rule, id: stable("route/" + tag), action: reject ? "reject" : "route",
      outbound: reject ? "default" : dest, sniffer: [], strategy: "default", server: "" });
    if (part === "names") {
      dns.push({ ...rule, id: stable("dns/" + tag), action: dir === "reject" ? "predefined" : "route",
        server: dir === "reject" ? '{"rcode":"NXDOMAIN"}' : dir === "direct" ? local.id : remote.id,
        match_response: "", tag: "", disable_cache: false, client_subnet: "" });
    }
  }
  p.route.rules = insertAtMarker(p.route.rules, routes);
  p.dns.rules = insertAtMarker(p.dns.rules, dns);
  checkDNSFallback(original.dns.rules.filter(r => r.enable && !r.match_response && r.type !== "InsertionPoint")
    .map(r => ({ ...guiCondition(r), action: r.action, server: r.server })), remote.id);
  const freshId = () => "ID_" + randomBytes(8).toString("hex");
  p.id = opts.id || freshId();
  p.name = opts.name || full.name;
  p.experimental.cache_file.cache_id = opts.cacheId || freshId();
  if (!previous) p.script = { ...p.script, code: profileSource(opts.seed, model.source || source) };
  return p;
}


const defaultScript = /^const onGenerate\s*=\s*async\s*\(config\)\s*=>\s*\{\s*return config;?\s*\};?$/;
function libraryLookup(library) {
  // Compare path spellings without resolving or opening user-supplied paths.
  // Use positions so a YAML alias repeated twice is still a duplicate.
  const win = require("node:path").win32;
  const keys = r => ["id:" + r.id, "url:" + r.url,
    "path:" + (typeof r.path === "string" ? win.normalize(r.path).toLowerCase() : "")];
  const byKey = new Map();
  library.forEach((row, index) => {
    for (const k of keys(row)) {
      if (!byKey.has(k)) byKey.set(k, []);
      byKey.get(k).push(index);
    }
  });
  return row => Array.from(new Set(keys(row).flatMap(k => byKey.get(k) || [])), i => library[i]);
}

// Old drafts may already contain a newer seed alongside an obsolete library
// row. Reconstruct all supported shard identities from this template instead
// of trusting the old seed alone. Never remove files or read a library path.
function reconcileShards(library, seed, profiles, target, mode) {
  const wanted = new Set(filterResources(seed?.counts).map(r => r.id));
  const removed = new Set(), retainedShards = [], removedShards = [];
  const lookup = libraryLookup(library);
  const unknown = profiles.some(p => {
    if (!Array.isArray(p.route?.rule_set)) return true;
    if (p.mixin && (typeof p.mixin !== "object" || Array.isArray(p.mixin))) return true;
    const config = p.mixin == null ? "" : p.mixin.config;
    if (typeof config !== "string" || config.trim()) return true;
    if (p === target || !p.script) return false;
    const code = p.script.code;
    return typeof code !== "string" || !!code.trim() && !defaultScript.test(code.trim());
  });
  // Local GUI rule sets store the library ID in path. Also cover nested
  // route/DNS payloads, paths, URLs and references outside the usual fields.
  let references;
  for (const row of filterResources(maxSlots)) {
    if (wanted.has(row.id)) continue;
    const id = row.url.split("/").at(-1).slice(0, -4);
    const matches = lookup(row);
    if (!matches.length) continue;
    const [item] = matches;
    // GUI updates the timestamp after downloading a binary. Any other
    // difference (including an extra field) may be a user's customization.
    const original = Number.isSafeInteger(item.updateTime) && item.updateTime >= 0 &&
      equal(item, { ...row, updateTime: item.updateTime });
    let reason;
    if (matches.length !== 1) reason = "标识、地址或缓存路径冲突";
    else if (!original) reason = "登记已修改或无法确认归属";
    else if (unknown) reason = "其他配置或混入可能动态引用";
    else {
      references ??= JSON.stringify(profiles).toLowerCase();
      // A generated name ending in " · 20" is not a reference to " · 2".
      const mentions = text => [row.id, id, JSON.stringify(row.name)].some(k => text.includes(k.toLowerCase()));
      if (mentions(references) || library.some(r => r !== item && mentions(JSON.stringify(r).toLowerCase())))
        reason = "配置或其他登记仍有引用";
      else if (mode === "install") reason = "首次创建副本，保留已有登记";
    }
    if (reason) retainedShards.push({ id, reason });
    else {
      removed.add(item);
      removedShards.push(id);
    }
  }
  ensure(mode !== "audit" || !removed.size,
    "顶栏仍有未引用的旧防护分片（" + removedShards.join("、") + "），请用同批索引重新升级草稿。");
  const report = {};
  if (removed.size) report.removedShards = removedShards;
  if (retainedShards.length) report.retainedShards = retainedShards;
  return { library: library.filter(r => !removed.has(r)), report };
}

function mergeLibrary(existing, seed) {
  const all = structuredClone(existing || []);
  ensure(Array.isArray(all), "规则集清单格式错误。");
  // resources() has already checked uniqueness among all incoming rows.
  const lookup = libraryLookup(all);
  for (const row of resources(seed)) {
    const matches = lookup(row);
    ensure(matches.length <= 1, "已有重复的规则集记录，请先核对 ID、地址和缓存路径。");
    const [match] = matches;
    if (match?.id === row.id) {
      ensure(["id", "url", "format", "type", "path"].every(k => match[k] === row[k]) && !match.disabled,
        "已有同名规则集被修改或停用，请先核实。");
      continue;
    }
    ensure(!match && !all.some(x => x.name === row.name), "已有同源规则集，请先检查以免重复。");
    all.push(row);
  }
  return all;
}

function libraryText() {
  return resources().map(x => "- " + JSON.stringify(x) + "\n").join("");
}

// Migrate a verified, previously generated 95-platform copy in memory. Only
// our known rows are removed from this clone. No profile on disk is replaced.
function baseProfile(input) {
  const p = structuredClone(input);
  const code = (p.script?.code || "").replaceAll("\r\n", "\n").trimEnd();
  ensure(!p.mixin?.config?.trim(), "所选配置有自定义混入，请先准备一个干净的基础配置。");
  if (!code || defaultScript.test(code))
    return p;
  const digest = createHash("sha256").update(code).digest("hex");
  ensure(code === compact.source.replaceAll("\r\n", "\n").trimEnd() ||
    digest === "5dbd2838a0ebe3d26e0f7be8a669a305c28294f8bfb4d38d8e3bfc3ae5962135" || // last compact source before public web slots
    digest === "e897137b9a51f71adca9c8d9f90f51e858ef0759bff897e6984b5d42c7767ec5" || // compact source before child ordering
    digest === "d97c6b37533eafa4e122a1aca4e966942cd93d87fb4811068e05ce9f0eb9c973" || // rules-202612290344-f772ea8ce857
    digest === "470527905ec74752a0b5e455e4ab846f0592a8b2bc899abc55ef1beb87f97fcf" ||
    digest === "669fa611b17633b24453f057d10ac5ce8f624bcf49b78822c21e7a3b07f5e867" ||
    digest === "b3bd5578c20cd2104eb31ab3dcf28170bc7c7f349fb7f5f3ea51e94de665d119" ||
    digest === "b0fc776e56ceea4f03810255d4cc91afefb3ef8d5eb11c455ca7a9eee514a277" ||
    digest === "b828c8d1af58be7ea8213d0237402ac524a22944df7eb5c572f1ff2f9dcc13d0" ||
    digest === "f8735e9426dcd16ef048ba9f33a31078b7fafe3212941c75907b77a482f8f7fc",
    "所选配置含其他脚本，请选原始基础配置。");
  // Rebuild the 95-group bindings from the authenticated historical order.
  // An ID match alone cannot prove that a subscription or custom route is untouched.
  const plan = JSON.parse(code.match(/const plan = (\[[\s\S]*?\n  \]);/)[1]);
  const labels = JSON.parse(code.match(/const labels = (\{[\s\S]*?\n  \});/)[1]);
  const model = { ...compact, labels, plan, compact95: true };
  const { base } = unbind(p, true, null, model);
  base.script.code = "";
  return base;
}

const sha256 = text => createHash("sha256").update(text).digest("hex");
const legacyDigest = "b6ca749888b9376a675e03fe57c668e9ce3b04585c526d9b9120a371c718f2f8";
const reviewed = new Set([
  "2fd3acc2eb201ea389164e0f98e5cacb88a84d1089f21811d17e5e54813da237", // 44e79c5, before MrBeast
  "50596a117f946f6880e4079ed78291bc301066f1c9b6798cc0e3f2f4d06f7aa4", // reviewed baseline for daily additions
]);
// Exact normalized full templates, after protection seed validation. These
// releases already had regional protection and must not use the old guard layout.
const publishedDaily = new Set([
  "efeec1708b85d0af2c9b2ce44948f52c6a8d7306b280189074eaaa2e6c4aa53f", // rules-202612290344-f772ea8ce857
  "669d7e2c7ea5a555458be66dee170980c29caa2dc70a9f9cb1342f057201dfe0", // rules-202612300323-31b9b34a5bbf
  "f9b0e75abd1da3302bf3b59eb292d3f87f42412acb6b22bc5456e2eece689db7", // same policy, retained 1164 display order
]);

// Authenticate old daily builds without ever evaluating a profile. Restore
// only the same default-domain runs that edition.reconcile is allowed to sort.
// The complete script, including the reconstructed reserve offsets, must match.
function earlierEdition(template) {
  const { expand, families } = require("./full.cjs");
  const daily = families["新增平台"] || {};
  const labelsLine = template.match(/^  const labels = (\{.*\});$/m);
  const planLine = template.match(/^  const plan = (\[.*\]);$/m);
  if (!labelsLine || !planLine) return null;
  const ids = JSON.parse(labelsLine[1]);
  const order = JSON.parse(planLine[1]);
  if (!Array.isArray(order) || order.length > full.plan.length || !ids) return null;
  const rank = new Map(order.map(([id, part], i) => [key(id, part), i]));
  const movable = ([id, part, dir]) => part === "names" && dir === "default" &&
    Object.hasOwn(compact.labels, id) && id !== "PfOverseasRegion";
  const beforeReview = !order.some(([id]) => id.startsWith("reviewed-"));
  // Restore the original compact order before reconstructing reserve offsets.
  // A partially removed or reordered regional policy must not pass migration.
  const web = ["PfCiticsHk", "PfHkFinanceWeb", "PfHkPublicWeb", "PfHkMobileWeb", "PfFutuWeb", "PfFinanceWeb"];
  const count = web.filter(id => Object.hasOwn(ids, id)).length;
  if (count !== 0 && count !== web.length) return null;
  const omitted = new Set(count ? [] : web);
  const labels = Object.fromEntries(Object.entries(compact.labels).filter(([id]) => !omitted.has(id)));
  const plan = compact.plan.filter(([id]) => !omitted.has(id) && (!beforeReview || !id.startsWith("reviewed-")));
  for (let start = 0; start < plan.length;) {
    if (!movable(plan[start])) { start++; continue; }
    let end = start + 1;
    while (end < plan.length && movable(plan[end])) end++;
    const sorted = plan.slice(start, end).sort((a, b) => rank.get(key(a[0], a[1])) - rank.get(key(b[0], b[1])));
    plan.splice(start, sorted.length, ...sorted);
    start = end;
  }
  const removed = new Set(Object.keys(daily).filter(id => !Object.hasOwn(ids, id)));
  const groups = structuredClone(families);
  for (const members of Object.values(groups)) for (const id of omitted) delete members[id];
  for (const id of removed) delete groups["新增平台"][id];
  if (removed.size === Object.keys(daily).length) delete groups["新增平台"];
  const catalog = compact.catalog.filter(([id]) => !removed.has(id));
  const old = expand({ ...compact, labels, plan, catalog }, groups);
  const match = matchingLayout(template, old);
  if (match) return match;
  if (!beforeReview) return null;
  // Authenticate prior layouts against the original variable fields.
  // A digest of the surrounding program alone cannot authorize edited data.
  const fields = /^  const (labels|plan|reserves) = .+;$/gm;
  const digest = sha256(template.replace(fields, ""));
  const domesticAds = digest === "acec131f13133464f773334758720c14dc04c72784f10ccbb698a90986bf352a";
  const legacyProtection = digest === "cfa6d5f0495e144f536c3e8f8ad2f88b3cf676daa916b66f6e9a0fe09b2aa151";
  if (!domesticAds && !legacyProtection && digest !== "626cbe1f04349ae77f362f233212c27d15767b3395b2484b048ba859372ff2e2")
    return null;
  const prior = domesticAds ? old : expand({ ...compact, labels, plan, catalog }, groups, { beforeDomesticAds: true });
  if (!equal(template.match(fields), normalize(prior.source).match(fields))) return null;
  return { ...prior, legacyProtection };
}

// Authenticate the whole script with only its validated seed normalized.
function migration(code) {
  const previous = sha256(code) === legacyDigest;
  const { data, template } = previous ? { data: null, template: code } : snapshot(code);
  const matched = matchingLayout(template, full);
  if (matched) return { model: matched, previous, data };
  const digest = sha256(template);
  if (!previous && !reviewed.has(digest) && !publishedDaily.has(digest)) {
    const model = earlierEdition(template);
    ensure(model, "无法识别原有全量副本，请核对模板版本或自定义更改。");
    return { model, previous, data };
  }
  const labels = JSON.parse(template.match(/^  const labels = (\{.*\});$/m)[1]);
  const plan = JSON.parse(template.match(/^  const plan = (\[.*\]);$/m)[1]);
  return { model: { labels, plan, legacyProtection: reviewed.has(digest) }, previous, data };
}
// Only strip bindings we can reproduce exactly. A local customization is a
// reason to stop, never a reason to silently re-create its selector defaults.
function unbind(p, previous = false, seed, model = full) {
  const rows = model.plan;
  const tags = new Set(Object.keys(model.labels).map(stable));
  const sets = new Set(resources(seed, previous, model).map(r => r.id));
  const routes = new Set(rows.map(([id, part]) => stable("route/" + key(id, part))));
  const dns = new Set(rows.filter(r => r[1] === "names").map(([id, part]) => stable("dns/" + key(id, part))));
  if (!previous) for (const i of [0, 1]) {
    routes.add(protectionId("route", i));
    dns.add(protectionId("dns", i));
  }
  const base = structuredClone(p);
  const without = (items, ids) => items.filter(r => !ids.has(r.id));
  base.outbounds = without(base.outbounds, tags);
  base.route.rule_set = without(base.route.rule_set, sets);
  base.route.rules = without(base.route.rules, routes);
  base.dns.rules = without(base.dns.rules, dns);
  const opts = { id: p.id, cacheId: p.experimental.cache_file.cache_id, name: p.name, seed };
  const rebuilt = project(base, opts, previous, model);
  ensure(equal(p.outbounds, rebuilt.outbounds), "原生平台出站缺失或订阅引用不一致。");
  ensure(equal(p.route.rule_set, rebuilt.route.rule_set), "原生远程文件、地址或更新间隔不一致。");
  ensure(equal(p.route.rules, rebuilt.route.rules), "原生路由绑定或优先级不一致。");
  ensure(equal(p.dns.rules, rebuilt.dns.rules), "原生 DNS 绑定或优先级不一致。");
  return { base, opts, tags, routes, dns };
}
function upgrade(p, seed) {
  ensure(!p.mixin?.config?.trim() && p.id && p.experimental?.cache_file?.enabled && p.experimental.cache_file.cache_id,
    "现有全量副本有混入或缺少独立缓存。");
  const code = normalize(p.script?.code || "");
  const { previous, data: oldSeed, model } = migration(code);
  const { base, opts } = unbind(p, previous, oldSeed, model);
  const retained = Object.keys(model.labels);
  const preserves = candidate => equal(retained,
    Object.keys(candidate.labels).filter(id => Object.hasOwn(model.labels, id)));
  const layout = preserves(full) ? full : alternateDisplay(full);
  ensure(layout && preserves(layout), "升级将影响原有出站顺序，已中止。");
  const next = project(base, { ...opts, seed: seed || oldSeed || bundledSeed }, false, layout);
  const added = new Set(Object.keys(labels).filter(id => !Object.hasOwn(model.labels, id)).map(stable));
  ensure(equal(p.outbounds, next.outbounds.filter(o => !added.has(o.id))) &&
    next.outbounds.length === p.outbounds.length + added.size && equal(p.experimental, next.experimental),
    "升级将影响原有出站或缓存，已中止。");
  return next;
}

const hasFullScript = p => typeof p.script?.code === "string" && p.script.code.includes(full.marker);
// This utility emits a pair of drafts. It never writes to the live GUI directory.
function prepare(input, output, selection = "", options = {}) {
  const path = require("node:path");
  const fs = require("node:fs");
  const yaml = require("yaml");
  const isSame = require("node:util").isDeepStrictEqual;
  const clean = s => yaml.parse(s, { logLevel: "silent", maxAliasCount: 100 });
  const dir = fs.realpathSync(input);
  const dest = path.resolve(output);
  const parent = fs.realpathSync(path.dirname(dest));
  const relative = path.relative(dir, parent);
  ensure(!fs.existsSync(dest) && (path.isAbsolute(relative) || relative === ".." || relative.startsWith(".." + path.sep)),
    "输出必须是软件数据目录之外的新文件夹。");
  const read = key => fs.readFileSync(path.join(dir, key + ".yaml"), "utf8");
  const raw = read("profiles");
  const profiles = clean(raw);
  ensure(Array.isArray(profiles) && profiles.length, "没有可用的配置。");
  const chosen = selection ? null : clean(read("user"))?.kernel?.profile;
  const index = selection ? Number(selection) - 1 : profiles.findIndex(p => p.id === chosen);
  const base = profiles[index];
  ensure(Number.isInteger(index) && base && (!selection || /^[1-9][0-9]*$/.test(selection)), "请指定已有配置的序号，从 1 开始。");
  const copies = profiles.filter(p => p.name === full.name || hasFullScript(p));
  if (options.upgrade)
    ensure(copies.length === 1 && copies[0] === base && profiles.every(p => p === base ||
      (p.id !== base.id && p.experimental?.cache_file?.cache_id !== base.experimental?.cache_file?.cache_id)),
      "升级须选中唯一的全量平台副本，且配置和缓存标识不可冲突。");
  else ensure(!copies.length, "已存在全量平台副本，请勿重复生成。");
  ensure(base.experimental?.cache_file?.enabled && base.dns.servers.every(s => s.type !== "fakeip"
    || (base.dns.final !== s.id && !base.dns.rules.some(r => r.enable && r.server === s.id))),
    "需要普通 DNS 配置和独立的缓存文件。");
  const seed = options.index && indexSeed(options.index);
  const added = options.upgrade ? upgrade(base, seed) : asNative(baseProfile(base), { seed });
  const existing = fs.existsSync(path.join(dir, "rulesets.yaml")) ? clean(read("rulesets")) : [];
  const { seed: layoutSeed } = currentProfile(added.script.code);
  const encode = x => yaml.stringify(x, { lineWidth: 0, aliasDuplicateObjects: false });
  const next = profiles.slice();
  if (options.upgrade) next[index] = added;
  else next.push(added);
  const { library, report } = reconcileShards(mergeLibrary(existing, layoutSeed), layoutSeed, next, added,
    options.upgrade ? "upgrade" : "install");
  const result = options.upgrade ? encode(next) : raw + (raw.endsWith("\n") ? "" : "\n") + encode([added]);
  const records = encode(library);
  ensure(isSame(clean(result), next) && isSame(clean(records), library),
    "原配置格式无法无损追加，未生成副本。");
  fs.mkdirSync(dest, { mode: 0o700 });
  for (const [name, bytes] of [["profiles", result], ["rulesets", records]]) {
    fs.writeFileSync(path.join(dest, name + ".yaml"), bytes, { mode: 0o600, flag: "wx" });
  }
  return { previousProfiles: profiles.length, profiles: next.length, platforms: Object.keys(labels).length,
    httpBinary: resources(layoutSeed).length, libraryTotal: library.length, userSettingsChanged: false, ...report };
}

// Local, data-only verification. Never execute the profile script or read subscriptions.
function audit(input, sumsPath, extPath) {
  const fs = require("node:fs"), path = require("node:path");
  const yaml = require("yaml"), equal = require("node:util").isDeepStrictEqual;
  const dir = fs.realpathSync(input);
  const read = name => yaml.parse(fs.readFileSync(path.join(dir, name + ".yaml"), "utf8"),
    { logLevel: "silent", maxAliasCount: 100 });
  const profiles = read("profiles");
  const found = profiles.filter(hasFullScript);
  ensure(found.length === 1, "未找到唯一的平台副本，请检查配置文件。");
  const p = found[0];
  const { seed, model } = currentProfile(p.script.code);
  const cacheId = p.experimental?.cache_file?.cache_id;
  ensure(p.id && cacheId && p.experimental.cache_file.enabled && profiles.every(o => o === p ||
    (o.id !== p.id && o.experimental?.cache_file?.cache_id !== cacheId)), "副本的配置或缓存 ID 冲突。");
  const expected = resources(seed, false, model);
  ensure(fs.existsSync(path.join(dir, "rulesets.yaml")), "未找到原生规则库，请同时安装两份草稿。");
  const library = read("rulesets");
  ensure(Array.isArray(library), "原生规则库格式错误。");
  const { tags, routes, dns } = unbind(p, false, seed, model);
  const { report } = reconcileShards(library, seed, profiles, p, "audit");
  const sums = new Map();
  const extension = new Map();
  if (extPath) {
    const manifest = JSON.parse(fs.readFileSync(extPath, "utf8"));
    const current = indexSeed(extPath);
    ensure(sumsPath && createHash("sha256").update(fs.readFileSync(sumsPath)).digest("hex") ===
      manifest.core.client_checksums_sha256, "核心和扩展的校验批次不一致。");
    for (const r of [...shield.groups.flatMap(k => manifest.groups[k].shards),
      ...manifest.groups["balanced-combined"].ad_guards]) extension.set(shield.url(r.id), r.files.srs.sha256);
    ensure(!seed || current.tag !== seed.tag || equal(seed, current), "安装快照与清单冲突。");
    ensure(equal(filterResources(seed?.counts), filterResources(current.counts)),
      "安装快照与扩展索引的防护分片不一致，请使用同批索引升级草稿。");
  }
  if (sumsPath) {
    for (const line of fs.readFileSync(sumsPath, "utf8").replace(/^\uFEFF/, "").split(/\r?\n/)) {
      if (!line) continue;
      const m = /^([a-f0-9]{64})  (.+)$/.exec(line);
      ensure(m && !sums.has(m[2]), "校验清单格式错误或有重复项。");
      sums.set(m[2], m[1]);
    }
  }
  let files = 0, bytes = 0, verified = 0;
  const lookup = libraryLookup(library);
  for (const row of expected) {
    const matches = lookup(row);
    ensure(matches.length === 1 && !matches[0].disabled &&
      ["id", "type", "format", "url", "path"].every(k => matches[0][k] === row[k]),
      "规则库缺项、重复、禁用或地址不符，检查 " + row.name);
    // Read only the public filenames fixed by this template, never a path supplied in YAML.
    const file = path.join(dir, "rulesets", path.basename(row.path));
    if (!fs.existsSync(file)) {
      ensure(!sumsPath, "尚未下载文件，请先更新规则集，检查 " + row.name);
      continue;
    }
    const info = fs.lstatSync(file);
    ensure(info.isFile() && info.size > 4 && info.size <= 4 * 1024 * 1024, "规则文件类型或大小异常，检查 " + row.name);
    const data = fs.readFileSync(file);
    ensure(data.subarray(0, 3).toString() === "SRS", "文件缺少 SRS 标头，检查 " + row.name);
    files++;
    bytes += data.length;
    if (sumsPath) {
      const hash = row.url.startsWith(feed) ? sums.get(row.url.slice(feed.length)) : extension.get(row.url);
      ensure(createHash("sha256").update(data).digest("hex") === hash,
        "文件与指定的核心或扩展批次不一致，检查 " + row.name);
      verified++;
    }
  }
  return { platforms: tags.size, registered: expected.length, routeRules: routes.size, dnsRules: dns.size,
    remoteTotal: p.route.rule_set.filter(s => s.type === "remote").length,
    downloaded: files, missing: expected.length - files, bytes, sha256Verified: verified, ...report };
}

module.exports = { baseProfile, resources, asNative, mergeLibrary, prepare, libraryText, audit, indexSeed, upgrade };
if (require.main === module) {
  try {
    const warnRetained = info => {
      for (const { id, reason } of info.retainedShards || [])
        console.warn("已保留旧防护分片 " + id + "（" + reason + "），请复核顶栏更新。");
    };
    const args = process.argv.slice(2);
    if (args[0] === "--library" && args.length === 1) process.stdout.write(libraryText());
    else if (args[0] === "--check") {
      ensure([2, 4].includes(args.length), "用法 node native.cjs --check <数据目录或草稿目录> [feeds 校验清单 extensions 索引]");
      const info = audit(args[1], args[2], args[3]);
      console.log("原生绑定核对通过。", info);
      warnRetained(info);
      if (info.missing) console.log("部分 GUI 缓存尚未下载，可在规则集页更新。");
    } else {
      const upgrade = args[0] === "--upgrade";
      if (upgrade) args.shift();
      const index = args[0] === "--index" ? args.splice(0, 2)[1] : undefined;
      ensure(args.length === 2 || args.length === 3, "用法 node native.cjs [--upgrade] [--index 扩展索引] <GUI 数据目录> <新输出目录> [原配置序号]");
      const info = prepare(args[0], args[1], args[2], { upgrade, index });
      console.log("草稿生成并回读成功。未修改原文件。", info);
      warnRetained(info);
    }
  } catch (error) {
    // Never report YAML fragments, subscription identifiers, or private paths.
    const reason = error.code === "MODULE_NOT_FOUND" ? "请先在脚本目录执行 npm ci --ignore-scripts。"
      : (error instanceof Error && error.constructor === Error && !error.code && /^[\u4e00-\u9fff]/.test(error.message)
        ? error.message : "请检查输入格式、文件权限与输出路径。请勿上传私人文件。");
    console.error(reason);
    process.exitCode = 1;
  }
}
