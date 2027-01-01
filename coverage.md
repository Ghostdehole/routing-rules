# 扩展覆盖与变更报告

所有扩展默认关闭。原始数量按分组计数，分级包有重叠，不能相加当作全网去重总量。

- 核心版本 `rules-202612312203-d0a398f81846`，订阅快照 `feeds-202612312203-d0a398f81846-3a6a1c53ece9999b`。
- 公开白名单核查 29 个项目，读到 70 份文件，合并为 24,362 个不同主机名。与 PRO 待核项重合 50 个，自动放行 0 个。各源状态见 allowlists.json。{"archive":1,"current":28}
- 搜索与视频验收覆盖 35 个正常主机、3 个广告或上报主机，5 个仅观察。对比 4 种组合的路由与 DNS。
- 保留 7 项PassWall 核心接口及 17 个核心附件。ADG 过滤器新增 0 字节。
- 151 个可选包，183 个分片。最大 SRS 为 367,139 字节。
- PRO、TIF Mini、秋风的去重组合含 336,521 条，SRS 共 2,823,650 字节。
- 精确广告例外共 2662 个主机。命中后继续原有分流，TIF Mini 命中者剔除，仿冒防护单独判断。
- 扣除威胁命中前，广告例外按来源统计为国内 2,050 个，cn 片 2,048/2,048，海外 612 个，world 片 614/2,048。跨片存放 2 个，共余 1,434 个位置。两片合用，不指定出口。总量超限时中止发布。
- 另有 9 个经审核的广告例外后缀。只在合并威胁源前扣除广告项。
- 用 213,784 个服务域名条件核查 PRO，实际冲突已保护 69 个主机。另有 1,500 个重叠候选，仅供复核。详见 ad-review.json。
- 27 个已补策略位和 151 个扩展均完成四项检查。每个选项另有实际命中记录。
- 168 个可选软件与安全组，747 条匹配条件，已验证全部同时启用时的路由与 DNS 优先级。
- 海外未命中域名走代理和远程 DNS。路由与 DNS 检查覆盖已知样例，不证明所有域名都正确。
- 本报告只含离线验证。UDP 测试不代表真实游戏会话、语音或 IPv6 出口测试。

## 改造前的真实覆盖

| 专项 | 相关组 | 有单文件 | 进入默认顺序 | 旧样例胜出 |
|---|---:|---:|---:|---:|
| games | 69 | 69 | 23 | 9 |
| messaging | 5 | 5 | 3 | 0 |
| protocol | 14 | 14 | 7 | 7 |
| mainland | 9 | 9 | 9 | 7 |
| brand | 12 | 12 | 9 | 8 |

同一服务可能属于多个专项。旧样例按默认配置的最终胜出者计，不能用它推断是否有文件。

## 联机与 DNS

| 场景 | 路由与 DNS 配对 | 网络与端口 | 同时生效的业务组 |
|---|---:|---:|---:|
| baseline | 309 | 65 | 0 |
| strict | 309 | 65 | 0 |
| balanced | 309 | 193 | 122 |
| balanced-cn | 309 | 193 | 122 |
| balanced-strict | 309 | 193 | 122 |
| heavy-strict | 309 | 193 | 122 |

每个内核都只向本地模拟上游发包，使用合成结果测试正常查询、主备切换和两路同时失败。

- sing-box 1.14.9 完成 1934 项本地解析，意外进入模拟 ADG 的请求为 0。
- sing-box 1.14.7 完成 1934 项本地解析，意外进入模拟 ADG 的请求为 0。

- 8 个单平台优先于所属地区的组合通过验证。同时启用 27 个旧策略位时，各自样例均命中。
- Telegram 专用段仅作代理选择。官方地址并集与 8 个直连地址组无重叠，另有 14 个 IPv4 / IPv6 地址样例分别验证 TCP 和 UDP。
- 严格 STUN 拦截优先于游戏。海外 P2P、NAT 打洞及部分语音可能受到影响。
- PSN 未确认大陆专用 CDN，保留独立全球下载选择。Steam 与 Xbox 国区独立处理。
- 米哈游两条旧遥测记录属于已标注的日志端点，登录、匹配和游戏更新独立核验。

