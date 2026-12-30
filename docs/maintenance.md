# 固定策略与动态数据

## 怎样确认旧版拦截是否仍然生效

查看扩展任务的「本批移出或收窄的域名范围」表，再下载同次运行的 `filter-coverage-changes`。保留 7 天，不进入 Release 或设备。表中分层统计基础广告、PRO、秋风、TIF Mini、三合一和活跃仿冒，同一名称可能出现在多层。若旧后缀仍由同一层的父域覆盖，则不算退出。若仅保留原名，原来的子域范围已经收窄，仍计入。

`changes.json` 中的 layers 按匹配类型列出移出的记录。witnesses 按名称保存本批基础、严格、日常增强三种方案的首次命中组和方向，已校验 DNS。每个退出后缀另测一个长度合规的合成子域。listed 表示本批威胁名单归属。仍被当批 Mini 或活跃仿冒覆盖、增强方案却未拒绝的样本会阻止发布。仅 Medium 收录不改变日常方案。检查不会恢复已过期的条目，也不会请求待审网站。

旧版仅从已核验的发布标签和清单读取。已有两批快照时可以完全离线复核，最后一个参数指向旧批扩展根目录。

    python3 -B -m routing_rules.checks.filter_changes new/core new/extensions old/extensions/index.json old/dist/ads.json changes.json --local-prior old/extensions

## 全量核验

1. 先固定同一份发布回执里的核心包、客户端标签和扩展标签。GitHub Raw 返回临时错误时，允许用 GitHub Contents API 读取原标签的同一路径。摘要、格式、内容长度或批次不符时停止。后备接口也失败时保留已发布的版本。
2. 用 [record_identity](../routing_rules/checks/record_identity.py) 核对源记录，用 [selector_identity](../routing_rules/checks/selector_identity.py) 逐组检查分配给平台的成员。单独记录源行、跨组出现次数、按类型和值去重后的条数，以及可选组。不同平台可能共享域名，不能因为相同就删掉其中一个平台的选择权。
3. 按 [feeds 工作流](../.github/workflows/feeds.yml) 回读实际 SRS、MRS、DAT 和 MRS 无法表达的补充文件。用 [扩展检查](../routing_rules/checks/extension_binaries.py) 核对各客户端指向同一分片，并回读完整和共同子集的 MRS。IPv4、IPv6 单独比较地址并集。保留域名精确与后缀的区别，以及端口和协议同时成立的条件。
4. 按策略顺序检查域名命中、地址命中、DNS、可选防护和例外。全量结构核验无法证明每个站点的业务归属，也无法替代设备上的真实连通性验证。证据不清时记录疑点，保留现有用户选项。

## 下载失败的复核

