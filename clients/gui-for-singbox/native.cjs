"use strict";
// GUI.for.SingBox 1.29.0 stores the public HTTP library and the active remote
// definition separately. Both are derived from the same ordered policy here.
const { createHash, randomBytes } = require("node:crypto");
const { labels, plan, source } = require("./check-profile.cjs");
const feed = "https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/";
const groups = {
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
const owners = { PfAppleIntelligence: "PfApple", PfSteamStore: "PfSteam", PfSteamCommunity: "PfSteam" };
const ensure = (flag, msg) => { if (!flag) throw Error(msg); };
const distinct = fields => fields.every(x => x && typeof x === "string") && new Set(fields).size === fields.length;
const key = (id, part) => "rr." + id + "." + part;
const stable = tag => "ID_rr" + createHash("sha256").update(tag).digest("hex").slice(0, 12);
function resources() {
  const items = plan.filter(row => row[1] !== "protocol").map(([id, part, , file]) => {
    const tag = key(id, part);
    const title = labels[id] || groups[id];
    ensure(title && dimension[part] && /^(split|network|sing-box)\/[A-Za-z0-9_.-]+\.srs$/.test(file), tag);
    return { id: stable(tag), name: title + " · " + dimension[part], updateTime: 0,
      format: "binary", type: "Http", url: feed + file, count: 0,
      path: "data/rulesets/" + tag + ".srs", disabled: false };
  });
  for (const k of ["id", "name", "path", "url"]) ensure(distinct(items.map(x => x[k].toLowerCase())), "重复字段 " + k);
  // Sort the library by family only. Never sort route or DNS rules here.
  const rank = new Map(Object.keys(labels).map((id, index) => [id, index]));
  const weight = item => {
    const id = item.path.split(".")[1];
    return rank.get(owners[id] || id) ?? 999;
  };
  return items.sort((a, b) => weight(a) - weight(b));
}

function insertAtMarker(list, addition) {
  const at = list.findIndex(row => row.type === "InsertionPoint");
  const leading = list.slice(0, at).filter(row => row.enable);
  ensure(at >= 0 && ["direct", "global"].every(mode => leading.some(r => r.type === "clash_mode"
    && r.payload === mode && r.action === "route" && !r.invert))
    && leading.every(r => ["sniff", "hijack-dns", "route-options"].includes(r.action)
      || (r.type === "clash_mode" && ["direct", "global"].includes(r.payload))),
    "请使用保留全局、直连和插入点的 GUI 基础配置。");
  return [...list.slice(0, at + 1), ...addition, ...list.slice(at + 1)];
}

// Only prepare a new object. No reads from subscriptions, writes to the GUI, or core launches.
function asNative(original, opts = {}) {
  const p = structuredClone(original);
  ensure(p.experimental?.clash_api?.external_controller && p.experimental.cache_file
    && p.route?.rule_set && p.dns?.servers && Array.isArray(p.outbounds), "缺少 GUI 配置字段");
  ensure(!p.route.rule_set.some(s => s.tag.startsWith("rr.")) &&
    !p.outbounds.some(o => Object.values(labels).includes(o.tag)), "该配置已包含平台，请勿重复导入");
  const local = p.dns.servers.find(s => s.tag === "Local-DNS");
  const remote = p.dns.servers.find(s => s.tag === "Remote-DNS");
  const preferred = p.outbounds.find(o => o.id === remote?.detour);
  const direct = p.outbounds.find(o => o.id === p.route.rules.find(r =>
    r.enable && r.type === "clash_mode" && r.payload === "direct")?.outbound);
  ensure(local && remote && preferred && direct && direct.outbounds[0]?.id === "direct",
    "请检查本地和远程 DNS、远程 DNS 代理组、直连组。");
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
      outbounds: [{ type: "Built-in", ...first }, ...structuredClone(subscriptions)],
      interrupt_exist_connections: false, url: "", interval: "3m", tolerance: 150, include, exclude, icon: "", hidden: false };
  });
  p.outbounds.push(...nativeSelectors);
  ensure(distinct(p.outbounds.map(o => o.id)) && distinct(p.outbounds.map(o => o.tag)), "出站重名");
  const lib = resources();
  const sets = lib.map(r => ({ id: r.id, tag: r.path.slice("data/rulesets/".length, -4), type: "remote",
    format: r.format, url: r.url, http_client: "", update_interval: "1d", rules: "", path: "" }));
  p.route.rule_set = [...sets, ...p.route.rule_set];
  ensure(distinct(p.route.rule_set.map(s => s.id)) && distinct(p.route.rule_set.map(s => s.tag)), "规则集标签或 ID 重复");
  const routes = [], dns = [];
  for (const [id, part, dir, file] of plan) {
    const tag = key(id, part);
    const owner = owners[id] || id;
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
  const freshId = () => "ID_" + randomBytes(8).toString("hex");
  p.id = opts.id || freshId();
  p.name = opts.name || "分流规则 · 平台出站";
  p.experimental.cache_file.cache_id = opts.cacheId || freshId();
  p.script = { ...p.script, code: source.trimEnd() };
  return p;
}


