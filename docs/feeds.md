# 按平台订阅规则与读取公开数据

日常订阅使用 `feeds` 分支。它保存从同一份正式路由器规则导出的客户端文件。路由器继续从 17 个正式版附件中取原有 7 项。新格式及部署边界见 [路由器指南](router.md)。[订阅索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json) · [服务目录](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/catalog.json) · [路由器正式版](https://github.com/Ghostdehole/routing-rules/releases/latest)

## 选择服务

在目录中按平台中文名、服务、`id` 或 `aliases` 搜索。例如 `oneplus` 是 `PfOppoIntl` 的别名。别名共用同一个规则 ID 和客户端节点选择。每个组的 `files` 给出对应客户端的相对路径。将路径接在 `https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/` 后即可订阅。每条订阅都需要在客户端指定出站。使用多个组时，按目录的 `position` 和 `rank` 把子服务和地区例外放在宽泛规则前面。

| 用途 | 分组 | sing-box 二进制订阅 |
| --- | --- | --- |
| 视频大流量独立选节点 | `PfYoutube` | [YouTube](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYoutube.srs) |
| 手动选择 GitHub 出口 | `PfGithub` | [GitHub](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGithub.srs) |
| Steam 大陆下载，放在全球下载前 | `PfSteamDownloadCn` | [大陆下载](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamDownloadCn.srs) |
| Steam 全球下载，放在 Steam 平台前 | `PfSteamDownloadWorld` | [全球下载](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamDownloadWorld.srs) |
| 北信科、超星及已核实校园地址 | `education-direct` | [教育直连](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/education-direct.srs) |
| 有独立证据的境内补集 | `cn-supplement` | [直连补集](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cn-supplement.srs) |
| 按地址匹配大陆网段 | `cn-ip` | [大陆地址](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cn-ip.srs) |
| 直接访问国家政务服务平台公开窗口 | `gov-direct` | [精确主机](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-direct.srs) |
| 只直连两个数据来源均收录的大陆 IPv4 网段 | `cn-bgp-agreement` | [保守直连](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cn-bgp-agreement.srs) |

### 各客户端怎么填

**Hiddify App 5.9** 的「设置 → 路由 → 添加规则 → URLset」可以填入单组 SRS 或 JSON 的完整远程地址，再选出站。Linux **dae** 用户可使用路由器正式发布中的 `geosite.dat` 与 `geoip.dat`，并在路由中分别引用 `domain(geosite:cn)` 和 `dip(geoip:cn)`。这两个入口已按官方文档核实，尚无本次前端或 dae 实机结果。[Hiddify 路由说明](https://hiddify.com/app/Routing-in-Hiddify-app/) · [dae 官方示例](https://github.com/daeuniverse/dae/blob/main/example.dae)

**Egern** 使用 `files.egern` 对应的原生 YAML，在客户端规则的 `rule_set.match` 填订阅 URL、`policy` 选择出站。[Egern 订阅示例及匹配方式](egern.md)

面向中国大陆网络，先处理局域网、校园认证、明示直连的域名和教育业务，再安排独立海外平台和中外子服务，最后才用境内域名、境内 IP 和默认海外出站兜底。不可根据同一 CDN 的一个地址推断整个平台或所有租户的出口。YouTube 可绑 HY2；Steam 大陆及全球下载可以各自选择。按域名分流时，客户端需要实际获得域名，裸 IP 请求只能依据已有地址证据处理。

- **sing-box / GUI.for.SingBox** 选择远程规则集，格式选 `binary`，粘贴目录 `files.srs` 的完整地址，再将规则集绑定到所需出站。源码对应 `files.sing-box`。本库使用 sing-box 1.14.9 编译，并使用 1.14.7 检查兼容性。[官方规则集文档](https://sing-box.sagernet.org/configuration/rule-set/)
- **Mihomo** 在 `rule-providers` 中用 `type: http`、`behavior: classical`、`format: text` 和 `interval: 86400`。URL 使用 `files.mihomo`，路由中用 `RULE-SET,提供者名称,策略组`。[官方提供者文档](https://wiki.metacubex.one/en/config/rule-providers/)
- **Surge** 在 `[Rule]` 中填写 `RULE-SET,订阅地址,策略组`，URL 使用 `files.classical`。需要仅对已有目标 IP 进行匹配时，可在对应规则上添加 `no-resolve`。[官方规则集手册](https://manual.nssurge.com/rules/ruleset.html)
- **Quantumult X** 在 `[filter_remote]` 中使用 `files.quantumult-x`，附上 `tag=服务名, force-policy=已有策略组, update-interval=86400, enabled=true`。组内的标准占位出站为 `proxy`、`direct` 或 `reject`。子服务要继承平台自选节点时，把两者指向同一客户端策略组。[官方配置样例](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)
- **AdGuard Home** 可在「过滤器 → DNS 封锁清单 → 添加自定义清单」订阅独立广告域名文件。后缀和仅限单个主机的规则分别保留。经确认的 IP 阻止条目仅用于支持 IP 的路由客户端。[广告域名过滤器](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/adguard/ads.txt) · [官方过滤语法](https://adguard-dns.io/kb/general/dns-filtering-syntax/)

部分平台使用域名正则。Mihomo 可接收能在其文本格式中无歧义表达的正则。Surge 和 Quantumult X 目录仅列出整个组都能转换的订阅。组缺少所需格式时，可使用该组的 sing-box SRS。目录中的 `program=advertising` 表示专用过滤组。订阅教育、视频或游戏下载本身不会启用通用广告拦截。

发布索引的 `coverage` 列出每种格式实际可订阅的组数。对于仍有缺项的平台，可查到具体表达式、受影响格式和完整替代文件。历史对照列出原先缺少的 22 个组，方便区分恢复的服务和仍有缺项的服务。[本期逐项差异](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/format-coverage.json) · [原始差异及转换依据](quantumult-compatibility.md)

### 其他内核和前端

2026 年 12 月 4 日，GL-MT3600BE 上的 Xray 26.11.9 对公开固定版 `feeds-v1-202612032204-3a3931c7289e-caa3cfab8be67e89` 的教育直连、Steam 大陆下载、YouTube、国内补集四个 JSON 片段做了配置校验。下载内容与该版 SHA256SUMS 一致，四份配置均通过 `xray run -test`。这项检查覆盖核心加载，不包含逐站流量回放。[固定版本](https://github.com/Ghostdehole/routing-rules/releases/tag/feeds-v1-202612032204-3a3931c7289e-caa3cfab8be67e89)

下面列出可消费的产物、接入方式与证据层级。各客户端自身的 DNS 模式、匹配顺序和是否启用订阅均可能影响实际命中。[机器可读兼容性目录](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/client-formats.json)

| 客户端或内核 | 应使用的文件 | 接入与验证范围 |
| --- | --- | --- |
| Xray、V2Ray、v2rayN / v2rayNG 中相应内核 | 正式版 `geosite.dat`、`geoip.dat`，或任一组的 `files.v2ray-routing` | DAT 用原生标签。JSON 片段需将 `SELECT_OUTBOUND` 换成实际出站，再合入 `routing.rules`。域名和 IP 分成两条，任一命中均可选择该出站。两者在同一条规则中会要求同时命中。[Xray](https://xtls.github.io/en/config/routing.html) · [V2Fly](https://www.v2fly.org/config/routing.html) |
| Clash Verge Rev、OpenClash 等 | 按正在运行的内核选择 Mihomo 文本或传统 `files.classical-yaml` | 选择支持 `rule-providers` 的内核。传统 YAML 使用 `behavior: classical`。管理界面能否直接导入整个路由片段取决于其版本。[Mihomo](https://wiki.metacubex.one/en/config/rule-providers/) |
| Stash | `files.classical` 的文本或 `files.classical-yaml` 的 YAML | 在 `rule-providers` 配置 URL 和独立缓存 `path`，行为选 `classical`。支持 `DOMAIN-REGEX` 的新版还可使用相应的 `files.mihomo`。[规则集](https://stash.wiki/en/rules/rule-set) · [规则类型](https://stash.wiki/en/rules/rule-types) |
| Loon | `files.classical` | 在 `[Remote Rule]` 添加“订阅地址,策略名”。文件只含匹配条件。域名优先、解析后匹配 IP 等细节由 Loon 控制。[订阅](https://nsloon.app/en/docs/Rule/sub_rule/) · [优先级](https://nsloon.app/docs/Rule/) |
| Shadowrocket | 可用 `files.classical` 在配置中尝试远程规则集 | 开发者明确记录远程规则、域名/后缀/关键词/CIDR 和 IPv6 功能。本库检验了这些数据类型与文本，未在 Shadowrocket 真机逐项验证。先测试一组已知域名和 IP 并检查请求记录。[开发者产品说明](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| PassWall2 | 原更新器沿用 7 项核心文件 | 不同版本的 PassWall2 使用不同核心与适配方式。仅订阅数据不会自动添加分流节点。[正式资产](https://github.com/Ghostdehole/routing-rules/releases/latest) |
| 其他只有节点订阅的程序、普通 HTTP/SOCKS 或 WireGuard 配置 | 使用上层支持规则的客户端、系统网关，或以规范数据编写适配器 | 节点列表与域名路由规则用途不同。仅支持 IP 路由的客户端需单独处理域名策略 |

CI 实际编译 SRS，对其他导出做规则字段与集合对照。文档标注的客户端兼容范围按其原生格式核对。需要具体 app 版本的真机证据时，应记录导入结果和实际请求命中。

**English quick start.** Read the stable index, select a group in the catalog, and attach a client-compatible file to your own outbound. For a reproducible session, use the index's pinned URL for every file. DNS filters and application routing sets are separate. The suggested order is designed for mainland China and campus networks.

## 开发者和 AI 读取方式

首先读取 `index.json`，保存 `feed_tag` 和 `canonical_tag`。同一批任务的后续请求都使用 `pinned` 下载客户端文件，使用 `data` 下载规范数据。两个前缀均已包含版本。每个客户端文件的校验值位于 `pinned + SHA256SUMS`，数据文件的位于 `data + SHA256SUMS`，索引提供两个清单的 SHA-256。

| 数据文件 | 行结构和用途 |
| --- | --- |
| `domains.jsonl.gz` | 一行一个组内匹配项，字段包括 `group`、`kind`、`value`、`source`、`attributes`。完整域名、域名后缀、关键字和正则分别保留 |
| `ips.jsonl.gz` | 一行一个地址前缀的组成员身份，`kind` 为 `ipv4` 或 `ipv6`。国家和地区之间互斥，CN 与其他地区有争议的地址归入 CN；同一地址仍可能属于某个地区和多个运营商或服务组 |
| `iana-special.ndjson.gz`、`iana-provenance.json` | IANA 特殊用途地址登记与其来源。解释一条地址时应优先检查最具体前缀及登记的例外属性 |
| `gitlab-service-scope.ndjson.gz`、`gitlab-provenance.json` | GitLab 官方公布的服务目的地、依赖和源地址用途。Webhooks 发起连接的地址单独标记，不会作为用户访问 GitLab 的目的地址 |
| `sagernet-official-index.ndjson.gz`、`sagernet-provenance.json` | SagerNet 官方 sing-geosite 和 sing-geoip 发布分支中的 SRS 文件索引，含固定提交、路径与 Git blob。构建索引时抽查文件，切换订阅前校验两个归档的全部文件并按内容去重解码。平台订阅的 SRS 由本项目编译或从同一正式版复制 |
| `gov-direct.json`、`gov-direct-provenance.json` | [官方窗口台账](../government/README.md)中的精确主机、公开出处、默认分流与关闭广告后的命中记录。排除门户候选和与平台选择冲突的主机，不收录推测的子域或 IP |
| `cn-bgp-agreement.json`、`cn-bgp-provenance.json` | Misaka chnroutes2 的大陆 IPv4 公告网段与本次正式版 CN IPv4 的交集。该组用于需要更多证据的直连场景；仍应先匹配明确的国际平台例外。随附原始提交、许可与合并口径 |
| `provenance.json`、`canonical-manifest.json` | 从记录的 `source` 和组名定位上游文件、网址和校验值。复核本地修订时按正式发布标签查看源码 |
| `platform-coverage.json` | 平台的域名与 IPv4/IPv6 覆盖、来源和共享基础设施说明。缺乏独立地址证据的服务继续按域名识别 |
| `NOTICES.txt` | 数据署名与上游许可，包含 DB-IP 地理位置等提供方 |

组成员的总数包含跨组重叠。地址地理位置适合地区分类；据此判断具体应用、把共享 CDN 绑定给单个平台会造成误分。带 `@cn` 或其他属性的 GeoSite 条目可通过 `attributes` 筛选，平台政策的明确增补已出现在每组客户端 JSON 中。

索引的 `domain_records`、`ip_records` 统计规范数据中的分组记录数，含平台政策的字面匹配项。`unique_domain_matchers` 对“匹配类型和原值”跨组去重，因此同一字符串分别精确匹配和后缀匹配会计为两项。`unique_ip_prefixes` 对“地址族和 CIDR”跨组去重。两个有包含关系但长度不同的前缀仍是两项。这些数字不代表独立网站或终端设备的数量。

## 更新失败与回退

每日主工作流在发布前将同一份候选核心交给可复用的订阅构建任务，检查归属、匹配种类和文件摘要，再执行微信回归。全部数据资产上传并完成远端摘要检查后才推进稳定分支。上游下载失败、校验失败、发布不完整或构建期间正式版向前推进时，稳定订阅继续提供上一成功版本。[工作流记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)

需要在自己的客户端回退时，从之前保存的 `index.json` 取 `pinned`，接上原来的相对路径即可。也可到 `feeds` 分支提交历史，打开以前某个提交中的 `index.json`。同一批规则应全部切换到同一个 `feed_tag`。经确认恢复后改回 `feeds` 稳定地址。[稳定订阅历史](https://github.com/Ghostdehole/routing-rules/commits/feeds/)

维护者重新发布已验证过的同一套资产时，正式版会在比对所有文件摘要后重新选为 GitHub Latest。订阅分支会追加一次历史记录，恢复原固定版的文件及索引；原标签和其后的历史版本都可继续下载。有新的正式版时，订阅发布器会停止推进不同来源的订阅。

GitHub 的 Raw/CDN 会缓存分支地址。刚发布时，某些请求仍可能收到上一版完整索引。程序先读一次索引，再按其中固定标签取所有文件，可避免把不同版本拼在一起。离线设备继续使用已下载的有效规则；全新安装需要至少一次成功下载。
