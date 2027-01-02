# Routing Rules

**面向中国大陆网络的多客户端分流规则**　[下载订阅目录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/subscriptions.html) · [查看最新发布](https://github.com/Ghostdehole/routing-rules/releases/latest) · [查看构建状态](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)

**在 GUI.for.SingBox 里给每个平台选出口。** [导入全量原生副本](clients/gui-for-singbox/README.md) · [查看 71 类出站](clients/gui-for-singbox/families.json) · [远程二进制清单](clients/gui-for-singbox/rulesets.yaml) · [给 AI 的操作说明](clients/gui-for-singbox/AI.md)。全量目录每个服务都有独立选择器，数量随当批目录变化，支持直连、拦截、原有出站组和自己的订阅节点。Steam 下载、商店和社区可以分开选。[桌面验证](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml?query=branch%3Amain)通过后可下载当批的 `desktop-template` 模板。

## 规则从哪里来

| 来源 | 在这里做什么 |
| --- | --- |
| [Loyalsoldier](https://github.com/Loyalsoldier/v2ray-rules-dat) · [V2Fly](https://github.com/v2fly/domain-list-community) · [Felix Yan](https://github.com/felixonmars/dnsmasq-china-list) | 提供域名库、平台标签和大陆域名候选。新增直连项还要核对[独立证据](domains/independent-evidence.json)。 |
| [DB-IP Lite](https://db-ip.com/db/download/ip-to-country-lite) · [Loyalsoldier GeoIP](https://github.com/Loyalsoldier/geoip) · [APNIC](https://ftp.apnic.net/stats/apnic/) · [中国运营商路由](https://github.com/gaoyifan/china-operator-ip) | 区分全球地址和大陆路由。大陆 IP 补集只取分配记录与运营商实际通告的交集。 |
| [SagerNet 域名](https://github.com/SagerNet/sing-geosite) · [SagerNet IP](https://github.com/SagerNet/sing-geoip) · [Misaka](https://github.com/misakaio/chnroutes2) · [服务商公示](docs/sources.md#网络与平台) | 核对官方 SRS、地址边界和平台归属。Misaka 的 IPv4 交集另供选用。 |
| [应用服务官方资料与开源客户端](docs/application-evidence.md) · [完整主机与平台](policies/app-endpoints.json) | 复核原有 33 个应用主机，其中 28 个走代理、5 个走直连。为[金融与香港官网](docs/application-evidence.md#券商银行与香港公共入口)单独选择出口，核验官网、脚本和图片主机。另按[地区规则](policies/precedence.json)绑定 7 个 NI 主机和 [85 个网站、软件与资源入口](docs/application-evidence.md#网站与工程软件入口)，在单独平台关闭时为 [9 个入口](docs/application-evidence.md#关闭单独平台时的域名规则)保留域名匹配，并补充 120 个 [GitHub Actions 存储主机](docs/github-actions-storage.md)，只匹配已核实的完整名称。 |
| [教育部及逐校资料](universities/README.md) · [国家政务服务平台](https://gjzwfw.www.gov.cn/) · [工信部通报](docs/miit.md) | 核实学校与政务服务入口。通报供风险复核，不能凭应用名称封禁整个域名。 |
| [HaGeZi](https://github.com/hagezi/dns-blocklists) · [anti-AD](https://github.com/privacy-protection-tools/anti-AD) · [秋风](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) · [PhishDestroy](https://github.com/phishdestroy/destroylist) | HaGeZi 参与基础广告交叉验证，anti-AD 和秋风补充国内广告线索。威胁与仿冒防护可单独开启。 |
| [AdGuard](https://github.com/AdguardTeam/AdGuardSDNSFilter) · [BadBlock · GitLab](https://gitlab.com/celenityy/BadBlock) · [公开白名单与社区反馈](docs/allowlist-sources.md) | 发现误拦，核对正常登录、支付、图片和下载。公开白名单里的域名不会自动放行。 |

**[全部来源与用途](docs/sources.md)** · [逐文件输入和摘要](https://github.com/Ghostdehole/routing-rules/releases/latest/download/manifest.json) · [扩展与同源关系](sources/extension-review.json) · [署名与许可](NOTICES.txt)

## 这个项目能帮你做什么

想让 Steam 从大陆节点下载游戏，商店和社区走指定代理，同时保留微信通话和校园登录直连？Routing Rules 把这些选择拆成可以单独订阅的规则组。你在客户端选择出站，GitHub Actions 负责每天核对来源、去重、编译和测试。

- **按需取用。** 可以只订一组 YouTube，也可以给路由器加载完整规则。换客户端时，沿用同一套服务名称与匹配顺序，按[兼容表](docs/client-formats.json)选择对应格式。
- **看得见覆盖范围。** [逐校查询](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.html)列出教育部名册内 3,196 所高校。官网、统一认证、教务、图书馆、VPN 和两类 IP 分别标记证据与缺口。
- **给具体服务选出口。** 例如，百炼国际站和中国内地模型入口共享 `aliyuncs.com`。选择阿里云国际平台时，已核实的国际入口可以跟随它，域名相似的内地与专有网络服务保留原来的匹配规则。[查看应用边界和来源](docs/application-evidence.md)
- **让 GitHub Copilot 跟随自己的节点。** 为它选好出站后，公开代码比对、报告下载和七个实时连接入口都跟随这项选择。其他 Azure 租户与 GitHub 下载继续按各自规则分流。[查看主机和生效顺序](docs/application-evidence.md#github-copilot)
- **让验证码跟随 Signal 的出口。** `signalcaptchas.org` 默认走 `PfDomainsWorld`。手选 Signal 时先命中 `PfSignal`，启用对应消息服务扩展时核对 `im-signal`。这一项只覆盖验证码主机本身。[查看三端依据](docs/application-evidence.md#登录云服务更新和通知)
- **能查清误拦。** [广告例外](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/ad-review.json)保留原来的直连或代理方向。仿冒防护与威胁情报独立生效。[本次变更](https://github.com/Ghostdehole/routing-rules/releases/latest/download/diff.md)可以用来排查更新前后的差异。

## 从一个服务开始

1. 下载并打开[可搜索的订阅目录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/subscriptions.html)，选择客户端，搜索要用的服务。
2. 复制该组的跟随更新链接，添加到客户端的规则集或规则提供器，绑定已有的直连、代理或拒绝策略。仓库只提供匹配规则，不提供代理节点。
3. 使用规则模式，把范围较窄的服务排在平台和兜底规则之前。以 Steam 为例，先匹配大陆下载，再匹配全球下载，最后匹配商店、账号和社区。只想试一条时，先加大陆下载即可。

| 你正在用 | 从这里开始 |
| --- | --- |
| GUI.for.SingBox | [平台出站目录与独立选择器](clients/gui-for-singbox/README.md) · [桌面验证](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml) |
| sing-box | [Steam 大陆下载 SRS](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamDownloadCn.srs) · [全球下载 SRS](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamDownloadWorld.srs) · [YouTube SRS](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYoutube.srs) |
| Mihomo、Clash 系客户端 | [规则提供器示例](docs/feeds.md) · [MRS 与配套文本](docs/native.md) |
| Surge、Loon、Shadowrocket、Quantumult X、Egern | [订阅与策略绑定](docs/feeds.md) · [Quantumult X 兼容说明](docs/quantumult-compatibility.md) · [Egern 用法](docs/egern.md) |
| Xray、V2Ray、PassWall2 | [DAT 下载与规则标签](#订阅文件) · [路由器适配](docs/router.md) · [设备验收与恢复](docs/router-verification.md) |
| Xray 原生 JSON 广告分片 | [精确广告例外与有效期](clients/xray/README.md) · [可选包验收](https://github.com/Ghostdehole/routing-rules/actions/workflows/xray-guards.yml?query=branch%3Amain) |
| 开发者与数据使用者 | [基础索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json) · [扩展索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json) · [单次发布清单](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json) |

## 三个分支，单次发布

| 入口 | 内容 |
| --- | --- |
| [main](https://github.com/Ghostdehole/routing-rules/tree/main) | `routing_rules/` 放构建程序，`policies/` 放策略，`domains/`、`government/`、`universities/` 和 `sources/` 放证据与来源。测试集中在 `tests/`。 |
| [feeds](https://github.com/Ghostdehole/routing-rules/tree/feeds) | 基础订阅按客户端分目录。根目录的 `manifest.json`、`policy.json`、`dns.json`、`options.json` 给出构建与分流信息。`coverage.md` 和 `diff.md` 记录覆盖与变更。 |
| [extensions](https://github.com/Ghostdehole/routing-rules/tree/extensions) | 可选扩展从 `index.json`、`packs.json` 和 `subscriptions/` 查找。`ad-exceptions.json` 与 `ad-review.json` 记录广告例外与复核结果。 |

日常下载请使用 [最新发布](https://github.com/Ghostdehole/routing-rules/releases/latest) 或订阅目录的跟随更新链接。每次发布先核对附件，再一起推进两个订阅分支。校验最新清单和两个分支后，旧的自动发布转为草稿。维护者仍能看到草稿和 Git 标签。固定订阅链接读取 Git 标签中的文件，如需长期复现完整压缩包，请同时在本地保存附件和摘要。

自动更新器应先读取同一次发布的 [release.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json)，用 GitHub 附件摘要校验清单，再按 `refs.feed` 与 `refs.extensions` 指向的固定标签下载索引，分别比对 `feed_index_sha256` 和 `extensions_index_sha256`。这样在分支切换或缓存尚未刷新的时候也能取得配套文件。校验失败请保留当前可用版本。

**固定策略与动态数据分开管理。** 微信保护、例外范围、服务顺序与用户出站规则需要人工复核。每日构建只刷新上游数据，在构建区生成成品。详见[维护与验收](docs/maintenance.md)、[策略顺序](policies/precedence.json)和[文件分类](sources/lifecycle.json)。

## 选用扩展

所有扩展默认关闭。需要时可从[扩展目录](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json)选包，核对[使用说明](docs/extensions.md)与[本期覆盖](https://github.com/Ghostdehole/routing-rules/blob/extensions/coverage.md)。

- [软件与下载站](docs/security.md)按下载器、推广链、跟踪和整站拆分。可单独控制 360、2345 等软件的具体行为，先检查[正常服务保护](policies/cn-web.json)和[分类依据](policies/optional-controls.json)。
- [广告与安全](docs/allowlist-sources.md)将基础过滤、国内增强、PRO、TIF Mini、秋风和活跃仿冒网站分开。使用三合一包时无需再叠加相同的三个分包。
- [原生规则](docs/native.md)由 Actions 预编译。PassWall2 外置适配器复用 SRS，准备切换到 Xray 时才需另取同一版 DAT。大规则留在分流内核，不占原厂 AdGuard Home 过滤器空间。

## 中国大陆分流验证

主规则发布前检查[政务及公共服务样本](government/README.md)、高校公开主机、已确认的完整校园网段和平台选择。客户端订阅切换前校验同版数据、核对 SagerNet 官方 SRS 索引和抽查文件，分别统计域名、IPv4 和 IPv6。打开[订阅构建记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)查看摘要或下载 `mainland-report`。详见[升级规划](docs/mainland.md)。

[政务直连订阅 gov-direct](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-direct.srs) 只列国家政务服务平台公开导航中的精确主机，供单独订阅。已有主规则的路由器无需重复加载。

## 订阅文件

需要选择客户端格式时，查阅[订阅配置](docs/feeds.md)和[规则目录](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/catalog.json)。不同客户端支持的条件有差异，具体组数、配套文本和未支持项以[覆盖报告](https://github.com/Ghostdehole/routing-rules/releases/latest/download/coverage.md)为准。

| 文件 | 用途 |
| --- | --- |
| [geosite.dat](https://github.com/Ghostdehole/routing-rules/releases/latest/download/geosite.dat) | 完整的 Loyalsoldier 域名库，字节与该版本上游相同，包含服务、企业、地域和带属性的子集 |
| [geoip.dat](https://github.com/Ghostdehole/routing-rules/releases/latest/download/geoip.dat) | V2Ray 格式全球国家、地区、服务商和私有地址。国家数据来自 DB-IP Lite，中国大陆采用运营商公布路由 |
| [education-direct.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/education-direct.srs) | 高校有来源的域名和公网地址、北信科与超星学习通，按匹配范围去重 |
| [高校覆盖报告](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.md) · [逐校 JSON](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.json) | 教育部名单的 3,196 所高校，可按学校标识码查询官网、统一认证、教务、图书馆、VPN、IPv4、IPv6 和在线学习的证据与缺口 |
| [cn-supplement.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/cn-supplement.srs) | 自定义、教育域名及多源核对后补入的国内域名和 IP 段 |
| [ads.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/ads.srs) · [可读源数据](https://github.com/Ghostdehole/routing-rules/releases/latest/download/ads.json) | 双清单交叉核验的广告与跟踪域名，可绑定独立拒绝出站 |
| [platform-coverage.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/platform-coverage.json) | 每个分流选项对应的域名条目数、已应用的 IPv4 与 IPv6 前缀数、归属证据，以及仅供参考的共享网段 |
| [policy.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json) | 常用平台、独立出站选项、匹配顺序。含 Steam 大陆下载和 Steam 全球下载 |
| [catalog.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json) | 可以按需启用的长尾服务、Steam 商店及社区。每组独立 ID，按 rank 排序 |
| [tag-index.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/tag-index.json) | 全部 GeoSite 标签的用途，包括平台映射、地域和组合分类 |
| [manifest.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/manifest.json) | 版本、各项输入的 URL 与哈希、规模、待核实域名和可校验的产物摘要 |

点击文件名可下载最新版。需要复现或回退时，请在电脑上留存本次所需文件和对应的清单。核心用 `SHA256SUMS`，批量数据用 `feed-SHA256SUMS`，扩展用 `extensions-SHA256SUMS`。合并发行中重名附件按 `release.json` 的 files 映射恢复原名。在该目录运行 `sha256sum -c SHA256SUMS` 前应下齐清单中的文件。SHA-256 检查传输完整性，来源以本仓库和上游发布账户为准。

## 如何分流

高校名单、各服务的核验标准和按学校标识码查询的例子见[高校目录说明](universities/README.md)。[下载高校覆盖报告](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.html) 后可离线按学校、地区、缺失项目或候选未直连筛选，点校名查看证据，也可导出 CSV。名册收录、服务归属、离线规则命中与网络实际可达性分别统计。

1. 国内分流的前四项依次为 **自定义直连 → 微信 → 北信科与超星学习通 → 广告与跟踪**。微信登录、收发消息、支付、小程序和音视频优先受保护。[微信依据](policies/wechat.json) · [规则优先级](policies/precedence.json)
2. 优先处理已明确区分国内、国际的服务分支。TikTok、哔哩哔哩国际版、国内外 Steam 下载分别匹配。Steam 全球商店、登录及社区继续采用各自的平台策略。共享 CDN 的同一主机可能同时承载多类内容。
3. 常用全球平台各有选择，其余已识别的平台可在目录中按需启用。按服务细分后再匹配集团、跨业务平台和共享云服务。YouTube 有独立出站建议，具体端点、协议支持及带宽由订阅端决定。
4. 国内域名和已核实的国内 IP 直连。未知目的地可设置海外代理兜底。仅能看到 IP 的连接、同域多业务以及未公布的新域名仍有判定边界。

当同一域名同时属于品牌和地区规则时，路由器和全量桌面模板按[地区判定表](policies/regional.json)中的具体服务统一默认方向。例如宏碁中国站 `acer.com.cn` 直连，全球下载站 `global-download.acer.com` 走代理。石头科技的 `roborock.com` 和 `rockrobo.com` 保留国内默认路线，`roborock.jp` 和 `rockrobo.net` 默认走代理。后续以当批判定和[离线回放](docs/maintenance.md#复核品牌与地区规则的交集)为准。已有桌面副本需要[升级模板](clients/gui-for-singbox/README.md#在本机安装)才能使用新规则和[按地区自动](clients/gui-for-singbox/README.md#按地区自动与手动选择)。前置安全拦截仍然生效。

### 单独设置子服务

在平台目录中可以分别选择 Gmail、Google Drive、Google Maps、YouTube Music、Microsoft 365 门户与 Office 网页版，以及 GitHub 遥测。未单独选择时，原有集团或平台出站继续生效。YouTube Music 的网页入口可以单选，音乐和普通视频共用的 `googlevideo.com` 播放流继续使用 YouTube 出站。微软的公共登录、OneDrive 和中国运营端点也保留各自的匹配顺序。GitHub 遥测采用上游 `@telemetry`，已命中广告拦截组的域名仍先拦截。[子服务主机及供应商依据](policies/subservices.json) · [GitHub 上游标注](https://github.com/v2fly/domain-list-community/blob/master/data/github)

## 国内增量如何核验

数据构建保留原始 GeoSite 的精确、后缀、正则与关键词含义。Felix Yan 的大陆、Apple 和 Google 表均纳入来源清单。主表中新出现、尚未覆盖的域名须另有独立来源方可自动加入。机构官网的相关证据列于 [域名证据](domains/independent-evidence.json)。Apple、Google 和带中国属性的具体服务按平台规则处理。待核实项可在发布清单查看。

IP 补集先求 APNIC 中国分配记录与运营商 BGP 前缀的交集，再按地址扣除已有 `CN` 和同批上游的 `CN-WITHOUT-BGP`。两份路由快照有分歧时，重叠部分仍排除。IPv4 与 IPv6 独立计算，某一地址族可以没有新增地址。APNIC 反映初始登记，BGP 反映网络通告，两项均有地域判定局限。

## 广告过滤和平台 IP

基础广告组取 GeoSite 的 `category-ads-all` 与 [HaGeZi Multi LIGHT](https://github.com/hagezi/dns-blocklists) 的交集。两份清单可能引用相同来源。构建时保留域名标签边界，排除受保护服务。启用后，广告规则先于普通平台匹配。关闭广告组，才会继续尝试 Taboola 等平台的出站设置。

例外分为[精确主机](policies/ad-guards.json)与[经核准的后缀](policies/ad-suffixes.json)。在 `iproyal.com` 的例子里，主域及 `cms.iproyal.com` 受保护，`notiproyal.com` 不受影响。例外只解除广告误拦，不能跳过威胁防护或改写用户选定的出口。

域名过滤可以拦截独立的广告请求。搜索结果、视频推荐和广告卡片共用同一响应时，拦截点击地址仍可能留下卡片。为保护正常内容，仓库只收录有证据的独立主机。[搜索与视频回归](docs/search-ads.md)

发布的覆盖报告逐项区分运营方给出的服务地址、集团共用地址、共享基础设施和缺少可信专用地址的情形。Telegram 采用官方 CIDR。Google 集团的 `geoip:google-service` 扣除 Google Cloud 客户地址。GitHub 集团的 `geoip:github-family` 取官方 Web、API、Git 重合地址和 AS36459 通告范围的交集，再扣除第三方托管地址。已知域名优先将 YouTube、Copilot 等业务导向各自出站。同一公司 IP 上的加密流量有时只能识别到集团。CloudFront 和 Cloudflare 租户、Steam 下载及普通广告均可能共享地址。[GitHub IP 官方说明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-githubs-ip-addresses)

广告专用 IP 可在 `policies/ads.json` 的 `dedicated_ips` 增补。一项需给出公网单主机 `cidr`（IPv4 /32 或 IPv6 /128）、`operator`、`reviewed_on` 和由两方独立维护的 HTTPS `sources`。应在人工确认专用于广告后提交。当前配置通过域名过滤广告。

## 自动更新与复现

GitHub Actions 每天北京时间 **06:53**（前一天 UTC 22:53）计划启动，给 GitHub 调度、构建和验证预留 7 小时 7 分钟。实际启动时间可能延迟。也可在 **Actions → Refresh routing rules → Run workflow** 手动运行。GeoSite 跟踪发布版本，DB-IP Lite 每月更新，运营商和服务商数据按各自的更新周期读取。新域名标签按类型与子集自动映射，发布清单显示与上一版的变化。

配套的[路由器更新器](docs/router.md)从北京时间 **14:00** 检查当日正式发布。未就绪时在 14:15、14:30 重试，之后每个整点补查，断电错过则开机补查。直连失败后再通过本机代理下载，验证失败保留当前规则，成功后当天不重复下载。

发布前用同批规则、扩展和平台目录试生成 GUI.for.SingBox 配置，核对独立出站、分片完整性与 DNS 方向。正式发布后，桌面工作流再通过公开下载地址验证升级和客户端界面。只需要固定版本时，请下载[同批固定模板](docs/router.md)，保留对应批次的文件与校验清单。

[公开服务样本](policies/public-services.json)记录每个测试域名的来源。桌面验收会解码本批二进制规则，按实际顺序检查路由和 DNS 首次命中。国内应用广告增强覆盖全部精确域名和后缀，并单独核对哔哩哔哩广告、登录、支付、图片与播放域名。结果见桌面工作流摘要和模板包里的 `desktop.json`。[证据范围与维护方法](docs/maintenance.md#公开服务样本)

工作流固定 sing-box 编译器版本与校验值，校验上游发布摘要、类别数量、样例、所有可选平台的匹配优先级及上一版规模。全部检查通过后上传草稿，逐个比对 GitHub 端 SHA-256，再发布整版。失败时原有最新版仍可使用。

本地使用 Python 3.12、锁定版本的 Go 和官方工具链。用 sing-box 1.14.9 编译，另用 1.14.7 校验兼容性。首次构建请按 [构建步骤](docs/router.md) 准备基线与依赖。再次构建同一输入可用 `--cached`，并以 `--previous previous-manifest.json` 对比前一版。`.cache/` 保留各次输入的本地快照，`dist/` 为本次产物。

## 数据来源

[完整来源索引](docs/sources.md)按用途标明直接输入、间接来源、交叉核验、误拦线索与历史参考。核对某个版本时，请查看同一次发布的 [manifest.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/manifest.json)、[provenance.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/provenance.json) 和 [扩展清单](https://github.com/Ghostdehole/routing-rules/releases/latest/download/extensions-index.json)。

全球国家与地区分组按地址互斥。大陆路由采用 `geoip:cn`。同一地址若也出现在 DB-IP 的海外地区，就从该海外分组扣除。未冲突的海外地址完整保留，连续的同地区范围尽量合并。服务商、CDN 和私有地址分组可以与地区范围重叠。每版 `manifest.json` 的 `country_routing` 记录按地区、IPv4 和 IPv6 分开的扣除地址数，采用十进制字符串以保留 IPv6 的精度。这是大陆分流策略对归属争议的处理，物理位置仍可能与路由归属不同。

构建器从上游 GeoIP 文件按名称读取 `CN`（大陆路由）和 `PRIVATE`（私有地址）。`CN-WITHOUT-BGP` 仅用于排除，不作为分组发布。必需分组缺失、为空或反向匹配，排除集缺少任一地址族，或排除范围与 `CN`、合并教育规则后的补集重叠时，构建会中止。发布清单的 `cn_supplement.without_bgp` 分别记录 IPv4 和 IPv6 候选、排除及保留的地址数。[上游分组说明](https://github.com/Loyalsoldier/geoip/pull/475)

IP Geolocation by [DB-IP](https://db-ip.com)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。网页应用使用该数据时，应在显示结果的页面链接到 DB-IP。其他输入和条款见 [来源说明](NOTICES.txt)、[许可证原文](licenses/) 和各版本的 manifest。