function mergeLibrary(existing) {
  const all = structuredClone(existing || []);
  ensure(Array.isArray(all), "规则集清单格式错误。");
  for (const row of resources()) {
    const match = all.find(x => x.id === row.id);
    if (match) {
      ensure(["id", "url", "format", "type", "path"].every(k => match[k] === row[k]) && !match.disabled,
        "已有同名规则集被修改或停用，请先核实。");
      continue;
    }
    ensure(!all.some(x => x.url === row.url || x.name === row.name ||
      x.path?.toLowerCase() === row.path.toLowerCase()), "已有同源规则集，请先检查以免重复。");
    all.push(row);
  }
  return all;
}

function libraryText() {
  return resources().map(x => "- " + JSON.stringify(x) + "\n").join("");
}

// This utility emits a pair of drafts. It never writes to the live GUI directory.
function prepare(input, output, selection = "") {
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
  ensure(!profiles.some(p => p.name === "分流规则 · 平台出站" || p.script?.code?.includes("routing-rules/gui-platforms")),
    "已存在平台副本，请勿重复生成。");
  ensure(!base.mixin?.config?.trim() && (!base.script?.code?.trim()
    || /^const onGenerate\s*=\s*async\s*\(config\)\s*=>\s*\{\s*return config;?\s*\};?$/.test(base.script.code.trim())),
    "所选配置有自定义脚本或混入，请先准备一个干净的基础配置。");
  ensure(base.experimental?.cache_file?.enabled && base.dns.servers.every(s => s.type !== "fakeip"
    || (base.dns.final !== s.id && !base.dns.rules.some(r => r.enable && r.server === s.id))),
    "需要普通 DNS 配置和独立的缓存文件。");
  const added = asNative(base);
  const existing = fs.existsSync(path.join(dir, "rulesets.yaml")) ? clean(read("rulesets")) : [];
  const library = mergeLibrary(existing);
  const encode = x => yaml.stringify(x, { lineWidth: 0, aliasDuplicateObjects: false });
  const result = raw + (raw.endsWith("\n") ? "" : "\n") + encode([added]);
  const records = encode(library);
  ensure(isSame(clean(result), [...profiles, added]) && isSame(clean(records), library),
    "原配置格式无法无损追加，未生成副本。");
  fs.mkdirSync(dest, { mode: 0o700 });
  for (const [name, bytes] of [["profiles", result], ["rulesets", records]]) {
    fs.writeFileSync(path.join(dest, name + ".yaml"), bytes, { mode: 0o600, flag: "wx" });
  }
  return { previousProfiles: profiles.length, profiles: profiles.length + 1, platforms: Object.keys(labels).length,
    httpBinary: resources().length, libraryTotal: library.length, userSettingsChanged: false };
}

module.exports = { resources, asNative, mergeLibrary, prepare, libraryText };
if (require.main === module) {
  try {
    const args = process.argv.slice(2);
    if (args[0] === "--library" && args.length === 1) process.stdout.write(libraryText());
    else {
      ensure(args.length === 2 || args.length === 3, "用法 node native.cjs <GUI 数据目录> <新输出目录> [原配置序号]");
      console.log("草稿生成并回读成功。未修改原文件。", prepare(...args));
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
