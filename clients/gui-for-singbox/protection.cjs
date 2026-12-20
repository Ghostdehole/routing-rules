"use strict";
// This function is embedded verbatim in a native GUI generation script. No Node,
// user-supplied code, node data or subscription URLs enter the refresh request.
function protection(slotCounts) {
  const root = "https://raw.githubusercontent.com/Ghostdehole/routing-rules/";
  const cacheKey = "routing-rules/desktop/protection-edition";
  const groups = ["balanced-combined", "phishing-active", "global-pro", "cn-app-lite"];
  const guards = ["ad-guard-cn", "ad-guard-world"];
  const names = ["PRO + TIF Mini + 秋风", "活跃仿冒防护", "到期备用 · PRO", "到期备用 · 秋风"];
  const check = ok => { if (!ok) throw Error("桌面防护清单、有效期或分片不一致"); };
  const shard = (group, i) => group + "-" + String(i + 1).padStart(3, "0");
  const plain = counts => groups.map((k, n) => Array.from({ length: counts[n] }, (_, i) => shard(k, i)));
  // Snapshot of the native editor slots. The generated profile follows the
  // verified index at every generation, even if the number of shards changes.
  const slots = plain(slotCounts || [9, 1, 6, 1]);
  const library = slots.flatMap((items, n) => items.map((id, i) =>
    [id, names[n] + (items.length > 1 ? " · " + (i + 1) : "")])).concat([
    [guards[0], "广告例外 · 国内"], [guards[1], "广告例外 · 海外"]
  ]);
  const tag = id => "rrfilter." + id;
  const url = (id, edition = "extensions") => root + edition + "/sing-box/" + id + ".srs";
  const date = s => {
    const t = Date.parse(s);
    check(Number.isSafeInteger(t) && new Date(t).toISOString().replace(".000Z", "Z") === s);
    return t;
  };
  function validate(s) {
    check(s && /^extensions-\d{12}-[a-f0-9]{12}-[a-f0-9]{16}$/.test(s.tag));
    check(Array.isArray(s.counts) && s.counts.length === 4 && s.counts.every(n => Number.isInteger(n) && n >= 1 && n <= 32));
    check(Array.isArray(s.windows) && s.windows.length === 2);
    s.windows.forEach((pair, i) => {
      check(Array.isArray(pair) && pair.length === 2 && pair.every(v => typeof v === "string"));
      const lifetime = date(pair[1]) - date(pair[0]);
      check(lifetime > 0 && (i ? lifetime === 48 * 3600000 : lifetime <= 72 * 3600000));
    });
    return { tag: s.tag, counts: s.counts, windows: s.windows };
  }
  function fromIndex(x) {
    check(x?.schema === 1 && x.scope === "sidecar" && x.enabled === false && x.adg_filter_bytes === 0
      && x.shard_limit_bytes === 3145728 && x.pinned === root + x.tag + "/"
      && x.core.canonical_tag === "rules-" + x.tag.slice(11, -17));
    const combo = x.groups[groups[0]], phish = x.groups[groups[1]];
    check(combo.validity.timestamp_basis === "upstream_last_modified"
      && combo.validity.on_expiry.join(",") === "global-pro,cn-app-lite"
      && phish.source === "pd/dns/content_active.txt" && phish.validity.timestamp_basis === "last_file_commit"
      && phish.validity.on_expiry.length === 0);
    let bytes = 0;
    const part = (s, id) => {
      const a = s.files.srs;
      check(s.id === id && s.part === "names" && Number.isSafeInteger(s.count) && s.count > 0 &&
        a.path === "sing-box/" + id + ".srs" && /^[a-f0-9]{64}$/.test(a.sha256)
        && Number.isSafeInteger(a.bytes) && a.bytes > 4 && a.bytes <= x.shard_limit_bytes);
      bytes += a.bytes;
      return a.bytes;
    };
    check(combo.ad_guards.length === guards.length && !combo.ad_guard_for.includes("phishing-active")
      && [groups[0], groups[2], groups[3]].every(id => combo.ad_guard_for.includes(id)));
    guards.forEach((id, i) => {
      check(combo.ad_guards[i].count <= 2048);
      part(combo.ad_guards[i], id);
    });
    const counts = groups.map(id => {
      const g = x.groups[id];
      check(g.enabled === false && g.family === "filter" && g.policy === "reject" && g.part === "names"
        && g.shards.reduce((n, s, i) => n + part(s, shard(id, i)), 0) === g.srs_bytes
        && g.count > 0 && g.shards.reduce((n, s) => n + s.count, 0) === g.count);
      return g.shards.length;
    });
    check(bytes <= 12 * 1024 * 1024);
    return validate({ tag: x.tag, counts,
      windows: [combo, phish].map(g => [g.validity.source_utc, g.validity.expires_utc]) });
  }
  // Same compact-index integrity check as the release publisher. TLS and
  // a fixed origin establish provenance; a digest alone is not a signature.
  function bodyOf(raw, index) {
    let body = raw.trimEnd();
    check(body.length < 2 * 1024 * 1024);
    for (const k of ["tag", "download", "pinned"]) {
      const field = JSON.stringify(k) + ":" + JSON.stringify(index[k]) + ",";
      check(body.split(field).length === 2);
      body = body.replace(field, "");
    }
    return body;
  }
  // Only a small public edition descriptor is saved. Never take a host,
  // expression, path or outbound from either localStorage or the network.
  async function refresh(gui, seed) {
    let selected = seed && validate(seed);
    const newer = s => s.windows.every(w => date(w[0]) <= Date.now()) && (!selected ||
      (s.tag.slice(11, 23) >= selected.tag.slice(11, 23) && s.windows.every((w, i) => w[0] >= selected.windows[i][0])));
    try {
      const cached = JSON.parse(globalThis.localStorage?.getItem(cacheKey) || "null");
      if (cached && newer(validate(cached))) selected = validate(cached);
    } catch { /* retain the verified install snapshot */ }
    if (typeof gui?.HttpGet === "function") {
      try {
        const r = await gui.HttpGet(root + "extensions/index.json", {}, { Timeout: 5, Insecure: false, Redirect: false });
        check(r.status === 200);
        const raw = typeof r.body === "string" ? r.body : JSON.stringify(r.body);
        const x = JSON.parse(raw);
        const s = fromIndex(x);
        const digest = await globalThis.crypto.subtle.digest("SHA-256", new TextEncoder().encode(bodyOf(raw, x)));
        const prefix = Array.from(new Uint8Array(digest, 0, 8), b => b.toString(16).padStart(2, "0")).join("");
        check(s.tag.endsWith("-" + prefix));
        if (newer(s)) {
          selected = s;
          globalThis.localStorage?.setItem(cacheKey, JSON.stringify(s));
        }
      } catch { /* a failed refresh never renews an expiry */ }
    }
    return selected;
  }

  function selection(s, now = Date.now()) {
    const [combo, phishing, pro, light] = s ? plain(validate(s).counts) : slots;
    const live = i => s && date(s.windows[i][0]) <= now && now < date(s.windows[i][1]);
    return { ads: live(0) ? combo : [...pro, ...light], phishing: live(1) ? phishing : [], guards };
  }
  const initial = { ads: slots[0], phishing: slots[1], guards };
  const ids = selected => [...selected.phishing, ...selected.ads, ...selected.guards];
  function conditions(selected, key = tag) {
    const list = [];
    if (selected.phishing.length) list.push({ clash_mode: "rule", rule_set: selected.phishing.map(key) });
    list.push({ type: "logical", mode: "and", rules: [
      { clash_mode: "rule", rule_set: selected.ads.map(key) },
      { rule_set: selected.guards.map(key), invert: true }
    ] });
    return list;
  }
  function unwrap(sets, routes, dns) {
    const required = new Set(ids(initial).map(tag)), captured = new Map();
    sets = sets.filter(s => {
      if (!s.tag.startsWith("rrfilter.")) return true;
      const id = s.tag.slice(9);
      check(required.delete(s.tag) && s.type === "remote" && s.format === "binary"
        && s.url === url(id) && s.update_interval === "1d");
      captured.set(id, s);
      return false;
    });
    check(!required.size);
    function take(rules, isDNS) {
      const at = rules.findIndex(r => r.rule_set?.[0] === "rr.PfAdsSafe.names");
      const want = conditions(initial);
      check(at >= want.length);
      for (const [i, item] of want.entries()) {
        const row = rules[at - want.length + i];
        const { action, method, rcode, invert, ...condition } = row;
        check(!invert && (isDNS ? action === "predefined" && rcode === "NXDOMAIN" : action === "reject" && method === "default"));
        check(Object.keys(condition).length === Object.keys(item).length && Object.keys(item).every(k =>
          JSON.stringify(item[k]) === JSON.stringify(condition[k])));
      }
      return [...rules.slice(0, at - want.length), ...rules.slice(at)];
    }
    return { sets, routes: take(routes, false), dns: take(dns, true), captured };
  }

  function apply(s, captured, sets, routes, dns, now) {
    const selected = selection(s, now);
    // A fresh generation uses one immutable edition, including guards.
    // A new tag avoids reusing the previous edition's cached SRS.
    const key = id => tag(id) + (s ? "." + s.tag.slice(-16) : "");
    for (const id of ids(selected)) {
      const raw = captured.get(id) || captured.get(slots[0][0]);
      sets.push({ ...raw, tag: key(id), type: "remote", format: "binary", url: url(id, s?.tag), update_interval: "1d" });
    }
    for (const match of conditions(selected, key)) {
      routes.push({ ...match, action: "reject" });
      dns.push({ ...match, action: "predefined", rcode: "NXDOMAIN" });
    }
  }
  return { initial, ids, conditions, fromIndex, bodyOf, validate, refresh, selection, unwrap, apply, library, tag, url, groups, guards };
}
module.exports = { protection };
