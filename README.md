# 客户端订阅

本批次 [rules-202612312203-c0bb1c7e12cd](https://github.com/Ghostdehole/routing-rules/releases/tag/rules-202612312203-c0bb1c7e12cd) 收录 1,415 组。此分支由主线构建生成，修改规则请前往 [main](https://github.com/Ghostdehole/routing-rules/tree/main)。

[订阅索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json) · [覆盖报告](coverage.md) · [校验清单](SHA256SUMS) · [授权说明](NOTICES.txt) · [extensions](https://github.com/Ghostdehole/routing-rules/tree/extensions)

先读 [清单](manifest.json) 和 [分组目录](catalog.json)。自动更新请锁定索引中的 pinned 地址，再核对文件摘要。

[路由策略](policy.json) · [DNS](dns.json) · [网络选项](options.json) · [原生选择器](native-selectors.json) · [变更记录](diff.md) · [路由器包](https://github.com/Ghostdehole/routing-rules/releases/download/rules-202612312203-c0bb1c7e12cd/router.tar.gz)

[工信部应用通报与处置记录](security/miit/README.md) · [Android 与 Windows 终端可选规则](security/terminal/README.md)（默认关闭）

## 按客户端订阅

[下载可搜索的离线目录](https://github.com/Ghostdehole/routing-rules/releases/download/rules-202612312203-c0bb1c7e12cd/subscriptions.html) · [全部客户端索引](subscriptions.json) · 选择客户端查看每组直链和实际精度。多个客户端共用同一文件时只存放一份。

| 客户端 | 可用分组 | 原生完整组 | 部分匹配组 | 清单 |
| --- | ---: | ---: | ---: | --- |
| [Clash 经典格式](subscriptions/clash.md) | 1415 | 1398 | 17 | [JSON](subscriptions/clash.json) |
| [Egern](subscriptions/egern.md) | 1415 | 1415 | 0 | [JSON](subscriptions/egern.json) |
| [Loon](subscriptions/loon.md) | 1415 | 1398 | 17 | [JSON](subscriptions/loon.json) |
| [Mihomo / Clash Verge Rev](subscriptions/mihomo.md) | 1415 | 1415 | 0 | [JSON](subscriptions/mihomo.json) |
| [Quantumult X](subscriptions/quantumult-x.md) | 1415 | 1398 | 17 | [JSON](subscriptions/quantumult-x.json) |
| [Shadowrocket](subscriptions/shadowrocket.md) | 1415 | 1398 | 17 | [JSON](subscriptions/shadowrocket.json) |
| [sing-box / PassWall2 / GUI.for.SingBox](subscriptions/sing-box.md) | 1415 | 1415 | 0 | [JSON](subscriptions/sing-box.json) |
| [Stash](subscriptions/stash.md) | 1415 | 1415 | 0 | [JSON](subscriptions/stash.json) |
| [Surge](subscriptions/surge.md) | 1415 | 1404 | 11 | [JSON](subscriptions/surge.json) |
| [Xray / V2Ray](subscriptions/xray.md) | 1415 | 1415 | 0 | [JSON](subscriptions/xray.json) |

跨端一致模式使用相同的域名和 IP 条件。未支持的正则另列，不会自动扩大匹配。

## 文件入口

| 目录 | 文件数 |
| --- | ---: |
| [DNS 过滤文本](adguard/) | 1 |
| [浏览器内容过滤](browser/) | 2 |
| [clash](clash/) | 1 |
| [classical](classical/) | 1,398 |
| [classical-yaml](classical-yaml/) | 1,398 |
| [egern](egern/) | 1,415 |
| [loon](loon/) | 1 |
| [Mihomo 与 Clash](mihomo/) | 28 |
| [Mihomo 二进制](mrs/) | 1,460 |
| [端口和协议条件](network/) | 6 |
| [浏览器 PAC](pac/) | 1 |
| [跨客户端策略](portable/) | 147 |
| [quantumult-x](quantumult-x/) | 1,399 |
| [软件与安全分类及广告例外](security/) | 16 |
| [shadowrocket](shadowrocket/) | 1 |
| [shared](shared/) | 152 |
| [sing-box 原生 SRS 与源文件](sing-box/) | 2,830 |
| [域名与 IP 独立匹配](split/) | 105 |
| [stash](stash/) | 1 |
| [subscriptions](subscriptions/) | 20 |
| [surge](surge/) | 10 |
| [v2ray-routing](v2ray-routing/) | 1,415 |