先看失败步骤和调用栈。即使都报 `503`，上游数据与已发布批次的下载路径也可能不同。已审核的外部文件在解析出 40 位提交号后才可使用 [GitHub Contents](https://docs.github.com/en/rest/repos/contents#get-repository-content) 返回的原始字节。回执仍记载原始 URL、长度和摘要。遇到限速时遵守当前端点的等待要求，禁止为重试改用主分支或改变仓库。

| 路径 | 必须复查 | 断网测试 |
| --- | --- | --- |
| 核心 | 注册来源、校验和、许可证、缓存的输入回执 | [来源与缓存](../tests/test_sources_maintenance.py) |
| 国内 BGP 和发布回执 | Misaka 的 LICENSE、README 和前缀列表同一提交，国内域名校对使用固定提交，已发布文件使用同一不可变标签 | [固定批次](../tests/delivery/test_pinned_transport.py) |
| 扩展 | 提交、Git 文件标识、许可和时效，拒绝半截数据 | [扩展下载](../tests/security/test_extension_transport.py) |
| 白名单 | 仅限日更清单中的文件和许可，按来源整体复用已审核缓存或标注不可用 | [白名单下载](../tests/security/test_allowlist_transport.py) |

## 从哪里接手

先看 `git status --short --branch`、近期提交与改动，再核对[工作流](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)和[发布清单](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json)。发布清单与设备当前加载版本要分别核实。设备的现场记录保存在 GL-MT3600BE-Notes。续做时先查未验收项，避免重复已做的部署。不要把配置快照当作当前运行状态。

| 生命周期 | 维护内容 | 如何变更 |
|---|---|---|
| 固定策略 | [策略](../policies/)、[自定义直连](../domains/direct.txt)、客户端模板 | 有意修改、审查优先级与正反样本、随源码提交 |
| 复核过的证据 | [独立证据](../domains/independent-evidence.json)、高校、政务、来源清单、授权说明 | 保存来源、范围与必要的快照或指纹。调整采信条件时复核许可证与镜像关系 |
| 动态数据 | 当天上游域名与 IP、公开白名单线索、广告与威胁情报、工信部通报、目录更新 | 只写构建区。上游不可用时按来源策略使用有凭据的快照、标记复核或中止发布。海外 CI 不以访问失败删除境内域名 |
| 发布成品 | `feeds`、`extensions` 与同次 Release | CI 去重、交叉校验、官方内核编译、校验 SHA-256 后发布。源码保留在 `main`，长尾按客户端归档 |

[路径清单](../sources/lifecycle.json)在仓库内定义固定输入和构建区。CI 在核心、客户端与扩展构建前后分别核对固定文件的内容与文件名，发现增删改即中止。这样仍可以通过正常代码审查更新固定策略。日常构建不会把外部数据写回策略。手动复核时，在同一检出中分别运行 `python -m routing_rules.checks.lifecycle snapshot .cache/fixed.json` 和 `python -m routing_rules.checks.lifecycle check .cache/fixed.json`。

## 哪些行为需要验证

1. 检查自定义直连、微信、北信科与超星、广告与跟踪的先后，以及实际路由、DNS、专用端口和微信保护。私网与协议保护有专门顺序。具体服务先于覆盖面更大的平台组。已知海外联网检测、海外与未知域名不能回落国内 DNS。中国大陆 IP 补集取 APNIC 与 BGP 交集，逐地址扣除同批 `CN` 和 `CN-WITHOUT-BGP`。
2. [广告例外](allowlist-sources.md)只能豁免广告误判。保留手选阻断、活跃仿冒、威胁情报、用户节点和原有 DNS 方向。指定后缀按标签边界匹配，混合用途主机逐项核实。搜索推广、视频推荐和正常图片同源时保留正常内容。360 导航维持原设置。
3. 跑 `python -m unittest discover -s tests -t .`、真实客户端、独立微信和路由与 DNS 一致性检查。每个已知业务域名还要分别配上本批大陆和非大陆的 IPv4、IPv6 兜底地址，核对第一条命中和动作均保持一致。地址仅用于离线回放，单独匹配时必须先证明它们确实命中相应兜底组。未知域名仍由远程 DNS 解析，建立连接时可以按确认的 IP 归属分流。对照同次发布的覆盖率、差异、例外命中和降级来源。客户端无法表达的条件记在报告，禁止无提示地扩大匹配。
4. Actions 计划于北京时间 06:53（前一天 UTC 22:53）启动。设备 14:00 首查，未就绪则在 14:15、14:30 和随后整点补查，开机也会补查。变更调度时间时一并核对设备按 GitHub 正式发布时间判断的批次边界，标签中的上游时间不能代替发布时间。直连失败再经代理，校验或健康检查失败保留上次可用版本。设备使用云端原生 SRS，Xray 按需取 DAT。大名单不写 ADG。
5. 需要实机操作时先在电脑验证加密备份。保留原包、用户节点、微信、校园守护、登录方式、双 TProxy、ADG 和已关闭的 IPv6。按用户日常登录入口验收。临时校验使用内存盘，结束清理设备临时文件。把版本、结果、未测项目、回退和下一步写入 Notes，勿披露凭据。

## 账户、运营商与容易混淆的失败

1. 在 [业务回放](../policies/route-dns-cases.json) 的 `route_only` 记录关键入口。用 `owner` 指定正常策略的首个业务组，`desktop_owner` 仅声明全量桌面独有的细分选择器，`extension_owner` 仅在相应扩展已选中时适用。路由和 DNS 即使都指向同一个错误的代理组也会失败。这些检查不指定用户的节点或地区，不添加广告例外。
2. 参考 [Apple 网络要求](https://support.apple.com/zh-cn/101555)，将账号、认证、激活、商店、iCloud 与大陆资源分开核验。例如 `account.apple.com` 归 Apple，`setup.icloud.com` 归 iCloud，`appleid.cdn-apple.com` 保持国内解析。全量桌面模板还要分别验证 Apple 更新与 iTunes 的独立选择器。CI 在隔离回环中测试选择结果，不向真实网站提交用户资料。
3. 对照[移动](https://www.10086.cn/support/service/channel/mobile/)、[联通](https://www.10010.com/wt_links/)、[电信](https://e.189.cn/help/loginHelp.do)和[广电](https://m.10099.com.cn/h5wap/busiClient/account/d100/)的业务入口。用 `python -m routing_rules.checks.carriers dist export/clients` 读取本批 GeoSite 的四个运营商标签和境外属性，按表达式类型检查精确名、后缀、下级主机和相似域名。独立统计混用端点的拦截，禁止从运营商身份推导整网白名单。号码认证例外见[证据表](allowlist-sources.md#运营商号码认证)。
4. 现场按域名核对第一条路由、第一条 DNS、保护包、客户端选择和最后出口。手动直连的海外服务仍可能保留远程解析，应按明确的国内解析范围判断。区分无地址、TCP 失败、TLS 超时、证书错误和 HTTP 拒绝。HTTP 响应仅说明请求抵达该入口，无法证明登录、支付或音视频可用。线路故障不应自动加入白名单或改换登录地区。

## 复核品牌与地区规则的交集

[地区判定表](../policies/regional.json)记录规则范围、原先首个命中的桌面平台与路由器分组、目标方向、依据和置信度。首批 `decisions` 涉及 120 个平台，共 519 条条件。按方向分为 275 条直连、244 条代理，按范围分为 109 条精确主机、410 条后缀。3 个名称同时有两种范围，去重后是 516 个名称。其中 75 个名称命中多个可选品牌，涉及 76 条条件。各维度分别统计，后续按当批数据重算。

2026 年 12 月 30 日恢复石头科技品牌组后，追加 4 条国内交集。此时共 523 条判定，涉及 121 个平台，其中直连 279 条、代理 244 条。合并 7 条补充边界后共核对 937 个名称及合成子域。对照[品牌来源](sources.md#网络与平台)，另 7 个海外后缀仍按平台出站。桌面端可手选整个品牌，关闭后继续匹配后续规则。

当桌面全量与精简策略的默认方向不同，或任一配置的路由和 DNS 首次命中不一致，构建在失败前逐行输出 `regional_conflict`。按 `root` 归并同一后缀的根域和子域。额外的正则见证标为 `regex`，不推断所属后缀。分别检查 `desktop`、`compact` 的首组和方向。`push` 兼容回放使用已发布提交的服务样本与地区判定表，候选构建和发布后回放仍验证新表。

`boundaries` 单列补充的父子域边界。精确项仅管主机本身。例如 `drivers.amd.com` 直连，未单独核实的下级域名走代理。回放时合并当批两张表，对每个不同名称核对一次，再给每条后缀加前缀 `regional-test.`。合成子域仅用于离线验证匹配范围，不发起网络请求，也不写入分流表。

[保护样本](../policies/regional-protection.json)单独回放。分别核对已审范围内被拦截的下级域名，以及与 `heavy-strict` 中 PRO Plus 重叠的后缀及其合成子域。命中当批有效拦截时保留拒绝。样本只用于回归，不增加地区判定数，也不生成广告例外。

地区检查还会单独核对 `collect.my.moomoo.com` 和 `collect.sg.moomoo.com`。两者是已审查的窄范围采集样本。只有在当批 PRO 与组合包都覆盖对应名称、且未命中广告例外时，组合方案才要求同一分片在路由和 DNS 上优先拒绝。基础方案仍验证原地区方向。来源撤回时自动恢复常规校验。其他域名、主域扩大、新的拒绝来源或单侧拒绝仍会触发复核。桌面端以本批实际启用的分片为准，同时用不含过滤层的内存副本复核手选与自动归属。

1. 新差异先用同批 SRS 找出路由和 DNS 的第一条命中。新增判定追加到 `decisions` 末尾，精确例外记入 `boundaries`。测试锁定首批 519 项的原始范围、名称和两端首组，允许按证据调整目标与理由。核对同名精确项、父子域、其他命中品牌及关闭首个平台后的行为。不要整组移动品牌或改广告例外来消除差异。
2. [地区规则生成器](../routing_rules/policy/regional.py)保留原始 GeoSite。路由器在国内购物与地区规则前处理更具体的子服务，在国内域名兜底前处理其余代理项。全量桌面另用 `reviewed-cn` 让中国站优先于可选品牌。文件范围有交叠，不能把各文件条数相加当作域名总数。
3. 用[多方案检查](../routing_rules/checks/regional_profiles.py)和[桌面检查](../clients/gui-for-singbox/regional_audit.py)核对默认方向、手选与前置防护。桌面检查从品牌和地区两侧提取精确名称、后缀与合成子域，再用实际规则回放。任意正则之间的交集无法据此穷尽。发布前后核对同批二进制，验收时查看 `desktop.json` 中的 `regional_alignment` 和 `replay.regional`。新增未解释的方向差异须复核，不能只比较总数。

## 公开服务样本

[样本表](../policies/public-services.json)仅用于回归，不参与生成白名单、出站或节点选择。按域名排序，逐条标出 `evidence`。`scope` 为域名时，来源固定到 V2Fly 数据的提交和行号，只证明该主机名或其后缀已被公开收录。`origin` 是公开网站入口，`endpoint` 是厂商公开资料。主站可访问不能证明登录、支付、游戏联机等完整业务正常。

将明确的预期记为 `direct` 或 `proxy`。无法证明地域归属的用 `observe`，仍检查误拦和路由、DNS 是否一致。特定防护组合有意拦截的端点须单独核实。禁止从样本推导整站放行，禁止附带设备信息、浏览记录或私人链接。

在[扩展工作流](../.github/workflows/extensions.yml)准备好本批输入后运行 `python -m routing_rules.checks.public_services .cache/core .cache/edition/direct`。桌面发版前后的检查另用同批 SRS 回放。遇到失败，先找两条真实的首次命中，再检查更早的防护、例外和平台位置。国内应用广告须同时通过整组拦截、正常域名和相似域名测试。测试不访问样本站点，也不根据境外 CI 的可达性删规则。

## 日常检查覆盖哪些故障

- 差异报告从同一版已校验的 `coverage.json` 与 `regression.json` 读取基线。`effective_decisions` 逐项对照两次回放的首个命中组和动作。仅合并配置、查询条件和结果都相同的重复样本，同一域名的 DNS、TCP、UDP 与不同策略分别计数。新增和移出单列。
- `sample_winner_changes` 只比较两版核心组。`current_overlays` 解释本版策略如何覆盖本版核心，例如公共加密 DNS 可以继续保持拦截。判断本次更新是否新增拦截，请查看 `effective_decisions.changed` 中的动作变化。

- 真实导出的路由与 DNS 配置要逐条核对。STUN 协议识别和端口规则须在微信及国内通话例外之后。启用海外 QUIC 拦截时，UDP 443 条件必须紧邻对应的海外出口，不能移到直连服务之前。同一项缺失、重复或动作变更均阻止发布。
- IP 回放在每个规则组内部按 IPv4 和 IPv6 分别合并区间，用二分查找判断是否命中。不同组保留原始先后顺序。用独立的逐网段判断核对端点、空隙、嵌套网段和两种地址族。
- 用本批 `geoip-only-cn-private.dat` 的 `CN-WITHOUT-BGP` 作为排除集。两种地址族都需要有效输入，扣除后任一族的增量可以为零。核对 `manifest.json` 中 `cn_supplement.without_bgp` 的候选地址数等于排除与保留之和。合并教育规则后反编译 `cn-supplement.srs`，核对地址并集与 JSON 一致且未重新引入排除地址。出现冲突时停止发布，保留独立教育规则供复核。
- 上游合并重复域名后，父组可能比子服务更小。完整包含关系优先于数量排序，带条件的包含关系不能整组前移。已由区域规则覆盖的全量 `@cn` 标签保留在 GeoSite 中，避免生成永远选不到的出站。
- [上游 Greatfire Analyzer](https://github.com/Loyalsoldier/v2ray-rules-dat) 与 GFWList 都是跨平台域名集合。保留 GeoSite 数据，平台目录只为 GreatFire 自身提供独立出站。发布前用同批 SRS 检查每个桌面出站都有首条命中样本，避免合集遮住 Threads、Hugging Face、xAI 和 Google FCM。
- 分组骤降仍按原门槛熔断。唯一可自动确认的压缩是同一纯域名分组只移除了无附加属性的精确主机，且每个主机都匹配两版中原样保留的域名后缀。新后缀、属性变化、混合 IP、少一个有效主机或与产物条数不符均不能通过此证明。差异报告记录通过的组及条数。
- 公开白名单按主机归并来源。同一维护者有多份清单，且其一被另一项目镜像时，重复命中的主机只计一次。只观察的来源不能贡献复核票，已命中威胁名单的主机不计入多源候选，所有线索都需人工复核。
- 发布重试只补传同一提交下自动草稿中缺少的附件。人工草稿、内容冲突和已归档版本均保留。每次归档前重新核对最新清单、分支和待归档版本，出现并发变更就停止。
- 上一版的核心文件、覆盖统计、工信部记录和扩展都以同一份 `release.json` 为准。先对照 GitHub 的附件摘要，再按清单里的固定标签读取两份索引。即使发布后更新订阅分支的过程被中断，下一次构建仍能对照已发布的版本，验证通过后再一起更新两个分支。基线缺失、摘要不符或分组不完整时停止发布。
- 首个构建任务将已核验的扩展索引原文 `previous-extensions.json` 随构建输入传给客户端和扩展任务。扩展任务用首个任务单独输出的 SHA-256 验证文件，再比对索引标识和 `diff.json` 的 `from`。因此并行发布将旧版转成草稿后，已固定基线的验证仍可完成。基线文件只留在短期构建产物中。发布前仍须检查主分支和当前正式版，拒绝过期候选。