## 威胁包时效

以下均为 UTC。过期后重新生成选择时会跳过相关情报，组合包只保留 PRO 和秋风。已加载的静态文件无法自行撤销。

| 包 | 来源修改 | 建议刷新 | 停用 |
|---|---|---|---|
| balanced-combined | 2027-01-01T07:45:00Z | 2027-01-01T15:45:00Z | 2027-01-04T07:45:00Z |
| gateway-threat-ipv4 | 2027-01-01T08:12:29Z | 2027-01-01T16:12:29Z | 2027-01-03T08:12:29Z |
| phishing-active | 2027-01-01T00:47:22Z | 2027-01-01T08:47:22Z | 2027-01-03T00:47:22Z |
| threat-medium | 2027-01-01T07:44:00Z | 2027-01-01T15:44:00Z | 2027-01-04T07:44:00Z |
| threat-mini | 2027-01-01T07:45:00Z | 2027-01-01T15:45:00Z | 2027-01-04T07:45:00Z |

## 共享服务复核

暂缓下列来源中的冲突条件，不给域名新增放行或指定出站。独立威胁来源仍生效。

- `phishing-active` 本轮暂缓 1 条。
- `badware-hoster` 本轮暂缓 1 条。
- `bypass-strict` 本轮暂缓 1 条。

具体租户指标只按对应威胁源及其有效期生效。下表按去重前的来源行统计，业务冲突暂缓项需另行复核。上游排除与人工暂缓单独统计。

| 威胁包 | 保留 DDNS 子域 | 保留 Pages 子域 | 暂缓服务根域 | 暂缓关键主机及上级 | 暂缓其他业务冲突 |
|---|---:|---:|---:|---:|---:|
| `phishing-active` | 0 | 0 | 1 | 1 | 3 |
| `threat-medium` | 82 | 24 | 5 | 2 | 21 |
| `threat-mini` | 81 | 24 | 5 | 0 | 14 |

广告后缀例外在威胁包合并前生效，按 DNS 标签覆盖主域和子域。
`appattest.apple.com` · `dl.delivery.mp.microsoft.com` · `id.meeting.qq.com` · `id.tencentmeeting.cn` · `iproyal.com` · `push.apple.com` · `sso.meeting.qq.com` · `sso.tencentmeeting.cn` · `sso.voovmeeting.com`
- `global-pro` 从原始广告源扣除 1 条。
- `global-pro-plus` 从原始广告源扣除 1 条。

## 可选防护的实际重合范围

- 27 个域名包共有 1,471,315 条，按类型和值去重后有 641,315 条。再去掉已被父域后缀覆盖的条件，剩 600,872 条后缀、19,797 条精确主机。
- 2 个 IPv4 包共有 34,747 条网段。并集归并到 34,746 条网段，覆盖 40,905 个地址。
- 跨包并集共 655,415 条。统计包括互斥选项，不能作为推荐配置或路由器已启用数量。

下表对照同版 PRO、TIF Mini、秋风组合。只统计该组合未完全覆盖的域名条件。单条后缀可能覆盖多个主机。各行可重叠，不能相加，也不能据此判断误拦或威胁数量。

