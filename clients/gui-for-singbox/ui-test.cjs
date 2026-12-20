"use strict";
// Headless UI smoke test. Uses only a disposable browser context and the synthetic profile.
const { chromium } = require("playwright-core");
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const { source } = require("./check-profile.cjs");
async function test() {
  const [sample, vue, screenshots] = process.argv.slice(2);
  const example = JSON.parse(fs.readFileSync(sample, "utf8"));
  assert.equal(example.experimental.cache_file.cache_id, "isolated-test");
  const browser = await chromium.launch({ headless: true, executablePath: process.env.BROWSER_PATH || undefined });
  try {
    const page = await browser.newPage({ viewport: { width: 1150, height: 790 } });
    page.setDefaultTimeout(4500);
    const errors = [];
    page.on("pageerror", err => errors.push(err.message));
    await page.route("**/*", route => route.request().url() === "http://localhost/fixture"
      ? route.fulfill({ contentType: "text/html", body: '<meta charset="utf-8"><style>body{font:14px system-ui;color:#23364f;background:#f4f7fb} main{margin:32px auto;padding:24px;box-shadow:0 6px 20px #0001;background:#fff;border-radius:14px} h2{margin:0 0 14px}</style><nav></nav><main></main>' })
      : route.abort());
    await page.goto("http://localhost/fixture");
    await page.addScriptTag({ path: vue });
    await page.evaluate(async ({ source, config }) => {
      const { createApp, h, reactive } = Vue;
      const profile = { id: "copy-A", script: { code: source }, experimental: config.experimental };
      const profiles = reactive({ profiles: [profile], currentProfile: profile });
      const nav = document.querySelector("nav");
      // The 1.29.0 CustomAction component reuses the first resolved action with a given ID
      // when the store removes and adds items in the same Vue update.
      const entries = Vue.ref([]);
      let cached = new Map();
      Vue.watch(entries, actions => {
        cached = new Map(actions.map(a => [a.id, cached.get(a.id) || a]));
        nav.replaceChildren();
        for (const item of cached.values()) {
          const button = document.createElement("button");
          button.textContent = item.componentSlots.default;
          button.onclick = item.componentProps.onClick;
          nav.append(button);
        }
      }, { deep: true });
      const app = {
        removeCustomActions: (_, id) => { entries.value = entries.value.filter(x => x.id !== id); },
        addCustomActions: (target, action) => {
          if (target !== "core_state") throw Error("Unknown slot");
          entries.value.push(action);
          return () => app.removeCustomActions(target, action.id);
        }
      };
      const kernel = { running: true, proxies: {} };
      window.Plugins = {
        useProfilesStore: () => profiles, useAppStore: () => app, useKernelApiStore: () => kernel,
        message: { success: () => {}, warn: () => {} },
        modal: (opts, slots) => {
          const elem = document.querySelector("main");
          const view = createApp({ render: () => [h("h2", opts.title), slots.default()] });
          elem.style.width = opts.width + "%";
          const close = () => {
            opts.afterClose?.(false);
            if (opts.destroyOnClose !== false) view.unmount();
          };
          return { open: () => view.mount(elem), close, destroy: () => { throw Error("Double dismissal"); } };
        }
      };
      const fn = new (Object.getPrototypeOf(async function () {}).constructor)("config", source + ";return await onGenerate(config)");
      window.preview = () => fn(config);
      window.switchProfile = () => profiles.currentProfile = { id: "copy-B" };
      window.replaceNode = (before, after) => {
        config.outbounds.find(o => o.tag === before).tag = after;
        for (const group of config.outbounds.filter(o => o.outbounds))
          group.outbounds = group.outbounds.map(t => t === before ? after : t);
        return preview();
      };
      await window.preview();
      await window.preview();
    }, { source, config: example });
    const button = text => page.getByRole("button", { name: text, exact: true });
    const select = id => page.locator('[data-platform="' + id + '"]');
    const search = page.getByRole("searchbox");
    await button("平台出站目录").click();
    await page.getByRole("button", { name: /^全部服务\s+1328$/ }).waitFor();
    assert.equal(await page.locator("select").count(), 0);
    if (screenshots) await page.screenshot({ path: path.join(screenshots, "directory.png") });
    await search.fill("Gmail");
    assert.equal(await select("PfGoogleGmail").locator("option").count(), 70);
    await select("PfGoogleGmail").selectOption("node:测试节点 2");
    await search.fill("Steam");
    await select("PfSteamCommunity").selectOption("node:测试节点 2");
    await select("PfSteamDownloadCn").selectOption("direct");
    if (screenshots) await page.screenshot({ path: path.join(screenshots, "steam.png") });
    await search.fill("PfOptQihooBrowser");
    assert.equal(await select("PfOptQihooBrowser").locator("option").count(), 2);
    await select("PfOptQihooBrowser").selectOption("reject");
    await search.fill("PfWechat");
    assert.equal(await page.locator("select").count(), 0);
    await search.fill("");
    await button("待保存 3").click();
    await page.setViewportSize({ width: 530, height: 740 });
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await button("保存选择").click();
    const report = await page.evaluate(async () => {
      const out = await preview();
      const row = id => out.route.rules.find(r => r.rule_set?.[0] === "rr." + id + ".names");
      const group = id => out.outbounds.find(o => o.tag === row(id).outbound);
      return [group("PfGoogleGmail").default, group("PfSteamCommunity").default, group("PfSteamDownloadCn").default,
        row("PfOptQihooBrowser").action, group("PfGoogleGmail").outbounds.length, localStorage.length];
    });
    assert.deepEqual(report, ["测试节点 2", "测试节点 2", "direct", "reject", 66, 1]);
    await button("平台出站目录").click();
    await search.fill("Gmail");
    assert.equal(await select("PfGoogleGmail").inputValue(), "node:测试节点 2");
    await select("PfGoogleGmail").selectOption("off");
    await button("撤销更改").click();
    assert.equal(await select("PfGoogleGmail").inputValue(), "node:测试节点 2");
    await button("关闭").click();
    await page.evaluate(() => replaceNode("测试节点 2", "更新后的节点"));
    await button("平台出站目录").click();
    await button("节点失效 2").click();
    assert.equal(await select("PfGoogleGmail").getByText("更新后的节点", { exact: true }).count(), 1);
    assert.equal(await select("PfSteamCommunity").locator("option:checked").isDisabled(), true);
    await button("关闭").click();
    await page.evaluate(() => switchProfile());
    await button("平台出站目录").waitFor({ state: "detached" });
    assert.deepEqual(errors, []);
    console.log("Vue UI passed: collapsed categories, search, 66 nodes, safe controls, save, undo, node refresh and profile change");
  } finally {
    await browser.close();
  }
}
test().catch(e => { console.error(e); process.exitCode = 1; });
