# 规则来源与维护状态

2026 年 12 月 17 日新增[广告误拦与白名单来源目录](allowlist-sources.md)，覆盖官网资源、厂商文档、维护项目和社区反馈。下文保留此前的基础来源审查记录。

截至 2026 年 12 月 4 日，目录登记了 64 个数据源、分发位置和历史项目，保留了 11 个发现渠道的核查记录。日常维护应先查构建实际使用了哪些输入，再看候选来源能否填补具体缺口。每次发行所用数据的准确版本和摘要以该次发行的 manifest 和来源记录为准。[机器可读目录](../sources/discovery.json) · [路由制品输入](../routing_rules/core/inputs.py) · [增补订阅输入](../routing_rules/clients/feeds_extra.py) · [数据归属](../NOTICES.txt)

| 如何使用 | 条目数 | JSON 中的 disposition |
| --- | ---: | --- |
| 原有路由制品直接获取的数据、分类标签或运营方前缀 | 16 | `build_input` |
| 已随上游制品进入本项目 | 2 | `transitive` |
| 新增独立订阅渠道的索引、运营商资料、协议或交叉验证记录 | 5 | `feed_input` |
| 仅用于发现、格式比较或进一步审查 | 28 | `catalog_only` |
| 相同资料的其他发布位置 | 8 | `mirror_only` |
| 已归档、维护方式已变或长期缺少更新的历史参考 | 5 | `historical` |

## 从哪里找

