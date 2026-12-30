# 接手 routing-rules

复核桌面端时，保留 [全量名称回放](clients/gui-for-singbox/all_names.py) 和 [逐服务校验](clients/gui-for-singbox/first_hit.py)。前者从同批已解码的 SRS 提取完整名称和后缀，用带相同防护的精简策略核对默认方向。后者验证独立出站、手选与地区优先级。两者分别报告，用户设备上的真实网络状态另行核验。

## 先确认改动会到哪里

先看当前工作区、最近一次成功发布的清单和对应的 Actions。分别记录源码、候选产物、正式产物、客户端已导入的副本和正在运行的配置。仓库模板更新不会重写用户已保存的副本。只要求修仓库时，在隔离目录用合成配置验收，勿写入 GUI 数据、开启系统代理或 TUN、修改路由器或切换登录出口。

日更从北京时间 06:53 计划触发，实际发布以 [规则工作流](.github/workflows/rules.yml) 和校验和为准。路由器 14:00 首查，保留补查、代理重试和失败沿用当前版。接续实机部署时先查看 GL-MT3600BE-Notes 和当前实机状态，先在电脑加密备份并验证，保留自动回退。规则归本仓库，gl-inet-onescript 只做外围适配。保留 PassWall2 原包、节点选择、校园守护、原厂 ADG、关闭的 IPv6 和双 TProxy。

## 发布和复核

