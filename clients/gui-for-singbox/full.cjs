"use strict";
// Pure desktop projection. The compact policy, ordered slots and family names
// are public inputs. An outbound's display position never sets its priority.
const families = require("./families.json");
const priority = require("./precedence.json");
const { protection } = require("./protection.cjs");
// Only fully covered non-selector fallbacks are folded. Each daily check
// proves earlier coverage against the published binaries, not the titles.
const covered = {
  "gov-provinces-cn.names": [],
  "academic-ieee.names": ["PfIeee"],
  "academic-global.names": ["PfElsevier", "PfSpringer"],
  "shopping-global.names": ["PfAmazon", "PfDomesticRegion", "PfEbay", "PfShopify"],
  "payments-global.names": ["PfPaypal", "PfStripe", "PfWise"],
  "non-mainland.names": ["PfDomainsWorld"],
  "PfDomesticRegion.ranges": []
};
const encrypted = { "dns-public-cn": "direct", "dns-public-world": "default", "dot-doq": "default" };
const protectedIds = ["PfWechat", "PfEducationBistu", "PfEducationChaoxing", "PfLocalDirect"];
const marker = "// routing-rules/gui-platforms/native-full";
const name = "分流规则 · 全量平台出站";
const assert = (value, msg) => { if (!value) throw Error(msg); };

// An older, verified release has none of these groups. A partially published
// set must never produce a template that silently skips just one boundary.
function hasRegionalPolicy(plan) {
  const expected = [
    ["reviewed-world-specific", "default", "reviewed-cn-specific"],
    ["reviewed-cn-specific", "direct", "reviewed-world"],
    ["reviewed-world", "default", "shopping-cn"],
    ["reviewed-world-late", "default", "PfDomainsCn"]
  ];
  const count = plan.filter(([id]) => id.startsWith("reviewed-")).length;
  if (!count) return false;
  assert(count === expected.length && expected.every(([id, direction, next]) => {
    const i = plan.findIndex(r => r[0] === id);
    const row = plan[i];
    return row?.[1] === "names" && row[2] === direction && row[3] === "sing-box/" + id + ".srs" &&
      plan[i + 1]?.[0] === next && plan[i + 1][1] === "names";
  }), "跨端服务规则不完整或优先级错误");
  return true;
}

