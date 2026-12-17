# Routing Rules

[固定策略、动态数据与接手续做](docs/maintenance.md) · [优先级](policies/precedence.json) · [例外来源](docs/allowlist-sources.md)

[下载可搜索的客户端订阅目录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/subscriptions.html) · [单次发布清单](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json) · [工信部通报与终端控制](docs/miit.md)

每天北京时间 13:30 计划构建。配套更新器在 14:00 检查当日发布，关机错过时开机补查。若 Actions 排队或网络暂时不可用，之后每小时补查，成功后当天不重复下载。校验通过前沿用当前规则。

## 三个分支，单次发布

| 入口 | 内容 |
| --- | --- |
| [main](https://github.com/Ghostdehole/routing-rules/tree/main) | `routing_rules/` 放构建程序，`policies/` 放策略，`domains/`、`government/`、`universities/` 和 `sources/` 放证据与来源。测试集中在 `tests/`。 |
| [feeds](https://github.com/Ghostdehole/routing-rules/tree/feeds) | 基础订阅按客户端分目录。根目录的 `manifest.json`、`policy.json`、`dns.json`、`options.json` 给出构建与分流信息。`coverage.md` 和 `diff.md` 记录覆盖与变更。 |
| [extensions](https://github.com/Ghostdehole/routing-rules/tree/extensions) | 可选扩展从 `index.json`、`packs.json` 和 `subscriptions/` 查找。`ad-exceptions.json` 与 `ad-review.json` 记录广告例外与复核结果。 |

日常下载请使用 [最新发布](https://github.com/Ghostdehole/routing-rules/releases/latest) 或订阅目录的跟随更新链接。每次发布先核对附件，再一起推进两个订阅分支。校验最新清单和两个分支后，旧的自动发布转为草稿。维护者仍能看到草稿和 Git 标签。固定订阅链接读取 Git 标签中的文件，如需长期复现完整压缩包，请同时在本地保存附件和摘要。

[软件、下载站与安全防护](docs/security.md) · [分类来源](policies/optional-controls.json) · [正常服务保护](policies/cn-web.json) · [安全厂商证据审计](sources/security-audit.json)

360、2345、下载器链路、整站、网页跟踪和设备遥测可独立拦截。活跃钓鱼、短链接、动态域名与博彩通过独立的可选包选择。新增限制默认关闭，正常服务例外精确到主机名。

[云端预编译和按需下载](docs/native.md) · [订阅入口](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json) · [原生规则清单](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/manifest.json)

sing-box 使用 Actions 预编译的 SRS，Mihomo 使用 MRS 和必要的文本配套规则。PassWall2 的外置适配器按标签复用规则包内的 SRS，仅在准备 Xray 时另取同一发布的两份 DAT。当前发布的附件名和各分支版本均以 [release.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json) 为准。

[独立扩展使用说明](docs/extensions.md) · [可选分包索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json) · [逐项实测与变更](https://github.com/Ghostdehole/routing-rules/blob/extensions/coverage.md) · [许可审计与同源关系](sources/extension-review.json)

按平台独立选择出口、将游戏账号与下载分开，或单独选用隐私与威胁情报包。全部扩展默认关闭。PassWall2 使用外置更新器，ADG 保持原状。

[分流订阅与构建](docs/router.md) · [设备验收与恢复](docs/router-verification.md) · [本次差异](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/diff.md) · [覆盖报告](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/coverage.md)

为 PassWall2、sing-box 和其他兼容客户端提供可订阅的全球域名、IP 地址库及直连补集。每个版本附带可选平台目录、数据来源和 SHA-256 校验值。[查看最新版本](https://github.com/Ghostdehole/routing-rules/releases/latest)

## 中国大陆分流验证

主规则发布前检查[政务及公共服务样本](government/README.md)、高校公开主机、已确认的完整校园网段和平台选择。客户端订阅切换前校验同版数据、逐份比对 SagerNet 官方 SRS，分别统计域名、IPv4 和 IPv6。打开[订阅构建记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)查看摘要或下载 `mainland-report`。详见[升级规划](docs/mainland.md)。

[政务直连订阅 gov-direct](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-direct.srs) 只列国家政务服务平台公开导航中的精确主机，供单独订阅。已有主规则的路由器无需重复加载。

## 订阅文件

桌面和手机可以分别订阅 YouTube、GitHub、Steam 大陆下载、Steam 全球下载等服务。每个服务提供 sing-box 源文件和二进制 SRS。Mihomo、Surge 和 Quantumult X 的可用格式列在目录中。开发者和 AI 工具可读取附来源和校验值的域名、IPv4 和 IPv6 数据。[客户端配置与数据说明](docs/feeds.md) · [稳定索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json) · [全部订阅组](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/catalog.json)

需要按程序、格式和验证层级选订阅时，查看[客户端兼容表](docs/client-formats.json)。上游项目的维护状态、许可证和此次检索过的 GitHub 以外渠道见[规则来源调查](docs/source-discovery.md)及[机器可读来源清单](sources/discovery.json)。

| 文件 | 用途 |
| --- | --- |
| [geosite.dat](https://github.com/Ghostdehole/routing-rules/releases/latest/download/geosite.dat) | 完整的 Loyalsoldier 域名库，字节与该版本上游相同，包含服务、企业、地域和带属性的子集 |
| [geoip.dat](https://github.com/Ghostdehole/routing-rules/releases/latest/download/geoip.dat) | V2Ray 格式全球国家、地区、服务商和私有地址；国家数据来自 DB-IP Lite，中国大陆采用运营商公布路由 |
| [education-direct.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/education-direct.srs) | 高校有来源的域名和公网地址、北信科与超星学习通，按匹配范围去重 |
| [高校覆盖报告](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.md) · [逐校 JSON](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.json) | 教育部名单的 3,196 所高校，可按学校标识码查询官网、统一认证、教务、图书馆、VPN、IPv4、IPv6 和在线学习的证据与缺口 |
| [cn-supplement.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/cn-supplement.srs) | 自定义、教育域名及多源核对后补入的国内域名和 IP 段 |
| [ads.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/ads.srs) · [可读源数据](https://github.com/Ghostdehole/routing-rules/releases/latest/download/ads.json) | 双清单交叉核验的广告与跟踪域名，可绑定独立拒绝出站 |
| [platform-coverage.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/platform-coverage.json) | 每个分流选项对应的域名条目数、已应用的 IPv4 与 IPv6 前缀数、归属证据，以及仅供参考的共享网段 |
| [policy.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json) | 常用平台、独立出站选项、匹配顺序；含 Steam 大陆下载和 Steam 全球下载 |
| [catalog.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json) | 可以按需启用的长尾服务、Steam 商店及社区；每组独立 ID，按 rank 排序 |
| [tag-index.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/tag-index.json) | 全部 GeoSite 标签的用途，包括平台映射、地域和组合分类 |
| [manifest.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/manifest.json) | 版本、各项输入的 URL 与哈希、规模、待核实域名和可校验的产物摘要 |

点击文件名可下载最新版。需要复现或回退时，请在电脑上留存本次所需文件和对应的清单。核心用 `SHA256SUMS`，批量数据用 `feed-SHA256SUMS`，扩展用 `extensions-SHA256SUMS`。合并发行中重名附件按 `release.json` 的 files 映射恢复原名。在该目录运行 `sha256sum -c SHA256SUMS` 前应下齐清单中的文件。SHA-256 检查传输完整性，来源以本仓库和上游发布账户为准。

## 如何分流

高校名单、各服务的核验标准和按学校标识码查询的例子见[高校目录说明](universities/README.md)。[下载高校覆盖报告](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.html) 后可离线按学校、地区、缺失项目或候选未直连筛选，点校名查看证据，也可导出 CSV。名册收录、服务归属、离线规则命中与网络实际可达性分别统计。

1. 对自定义及教育服务设置前置直连。独立教育集收录经过核对的域名和公开主机地址，以及 GeoSite 的整组超星规则。域名后缀按完整标签匹配。
2. 优先处理已明确区分国内、国际的服务分支。TikTok、哔哩哔哩国际版、国内外 Steam 下载分别匹配。Steam 全球商店、登录及社区继续采用各自的平台策略。共享 CDN 的同一主机可能同时承载多类内容。
3. 常用全球平台各有选择，其余已识别的平台可在目录中按需启用。按服务细分后再匹配集团、跨业务平台和共享云服务。YouTube 有独立出站建议，具体端点、协议支持及带宽由订阅端决定。
4. 国内域名和已核实的国内 IP 直连。未知目的地可设置海外代理兜底。仅能看到 IP 的连接、同域多业务以及未公布的新域名仍有判定边界。

### 单独设置子服务

在平台目录中可以分别选择 Gmail、Google Drive、Google Maps、YouTube Music、Microsoft 365 门户与 Office 网页版，以及 GitHub 遥测。未单独选择时，原有集团或平台出站继续生效。YouTube Music 的网页入口可以单选，音乐和普通视频共用的 `googlevideo.com` 播放流继续使用 YouTube 出站。微软的公共登录、OneDrive 和中国运营端点也保留各自的匹配顺序。GitHub 遥测采用上游 `@telemetry`，已命中广告拦截组的域名仍先拦截。[子服务主机及供应商依据](policies/subservices.json) · [GitHub 上游标注](https://github.com/v2fly/domain-list-community/blob/master/data/github)

## 国内增量如何核验

数据构建保留原始 GeoSite 的精确、后缀、正则与关键词含义。Felix Yan 的大陆、Apple 和 Google 表均纳入来源清单。主表中新出现、尚未覆盖的域名须另有独立来源方可自动加入。机构官网的相关证据列于 [域名证据](domains/independent-evidence.json)。Apple、Google 和带中国属性的具体服务按平台规则处理；待核实项可在发布清单查看。

IP 补集先求 APNIC 中国分配记录与运营商 BGP 前缀的交集，再扣除现有 CN 地址空间。IPv4 与 IPv6 独立计算。APNIC 反映初始登记，BGP 反映网络通告，两项均有地域判定局限。

## 广告过滤和平台 IP

开启广告组后，广告平台的域名也会按优先级被拒绝。例如，单独为 Taboola 选出口时，需要先关闭广告组才能观察到它走这个出口。构建测试会分别报告开启和关闭广告组时可命中的平台数量。

「广告与跟踪」在自定义及教育直连之后、平台规则之前匹配。PassWall2 可选拒绝或关闭。上游 GeoSite 的 `category-ads-all` 和 HaGeZi Multi LIGHT 均命中的域名才会入集。两份清单可能引用相同的原始来源。匹配保留子域边界、排除白名单和受保护服务。路径、页面元素和带浏览器上下文的拦截条件仍交给客户端过滤器。可见域名的透明代理流量即使使用远程 DNS，也可按域名拦截；仅有目的 IP 的连接无法识别域名广告。共享视频域名内部的广告和节目可能使用同一连接。[HaGeZi 上游](https://github.com/hagezi/dns-blocklists)

发布的覆盖报告逐项区分运营方给出的服务地址、集团共用地址、共享基础设施和缺少可信专用地址的情形。Telegram 采用官方 CIDR。Google 集团的 `geoip:google-service` 扣除 Google Cloud 客户地址。GitHub 集团的 `geoip:github-family` 取官方 Web、API、Git 重合地址和 AS36459 通告范围的交集，再扣除第三方托管地址。已知域名优先将 YouTube、Copilot 等业务导向各自出站；同一公司 IP 上的加密流量有时只能识别到集团。CloudFront 和 Cloudflare 租户、Steam 下载及普通广告均可能共享地址。[GitHub IP 官方说明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-githubs-ip-addresses)

广告专用 IP 可在 `policies/ads.json` 的 `dedicated_ips` 增补。一项需给出公网单主机 `cidr`（IPv4 /32 或 IPv6 /128）、`operator`、`reviewed_on` 和由两方独立维护的 HTTPS `sources`。应在人工确认专用于广告后提交。当前配置通过域名过滤广告。

## 自动更新与复现

GitHub Actions 每天 UTC 05:30（北京时间 13:30）运行，也可在 **Actions → Refresh routing rules → Run workflow** 手动运行。GeoSite 跟踪发布版本，DB-IP Lite 每月更新，运营商和服务商数据按各自的更新周期读取。新域名标签按类型与子集自动映射，发布清单显示与上一版的变化。

工作流固定 sing-box 编译器版本与校验值，校验上游发布摘要、类别数量、样例、所有可选平台的匹配优先级及上一版规模。全部检查通过后上传草稿，逐个比对 GitHub 端 SHA-256，再发布整版。失败时原有最新版仍可使用。

本地使用 Python 3.12、锁定版本的 Go 和官方工具链。用 sing-box 1.14.9 编译，另用 1.14.7 校验兼容性。首次构建请按 [构建步骤](docs/router.md) 准备基线与依赖。再次构建同一输入可用 `--cached`，并以 `--previous previous-manifest.json` 对比前一版。`.cache/` 保留各次输入的本地快照，`dist/` 为本次产物。

## 数据来源

全球国家与地区分组按地址互斥。大陆路由采用 `geoip:cn`；同一地址若也出现在 DB-IP 的海外地区，就从该海外分组扣除。未冲突的海外地址完整保留，连续的同地区范围尽量合并。服务商、CDN 和私有地址分组可以与地区范围重叠。每版 `manifest.json` 的 `country_routing` 记录按地区、IPv4 和 IPv6 分开的扣除地址数，采用十进制字符串以保留 IPv6 的精度。这是大陆分流策略对归属争议的处理，物理位置仍可能与路由归属不同。

构建器从上游 GeoIP 文件按名称读取 `CN`（大陆路由）和 `PRIVATE`（私有地址）。上游另外提供的 `CN-WITHOUT-BGP` 是已分配但未在 BGP 宣告的大陆地址。它单独出现时不会扩大本仓库的大陆直连范围。新增标签会记入构建日志，所需分组缺失、为空或反向匹配时会中止发布。[上游分组说明](https://github.com/Loyalsoldier/geoip/pull/475)

IP Geolocation by [DB-IP](https://db-ip.com)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。网页应用使用该数据时，应在显示结果的页面链接到 DB-IP。其他输入和条款见 [来源说明](NOTICES.txt)、[许可证原文](licenses/) 和各版本的 manifest。
