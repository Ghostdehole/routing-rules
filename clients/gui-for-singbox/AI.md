# GUI.for.SingBox 全量平台出站 · 给 AI 的操作说明

## 可以直接复制给助手

> 请按 [routing-rules 全量原生指南](https://github.com/Ghostdehole/routing-rules/tree/main/clients/gui-for-singbox) 使用本机订阅创建或升级「分流规则 · 全量平台出站」。每个平台和子服务保留独立中文选择器，组内包含全部有效节点、原有组、自动选择、漏网之鱼、direct 和 block。已复核服务默认按地区自动分流，保留我已保存的平台选择和前置防护。使用可更新远程二进制，启用 PRO + TIF Mini + 秋风、独立活跃仿冒保护和两份广告例外。加密 DNS 按国内直连、海外代理、其余 853 代理。先本机备份，再离线验证。保留当前配置 ID、缓存、节点选择与订阅。未经我明确授权，不启动或停止核心，不切换配置，不重启软件，不改系统代理、TUN 或路由器。不要上传我的配置。

## 防护和顺序

对照[官网与页面资源](../../policies/public-web.json)核对 6 个独立选择器。中信证券香港按后缀直连，香港银行与券商、公共服务及移动官网仅按列出的完整主机直连。富途页面与资源共用一个选择器，其他海外金融入口单列，默认均沿用原代理。保留用户已选出口。命中应晚于安全拦截、早于品牌和地区汇总。核对路由和 DNS 首个有效命中，再检查关闭独立组后的原有方向。不能把所有香港网站或共享 CDN 整体设为直连。

新版把 `www.ocbc.com` 从 `PfOverseasRegion` 移到 `PfFinanceWeb`，并让 `secure.fundsupermart.com` 跟随引用它的 `www.ifastgb.com`。只匹配这两个完整主机。保留 `fsm.global` 和包括 `auth.fsm.global` 在内的子域原有的匹配结果。回放旧包时，OCBC 仍由原地区组处理。新包即使金融组先命中，也要核对地区组没有残留。

单独核验精简脚本与全量副本。在精简脚本里分别启用哔哩哔哩国际 CDN、Dola、字节海外 AI、阿里云国际两个子组、myTV SUPER 与 Verisign PKI。检查子服务和父服务同时启用、各自关闭时的路由与 DNS。不要为让某个服务可达而提升广告控制项或整组移动地区例外。只有用户要求使用精简脚本时才安装它。

若当批公开样本含香港和法兰克福两个 [OSS 双栈端点](../../docs/application-evidence.md#oss-公网双栈入口)，一并校验两个端点及各自的合成桶名。全量配置应先选 `PfAliyunIntl`，停用子组后由 `PfAlibabaIntl` 接管。沿用用户给各平台指定的出站。不要给全部阿里云域名加直连或广告例外。

用同批公开样本核对全量模板的自动和手选配置。两套配置的路由与 DNS 都应先命中对应平台。Zoho Analytics 美、欧、印三个报表入口应命中 `PfZoho`，Creative Cloud 资源库、Acrobat Sign NA2、Acrobat AI 授权与 Marketo 回调应命中 `PfAdobe`。即使出口方向相同，先命中通用代理或最终兜底也会绕过平台选择。`desktop.json` 的 `replay.services.selector_hits` 只统计在两套配置中都选对平台的指定样本。本批为 Zoho 3 个、Adobe 4 个、应用代理组 30 个，共 37 个完整主机。3 个国内主机另验默认和手选的第一命中组。对于同时属于具体平台和上层组的 14 个应用主机，以及 9 个有世界组兜底的入口，验证器会依次屏蔽具体平台，在两套配置中复核下一条命中和 DNS。NI、网站入口及 GitHub 存储也另有检查。不要把 37 当作出站总数，也不要把这个随样本变化的数字写死在导入脚本里。精简版不做这项检查，旧版只回放该批已有样本。

对照[应用服务核验表](../../docs/application-evidence.md)核对本批 33 个应用主机。按[应用绑定](../../policies/app-endpoints.json)检查 30 个平台绑定。两个移动官网优先命中独立直连组，关闭该组时再验证原运营商分组。全量模板在有子选择器时交给子选择器，沿用该组原来的默认值。手选后检查同一个 ID 是否先命中。3 个国内主机 `chatbox.run`、`download-cdn.chatbox.run`、`www.gzcbn.com` 应先命中 `PfDomesticRegion` 并直连。不要把 Chatbox 下载站的直连扩展到 API 或整个后缀。只对包含这些主机的批次执行相应检查。

保留 [9 个应用和测速主机](../../docs/application-evidence.md#关闭单独平台时的域名规则)的平台入口。桌面完整模板应先命中 `PfGoogleRegistryTld`、`PfAmplitude` 或 `PfSpeedtest`。`PfDomainsWorld` 中也有这些完整名称，只在前面的平台未接管时生效。不要按名字相同删除后面的规则。

同批还有 [7 个 NI 软件主机和 54 个已核对的网站与软件入口](../../docs/application-evidence.md#网站与工程软件入口)。这 54 项中有 51 个已在公开样本表内，另 3 个用于 Altium 登录等待和旧版安装更新。逐个检查自动与手选时首次命中的平台均为 `PfOverseasRegion`，不能用 `Final` 代理代替。测试公司或学校内网时，请保留机构配置的许可服务器和私网解析，勿把整个 `ni.com` 或共享图片 CDN 划入这个组。

验证 [GitHub Copilot 的专用主机](../../docs/application-evidence.md#github-copilot)。令 GitHub、Azure 和 GitHub Copilot 使用不同的占位选择，核对全部七个实时入口、公开代码比对、报告下载和建议代理服务。默认与手选均须先命中 `PfGithubCopilot`，DNS 与流量匹配同一组。切勿把整个 `githubusercontent.com` 或 `webpubsub.azure.com` 绑定到此组。不要为用户另建节点。

特别核对 Signal 验证码主机 `signalcaptchas.org`。常规策略未启用细分组时默认命中 `PfDomainsWorld`。全量桌面的自动和手选配置都应由 `PfSignal` 先接管路由和 DNS，另行回放[消息服务扩展](../../policies/extension-network.json)时核对 `im-signal` 的已登记分片。不要把这一项扩为后缀。

另行核对 [GitHub Actions 存储](../../docs/github-actions-storage.md)。新版 `PfGithub` 保留原有 20 个主机，新增 120 个，共 140 个完整主机。自动和手选两种模板都应先命中 GitHub，别用 `windows.net`、共享存储后缀或原始编号正则替代。单独检查 GitHub Copilot 和遥测原有优先级。早期发布只包含 20 项，兼容回放使用当批清单。

每日目录可能按域名数量重排。按 ID 对应本批模板，保持既有选择器顺序与节点选择，按模板检查路由和 DNS 的首条命中。已有的 `@!cn` 国际业务组也适用。别名、固定端点和分流位置要与已审定义一致。只有同批二进制证明所有逆序服务及其前置子服务互不相交时，才可自动通过。出现冲突或缺少证据时，保留上次通过的模板，核实报错中的两组及冲突域名。禁止按下载清单行号重新绑定用户节点。

- 使用同一提交的完整模板，包含 [protection.cjs](protection.cjs) 和[防护批次快照](protection-seed.json)。仓库内的快照与[顶栏清单](rulesets.yaml)是静态示例。发布包内的快照、顶栏清单与 `desktop.json` 应来自同一批次。按安装时使用的 [extensions 索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json) 核对实际分片和有效期，运营商域名、节点、订阅 URL 绝不用于请求。只运行完整模板自带的生成器，禁止执行用户配置中来源不明的脚本。
- 保留直连、全局和插入点。规则模式下微信先于北信科、学习通和广告。加密 DNS 的域名、IPv4 和 IPv6 用专用规则，已知国内直连并用本地 DNS，已知海外走原代理和远程 DNS。保留金丝雀与节点引导解析。未知域名的 A 和 AAAA 必须由 `Remote-DNS` 经原代理组兜底，检查 `dns.final`、实际代理路径及远程失败时的行为。发现冲突就停止，勿直接改用户的 DNS。
- 853 是专用端口。微信、前段私网及教育 IP、已知解析器先匹配。其余 TCP/UDP 853 走代理，顺序早于自定义直连、北信科和超星的**域名**规则。分别核对普通连接、带教育 IP 的连接和只有主机名的 853 连接。
- 仿冒仅匹配精确主机名，在可调的 Taboola 之前独立拦截。三合一仅匹配“命中组合且未命中广告例外”。国内与海外例外不能放行仿冒、不能变成直连规则。TIF 到期后下一次生成退回 PRO 与秋风，仿冒到期单独停用。禁止把三合一和到期备用同时加载。顶栏使用稳定链接，生成的防护地址固定到本次验证的标签，重新生成时更新。
- 国内应用广告增强 `ads-cn-extra` 单独启用。检查 `rr.ads-cn-extra.names` 使用 `feeds/sing-box/ads-cn-extra.srs`，位于带例外过滤之后、`PfAdsSafe` 前。手动拒绝控制先于防护块。关闭 Taboola 或基础广告仍要保留独立防护。不要给整站或共享 CDN 加拦截。
- 在规则模式核实 `cm.bilibili.com`、`dataflow.biliapi.com`、`apm-misaka.biliapi.net` 拒绝连接且 DNS 返回 NXDOMAIN。`video.cm.bilibili.com`、`api.bilibili.com`、`passport.bilibili.com` 和 `pay.bilibili.com` 应正常直连。命中点击域名不能保证移除同一网页中的卡片。
- 目录展开后，确认 `www.asus.com.cn`、`www.intel.cn`、`download.visualstudio.microsoft.com` 仍按大陆规则优先处理。核对原有平台的节点选择和分流顺序时，区分服务名相同、实际命中相同与方向相同。
- 在同批全量模板中核对五份 `reviewed-*.srs`。它们只调整已复核范围，不新增选择器。默认配置检查 `acer.com.cn` 直连和本地 DNS、`global-download.acer.com` 代理和远程 DNS、`sa.adidas.cn` 拒绝和 NXDOMAIN。用合成副本验证手选和恢复自动，勿清空用户选择来套用默认检查。
- 只折叠经过二进制覆盖检查的 7 个后备组。只处理完全符合原模板的 Category-Ads 与 GeoIP-CN。不得删除其他副本引用的共享文件。保护优先时，出站可选与目标可访问是两项独立结论。
- 只接受三合一组声明的国内、海外两份例外。核对三种文件的地址、大小和摘要，同一格式两区内容须不同。作用范围严格限于三合一、PRO、PRO Plus 和秋风。其他组不得附带例外。索引校验失败时保留已核实的快照和原到期时间。

## 先分清四种对象

| 数据 | 正确做法 |
| --- | --- |
| 平台出站 | 按 [分类表](families.json) 的服务 ID 建独立 `selector`。已归类版本有 71 类、1,161 项。每日模板以 `desktop.json` 和分类表为准。关联的服务相邻显示，路由与 DNS 均按策略顺序。 |
| 组内候选 | 每一组必须包含筛选后的全部订阅节点、所有原有选择组和测速组、内置 `direct` 与 `block`，各出现一次。拒绝循环引用。重名时按 GUI 内存中的订阅 ID 与节点 ID 逐组核对实际顺序，检查只引用部分订阅和倒序的原有组。身份无法唯一还原就停止，勿按出现次序猜测。 |
| 路由和 DNS | 每项域名、IP 或端口规则指向自己的平台。固定直连、基础协议等按策略处理。顶栏为 `Http + binary`，副本内为 `remote + binary + 1d`。 |
| 可选安全控制 | 168 项只允许继续匹配或拦截，默认关闭。微信、北信科、超星和自定义直连保持固定保护。 |

[policy.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json) 中的 `outbound` 是初始方向。按当批基础 ID 扣除 4 项保护，再加 [catalog.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json) 的可调服务。例如 91 + 1,070 = 1,161 个出站。逐 ID 核对并排除安全控制，禁止用示例数量截断目录。不要停在基础组，不要把全部规则直接绑到节点选择或全球直连，不要按文件数或方向数建组。不要新增 HY2 或移除订阅里原有的节点。

## 操作顺序

1. 读[完整指南](README.md)与[最近一次桌面验证](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml)。优先选 `main` 最近成功运行的 `desktop-template` 完整包，核对 `desktop.json` 的发布标签、平台数与新增项。验收地区分流须确认 `regional_alignment` 为 `true`。旧版兼容通过只能证明旧版可用。使用源码时核实同批远程规则已齐备。刷新 SRS 无法补齐新绑定，禁止拼接不同版本的脚本和清单。原生适配基于 1.29.0，其他版本先复核数据结构。
2. 本机只读确认进程、当前配置、代理状态、订阅引用和筛选条件。不要在输出中展示订阅 URL、密钥、节点地址或原始配置。如果用户正在靠该代理上网，只在外部目录生成草稿，不得擅自退出或覆盖文件。
3. 在模板目录执行 `npm ci --ignore-scripts --no-audit --no-fund`。生成前下载公开扩展索引，保留原始字节与标签。新装和升级都传入 `--index`。省略时，新装使用随包快照，升级优先沿用旧副本快照，可能与当前分片数量不符。按[安装指南](README.md)生成草稿并核对分片。
   - 首次生成用 `node native.cjs --index "扩展索引" "数据目录" "新草稿目录"`。旧版 95 组先核对脚本摘要，按当时的顺序重建选择器、订阅和路由、DNS 绑定，逐项相等才生成新副本。保留原配置，使用独立 ID 和缓存。旧平台若有额外订阅或手工改动，停止并复核。
   - 已有唯一全量副本时，用 `node native.cjs --upgrade --index "扩展索引" "数据目录" "新草稿目录"`。默认升级当前选中项，也可在末尾加经核对的序号。核对配置副本数、选中项、配置与缓存 ID 未变。按稳定 ID 逐项比较原出站对象与相对顺序，只允许目录新增项增加选择器。无法识别的脚本、混入、变更过的绑定或订阅引用需要停止复核。
   - 升级每日生成的目录，请核对 `desktop.json` 中的 `migrations.staged` 与 `template_sha256.current` 一致，并检查旧版到本批的验收路径和草稿回读。1,164 项旧副本升级到 1,166 项时，V2ex 和 Yadro 在出站列表、标签、规则集登记中的前后顺序可与新装不同。保留旧出站顺序。路由规则和 DNS 规则必须逐项与同批新装一致。不要以显示位置重排优先级，不要执行旧配置里的脚本。
   - 对照安装索引逐 ID 核对新增和撤下的分片。检查升级报告中的 `removedShards` 和 `retainedShards`（空项可省略）。升级仅可移除模板生成、未经改动且所有保留副本都未引用的多余防护登记。保留项按原因逐一复核，禁止清理用户文件和旧缓存。若 PRO 从 7 片减到 6 片，顶栏仍启用的第 7 片可能返回 404。不要仅凭该错误判定核心防护失败。
4. 对草稿执行 `node native.cjs --check "新草稿目录"`。若首次创建的草稿只因未引用旧分片而失败，按[分片增减说明](README.md#核对分片增减)核对唯一全量副本的序号，用同一索引将草稿升级到另一个新目录并重新检查。检查通过并确认 GUI 已退出、备份能还原、输入未改变后，同时安装草稿里的 `profiles.yaml` 和 `rulesets.yaml`。保留 `user.yaml`、订阅、代理设置与缓存数据库。任一失败只回退本次写入。
5. 核对本批 `desktop.json` 的 `core_srs`（含国内增强与地区规则）、`active_protection_srs` 和 `library_srs`。安装索引更新时，用该索引的实际分片和两份例外重新计算防护数量，另计原配置、其他副本与保留项。顶栏同时登记备用包，核心依据有效期选择主用或备用。对获准更新的安装目录再次执行 `--check`。下载完成后执行 `node native.cjs --check "数据目录" "feeds 的 SHA256SUMS" "同批次扩展索引"`，区分顶栏登记、磁盘文件、哈希通过和核心实际加载。
6. 对未自定义的完整 JSON 运行 `node check-profile.cjs --index "生成时同批扩展索引" "generated.json"`，核对防护标签、到期状态、全部分片和路由及 DNS 引用。缺少索引只能核对结构。若 GUI 已刷新到新标签，请核实该标签对应的公开索引并重新检查。所有版本都要执行 `sing-box check -c "generated.json"`。已有手选时按实际选择另查交集和 DNS。均无需启动代理。禁止将私人配置交给测试。模板测试 `verify.py` 默认在 CI 启动本地隔离服务，用户不允许启动时只使用 `--check-only` 并传入公共测试素材。
7. 汇报副本名称、每组的真实节点数与原有组数、独立出站数、规则文件数、检查结果、原选择和核心状态。清楚标明哪些仅在隔离环境验证过。未经明确授权，停在静态检查完成的状态。

## 验收时实际检查这些位置

- 对照同一发行批次。检查桌面验收报告的 `replay.all_names`，分别说明去重后的域名和后缀数量、模拟子域数、正则数及正例次数。更具体的分组先命中时要核对最终方向。默认方向冲突或路由与 DNS 先后顺序冲突都要查清，勿用改节点或停用防护消除差异。将用户有意手选的结果单列，不用默认值覆盖。

- 核心关闭时在「配置 → 分流规则 · 全量平台出站 → 编辑 → 出站设置」查看原生组。顶部「规则集」要有远程 `.srs`。只粘贴 [on-generate.js](on-generate.js) 会得到精简运行时模板，只复制 [rulesets.yaml](rulesets.yaml) 缺少出站与路由。
- Google、Gmail、YouTube、YouTube Music 各自独立。单独切换「在线视频 · MrBeast」时确认 `mrbeast.store` 和 `feastables.com` 使用它的选择，YouTube 与 Twitch 保留各自出口。Steam 主组、商店、社区、大陆下载、全球下载分开。改变其中一个，其他服务仍保持原选择。用实际首条命中验证，不能按编辑器里的排列猜测优先级。
- 在用户明确许可启动后，才到「概览 → 控制器」实际切换。测试直连、阻断、原自动选择、漏网之鱼和两个不同节点。多数原有组可再次改选，不能根据名称把它当固定直连或拦截。
- 控制器只切换流量出口。要改变域名解析方向，在「概览 → 平台出站目录」保存「直连」或「拦截」，下次生成时核对本地 DNS 或 NXDOMAIN。选择动态组或具体节点时仍使用原有远程 DNS。核心首次下载与顶栏缓存互相独立，禁止把顶栏文件齐全当作联网启动成功。
- 按[自动与手选说明](README.md#按地区自动与手动选择)复核同一域名的第一个启用平台。目录内明确选择「默认节点」会跟随原代理组。「按地区自动」才会清除该平台手选。「关闭此项」让后续规则接管。控制器不能改写先命中的地区规则。手选不越过更早的子服务和安全拦截。
