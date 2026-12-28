# 按需订阅扩展

扩展索引的 `groups.balanced-combined.ad_guards` 列出两份需同时加载的精确广告例外。文件名保留 cn 和 world，分片不决定出站。按需渲染会下载相应 SRS 并在路由、DNS 上作相同的排除判断。Mihomo 可用 `clients.tar.gz` 中的 `mrs-providers.yaml` 与 `examples/balanced-combined.mihomo.yaml`，按索引下载对应的 MRS。只加入所需提供器，放在宽泛区域规则之前。原始广告列表和独立文件不会自动读入例外。

[已审核的广告后缀](../policies/ad-suffixes.json)在构建时从广告源扣除，适用于单文件和组合包，保留威胁判断。详见[可选控制、活跃钓鱼包、时效与误拦保护](security.md)。基础服务策略和软件控制均按本次发布索引读取。

离线使用 `clients.tar.gz` 时，四个广告组合应按 `selections.json` 的 `positive_ad_files` 选取 `shared/` 下对应的文本分片。`.conf` 已引用这些相对路径，导入时保留目录结构。它们与同批在线订阅使用相同的文件。顶层同名列表保留原始匹配，叠加导入会恢复误拦。无法表达精确排除的客户端会少拦部分下级名称，详见包内 `ad-exceptions.json`。

扩展与核心在同一次发布中生成并校验，按需单独下载，默认关闭。路由器基础包限制为 12 MiB、单个对象 4 MiB。扩展分片上限 3 MiB。ADG 过滤目录新增占用为 0 字节。

### 多片订阅如何更新

普通客户端从 `subscriptions/<客户端>.json` 读取整组文件。PRO、PRO++、秋风、三合一的成品均走 `shared/`，即使当天某片没有命中例外，也保持该片的路径。能够执行逻辑排除的原生配置继续使用原始分片、精确例外和独立威胁判断。切勿把两种用法混在一起。

分片数会变化。升级旧订阅时重新读取清单，按清单整组替换。只更新原来的几个网址，可能漏掉新增分片、继续请求退役分片，或漏用后续更新的例外。要避免滚动更新期间混用两批文件，可先读取[正式版回执](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json)，用其中的 `refs.extensions` 固定扩展标签，检查同批清单、有效期与文件摘要。全部通过后再切换，失败时保留仍有效的旧组。限时组到期须按索引停用或降级。