- [OSS 双栈地域](docs/application-evidence.md#oss-公网双栈入口)只按官方地域表和桶命名规则补充。校验两个区域的根名、桶名、手选优先级、关闭子平台后的父组及广告拦截顺序。不得扩到整个 `oss.aliyuncs.com`，也不要将地域规则写入仅接受完整主机的清单。

- [GitHub Actions 存储](docs/github-actions-storage.md)用当批官方 Meta 核验完整主机清单，分别检查 `PfGithub`、`dev-github`、原生桌面自动及手选归属。保留编号空档、前导零、额外子域和 Azure 其他租户作为反例。不得用共享后缀代替清单，不得放宽通用数量门槛。原始 DAT 和显式自定义标签仍遵守上游语义。

- 小组条数翻倍也要触发规模保护。仅在完整核对前后文件及选项后，按[已审核的增量](routing_rules/extensions/reports.py)放行这一对摘要，并补充[反例](tests/security/test_taptap_growth.py)。相同的目录与扩展项须检查手选冲突，保留核心可选位的原有边界。
- 对照 [GitHub Copilot 官方清单](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)单独复核实时连接、公开代码比对和报告下载。核对 `PfGithubCopilot` 的手选结果及 `ai-copilot` 的可选行为。单开 `dev-github` 必须排在 `PfGithubCopilot` 之后、`PfGithub` 之前，路由和 DNS 都要逐项验证。保留同一平台其他租户的边界，切勿将 Azure、GitHub 或共享存储后缀整体指定给 Copilot。
- [单独平台关闭后的域名匹配](docs/application-evidence.md#关闭单独平台时的域名规则)放在 `after_selectors`。验证平台启用时先命中手选分组。关闭单独平台后，先检查仍生效的专用扩展，余下的主机应命中 `PfDomainsWorld`。`www.speedtest.net` 在 `balanced`、`balanced-cn`、`balanced-strict`、`heavy-strict` 四套方案中先匹配 `speedtest-001`。这些命中都要早于 IP 判断。不能提前到 `PfOverseasRegion` 覆盖这些平台。
- 检查 [网站及工程软件入口](docs/application-evidence.md#网站与工程软件入口)时，只给已确认的完整名称指定已有组。即使最终出口相同，也要逐项拒绝路由或 DNS 经 IP 兜底、父域覆盖或子域越界。公开测试表只用于验收，不能自动转成分流或广告例外。
- 核对[下载和会议入口](docs/sources.md)时，用 [route_only](policies/route-dns-cases.json) 检查方向和 DNS。NI 官网及软件源要求完整主机优先于 IP 回退，禁止扩大到共享图片域、校内授权服务或所有子域。会议个人版不得套用企业媒体地址表。不要把方向样本自动抄入广告例外。
- 按[应用服务证据](docs/application-evidence.md)复核[完整主机](policies/app-endpoints.json)。先定平台优先级，再把有明确用途的完整主机绑定到现有平台。父组处理默认选择，手选子服务需先命中。桌面端分别验证默认和手选下的路由与 DNS 首条匹配，包括同方向的国内主机。屏蔽单独平台时保留其余规则顺序，逐个复核备用分组。公开用例数、手选见证数和全部出站数分开统计。保留同品牌国内站、共享后缀和专有网络反例。不要依据单个字符串改变租户、整站或共享地址段的方向。应用端点采用可核验的发布配置与厂商文档。注册、登录和更新还须核对选中分组，特别是 Signal 验证、飞书与 Lark 登录及受托管的更新清单。测试地址、架构命名空间和证书信息不能单独证明业务归属。
- 改动应用规则时同步核验公开来源、[跨模板样本](policies/public-services.json)、[平台归属检查](routing_rules/checks/public_services.py)和[原生桌面回放](clients/gui-for-singbox/domain_replay.py)。同时验证默认、逐组手选、多组同时手选、路由与 DNS 两侧的首条命中。安全层冲突须独立复查。仅把可公开核实的服务样本纳入仓库，原始使用记录和软件包留在本地。

- 目录项随上游条数变化时，保留原生选择器和新服务的插入位置。检查每对逆序项目及其前置子服务时，从候选 SRS 回读。只允许有完整标签边界且能无损、有限展开的后缀表达式用于交集证明。遇到部分锚定、关键字、无界表达式、真实冲突或拒绝优先级变化需停止发布。不得为了消除告警重排用户选择。修改验证器时同步执行候选和主线的发布前检查。

- 处理名称与遥测关键词相同的产品入口时，先核对同批过滤、正常用途和独立安全层。仅在已审核的服务组内同时固定厂商文档和完整主机集合，保留自引、近似名称、采集端点及子域的反例。不得为单个产品放宽全局遥测判断。
- 检查过滤范围收窄时，核对扩展工作流的 filter-coverage-changes。旧版只提供回放样本。不得为了消除差异将过期威胁、失去共同佐证的广告或仅在 Medium 出现的主机强加到日常方案。保持审核文件在短期构建产物内。

- 上游可保留大小写。域名匹配和去重统一用小写，原始条数按来源记录。精确子项和后缀子项分别复核，禁止将精确项扩为通配。正向广告表应逐片对照实际导出的每种格式和差异报告，不能只比对地址、文件名或校验和。

- 安全包独立检查使用 `python3 -B -m routing_rules.checks.service_threats .cache/core .cache/edition/direct`。每批对全部业务完整域名与后缀根名分别检查 Mini、Medium 和活跃仿冒，核验单包首个路由和 DNS 动作。不要只拿 PRO 交集或符合广告例外资格的名称做分母。命中仅作复核线索。

- 日常基础广告先按校验过的上一版和独立审批记录筛选。保留候选摘要与待审明细，对最终会编译的集合重新检查所有保护主机和后缀。恢复的子项同样检查，实际冲突必须阻止发布。不得通过删掉整个父域或把候选自动转成例外来绕过检查。
- 对桌面版区分推送触发的兼容测试与正式发布后的同批回放。核对发布提交、运行 ID、构建尝试、触发尝试和三份标签。只重跑失败的发布步骤时可以复用同一运行中较早的成功构建。旧显示名迁移仅允许整套已知模板，必须保留私有修改检查。

## 桌面与路由器对齐

处理 GUI.for.SingBox 桌面配置时先读 [客户端操作说明](clients/gui-for-singbox/AI.md)。默认用 native.cjs 生成全量原生副本。按分类表逐 ID 建独立选择器，逐组核对原有选择组、测速组、direct、block 和本机有效节点。核对顶部远程二进制规则库和副本中的远程规则、首条命中、路由与 DNS。保留原配置、当前选择、节点和代理开关。只粘贴脚本无法完成原生导入。

- 对齐当前启用的策略。全量桌面预设逐项检查活跃仿冒、PRO + TIF Mini + 秋风、广告例外、国内应用广告增强（ads-cn-extra）、基础广告、Firefox 金丝雀。三合一不包含独立的国内增强。核对有效期和降级，勿为通过检查而全开可选组。
- 国内已知加密 DNS 直连，海外已知加密 DNS 走代理，未知 TCP/UDP 853 走代理。普通未知域名继续使用远程 DNS。检查路由与 DNS 各自的首条有效动作、例外范围及用户选择，不能靠文件数判断。
- 改动模板、可选槽或优先级时，同步检查 [原生投影](clients/gui-for-singbox/full.cjs)、远程二进制清单、旧副本升级、[独立验收](clients/gui-for-singbox/verify.py) 和 [首次命中回放](clients/gui-for-singbox/first_hit.py)。按 [哔哩哔哩证据](policies/bilibili-ads.json) 验证 cm.bilibili.com 等精确拒绝，并验证子域、相似域、登录、播放、支付、共享资源仍可用。

- 审核同一域名在可选品牌和地区集合里的冲突时，先查[地区判定表](policies/regional.json)。区分完整主机、后缀、子服务和相似域，逐条核对依据和置信度。手选出站、防护拒绝和默认分流分开验收。不能靠移动整个品牌、地区组或放宽广告白名单消除差异。新增未解释的方向差异需给出可复核的处置依据。
- 保留同一批次的审计。路由器在可选服务之后处理地区冲突，桌面全量模式在 `PfSteamCommunity` 后先处理代理子域，再处理国内例外。原有显式平台选择须按品牌顺序对交集生效。新包缺少任一地区资产应拒绝，勿从别的批次凑齐。
- 新增或恢复品牌组时，同时验证平台与国内组的交集、其余后缀、手选和关闭。诊断里的 `regional_conflict` 逐行列出两个配置的路由、DNS 和命中组。只在 push 兼容回放使用已发布提交的两张判定表，候选构建和正式发布后回放均用新表。
- 变更平台排序前，对比相同匹配范围在旧表和新表中的相对顺序。GitHub 存储账号从逐条名称改为表达式时，排序按原有账号数折算，导出仍严格校验官方清单。
- 保留最初 519 条判定的来源。日更可在同向国内组间迁移，后缀仍需由真实后缀覆盖。发布前在隔离环境按品牌及自动首组逐条验证 TCP 与 DNS，发布后核对触发提交和运行号。桌面兼容旧包的成功记录不能替代本批验收。
- GUI 防护分片数量来自已校验的当批索引。变更顶栏登记或迁移脚本时同步更新种子、清单和两份指南，运行 [缩片与增片回归](clients/gui-for-singbox/library-upgrade-test.cjs)。仅在升级草稿中移除确属本模板且没有引用的退役登记。手工、共享及无法确认的登记保留并提示复核，禁止据此删除缓存或用户文件。
- 对照 [普通订阅的多片更新说明](docs/extensions.md)。四类广告组合的正向表在有例外、无例外两种情况下都必须指向同一 `shared/` 目录，逐片检查原生文件与订阅文件。例外仅用于广告，不得越过 TIF、活跃仿冒或指定的跟踪收集端点。跨批不要沿用旧分片数量。
- 精确广告例外按完整主机名固定证据。保留两片原有 ID，每片最多 2,048 项，地区标签仅供复核。先分片再剔除威胁，验证跨片的首条规则和 DNS，超出总量要中止。不得用通配符压缩名单。单独选择的设备过滤不受广告例外影响。

下表由桌面验收按生成顺序核对。`default` 沿用原代理选择组。域名规则的 DNS 分别对应本地解析、远程代理解析和 NXDOMAIN。表中只列关键位置，完整顺序以生成的路由与 DNS 为准。

<!-- native-priorities -->
| 规则 ID | 类型 | 初始方向 |
| --- | --- | --- |
| PfWechat | ranges | direct |
| PfWechat | names | direct |
| PfEducationBistu | ranges | direct |
| firefox-canary | names | reject |
| dns-public-world | names | default |
| dns-public-world | ranges | default |
| dns-public-cn | names | direct |
| dns-public-cn | ranges | direct |
| dot-doq | transport | default |
| rtc-world | names | default |
| PfEducationBistu | names | direct |
| PfEducationChaoxing | names | direct |
| PfTaboola | names | reject |
| ads-cn-extra | names | reject |
| PfAdsSafe | names | reject |
| reviewed-world-specific | names | default |
| reviewed-cn | names | direct |
| reviewed-cn-specific | names | direct |
| reviewed-world | names | default |
| reviewed-world-late | names | default |
<!-- /native-priorities -->

## 来源、隐私与交付

- [工信部通报](docs/miit.md)分别看公告日期、最近完整核验日期和待核记录。对多处发布的同一份附件，先核对日期、批次、完整地址、摘要和行数。人工结论只适用于被复核的历史账本。禁止对整个站点放宽校验或用新批次消除旧争议。

先读 [维护与验收](docs/maintenance.md) 和 [分流优先级](policies/precedence.json)。当用户约定或默认策略改变时，同步检查本文件、对应指南和可执行测试。可变数量从当前产物推导。

- 分开检查规则发布和发布后触发的[桌面验收](.github/workflows/gui-for-singbox.yml)，核对两边的批次。遇到 GitHub Raw 暂时不可用，只能用同一标签、同一路径的官方接口复查。保持体积、格式与摘要验证，禁止改用移动分支拼包。验收下载与桌面核心的实际联网更新要分别说明。
- 来源出现 503 时先确认是核心数据、国内 BGP 对照、扩展还是白名单。外部仓库的 Contents 后备只接受已审核仓库、完整提交和原文件路径。不得以切换端点规避授权或限速。修改下载逻辑时按[四条获取路径](docs/maintenance.md#下载失败的复核)分别模拟故障，并核对重跑是否保留原批次。
- 构建开始时用同一份发布回执固定核心、客户端和扩展基线。跨任务传递扩展索引原文，并用首个任务输出的 SHA-256 复核。旧发布可能在并行验证中转为草稿，禁止后续任务重新查旧发布或改读最新一版。过期候选仍须拒绝发布。
- 动手前先查已有实现、原始来源、逐文件许可及复用条件。人工维护策略与证据，日更只写构建区。路径见 [lifecycle.json](sources/lifecycle.json)。
- 以实际路由与 DNS 的首次命中验收。微信优先于北信科与超星，二者优先于广告。广告白名单只修正误拦，保留原出口、威胁拦截和用户选择。检查根域、子域、相似域和合成冲突。
- 更新公开服务回放时，将新增样本与修复放在同一提交。推送时桌面兼容检查以已发 SRS 对应提交的公开样本为准。候选构建和发布后的桌面回放必须用新样本，不得因旧批仍拦截就将服务改为观察或豁免威胁检查。
- 离线 `clients.tar.gz` 的广告示例、`selections.json` 和五类正向列表必须复用本批订阅的 `shared/` 文件。打包后比对订阅摘要。原始 MRS 与精确例外继续用于逻辑规则，不能把两种方案叠加。
- 比较新旧版时，把新增和退出的主机名都在两版策略中回放，区分同名出站变化、后缀继承和名单到期。不得仅凭退库或品牌相似自动放行或永久封禁。对只有正向列表的客户端，单独核验未获例外批准的父域、[原有采集分支](policies/collection-services.json)及被合并的威胁子域，记录无法精确表达的范围。
- 只在网络层处理有独立证据的广告。保留正常搜索、视频和共享资源，勿为隐藏同页广告扩大封锁或加装插件。
- 运行[四大运营商检查](routing_rules/checks/carriers.py)。[跨端公开样本](policies/public-services.json)同时由[多方案回放](routing_rules/checks/public_services.py)与[桌面二进制回放](clients/gui-for-singbox/domain_replay.py)使用。只提交有公开依据的通用样本，保留证据范围和不确定项。勿公开设备来源、安装清单、收藏、订阅或真实流量。样本不能自动生成白名单。禁止海外 CI 凭网络探活删规则。
- 按[全量核验流程](docs/maintenance.md#全量核验)记录源行、分组成员、不同匹配条件与运行时命中，分别统计。任何缺失、多出、内容串组或授权范围变化均须查明。用正式包里的实际二进制回读，不能只测重编译结果。
- 中国大陆补集只保留 APNIC 与已审核 BGP 同时覆盖的地址。按地址区间扣除 CN 主集和 CN-WITHOUT-BGP，复核 IPv4、IPv6 的交集与地址守恒。不得仅凭 CIDR 文本或前缀条数判断是否相同。
- 变更后做相关单测和真实内核验证。记录提交、CI、发布清单、实机结果与未测项目。勿提交私密资料、密钥、原始日志或设备备份。