| 想解决的问题 | 优先查阅 | 适用范围 |
| --- | --- | --- |
| 给某个平台或子服务独立选节点 | [V2Fly 域名源](https://github.com/v2fly/domain-list-community) · [Loyalsoldier 构建](https://github.com/Loyalsoldier/v2ray-rules-dat) | 平台、子服务、国家属性和 include 关系。多个格式若由同一项目转换，只计一个上游。 |
| 国内分流误判 | [felixonmars](https://github.com/felixonmars/dnsmasq-china-list) · [中国运营商路由](https://github.com/gaoyifan/china-operator-ip) · [APNIC 分配统计](https://ftp.apnic.net/stats/apnic/) | 结合域名、网络和实测记录。境内 CDN、在华全球产品和校园出口尤其需要核实。 |
| 对照世界各地区的 IPv4/IPv6 | [DB-IP Country Lite](https://db-ip.com/db/download/ip-to-country-lite) · [NRO 五个注册机构的统计](https://www.nro.net/about/rirs/statistics/) · [IPverse](https://github.com/ipverse/as-ip-blocks) | 区分注册国家、地理估计和 BGP 来源。范围涵盖非洲、美洲、欧洲、中东、中亚、其余亚太及大洋洲。 |
| 区分平台专网和共享云 | [GitHub Meta](https://api.github.com/meta) · [Telegram CIDR](https://core.telegram.org/resources/cidr.txt) · [Cloudflare](https://www.cloudflare.com/ips/) · [Google Cloud](https://www.gstatic.com/ipranges/cloud.json) | 先看运营方是否明确把某段分配给特定服务。共享云地址只归为基础设施；无专属 IP 的子服务保留域名选择。 |
| 广告过滤或地区语言覆盖 | [HaGeZi](https://github.com/hagezi/dns-blocklists) · [EasyList 地区项目](https://easylist.to/pages/other-supplementary-filter-lists-and-easylist-variants.html) · [AdGuard DNS 生成配置](https://github.com/AdguardTeam/AdGuardSDNSFilter/blob/master/configuration.json) | 目录覆盖中文、韩文、日文、越南文、印尼文、阿拉伯文、多种欧洲语言与拉美常用语言。地区对应的是内容或语言，不能据此定义整个国家的路由行为。 |
| 查看伊朗或俄罗斯本地项目 | [Iran sing-box rules](https://github.com/Chocolate4U/Iran-sing-box-rules) · [Russia V2Ray rules](https://github.com/runetfreedom/russia-v2ray-rules-dat) | 参考地区服务名称、域名、数据原点。当地运营者为自己设置的直连动作并不适用于中国校园网。 |

非洲或大洋洲的注册网段可在 RIR 和全球数据库中查询。本次未验证两地各国全部本地平台的应用域名。全球 IP 库也无法证明一个共享地址具体服务哪个网站。

独立订阅增加了五个有明确用途的来源。IANA 提供 IPv4、IPv6 特殊用途地址的协议标志。GitLab.com 的产品文档区分访问目标、Registry 的共享依赖以及 Webhook 等出站源地址。SagerNet 两个仓库只做官方 SRS 索引和抽验。Misaka 的大陆 IPv4 BGP 前缀与既有 CN 数据求交集，作为可选对照集。JSON 中的 `publication_role` 可用于自动区分这些用途。已有路由器的分流决策仍取决于实际订阅和配置。[IANA IPv4](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xml) · [IANA IPv6](https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xml) · [GitLab.com](https://docs.gitlab.com/user/gitlab_com/) · [SagerNet 域名](https://github.com/SagerNet/sing-geosite) · [SagerNet IP](https://github.com/SagerNet/sing-geoip) · [Misaka BGP](https://github.com/misakaio/chnroutes2)

## GitHub 之外的托管与社区

- **GitLab** 承载原创数据和衍生项目。NoTrack 由 Quids 在 GitLab 维护。URLhaus Filter 以 GitLab 为主仓，将 Abuse.ch 的 URL 情报转换成适用不同客户端的列表，其 GitHub 页面明确自称镜像。[NoTrack 维护者说明](https://gitlab.com/quidsup/notrack-blocklists/-/raw/master/README.md) · [URLhaus Filter 主仓](https://gitlab.com/malware-filter/urlhaus-filter) · [GitHub 镜像说明](https://github.com/curbengh/urlhaus-filter)
- **Codeberg** 的 HaGeZi 镜像由维护者亲自列出，同时还提供 GitLab 镜像。本次搜索工具无法直接抓取 Codeberg；关系由发布者文档核实，未声称实测过镜像同步进度。[HaGeZi FAQ 第 10 节](https://github.com/hagezi/dns-blocklists/blob/main/FAQ.md) · [Codeberg 镜像](https://codeberg.org/hagezi/mirror2)
- **Gitee** 能查到 felixonmars 的同名 DNS 配置、GFWList 镜像及由中国 IP 与 GFWList 二次生成的 RouterOS 脚本。若把这些 URL 用作下载备份，须比对预期摘要，不能把三个下载地址算成三方佐证。[DNS 配置构建文件](https://gitee.com/felixonmars/dnsmasq-china-list/blob/master/Makefile) · [RouterOS 分发说明](https://gitee.com/hanksuuu/chnroute/blob/master/README.en.md)
- **Bitbucket、Repo.or.cz 和 GitLab** 也分发 GFWList。维护者在 README 提醒镜像可能不同步；这里保留发现途径，不自动把任意镜像提升为下载源。[GFWList 官方说明](https://raw.githubusercontent.com/gfwlist/gfwlist/master/README.md)
- **Reddit、V2EX、LINUX DO、Telegram 和 EasyList Forum** 用于发现维护者、订阅格式、误杀讨论和替代源。X/Twitter 已按 HaGeZi、Sukka、AdGuard 和 DNS rules 检索，本轮没有查到能核实新增原始数据源的公开帖子。规则内容和使用权回到原作者处确认。[Reddit 对 HaGeZi 的讨论](https://www.reddit.com/r/nextdns/comments/13vroxd/hagezis_lists_dns_blocking_analysis/) · [V2EX 规则集讨论](https://www.v2ex.com/t/1178174) · [LINUX DO](https://linux.do/t/topic/1353812) · [Sukka 公开频道](https://t.me/s/SukkaChannel) · [EasyList Forum](https://forums.lanik.us/viewtopic.php?t=35815)

## 维护状态如何判断

| 项目 | 这次能证实的事实 | 当前处理 |
| --- | --- | --- |
| blackmatrix7/ios_rule_script | GitHub API 返回 `archived=true`，记录的最后推送日期为 2026-10-27。[仓库元数据](https://api.github.com/repos/blackmatrix7/ios_rule_script) | 保留历史分类，不作每日输入 |
| malware-filter/pup-filter | 作者公告从 2023-05-10 起暂停每日更新，等待上游迁移，未公布恢复日期。[原始公告](https://gitlab.com/malware-filter/pup-filter/-/raw/main/README.md) | 单独标为暂停；该公告范围仅为 PUP |
| NoTrack Blocklist | 维护者从 2023-05-05 起关闭新提交，仍允许自动发现及个人补充。[原始公告](https://gitlab.com/quidsup/notrack-blocklists/-/raw/master/README.md) | 标为限制维护；可能继续产生自动提交 |
| 17mon/china_ip_list、easylistbrasil/easylistbrasil | 截至核查日均未归档；对应路径最后推送分别在 2025-03 和 2021-09。[17mon 元数据](https://api.github.com/repos/17mon/china_ip_list) · [EasyList Brasil 元数据](https://api.github.com/repos/easylistbrasil/easylistbrasil) | 标为长期无推送，实际维护状态待确认 |

GitHub 的 `last_push` 是全仓库活动时间。超过 180 天未推送仅记为 `stale_unconfirmed`。即使 `recent_push`，也应查具体数据文件的日期、上游公告及发布记录；机器人刷新 README 不足以证明规则有更新。

## 增加来源时的判断

1. **先确定缺口。** 保存产生误判的域名、规则类别和预期动作。对 Steam 等需要独立选择下载出站的服务，区分商店、社区和内容分发。对多个平台共用的 CDN，不要把整个服务商网段分配给其中一个平台。
2. **追到提供数据的人。** `role` 区分原始维护、衍生、混合、索引和镜像。`related_upstreams` 给出已核实的本目录关联，不能据此推断列出了整个上游依赖图。`checked_revision` 固定的是此次调查时的 GitHub 默认分支快照；生产数据分支、标签或摘要需从发行 manifest 查证。
3. **确认再发布条款。** `repository_license_spdx` 是 GitHub 元数据，空值或 `NOASSERTION` 需要读原文。Sukka 的中国 IP 文件和项目其余部分许可有别。EasyList 区分自有与外部订阅。DuckDuckGo Tracker Radar 数据含非商业限制。收录在此目录不会自动改变任何一项来源的许可。[Sukka 许可](https://github.com/SukkaW/Surge#license) · [EasyList 许可](https://easylist.to/pages/licence.html) · [Tracker Radar 许可](https://github.com/duckduckgo/tracker-radar#licensing)
4. **验证规则语义及冲突。** URL 路径、元素隐藏、请求类型和域名例外通常不能无损变成网络级 DNS 拦截。域名后缀、精确域名、IPv4、IPv6 各自去重，保留可复查的差异样本，再检查选定客户端能否读取生成物。DNS 解析到的单个 CDN 地址不能作为该平台的固定网段。
5. **在通过验证后进入构建。** 为正式输入指定固定版本或摘要、上游可读原件、更新失败时的行为和署名。候选、镜像、论坛地址与长期状态不明的数据默认不参与定时发布。