构建时，若已审核上游的 GitHub Raw 文件遇到 503 或传输中断，下载器会在四次尝试内改用一次 [GitHub Contents](https://docs.github.com/en/rest/repos/contents#get-repository-content)，锁定同一仓库、完整提交和文件路径。每份输入仍限制为 32 MiB，收到的数据继续核对许可证、Git 对象或锁定摘要。校验失败即停止发布。设备只下载已发布的成品。

- [查看每个包的条数、大小、启用前后出口和核验结果](https://github.com/Ghostdehole/routing-rules/blob/extensions/coverage.md)
- [机器可读清单](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json) · [实际命中](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/coverage.json) · [对比上一版](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/diff.json)
- [默认和可选策略顺序](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/policy.json) · [逐文件出处](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/upstream.json) · [使用条款](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/NOTICES.txt)

## 从一项需求开始

下表中的选项都须主动选择。单项写成 `--choose 组名=动作`，预设写成 `--preset 预设名`。动作只允许索引中的 `choices`。`default` 使用代理出口 `proxy`，`hy2` 绑定另一个代理出口，`direct` 直连，`reject` 拒绝。没有任何一项会创建节点或导入密钥。

| 目的 | 可选项 | 使用边界 |
|---|---|---|
| 均衡拦截 | `balanced` 预设，只取 `balanced-combined` | PRO、TIF Mini、秋风先排除受保护目标，再做域名去重与后缀合并。无需再订阅三个原包 |
| 分别调强度 | `cn-app-lite`、`global-pro` 或 `global-pro-plus`、`threat-mini` 或 `threat-medium` | 同系强度互斥。没有默认启用数百万条的完整 TIF |
| 设备遥测 | `native-winoffice`、`native-apple`、`native-android` 预设、各厂商及电视单包、TikTok 普通或加强版 | 仅对有需要的设备使用。遥测域名可能承载其他功能 |
| 网关安全 | `gateway-threat-ipv4`、`fraud`、`badware-hoster`、`popup` | 仅核准的公开 IPv4，排除已知共享服务和关键地址。恶意 IP 会换手，勿永久固定 |
| 加密 DNS 旁路 | `encrypted-dns` 预设，或更严的 `bypass-strict` | 严格包包含 VPN 和代理绕过识别，可能影响正常业务。保留代理解析所需的 DoH 地址。无权控制应用内置的全部解析路径 |
| 海外 AI 与云开发 | `ai-*`、`dev-*`、`cloud-control-*`、`cdn-static`、`speedtest` | 区分 GitHub Copilot 与微软 Copilot。云控制面仅走有依据的域名，未把整段共享 CDN IP 设为直连 |
| 国际支付、券商与学术 | `payments-*`、`broker-*`、`crypto-*`、`academic-*` | 可给支付、证券、论文库分别选出口。学校数据库授权仍取决于实际网络和账户 |
| 媒体 | `stream-*`、`media-hk/tw/jp/sg/us/gb/eu` | 区域包是当地服务集合，非整个地区所有 IP。单个平台选择优先于区域选择 |
| 国内高频 | `cn-lite` 预设或 `cn-*` 各包 | 原核心已有 `ai-cn`。扩展 `cn-ai` 让 DeepSeek、Kimi、豆包、通义等有单独的直连入口。另测版权视频、镜像站、铁路、支付、家居和车机 |
| 组网与大流量 | `mesh` 预设、`mesh-ddns`、`bulk-*`、`time-ntp-cn` | Tailscale、ZeroTier、QuickConnect 可分别直连。CGNAT 仍为 100.64.0.0/10。DDNS 和公共 Tracker 改直连会向对方暴露本地出口 IP；Tracker 的出口不代表所有 BT 对等连接 |

需要一组起步配置时，`--preset starter-cn --preset starter-global` 可同时选择国内和海外常用服务，不包含额外拦截。学校通过校园出口授权时，单独使用 `--choose academic-ieee=direct`，其余海外 AI、即时通讯与流媒体的出口不受影响。务必确认自己拥有相应数据库的使用权限。

### 失效时间与误封风险

威胁域名按上游文件头的 UTC 修改时间计算，纯地址表按该文件的最后一次 Git 提交时间计算。8 小时后建议刷新。考虑到每日发布频率，本项目为网关地址设置 48 小时、TIF 域名设置 72 小时的停用期限。时钟比来源时间早 10 分钟以上也会暂时跳过该情报包。重复打包同一版本不会延长有效期。

重新生成时，过期的独立情报包被省略；均衡组合降为独立的 PRO 与秋风。选中的节点及其他服务不变。`selection.json` 记录请求、实际选择、时间和告警。**已经运行的静态 SRS、MRS 和 PAC 无法自行退出。** 订阅程序需检查索引中的 `validity` 并在到期时重新生成。没有时效管理能力的客户端建议只选普通包。误封时先去掉问题分包，在新目录重新校验，再切回上一份已验证选择。

网关地址表只覆盖经过代理内核的目的地址，不能代替系统入站防火墙。严格旁路与托管商父域拦截可能影响其他租户和正常 VPN。请先检查本地节点引导域名。没有公开用户节点或修改路由器配置。

## 游戏、通话与推送

[游戏选择表](../policies/extension-games.json)中每个包都有验证域名及来源。登录、匹配、商店和下载使用不同的规则时，较小的下载域名集先匹配，不能用整个平台的共享 IP 推断国区。选用 `games` 获得全部游戏选择，`downloads-cn` 只启用有依据的国内下载项。

- Steam 的 `games-steam-store`、`games-steam-community`、`games-steam-login` 独立于 `games-steam-download-cn` 和 `games-steam-download`。两个下载项都能单选直连、默认代理或 HY2。若想所有 Steam 下载都走 HY2，需要把国内和全球两个下载项一起改。蒸汽平台另有 `games-steam-china`。
- Xbox 国区仅纳入 `assets1.xboxlive.cn` 与 `assets2.xboxlive.cn`。[V2Fly 下载分类](https://github.com/v2fly/domain-list-community/blob/51adeaf86cb21c3a32963d9f4a42e2e3d29f7f9c/data/category-game-platforms-download)的国区标记还用于校验 Epic、育碧、战网下载。PSN 全球下载有独立选项，未确认 PSN 与 Switch 大陆专用下载地址，不自动放行。eShop 与 Nintendo 账号分开。
- Riot、EA、Epic、育碧、战网可区分下载和账号服务。按域名区分国服米哈游与 HoYoverse、暴雪国服与国际服、TapTap 国内与海外；单列 WeGame、腾讯游戏、ACE、网易、完美世界。原广告规则中已标注的米哈游日志项在覆盖报告中列明，不擅自取消原有拦截。
- `messaging` 预设含 Telegram 域名与[官方 DC](https://core.telegram.org/resources/cidr.txt) IPv4 / IPv6 两项、Discord 与语音媒体两项、WhatsApp、Signal、LINE。Telegram 的地址按区间并集比对，合并 CIDR 后不以行数判断缺失。含 IPv6 数据不代表已启用设备 IPv6。
- 普通模式为微信及已确认国内 STUN 保留直连，公共海外 STUN 走代理。`--strict` 同时选择严格 STUN 与海外 UDP 443 拦截。**开启 `reject_foreign_stun` 可能破坏海外 P2P 联机、NAT 打洞及 Discord 语音**，即使游戏已选择代理。测试区分带域名的普通 UDP、STUN 识别及常用端口。纯 IP、无域名且未识别协议的会话只能依靠地址规则或兜底。
- Google `connectivitycheck` 与 FCM、OneDrive、Copilot、Lark、海外 AI 均核验代理方向。苹果与国内联网检测、Windows Update 指定下载、飞书、Tesla CN 核验直连。Apple 更新与 Apple 中国 CDN、Apple Intelligence 分开选择。

## 在电脑上生成一份选择

在本仓库根目录执行。示例环境为 Bash、Git、GitHub CLI、jq、Python 3.12、Node.js，需能够下载公开 Release。下列命令只生成新目录。将示例中的目录换成空目录，执行前先阅读对应的使用条款。

~~~bash
set -euo pipefail
python3 -m routing_rules.delivery.materialize .cache/core
python3 -m routing_rules.extensions.cli render --core .cache/core --download \
  --out .cache/selection --preset balanced --preset messaging \
  --slot PfAppleUpdate=hy2 --choose games-steam-download-cn=direct \
  --choose games-steam-download=hy2 --choose games-psn-download=default
(cd .cache/selection && sha256sum --check --quiet SHA256SUMS)
~~~

输出 `profile.json` 为 **sing-box 路由及 DNS 片段**，并带有引用的二进制规则和 `selection.json`。使用者需提供与自身环境匹配的 `proxy`、`hy2`（选用时）、`direct` 出口和流量入口，确认 ADG 在本地 3053 可用，再用实际内核校验完整配置。不要直接拿片段替换运行中的 PassWall2 配置。此工具不会改 LuCI、节点、系统配置或网络开关。

`--slot` 从原有单文件选择，`--choose` 从扩展索引选择。27 个补齐的服务策略位位于 `optional_slots`，另有 `extension_slots` 记录分包的插入位置与顺序。两者都不自动追加到 `order`。例如 `--choose media-hk=default --slot PfTvb=hy2` 可让 TVB 优先走 HY2。别名表 `aliases` 中的同一服务不允许在两处指定冲突节点。只读取 `groups` 的字典顺序会丢失优先级。

## 自行订阅与失败回退

单组只包含正向匹配条件。手工插入时，路由和 DNS 都要沿用同一版核心的先后顺序。`clients.tar.gz` 中的 `selections.json` 用 `order[].before` 标注插入位置，下面两份 `.conf` 示例也注明了须保留的前置规则。

- 将 `games-steam-download` 放在 `PfSteamDownloadCn` 之后、紧靠 `PfSteamDownloadWorld` 之前。这样单选全球下载时，`alibaba.cdn.steampipe.steamcontent.com` 仍先命中大陆下载。
- 将 `cn-video` 放在 `PfIqiyiIntl` 之后、紧靠 `video-cn` 之前。这样 `international.iqiyi.com` 及其子域仍先命中国际版，`www.iqiyi.com` 继续走国内视频。

1. 每次只从 `extensions/index.json` 取得一次清单，核对 `core` 中两个版本和文件清单指纹。通过 `pinned` 指向的不可变地址获取 `SHA256SUMS` 和单片。不要混用浮动分支上的文件。下载当前配置所选包的**所有分片**，每份核对路径、长度及 SHA-256。
2. 普通订阅先读同一标签的 `subscriptions/sing-box.json` 或 `subscriptions/mihomo.json`，按组的 `files` 取齐 SRS 或 MRS。四种广告包都应指向 `shared/`。只有同时配置了两份精确排除与独立威胁判断的原生方案才可直接使用这四组的 `groups[组名].shards[].files` 原始分片。将 `download` 与 `clients.tar.gz` 或 `source.tar.gz` 拼接可取客户端合集或可读源文件。用 `archives_sha256` 验证归档。发布页的 SHA256SUMS 覆盖附件，分支的同名文件覆盖直链，清单本身单独核对。
3. `clients.tar.gz` 内有 classical 列表、YAML、Quantumult X、V2Ray 路由、Egern、Mihomo 提供者映射和策略片段。MRS 文件按索引下载并放在映射指定的相对路径。示例 PAC 以域名工作，不能替代 CIDR、端口、STUN 或内核级拒绝。无法无损转换的正则数量见 `coverage.json`。不要把预设同时套用到所有设备。
4. 在新目录核验并完成内核检查后再切换。若下载中断、版本错配、许可变化或校验失败，保留上一份完整配置和规则，等待下次成功。示例生成器拒绝覆盖现有目录。哈希校验检测内容损坏与混版，不能代替对发布账户的信任。

离线文本清单中，Surge 取 `classical`，Clash 取 `classical-yaml`。`mihomo` 是同一份 `classical` 文本的别名，需要 MRS 时使用上面的在线索引。只支持正向规则的订阅无法准确表达「拦截整个后缀但排除一个主机」。对 PRO++ 会尽量保留同版 PRO 已单列、原先就拦截的子分支。没有单独记录的其他子域仍可能少拦。保留独立威胁规则，并查看 `ad-exceptions.json` 对应的后缀及保留范围。

## 验证、数据来源与复现

日更时先验证前一版 `ads.json` 的长度和哈希。原有域名须仍获 GeoSite 与 LIGHT 共同支持，且不命中保护清单。共同上游会造成相关性，新增匹配范围进入 Actions 的 `pending-ad-review` 临时复核包，保留 7 天，不进入默认订阅。只有在 `policies/ads.json` 的 `reviewed_additions` 里记录了原始来源、独立理由、日期和复核结论的新增范围才有资格参与默认交集。新的父域不能扩大历史精确主机或子域的拦截范围。来源独立性仍需人工核实，不能靠两个 URL 自动证明。

扩展另有 8 个发布附件。逐文件来源保留在分支的 `upstream.json` 及源归档的 `sources.json` 中。威胁时效表也放入客户端归档。测试还会让两个真实 sing-box 逐一启动五套离线配置，使用回环接口上的模拟解析器与代理，核验主备失败和关键域名的实际请求方向。

- [28 项来源审计及同源关系](../sources/extension-review.json)记录可用边界。[逐文件许可锁](../sources/extensions.json)只选获准的数据。HaGeZi 各强度属于同一家族，秋风及 V2Fly 的输入也不作为默认过滤新增票数。未获明确再分发许可、受限或条款不适配的来源只用于分类参考。未复制 Spamhaus 或 FireHOL 的原始列表。
- 每包的 `attribution` 指向原文件、许可与核心组，`source` 标示业务参考或过滤输入。引用运营方公开说明仅用于确认单项事实。见 [NOTICES.txt](../NOTICES.txt) 与 [licenses](../licenses/)。GPL 分包随同一标签提供原始可读输入、构建脚本和修改说明。保留上游署名和授权条款。Misaka 只生成与核心 CN 已有范围的交集，不能用来扩大直连。中国补集仍须同时通过 APNIC 和运营商 BGP，不使用 CN-WITHOUT-BGP。
- [一致性检查](../routing_rules/checks/route_dns_consistency.py)读取导出的路由和 DNS 两份实际决策，先比对执行顺序与最终动作，再检验[固定域名样本](../policies/route-dns-cases.json)。已确认的直连组用 127.0.0.1:3053，代理组和未知域名的主、备用 DoH 都走代理，拦截组返回 NXDOMAIN。备用解析不能抢在国内例外前执行。该检查不枚举全网，也不代表路由器已经执行这些配置。
- [CI](../.github/workflows/extensions.yml)记录原有文件、选择项、真实引用和样本胜出四项状态。两个 sing-box 版本分别解码每片并比对内容，另用真实内核检查组合、Mihomo 校验提供者、Node.js 校验并执行 PAC。微信独立验收任务检查七条链路及每个过滤包。离线验证不测真实通话、延迟或物理出口。
- 每次更新使用同一上游的单一提交。上游许可变化、文件缺失、规则数骤变、命中误差、分片超限或前置版本改变均会阻止更新扩展分支。发布时先校验不可变标签与全部附件，再快进分支。正式版的 `release.json` 在 `files.extensions` 中列出扩展附件的发布文件名。

~~~bash
python3 -m routing_rules.delivery.toolchain --only sing-box --only sing-box-compat --only mihomo
python3 -m routing_rules.extensions.cli build --core .cache/core --out .cache/edition --refresh
python3 -m routing_rules.extensions.cli verify --core .cache/core --out .cache/edition --check dns
python3 -m routing_rules.extensions.cli verify --core .cache/core --out .cache/edition --check safety
python3 -m routing_rules.extensions.cli render --core .cache/core --direct .cache/edition/direct \
  --out .cache/example --preset games --choose media-hk=default --slot PfTvb=hy2
~~~

省略 `--refresh` 使用仓库已审定提交。已有对应缓存时可用 `--offline`。将上一版索引传给 `build --previous 文件路径` 可比较分片哈希和条数。若上一次扩展本身没有发布记录，首次差异报告以新增计数，不虚构增减。