| 域名包 | 精确主机 | 后缀 | 组合未覆盖 | 与组合的关系 |
|---|---:|---:|---:|---|
| `badware-hoster` | 0 | 1,371 | 1,132 | 单独可选 |
| `balanced-combined` | 1 | 336,520 | 0 | 比较基准 |
| `betting-mini` | 0 | 74,038 | 73,570 | 单独可选 |
| `bypass-strict` | 0 | 14,931 | 14,466 | 单独可选 |
| `cn-app-lite` | 0 | 892 | 0 | 互斥 |
| `doh-names` | 0 | 3,335 | 3,267 | 单独可选 |
| `dynamic-hosts` | 0 | 1,784 | 1,650 | 单独可选 |
| `fraud` | 0 | 9,677 | 1 | 单独可选 |
| `global-pro` | 1 | 241,556 | 0 | 互斥 |
| `global-pro-plus` | 1 | 283,709 | 57,727 | 互斥 |
| `native-amazon` | 0 | 371 | 41 | 单独可选 |
| `native-apple` | 0 | 89 | 36 | 单独可选 |
| `native-huawei` | 0 | 147 | 2 | 单独可选 |
| `native-lgwebos` | 0 | 463 | 1 | 单独可选 |
| `native-oppo-realme` | 0 | 512 | 8 | 单独可选 |
| `native-roku` | 0 | 54 | 1 | 单独可选 |
| `native-samsung` | 0 | 194 | 9 | 单独可选 |
| `native-tiktok` | 0 | 179 | 1 | 单独可选 |
| `native-tiktok-extended` | 0 | 344 | 158 | 单独可选 |
| `native-vivo` | 0 | 299 | 5 | 单独可选 |
| `native-winoffice` | 0 | 396 | 48 | 单独可选 |
| `native-xiaomi` | 0 | 373 | 4 | 单独可选 |
| `phishing-active` | 24,871 | 0 | 21,799 | 单独可选 |
| `popup` | 1 | 74,653 | 12 | 单独可选 |
| `short-links` | 0 | 9,332 | 9,076 | 单独可选 |
| `threat-medium` | 0 | 260,008 | 127,802 | 互斥 |
| `threat-mini` | 0 | 131,213 | 0 | 互斥 |

## 分包与差异

首发没有对照的扩展以 “新增” 表示。SRS 字节数按单包所有分片相加。

