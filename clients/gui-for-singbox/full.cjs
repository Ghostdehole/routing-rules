"use strict";
// Pure desktop projection. The compact policy, ordered slots and family names
// are public inputs. An outbound's display position never sets its priority.
const families = require("./families.json");
const protectedIds = ["PfWechat", "PfEducationBistu", "PfEducationChaoxing", "PfLocalDirect"];
const marker = "// routing-rules/gui-platforms/native-full";
const name = "分流规则 · 全量平台出站";
const assert = (value, msg) => { if (!value) throw Error(msg); };

function expand(compact, groups = families) {
  const { source, plan: base, labels: defaults, catalog } = compact;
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
  const plan = [];
  for (const row of base) {
    if (anchors.has(row[0])) {
      plan.push(...anchors.get(row[0]));
      anchors.delete(row[0]);
    }
    plan.push(row);
  }
  assert(!anchors.size, "缺少子服务插入位置");
  const keys = new Set(plan.map(([id]) => id));
  assert(Object.keys(labels).every(id => keys.has(id)), "存在无路由的选择器");
  for (const id of protectedIds) {
    assert(keys.has(id) && plan.every(([key,, dir]) => key !== id || dir === "direct"), "直连保护变更 " + id);
  }
  // Keep the GUI script self-contained. Render only the data section of the
  // bundled template, never evaluate a script supplied by an existing profile.
  const parts = source.split(/  \/\/ (?:BEGIN|END) PLATFORM DATA/);
  assert(parts.length === 3, "平台模板边界不完整");
  const script = marker + "\n" + parts[0] + [
    "  const fullNative = true;",
    "  const labels = " + JSON.stringify(labels) + ";",
    "  const parent = {};",
    "  const plan = " + JSON.stringify(plan) + ";",
    "  const catalog = " + JSON.stringify(controls) + ";",
  ].join("\n") + parts[2];
  return { labels, plan, source: script, alias: {}, controls, protectedIds, marker, name };
}

module.exports = { expand, families, marker, name };
