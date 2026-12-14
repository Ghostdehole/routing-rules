# 扩展覆盖与变更报告

所有扩展默认关闭。原始数量按分组计数，分级包有重叠，不能相加当作全网去重总量。

- 核心版本 `rules-202612122204-55c6cb434ead`，订阅快照 `feeds-v1-202612122204-55c6cb434ead-aab949f21a3dd949`。
- 保留 7 项旧接口及 17 个核心附件。ADG 过滤器新增 0 字节。
- 147 个可选包，176 个分片。最大 SRS 为 356,967 字节。
- PRO、TIF Mini、秋风的去重组合含 323,502 条，SRS 共 2,720,340 字节。
- 27 个已补策略位和 147 个扩展均完成四项检查。每个选项另有实际命中记录。
- 海外未命中域名走代理和远程 DNS。路由与 DNS 检查覆盖已知样例，不证明所有域名都正确。
- 本报告只含离线验证。UDP 测试不代表真实游戏会话、语音或 IPv6 出口测试。

## 改造前的真实覆盖

| 专项 | 相关组 | 有单文件 | 进入默认顺序 | 旧样例胜出 |
|---|---:|---:|---:|---:|
| games | 68 | 68 | 23 | 9 |
| messaging | 5 | 5 | 3 | 0 |
| protocol | 14 | 14 | 7 | 7 |
| mainland | 9 | 9 | 9 | 7 |
| brand | 12 | 12 | 9 | 8 |

同一服务可能属于多个专项。旧样例按默认配置的最终胜出者计，不能用它推断是否有文件。

## 联机与 DNS

| 场景 | 路由与 DNS 配对 | 网络与端口 | 同时生效的业务组 |
|---|---:|---:|---:|
| baseline | 100 | 65 | 0 |
| strict | 100 | 65 | 0 |
| balanced | 100 | 193 | 122 |
| balanced-strict | 100 | 193 | 122 |
| heavy-strict | 100 | 193 | 122 |

- 8 个单平台优先于所属地区的组合通过验证。同时启用 27 个旧策略位时，各自样例均命中。
- Telegram 专用段仅作代理选择。官方地址并集与 8 个直连地址组无重叠，另有 14 个 IPv4 / IPv6 地址样例分别验证 TCP 和 UDP。
- 严格 STUN 拦截优先于游戏。海外 P2P、NAT 打洞及部分语音可能受到影响。
- PSN 未确认大陆专用 CDN，保留独立全球下载选择。Steam 与 Xbox 国区独立处理。
- 米哈游两条旧遥测记录属于已标注的日志端点，登录、匹配和游戏更新独立核验。

## 分包与差异

首发没有对照的扩展以 “新增” 表示。SRS 字节数按单包所有分片相加。