| 标识 | 方向 | 匹配项 | 增减 | 分片 | SRS 字节 |
|---|---|---:|---:|---:|---:|
| `academic-acm` | proxy | 1 | +0 | 1 | 41 |
| `academic-arxiv` | proxy | 1 | +0 | 1 | 43 |
| `academic-elsevier` | proxy | 14 | +0 | 1 | 187 |
| `academic-ieee` | proxy | 54 | +0 | 1 | 488 |
| `academic-jstor` | proxy | 1 | +0 | 1 | 43 |
| `academic-sciencedirect` | proxy | 2 | +0 | 1 | 80 |
| `academic-springer` | proxy | 5 | +0 | 1 | 102 |
| `academic-wiley` | proxy | 2 | +0 | 1 | 60 |
| `ai-claude` | proxy | 19 | +0 | 1 | 270 |
| `ai-copilot` | proxy | 13 | +0 | 1 | 376 |
| `ai-cursor` | proxy | 5 | +0 | 1 | 94 |
| `ai-gemini` | proxy | 64 | +0 | 1 | 710 |
| `ai-grok` | proxy | 5 | +0 | 1 | 87 |
| `ai-huggingface` | proxy | 3 | +0 | 1 | 69 |
| `ai-openai` | proxy | 23 | +0 | 1 | 390 |
| `ai-perplexity` | proxy | 5 | +0 | 1 | 144 |
| `apple-intelligence` | proxy | 5 | +0 | 1 | 138 |
| `apple-private-relay` | proxy | 3 | +0 | 1 | 76 |
| `apple-update` | proxy | 21 | +0 | 1 | 227 |
| `badware-hoster` | reject | 1,371 | +2 | 1 | 8,759 |
| `balanced-combined` | reject | 336,521 | +1106 | 9 | 2,823,650 |
| `betting-mini` | reject | 74,038 | -3131 | 2 | 507,859 |
| `brand-feishu-cn` | direct | 2 | +0 | 1 | 65 |
| `brand-google-fcm` | proxy | 15 | +0 | 1 | 164 |
| `brand-lark` | proxy | 3 | +0 | 1 | 80 |
| `brand-ms-copilot` | proxy | 3 | +0 | 1 | 97 |
| `brand-onedrive` | proxy | 11 | +0 | 1 | 167 |
| `brand-tesla-cn` | direct | 4 | +0 | 1 | 90 |
| `brand-tesla-global` | proxy | 3 | +0 | 1 | 58 |
| `brand-windows-update` | direct | 5 | +0 | 1 | 138 |
| `broker-fidelity` | proxy | 1 | +0 | 1 | 47 |
| `broker-ibkr` | proxy | 21 | +0 | 1 | 312 |
| `broker-schwab` | proxy | 9 | +0 | 1 | 152 |
| `bulk-pcdn-cn` | direct | 2 | +0 | 1 | 78 |
| `bulk-storage-cn` | direct | 90 | +0 | 1 | 675 |
| `bulk-tracker-private` | direct | 126 | +0 | 1 | 1,034 |
| `bulk-tracker-public` | direct | 269 | +0 | 1 | 3,097 |
| `bypass-strict` | reject | 14,931 | +6 | 1 | 110,425 |
| `cdn-static` | proxy | 9 | +0 | 1 | 170 |
| `cloud-control-aws` | proxy | 5 | +0 | 1 | 114 |
| `cloud-control-azure` | proxy | 4 | +0 | 1 | 112 |
| `cloud-control-cloudflare` | proxy | 4 | +0 | 1 | 80 |
| `cloud-control-gcp` | proxy | 7 | +0 | 1 | 138 |
| `cn-ai` | direct | 12 | +0 | 1 | 181 |
| `cn-app-lite` | reject | 892 | +0 | 1 | 8,456 |
| `cn-apple-cdn` | direct | 6 | +0 | 1 | 103 |
| `cn-ecommerce` | direct | 6 | +0 | 1 | 102 |
| `cn-iot-auto` | direct | 4 | +0 | 1 | 84 |
| `cn-learning` | direct | 6 | +0 | 1 | 136 |
| `cn-storage-mirrors` | direct | 6 | +0 | 1 | 139 |
| `cn-video` | direct | 11 | +0 | 1 | 146 |
| `crypto-binance` | proxy | 46 | +0 | 1 | 514 |
| `crypto-coinbase` | proxy | 1 | +0 | 1 | 47 |
| `crypto-kraken` | proxy | 1 | +0 | 1 | 44 |
| `crypto-okx` | proxy | 9 | +0 | 1 | 144 |
| `dev-crates` | proxy | 2 | +0 | 1 | 53 |
| `dev-docker` | proxy | 6 | +0 | 1 | 207 |
| `dev-github` | proxy | 174 | +0 | 1 | 892 |
| `dev-gitlab` | proxy | 5 | +0 | 1 | 135 |
| `dev-npm` | proxy | 3 | +0 | 1 | 76 |
| `dev-pypi` | proxy | 3 | +0 | 1 | 72 |
| `doh-ip` | reject | 1,953 | +2 | 1 | 6,935 |
| `doh-names` | reject | 3,335 | +0 | 1 | 30,192 |
| `dynamic-hosts` | reject | 1,784 | -1 | 1 | 11,701 |
| `fraud` | reject | 9,677 | -11 | 1 | 73,619 |
| `games-ace-cn` | direct | 4 | +0 | 1 | 60 |
| `games-battlenet` | proxy | 26 | +0 | 1 | 364 |
| `games-battlenet-cn` | direct | 2 | +0 | 1 | 67 |
| `games-battlenet-download` | proxy | 8 | +0 | 1 | 143 |
| `games-battlenet-download-cn` | direct | 6 | +0 | 1 | 119 |
| `games-ea` | proxy | 154 | +0 | 1 | 1,571 |
| `games-ea-download` | proxy | 1 | +0 | 1 | 55 |
| `games-epic` | proxy | 28 | +0 | 1 | 348 |
| `games-epic-download` | proxy | 8 | +0 | 1 | 185 |
| `games-epic-download-cn` | direct | 1 | +0 | 1 | 86 |
| `games-hoyoverse` | proxy | 9 | +0 | 1 | 164 |
| `games-mihoyo-cn` | direct | 15 | +0 | 1 | 185 |
| `games-netease-cn` | direct | 7 | +0 | 1 | 117 |
| `games-nintendo` | proxy | 112 | +0 | 1 | 1,229 |
| `games-nintendo-eshop` | proxy | 4 | +0 | 1 | 88 |
| `games-psn` | proxy | 4 | +0 | 1 | 115 |
| `games-psn-download` | proxy | 1 | +0 | 1 | 55 |
| `games-riot` | proxy | 74 | +0 | 1 | 803 |
| `games-riot-download` | proxy | 6 | +0 | 1 | 112 |
| `games-steam-china` | direct | 5 | +0 | 1 | 123 |
| `games-steam-community` | proxy | 2 | +0 | 1 | 86 |
| `games-steam-download` | proxy | 8 | +0 | 1 | 191 |
| `games-steam-download-cn` | direct | 10 | +0 | 1 | 243 |
| `games-steam-login` | proxy | 5 | +0 | 1 | 129 |
| `games-steam-store` | proxy | 1 | +0 | 1 | 56 |
| `games-taptap-cn` | direct | 5 | +0 | 1 | 85 |
| `games-taptap-global` | proxy | 2 | +0 | 1 | 74 |
| `games-tencent-cn` | direct | 8 | +0 | 1 | 99 |
| `games-ubisoft` | proxy | 31 | +0 | 1 | 286 |
| `games-ubisoft-download` | proxy | 3 | +0 | 1 | 107 |
| `games-ubisoft-download-cn` | direct | 2 | +0 | 1 | 114 |
| `games-wanmei-cn` | direct | 5 | +0 | 1 | 86 |
| `games-wegame-cn` | direct | 3 | +0 | 1 | 90 |
| `games-xbox` | proxy | 23 | +0 | 1 | 245 |
| `games-xbox-download` | proxy | 4 | +0 | 1 | 80 |
| `games-xbox-download-cn` | direct | 2 | +0 | 1 | 68 |
| `gateway-threat-ipv4` | reject | 32,794 | +171 | 1 | 89,072 |
| `global-pro` | reject | 241,557 | +229 | 7 | 2,055,107 |
| `global-pro-plus` | reject | 283,710 | +667 | 8 | 2,466,720 |
| `im-discord` | proxy | 28 | +0 | 1 | 418 |
| `im-discord-voice` | proxy | 3 | +0 | 1 | 107 |
| `im-line` | proxy | 20 | +0 | 1 | 259 |
| `im-signal` | proxy | 9 | +0 | 1 | 162 |
| `im-telegram` | proxy | 22 | +0 | 1 | 251 |
| `im-telegram-dc` | proxy | 11 | +0 | 1 | 117 |
| `im-whatsapp` | proxy | 3 | +0 | 1 | 77 |
| `media-eu` | proxy | 8 | +0 | 1 | 114 |
| `media-gb` | proxy | 31 | +0 | 1 | 361 |
| `media-hk` | proxy | 20 | +0 | 1 | 302 |
| `media-jp` | proxy | 37 | +0 | 1 | 361 |
| `media-sg` | proxy | 3 | +0 | 1 | 86 |
| `media-tw` | proxy | 26 | +0 | 1 | 331 |
| `media-us` | proxy | 10 | +0 | 1 | 164 |
| `mesh-ddns` | direct | 111 | +0 | 1 | 1,022 |
| `mesh-quickconnect` | direct | 2 | +0 | 1 | 73 |
| `mesh-tailscale` | direct | 3 | +0 | 1 | 79 |
| `mesh-zerotier` | direct | 1 | +0 | 1 | 47 |
| `native-amazon` | reject | 371 | +0 | 1 | 3,376 |
| `native-apple` | reject | 89 | +0 | 1 | 1,135 |
| `native-huawei` | reject | 147 | +0 | 1 | 2,058 |
| `native-lgwebos` | reject | 463 | +0 | 1 | 703 |
| `native-oppo-realme` | reject | 512 | +0 | 1 | 3,784 |
| `native-roku` | reject | 54 | +0 | 1 | 685 |
| `native-samsung` | reject | 194 | +0 | 1 | 2,211 |
| `native-tiktok` | reject | 179 | +0 | 1 | 1,809 |
| `native-tiktok-extended` | reject | 344 | +0 | 1 | 3,084 |
| `native-vivo` | reject | 299 | +0 | 1 | 1,528 |
| `native-winoffice` | reject | 396 | +0 | 1 | 3,392 |
| `native-xiaomi` | reject | 373 | +0 | 1 | 2,968 |
| `payments-paypal` | proxy | 5 | +0 | 1 | 119 |
| `payments-stripe` | proxy | 5 | +0 | 1 | 101 |
| `payments-wise` | proxy | 2 | +0 | 1 | 53 |
| `phishing-active` | reject | 24,871 | +234 | 1 | 179,773 |
| `popup` | reject | 74,654 | +376 | 2 | 572,867 |
| `short-links` | reject | 9,332 | -2 | 1 | 46,332 |
| `speedtest` | proxy | 21 | +0 | 1 | 315 |
| `stream-disney` | proxy | 4 | +0 | 1 | 129 |
| `stream-netflix` | proxy | 24 | +0 | 1 | 249 |
| `stream-primevideo` | proxy | 22 | +0 | 1 | 359 |
| `stream-spotify` | proxy | 25 | +0 | 1 | 370 |
| `stream-tiktok` | proxy | 39 | +0 | 1 | 515 |
| `stream-twitch` | proxy | 35 | +0 | 1 | 447 |
| `stream-youtube` | proxy | 191 | +0 | 1 | 1,234 |
| `threat-medium` | reject | 260,008 | +2633 | 7 | 1,977,051 |
| `threat-mini` | reject | 131,213 | +834 | 4 | 1,012,049 |
| `time-ntp-cn` | direct | 23 | +0 | 1 | 233 |

