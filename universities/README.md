# 中国大陆高校目录

按教育部学校标识码记录 2026 年 6 月 17 日名单内的 3,196 所普通和成人高校。学校名称、所在地和办学层次来自两份正式名单。名单的复核方法、镜像和摘要见 [来源记录](roster-source.json)。[教育部公告](https://hudong.moe.gov.cn/jyb_xxgk/s5743/s5744/202606/t20260618_1441074.html)

## 查询一所学校

[下载高校覆盖报告](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.html)，用浏览器打开即可离线使用。也可以查看[订阅构建记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/feeds.yml)中的 `mainland-report`。仓库里的 `coverage.html` 是模板，成品才包含名册和证据。

程序可读取[订阅索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json)中的 `university_viewer` 获取该期核验簿下载链接。请将下载结果和索引 `data` 所指发行版的 `SHA256SUMS` 对照，核对清单自身的摘要与 `data_checksums_sha256` 一致。

搜索校名、学校标识码或域名，点学校查看各项引用。点击覆盖条会筛选缺少该项依据的学校。选择「优先核对 · 候选未直连」可找出至少一种广告过滤设置下没有命中直连的官网候选。选择「不同学校共用候选地址」可按校查看同一地址关联的其他学校。学校改名、共用门户和目录误填都可能造成重合。CSV 导出当前筛选的全部记录。

打开[覆盖概览](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.md)查看各栏目和各省份的计数。下载[逐校 JSON](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.json)，搜索中文校名或学校代码。例如，以下命令在已经下载的报告中查看北信科的证据。

```sh
jq '.schools[] | select(.name == "北京信息科技大学") | .services' universities-coverage.json
```

| 状态 | 含义 | 对分流的影响 |
|---|---|---|
| `documented` | 来源已明确指认学校或服务，可查引用和核验日期 | 已核实的主机、学校专属域名范围或公网地址可进入教育直连 |
| `corroborated` | 学校身份、官网精确主机在多份目录中相符，逐校记录列出引用 | 仅收录该主机 |
| `candidate_only` | 官网目录提供了候选地址，还缺少佐证 | 只在报告中展示 |
| `unverified` | 该栏目缺少归属证据 | 继续使用现有通用分流 |

七项包括官网、统一认证、教务、图书馆、校园 VPN、IPv4 和 IPv6。每项有一份符合条件的记录才会计入该校的七项覆盖。每个地址族有一条可核实记录就可以计数，不能据此推断覆盖全部校园网段。教务和在线课程分列，教务与图书馆按公开门户统计。统一认证和校园 VPN 依据学校说明或公开导航，`covered_by` 表示按已核准校域覆盖。学校间共用主域时，新增首页导航只保留公开精确主机。报告不验证登录全链路、第三方跳转或真实网络可达性。

## 核验依据

- [教育部名册](roster-source.json)决定学校身份。官网先查[教育部门与高校目录](reviewed-directories.json)，包括具名的学校网站。每条新增观测都保留来源、日期和网页摘要，按学校标识码合并。网页摘要用于追溯当时的内容，网页更新后摘要可能改变。
- [官网候选](homepage-leads.json)按中文校名和标识码比对，校名变化会暂停使用旧线索。与 [ROR](https://ror.org/) 一致的 `.edu.cn` 或与[中国高校之窗](https://www.gx211.cn/gxmd/gx-bj.html)同省同名且精确主机唯一的 `.cn`，可获目录印证。同一目录、不同镜像、相邻子域不能各算一票。
- [补充交叉核验](website-crosschecks.json)还会核对[河南省阳光高考平台](https://www.gaokao.haedu.cn/)的院校网址和 Wikidata 的[学校代码](https://www.wikidata.org/wiki/Property:P10472)、[官网](https://www.wikidata.org/wiki/Property:P856)。此路径要求 `.cn` 至少两份目录相符，其他后缀至少三份。目录可能互相引用。仅纳入人工复核范围内的精确主机，不用相同主域推断其他地址。
- [公开校园导航](campus-references.json)仅记录具名学校首页的公开服务主机或校内导航是否出现。使用指南与已核准网段见[逐校来源](evidence.json)。校园 IP 需有明确归属依据。单次 DNS 回答、共享 CDN、运营商出口和整个教育网不能作为学校专属分配依据。
- [CARSI 成员](https://www.carsi.edu.cn/IdPlist.html)按唯一校名关联，只展示已上线日期。它不授予直连，也不计入统一认证或 VPN 覆盖。

  若日志中 `dates_changed` 大于零，核对官网、仓库的 `federation.json` 和上次正式版 `universities-coverage.json` 中的 `federation_directory`。确认校名、学校标识码、日期和原始响应摘要后再更新快照。2026-12-18 复核时新增北京第二外国语学院、上海科学技术职业学院、贵州警察学院，并按官网将陕西工业职业技术大学的上线日期从 12 月 11 日更正为 12 月 14 日。其余记录未改动。

JSON 的 `counts.official` 和 `counts.corroborated_only` 互斥，二者相加等于 `counts.routed_homepages`。`ror_matches` 可与一手官网重合。未核实的学校保留 `homepage_review`，用于区分未找到候选、校名不符、缺佐证或来源变化。通用分流碰巧命中直连不会提高归属覆盖率。

### 仍需复核的地址线索

| 学校 | 已查资料 | 处理 |
|---|---|---|
| 北京信息科技大学 | [学校 IPv6 建设公告](https://inc.bistu.edu.cn/xwgg/zxxw/379243.html) | 能确认 IPv6 建设情况。仍需学校地址分配依据，暂不按整个教育网范围归属。 |
| 北京师范大学 | [学校 2016 年地址说明](https://info.bnu.edu.cn/cjwd/xywcjwtjd/85706.html) | 历史教育网地址的公开登记只确认到区域教育网。等待更新的学校归属证据。 |
| 南昌航空大学 | [学校网络中心公布的指引](https://nic.nchu.edu.cn/fwzn/content_113232) | 记录学校公开的教育网 IPv6 范围及发布日期。标注 NAT 的 IPv4 出口保留为线索。 |

## 更新和恢复

目录检查优先访问教育部发展规划司，连接失败或出现明文跳转时改用[教育部公告总目录](https://hudong.moe.gov.cn/jyb_xxgk/s5743/s5744/)，核对发布日期和文章编号。两份附件分别核对文件摘要或逐行标准化后的学校记录摘要。两个教育部域名只算一个来源。目录内容不符、学校记录变化或未知跨站跳转会暂停发布。

图书馆从[北京大学图书馆新版常用链接](https://www.lib.pku.edu.cn/lffw/jzg/gyfw/74b8e6e7d6c74e2780c4eb7c8a79fb4a.htm)核对。旧网址只用于识别历史快照，下载成功且内容通过检查后才更换来源及核验日期。

官网候选目录连接中断时只复用可逐校重现上次已验证发行版的本地副本。目录版本、来源摘要、学校代码、校名或候选主机不一致时，停止本轮更新并保留旧发行版。没有上次发行版或上游许可变化时同样停止。

原有工作流每天还会重查官网候选、ROR、CARSI 和已审过的 Wikidata 记录。Wikidata 返回其他主机或校名时撤回该项印证，公开编辑无法直接加入新规则。若网络中断、回应缺失或异常缩减，保留上次核验日期及已有排除项。教育部门专题页、逐校说明、学校导航和其他来源是带核验日期的人工快照，每次构建都会重新关联并检查。构建不会每天访问每一所学校，也不会尝试登录。

发布前用广告过滤开启和关闭两种设置逐一回放有依据的公开主机。分别反编译 `education-direct.srs` 和 `cn-supplement.srs`，核对 JSON、精确主机和校域范围。地址按完整区间检查，核对中国覆盖、美国范围重叠、跨校重复以及首个生效的分流动作。订阅切换前再核对规范数据、客户端转换结果和离线核验簿。检查的是发布文件中的默认策略，用户自定义顺序和实际出口需在客户端确认。

GitHub Actions 计划于每天北京时间 06:53 启动。构建会核实名册、归并来源、生成覆盖报告和客户端成品、检查实际编译的 SRS，再公布完整发行版。教育部发布新版名单或出现异常缩减时需要复核。如果暂时读不到已核验的一手目录，可携带原核验日期沿用快照。构建或校验失败时已有发行版继续可用。

路由器继续订阅现有成品。核验和去重在构建机完成，逐校报告和来源快照供开发者查询。校园是否要求认证或 VPN 取决于学校自己的访问政策，覆盖报告不测试账号或登录可用性。