| 标识 | 方向 | 匹配项 | 增减 | 分片 | SRS 字节 |
|---|---|---:|---:|---:|---:|
| `academic-acm` | proxy | 1 | 新增 | 1 | 41 |
| `academic-arxiv` | proxy | 1 | 新增 | 1 | 43 |
| `academic-elsevier` | proxy | 14 | 新增 | 1 | 187 |
| `academic-ieee` | proxy | 54 | 新增 | 1 | 488 |
| `academic-jstor` | proxy | 1 | 新增 | 1 | 43 |
| `academic-sciencedirect` | proxy | 2 | 新增 | 1 | 80 |
| `academic-springer` | proxy | 5 | 新增 | 1 | 102 |
| `academic-wiley` | proxy | 2 | 新增 | 1 | 60 |
| `ai-claude` | proxy | 19 | 新增 | 1 | 270 |
| `ai-copilot` | proxy | 5 | 新增 | 1 | 208 |
| `ai-cursor` | proxy | 5 | 新增 | 1 | 94 |
| `ai-gemini` | proxy | 57 | 新增 | 1 | 676 |
| `ai-grok` | proxy | 5 | 新增 | 1 | 87 |
| `ai-huggingface` | proxy | 3 | 新增 | 1 | 69 |
| `ai-openai` | proxy | 22 | 新增 | 1 | 375 |
| `ai-perplexity` | proxy | 5 | 新增 | 1 | 144 |
| `apple-intelligence` | proxy | 4 | 新增 | 1 | 125 |
| `apple-private-relay` | proxy | 3 | 新增 | 1 | 76 |
| `apple-update` | proxy | 21 | 新增 | 1 | 227 |
| `badware-hoster` | reject | 1,386 | 新增 | 1 | 8,852 |
| `balanced-combined` | reject | 323,502 | 新增 | 9 | 2,720,340 |
| `brand-feishu-cn` | direct | 2 | 新增 | 1 | 65 |
| `brand-google-fcm` | proxy | 15 | 新增 | 1 | 164 |
| `brand-lark` | proxy | 3 | 新增 | 1 | 80 |
| `brand-ms-copilot` | proxy | 3 | 新增 | 1 | 97 |
| `brand-onedrive` | proxy | 11 | 新增 | 1 | 167 |
| `brand-tesla-cn` | direct | 4 | 新增 | 1 | 90 |
| `brand-tesla-global` | proxy | 3 | 新增 | 1 | 58 |
| `brand-windows-update` | direct | 5 | 新增 | 1 | 138 |
| `broker-fidelity` | proxy | 1 | 新增 | 1 | 47 |
| `broker-ibkr` | proxy | 21 | 新增 | 1 | 312 |
| `broker-schwab` | proxy | 9 | 新增 | 1 | 152 |
| `bulk-pcdn-cn` | direct | 2 | 新增 | 1 | 78 |
| `bulk-storage-cn` | direct | 91 | 新增 | 1 | 690 |
| `bulk-tracker-private` | direct | 126 | 新增 | 1 | 1,034 |
| `bulk-tracker-public` | direct | 262 | 新增 | 1 | 2,995 |
| `bypass-strict` | reject | 15,386 | 新增 | 1 | 112,150 |
| `cdn-static` | proxy | 9 | 新增 | 1 | 170 |
| `cloud-control-aws` | proxy | 5 | 新增 | 1 | 114 |
| `cloud-control-azure` | proxy | 4 | 新增 | 1 | 112 |
| `cloud-control-cloudflare` | proxy | 4 | 新增 | 1 | 80 |
| `cloud-control-gcp` | proxy | 7 | 新增 | 1 | 138 |
| `cn-ai` | direct | 12 | 新增 | 1 | 181 |
| `cn-app-lite` | reject | 856 | 新增 | 1 | 8,204 |
| `cn-apple-cdn` | direct | 6 | 新增 | 1 | 103 |
| `cn-ecommerce` | direct | 6 | 新增 | 1 | 102 |
| `cn-iot-auto` | direct | 4 | 新增 | 1 | 84 |
| `cn-learning` | direct | 6 | 新增 | 1 | 136 |
| `cn-storage-mirrors` | direct | 6 | 新增 | 1 | 139 |
| `cn-video` | direct | 11 | 新增 | 1 | 146 |
| `crypto-binance` | proxy | 45 | 新增 | 1 | 499 |
| `crypto-coinbase` | proxy | 1 | 新增 | 1 | 47 |
| `crypto-kraken` | proxy | 1 | 新增 | 1 | 44 |
| `crypto-okx` | proxy | 9 | 新增 | 1 | 144 |
| `dev-crates` | proxy | 2 | 新增 | 1 | 53 |
| `dev-docker` | proxy | 6 | 新增 | 1 | 207 |
| `dev-github` | proxy | 54 | 新增 | 1 | 662 |
| `dev-gitlab` | proxy | 5 | 新增 | 1 | 135 |
| `dev-npm` | proxy | 3 | 新增 | 1 | 76 |
| `dev-pypi` | proxy | 3 | 新增 | 1 | 72 |
| `doh-ip` | reject | 1,350 | 新增 | 1 | 4,888 |
| `doh-names` | reject | 3,371 | 新增 | 1 | 30,126 |
| `fraud` | reject | 9,933 | 新增 | 1 | 75,303 |
| `games-ace-cn` | direct | 4 | 新增 | 1 | 60 |
| `games-battlenet` | proxy | 25 | 新增 | 1 | 364 |
| `games-battlenet-cn` | direct | 2 | 新增 | 1 | 67 |
| `games-battlenet-download` | proxy | 8 | 新增 | 1 | 143 |
| `games-battlenet-download-cn` | direct | 6 | 新增 | 1 | 119 |
| `games-ea` | proxy | 154 | 新增 | 1 | 1,571 |
| `games-ea-download` | proxy | 1 | 新增 | 1 | 55 |
| `games-epic` | proxy | 28 | 新增 | 1 | 348 |
| `games-epic-download` | proxy | 8 | 新增 | 1 | 185 |
| `games-epic-download-cn` | direct | 1 | 新增 | 1 | 86 |
| `games-hoyoverse` | proxy | 8 | 新增 | 1 | 142 |
| `games-mihoyo-cn` | direct | 15 | 新增 | 1 | 185 |
| `games-netease-cn` | direct | 7 | 新增 | 1 | 117 |
| `games-nintendo` | proxy | 112 | 新增 | 1 | 1,229 |
| `games-nintendo-eshop` | proxy | 4 | 新增 | 1 | 88 |
| `games-psn` | proxy | 4 | 新增 | 1 | 115 |
| `games-psn-download` | proxy | 1 | 新增 | 1 | 55 |
| `games-riot` | proxy | 52 | 新增 | 1 | 599 |
| `games-riot-download` | proxy | 6 | 新增 | 1 | 112 |
| `games-steam-china` | direct | 5 | 新增 | 1 | 123 |
| `games-steam-community` | proxy | 2 | 新增 | 1 | 86 |
| `games-steam-download` | proxy | 8 | 新增 | 1 | 191 |
| `games-steam-download-cn` | direct | 10 | 新增 | 1 | 243 |
| `games-steam-login` | proxy | 5 | 新增 | 1 | 129 |
| `games-steam-store` | proxy | 1 | 新增 | 1 | 56 |
| `games-taptap-cn` | direct | 5 | 新增 | 1 | 85 |
| `games-taptap-global` | proxy | 1 | 新增 | 1 | 43 |
| `games-tencent-cn` | direct | 8 | 新增 | 1 | 99 |
| `games-ubisoft` | proxy | 31 | 新增 | 1 | 286 |
| `games-ubisoft-download` | proxy | 3 | 新增 | 1 | 107 |
| `games-ubisoft-download-cn` | direct | 2 | 新增 | 1 | 114 |
| `games-wanmei-cn` | direct | 5 | 新增 | 1 | 86 |
| `games-wegame-cn` | direct | 3 | 新增 | 1 | 90 |
| `games-xbox` | proxy | 23 | 新增 | 1 | 245 |
| `games-xbox-download` | proxy | 4 | 新增 | 1 | 80 |
| `games-xbox-download-cn` | direct | 2 | 新增 | 1 | 68 |
| `gateway-threat-ipv4` | reject | 30,659 | 新增 | 1 | 83,047 |
| `global-pro` | reject | 232,891 | 新增 | 6 | 1,965,613 |
| `global-pro-plus` | reject | 246,528 | 新增 | 7 | 2,079,632 |
| `im-discord` | proxy | 28 | 新增 | 1 | 418 |
| `im-discord-voice` | proxy | 3 | 新增 | 1 | 107 |
| `im-line` | proxy | 20 | 新增 | 1 | 259 |
| `im-signal` | proxy | 8 | 新增 | 1 | 134 |
| `im-telegram` | proxy | 21 | 新增 | 1 | 248 |
| `im-telegram-dc` | proxy | 11 | 新增 | 1 | 117 |
| `im-whatsapp` | proxy | 3 | 新增 | 1 | 77 |
| `media-eu` | proxy | 8 | 新增 | 1 | 114 |
| `media-gb` | proxy | 31 | 新增 | 1 | 361 |
| `media-hk` | proxy | 20 | 新增 | 1 | 302 |
| `media-jp` | proxy | 37 | 新增 | 1 | 361 |
| `media-sg` | proxy | 3 | 新增 | 1 | 86 |
| `media-tw` | proxy | 26 | 新增 | 1 | 331 |
| `media-us` | proxy | 10 | 新增 | 1 | 164 |
| `mesh-ddns` | direct | 111 | 新增 | 1 | 1,022 |
| `mesh-quickconnect` | direct | 2 | 新增 | 1 | 73 |
| `mesh-tailscale` | direct | 3 | 新增 | 1 | 79 |
| `mesh-zerotier` | direct | 1 | 新增 | 1 | 47 |
| `native-amazon` | reject | 372 | 新增 | 1 | 3,382 |
| `native-apple` | reject | 90 | 新增 | 1 | 1,138 |
| `native-huawei` | reject | 147 | 新增 | 1 | 2,058 |
| `native-lgwebos` | reject | 463 | 新增 | 1 | 703 |
| `native-oppo-realme` | reject | 514 | 新增 | 1 | 3,811 |
| `native-roku` | reject | 54 | 新增 | 1 | 685 |
| `native-samsung` | reject | 194 | 新增 | 1 | 2,211 |
| `native-tiktok` | reject | 180 | 新增 | 1 | 1,852 |
| `native-tiktok-extended` | reject | 349 | 新增 | 1 | 3,159 |
| `native-vivo` | reject | 299 | 新增 | 1 | 1,528 |
| `native-winoffice` | reject | 397 | 新增 | 1 | 3,450 |
| `native-xiaomi` | reject | 364 | 新增 | 1 | 2,892 |
| `payments-paypal` | proxy | 5 | 新增 | 1 | 119 |
| `payments-stripe` | proxy | 5 | 新增 | 1 | 101 |
| `payments-wise` | proxy | 2 | 新增 | 1 | 53 |
| `popup` | reject | 71,500 | 新增 | 2 | 549,594 |
| `speedtest` | proxy | 21 | 新增 | 1 | 315 |
| `stream-disney` | proxy | 4 | 新增 | 1 | 129 |
| `stream-netflix` | proxy | 24 | 新增 | 1 | 249 |
| `stream-primevideo` | proxy | 22 | 新增 | 1 | 359 |
| `stream-spotify` | proxy | 25 | 新增 | 1 | 370 |
| `stream-tiktok` | proxy | 39 | 新增 | 1 | 515 |
| `stream-twitch` | proxy | 35 | 新增 | 1 | 447 |
| `stream-youtube` | proxy | 175 | 新增 | 1 | 1,141 |
| `threat-medium` | reject | 266,439 | 新增 | 7 | 2,039,238 |
| `threat-mini` | reject | 125,191 | 新增 | 4 | 984,022 |
| `time-ntp-cn` | direct | 23 | 新增 | 1 | 233 |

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
| `ads-cn-extra` | reject | `003store.com` |
| `cn-bgp-agreement` | direct | `1.1.8.0` |