function expand(compact, groups = families, { beforeDomesticAds = false } = {}) {
  const { source, plan: base, labels: defaults, catalog } = compact;
  const regional = hasRegionalPolicy(base);
  const expected = new Set(Object.keys(defaults).filter(id => !protectedIds.includes(id)));
  const anchors = new Map(), controls = [];
  const promoted = new Set(Object.keys(compact.alias));
  for (const row of catalog) {
    const [id, , anchor] = row;
    if (anchor === "PfAdsSafe") {
      controls.push(row);
      continue;
    }
    assert(!expected.has(id) && !protectedIds.includes(id), "目录服务重复或与固定保护冲突 " + id);
    expected.add(id);
    if (promoted.delete(id)) {
      assert(anchor === "" && base.some(([key, part]) => key === id && part === "names"), "独立子服务与发布不一致 " + id);
      continue;
    }
    assert(["PfOverseasRegion", "hong-kong"].includes(anchor), "未知的服务优先级 " + id);
    if (!anchors.has(anchor)) anchors.set(anchor, []);
    anchors.get(anchor).push([id, "names", "default", "sing-box/" + id + ".srs"]);
  }
  const labels = {};
  for (const [family, services] of Object.entries(groups)) {
    assert(/[\u4e00-\u9fff]/.test(family) && Object.keys(services).length, "分类名称无效或没有服务");
    for (const [id, title] of Object.entries(services)) {
      assert(!protectedIds.includes(id), "固定保护不可作为选择器 " + id);
      assert(expected.delete(id) && typeof title === "string" && title.trim() === title && title,
        "分类中有重复、未知或无标题的服务 " + id);
      labels[id] = family + " · " + title;
    }
  }
  assert(!expected.size && !promoted.size, "分类缺少服务，请先按正式发布补齐 " + [...expected].join(", "));
  assert(new Set(Object.values(labels)).size === Object.keys(labels).length, "出站标题重复");
  const anchored = [];
  for (const row of base) {
    if (anchors.has(row[0])) {
      anchored.push(...anchors.get(row[0]));
      anchors.delete(row[0]);
    }
    anchored.push(row);
  }
  assert(!anchors.size, "缺少子服务插入位置");
  // Promoting the entire optional catalog also promotes parent lists like
  // Alphabet, Sony and NVIDIA. Move only reviewed desktop slots. Stable order
  // of base policy rows and all locked protection rules is preserved.
  const before = { ...priority.before };
  // The previous release had no boundary after the mainland policy. Only
  // use that order when reproducing a historical profile for migration.
  if (beforeDomesticAds) delete before.PfFigma;
  const moved = Object.values(before).flat();
  const extras = new Set(catalog.filter(r => r[2] && r[2] !== "PfAdsSafe").map(r => r[0]));
  assert(moved.every(k => extras.has(k)) && moved.length === new Set(moved).size,
    "重排只能移动独立服务，且每项只能移动一次");
  const postponed = new Map(anchored.filter(r => moved.includes(r[0])).map(r => [r[0], r]));
  assert(postponed.size === moved.length && priority.rejectByDefault.length === 1 &&
    priority.rejectByDefault[0] === "PfTaboola", "独立广告服务应保持默认拦截");
  const previous = [];
  for (const row of anchored) {
    if (moved.includes(row[0])) continue;
    if (row[1] === "names") for (const id of before[row[0]] ?? []) {
      const slot = postponed.get(id);
      assert(slot && slot[1] === "names", "分类锚点重复或失效 " + id);
      previous.push(priority.rejectByDefault.includes(id) ? [id, "names", "reject", slot[3]] : slot);
      postponed.delete(id);
    }
    previous.push(row);
  }
  assert(!postponed.size && previous.length === anchored.length, "存在没有安放的服务");
  // The native preset mirrors the enabled router option, independent of the
  // expiring protection bundles. The compact policy stays opt-in. Reconstruct
  // the old order only to authenticate a previously generated profile.
  if (!beforeDomesticAds) {
    const cn = previous.findIndex(([id, part]) => id === "PfDomesticRegion" && part === "names");
    assert(cn > 0 && before.PfFigma.every((id, i) => previous[cn + i + 1]?.[0] === id),
      "国内下载、授时与银行优先级已漂移");
    const slot = previous.findIndex(([id, part]) => id === "PfAdsSafe" && part === "names");
    assert(slot > 0 && previous[slot - 1][0] === "PfTaboola" &&
      !previous.some(([id]) => id === "ads-cn-extra"), "国内广告增强槽位缺失或重复");
    previous.splice(slot, 0, ["ads-cn-extra", "names", "reject", "sing-box/ads-cn-extra.srs"]);
  }
  // Use only the reviewed subset here. Optional services remain independent
  // and keep their original order for saved platform choices.
  const regionalPlatforms = [];
  if (regional) {
    const at = previous.findIndex(([id, part]) => id === "PfSteamCommunity" && part === "names");
    const ads = previous.findIndex(([id]) => id === "PfAdsSafe");
    assert(ads >= 0 && at > ads && !beforeDomesticAds, "跨端直连不能早于防护与游戏平台");
    for (const [id, part, dir] of previous.slice(at + 1)) {
      if (part === "names" && dir === "default" && extras.has(id)) regionalPlatforms.push(id);
    }
    assert(regionalPlatforms.length === extras.size - priority.rejectByDefault.length,
      "可选服务被移到跨端直连之前或方向已变更");
    const specific = previous.findIndex(([id]) => id === "reviewed-world-specific");
    assert(specific > at, "海外子服务优先级错误");
    const [world] = previous.splice(specific, 1);
    previous.splice(at + 1, 0, world, ["reviewed-cn", "names", "direct", "sing-box/reviewed-cn.srs"]);
  }
  const reserves = [], plan = [];
  for (const row of previous) {
    const [id, part, dir, file] = row;
    const owners = covered[id + "." + part];
    if (owners) {
      reserves.push([plan.length, row, owners]);
      continue;
    }
    plan.push([id, part, encrypted[id] || dir, file]);
  }
  assert(reserves.length === Object.keys(covered).length, "桌面去重清单与发布不符");
  const keys = new Set(plan.map(([id]) => id));
  assert(Object.keys(labels).every(id => keys.has(id)), "存在无路由的选择器");
  for (const id of protectedIds) {
    assert(keys.has(id) && plan.every(([key,, dir]) => key !== id || dir === "direct"), "直连保护变更 " + id);
  }
  // Keep the GUI script self-contained. Render only the data section of the
  // bundled template, never evaluate a script supplied by an existing profile.
  const parts = source.split(/  \/\/ (?:BEGIN|END) PLATFORM DATA/);
  assert(parts.length === 3, "平台模板边界不完整");
  // A full profile already has the reviewed order. Omit the compact-only
  // call from our bundled source so existing signed-off scripts stay identical.
  const body = parts[2].split(/^  orderSelectedChildren\(expanded, choices\);\r?\n/m);
  assert(body.length === 2, "精简目录排序入口不完整");
  const script = marker + "\n" + parts[0] + [
    "  const fullNative = true;",
    "  const protectionSeed = null;",
    "  const shield = (" + protection.toString() + ")(protectionSeed?.counts);",
    "  const reserves = " + JSON.stringify(reserves) + ";",
    "  const regionalPlatforms = new Set(" + JSON.stringify(regionalPlatforms) + ");",
    "  const labels = " + JSON.stringify(labels) + ";",
    "  const parent = {};",
    "  const plan = " + JSON.stringify(plan) + ";",
    "  const catalog = " + JSON.stringify(controls) + ";",
  ].join("\n") + body.join("");
  return { labels, plan, previous, reserves, regionalPlatforms, source: script, alias: {}, controls, protectedIds, marker, name };
}

module.exports = { expand, families, marker, name };