## 启用后会改变出口的业务样例

下列差异只在主动选择相应扩展时出现。过滤包的单项差异见 coverage.json。

| 扩展 | 原命中 | 原方向 | 选择后 |
|---|---|---|---|
| bulk-tracker-public | Final | proxy | direct |
| mesh-ddns | Final | proxy | direct |
| mesh-quickconnect | PfDomainsWorld | proxy | direct |
| mesh-tailscale | PfDomainsWorld | proxy | direct |
| mesh-zerotier | Final | proxy | direct |

## 旧策略位与样例

| 组 | 可选值 | 验证样例 |
|---|---|---|
| `PfNpmjs` | default, hy2 | `registry.npmjs.org` |
| `PfPython` | default, hy2 | `pypi.org` |
| `PfRust` | default, hy2 | `crates.io` |
| `PfPaypal` | default, hy2 | `www.paypal.com` |
| `PfStripe` | default, hy2 | `api.stripe.com` |
| `PfWise` | default, hy2 | `wise.com` |
| `PfIbkr` | default, hy2 | `www.interactivebrokers.com` |
| `PfSchwab` | default, hy2 | `www.schwab.com` |
| `PfOkx` | default, hy2 | `www.okx.com` |
| `PfBinance` | default, hy2 | `www.binance.com` |
| `PfIeee` | default, hy2 | `ieeexplore.ieee.org` |
| `PfSpringer` | default, hy2 | `link.springer.com` |
| `PfElsevier` | default, hy2 | `www.elsevier.com` |
| `PfSciencedirect` | default, hy2 | `www.sciencedirect.com` |
| `PfIcloudprivaterelay` | default, hy2 | `mask.icloud.com` |
| `PfAppleUpdate` | default, hy2 | `gdmf.apple.com` |
| `PfSpeedtest` | default, hy2 | `www.speedtest.net` |
| `PfTvb` | default, hy2 | `www.tvb.com` |
| `PfViu` | default, hy2 | `www.viu.com` |
| `PfBahamut` | default, hy2 | `www.gamer.com.tw` |
| `PfHamivideo` | default, hy2 | `hamivideo.hinet.net` |
| `PfTver` | default, hy2 | `tver.jp` |
| `PfAbema` | default, hy2 | `abema.tv` |
| `PfHulu` | default, hy2 | `www.hulu.com` |
| `PfBbc` | default, hy2 | `www.bbc.co.uk` |
| `ads-cn-extra` | reject | `1500020991.vodplayer.wxamedia.com` |
| `cn-bgp-agreement` | direct | `1.1.8.0` |
