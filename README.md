# 可选扩展

本批次 [rules-202612202206-229fce76edf2](https://github.com/Ghostdehole/routing-rules/releases/tag/rules-202612202206-229fce76edf2) 收录 151 组。此分支由主线构建生成，修改规则请前往 [main](https://github.com/Ghostdehole/routing-rules/tree/main)。

[订阅索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json) · [覆盖报告](coverage.md) · [校验清单](SHA256SUMS) · [授权说明](NOTICES.txt) · [feeds](https://github.com/Ghostdehole/routing-rules/tree/feeds)

所有扩展默认关闭。[扩展清单](packs.json) 记录具体分片、许可、有效期和预设。广告例外仅对索引中指定的广告包有效，命中后沿用原先的路由与 DNS。仿冒网站防护独立执行。

[路由策略](policy.json) · [变更记录](diff.json) · [来源](upstream.json) · [使用说明](https://github.com/Ghostdehole/routing-rules/blob/main/docs/extensions.md)

[广告例外与候选](ad-review.json) · [公开白名单核对](allowlists.json)

## 按客户端订阅

[下载可搜索的离线目录](https://github.com/Ghostdehole/routing-rules/releases/download/rules-202612202206-229fce76edf2/subscriptions.html) · [全部客户端索引](subscriptions.json) · 选择客户端查看每组直链和实际精度。多个客户端共用同一文件时只存放一份。

| 客户端 | 可用分组 | 原生完整组 | 部分匹配组 | 清单 |
| --- | ---: | ---: | ---: | --- |
| [Clash 经典格式](subscriptions/clash.md) | 151 | 148 | 3 | [JSON](subscriptions/clash.json) |
| [Egern](subscriptions/egern.md) | 151 | 148 | 3 | [JSON](subscriptions/egern.json) |
| [Loon](subscriptions/loon.md) | 151 | 148 | 3 | [JSON](subscriptions/loon.json) |
| [Mihomo / Clash Verge Rev](subscriptions/mihomo.md) | 151 | 148 | 3 | [JSON](subscriptions/mihomo.json) |
| [Quantumult X](subscriptions/quantumult-x.md) | 151 | 148 | 3 | [JSON](subscriptions/quantumult-x.json) |
| [Shadowrocket](subscriptions/shadowrocket.md) | 151 | 148 | 3 | [JSON](subscriptions/shadowrocket.json) |
| [sing-box / PassWall2 / GUI.for.SingBox](subscriptions/sing-box.md) | 151 | 148 | 3 | [JSON](subscriptions/sing-box.json) |
| [Stash](subscriptions/stash.md) | 151 | 148 | 3 | [JSON](subscriptions/stash.json) |
| [Surge](subscriptions/surge.md) | 151 | 148 | 3 | [JSON](subscriptions/surge.json) |
| [Xray / V2Ray](subscriptions/xray.md) | 151 | 148 | 3 | [JSON](subscriptions/xray.json) |

扩展包可直接订阅各格式分片。分片只包含匹配条件，使用广告包请同时处理广告例外。

## 文件入口

| 目录 | 文件数 |
| --- | ---: |
| [classical](classical/) | 182 |
| [classical-yaml](classical-yaml/) | 182 |
| [egern](egern/) | 182 |
| [licenses](licenses/) | 33 |
| [Mihomo 二进制](mrs/) | 184 |
| [quantumult-x](quantumult-x/) | 182 |
| [shared](shared/) | 152 |
| [sing-box 原生 SRS 与源文件](sing-box/) | 368 |
| [subscriptions](subscriptions/) | 20 |
| [v2ray-routing](v2ray-routing/) | 182 |

## 按用途查找

| 分类 | 包数 | 可选 ID |
| --- | ---: | --- |
| 广告、隐私和安全 | 29 | `badware-hoster`、`balanced-combined`、`betting-mini`、`bypass-strict`、`cn-app-lite`、`doh-ip`、`doh-names`、`dynamic-hosts`、`fraud`、`gateway-threat-ipv4`、`global-pro`、`global-pro-plus`、`native-amazon`、`native-apple`、`native-huawei`、`native-lgwebos`、`native-oppo-realme`、`native-roku`、`native-samsung`、`native-tiktok`、`native-tiktok-extended`、`native-vivo`、`native-winoffice`、`native-xiaomi`、`phishing-active`、`popup`、`short-links`、`threat-medium`、`threat-mini` |
| 中国大陆 | 7 | `cn-ai`、`cn-apple-cdn`、`cn-ecommerce`、`cn-iot-auto`、`cn-learning`、`cn-storage-mirrors`、`cn-video` |
| 境外地区 | 7 | `media-eu`、`media-gb`、`media-hk`、`media-jp`、`media-sg`、`media-tw`、`media-us` |
| 影音 | 7 | `stream-disney`、`stream-netflix`、`stream-primevideo`、`stream-spotify`、`stream-tiktok`、`stream-twitch`、`stream-youtube` |
| 游戏、账号和下载 | 36 | `games-ace-cn`、`games-battlenet`、`games-battlenet-cn`、`games-battlenet-download`、`games-battlenet-download-cn`、`games-ea`、`games-ea-download`、`games-epic`、`games-epic-download`、`games-epic-download-cn`、`games-hoyoverse`、`games-mihoyo-cn`、`games-netease-cn`、`games-nintendo`、`games-nintendo-eshop`、`games-psn`、`games-psn-download`、`games-riot`、`games-riot-download`、`games-steam-china`、`games-steam-community`、`games-steam-download`、`games-steam-download-cn`、`games-steam-login`、`games-steam-store`、`games-taptap-cn`、`games-taptap-global`、`games-tencent-cn`、`games-ubisoft`、`games-ubisoft-download`、`games-ubisoft-download-cn`、`games-wanmei-cn`、`games-wegame-cn`、`games-xbox`、`games-xbox-download`、`games-xbox-download-cn` |
| 即时通讯 | 7 | `im-discord`、`im-discord-voice`、`im-line`、`im-signal`、`im-telegram`、`im-telegram-dc`、`im-whatsapp` |
| Apple | 3 | `apple-intelligence`、`apple-private-relay`、`apple-update` |
| 同品牌分区 | 8 | `brand-feishu-cn`、`brand-google-fcm`、`brand-lark`、`brand-ms-copilot`、`brand-onedrive`、`brand-tesla-cn`、`brand-tesla-global`、`brand-windows-update` |
| 云服务 | 4 | `cloud-control-aws`、`cloud-control-azure`、`cloud-control-cloudflare`、`cloud-control-gcp` |
| 开发工具 | 6 | `dev-crates`、`dev-docker`、`dev-github`、`dev-gitlab`、`dev-npm`、`dev-pypi` |
| 人工智能 | 8 | `ai-claude`、`ai-copilot`、`ai-cursor`、`ai-gemini`、`ai-grok`、`ai-huggingface`、`ai-openai`、`ai-perplexity` |
| 学术数据库 | 8 | `academic-acm`、`academic-arxiv`、`academic-elsevier`、`academic-ieee`、`academic-jstor`、`academic-sciencedirect`、`academic-springer`、`academic-wiley` |
| 金融与支付 | 10 | `broker-fidelity`、`broker-ibkr`、`broker-schwab`、`crypto-binance`、`crypto-coinbase`、`crypto-kraken`、`crypto-okx`、`payments-paypal`、`payments-stripe`、`payments-wise` |
| 组网 | 4 | `mesh-ddns`、`mesh-quickconnect`、`mesh-tailscale`、`mesh-zerotier` |
| 大流量下载 | 4 | `bulk-pcdn-cn`、`bulk-storage-cn`、`bulk-tracker-private`、`bulk-tracker-public` |
| 网络协议 | 1 | `time-ntp-cn` |
| 基础设施 | 2 | `cdn-static`、`speedtest` |
