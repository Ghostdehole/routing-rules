# GUI.for.SingBox · 每个平台单独选择出站

[给 AI 的安装要求](AI.md) · [按分类查看全部出站](families.json) · [顶栏清单示例](rulesets.yaml) · [桌面验证](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml)

在 **GUI.for.SingBox 1.29.0** 里，YouTube 可以固定用一个节点，GitHub 交给自动选择，Steam 大陆下载保持直连，Steam 商店和社区各自选出口。每一项都能在软件自带的出站设置里找到。按平台归类显示，匹配时优先照顾具体服务。

推荐运行 [native.cjs](native.cjs)，在本机新建或升级 **分流规则 · 全量平台出站**。保留自己的订阅、原有组和 DNS 服务器。全量副本默认使用 PRO、TIF Mini、秋风和活跃仿冒防护。已知国内公共加密 DNS 直连，海外公共加密 DNS 与其他 853 流量走原代理组。无需连接路由器。

## 获取最新模板

[打开桌面验证记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml?query=branch%3Amain)，选择 `main` 上最近成功的一次运行，登录 GitHub 后在 Artifacts 下载 `desktop-template`。解压后核对 `desktop.json` 中的发布标签、平台数和新增项，再从下文的 `npm ci` 开始。也可以直接使用本目录中的已归类模板。

**顶栏「更新全部」只刷新已登记的文件。** 防护分片增减、添加地区规则或新增出站时，请用当期扩展索引[升级全量副本](#生成两份草稿)。选择 `desktop.json` 中 `regional_alignment` 为 `true` 的完整包。字段缺失或为 `false` 时，仍按旧版顺序处理。例如从 1,160 项升级到已归类版本还会增加「在线视频 · MrBeast」，可与 YouTube 分开选。

桌面验证会把符合条件的普通新服务放进「新增平台」，逐项对照同批规则、优先级和 DNS。新增的安全控制、平台删除、跨策略移动等需要先复核。验证有误时不提供该次模板。工作流只读主规则发布，不会更新设备。

上游域名数量变化可能让目录中的两个服务换位。桌面模板保留已有服务的审核顺序，新服务留在发布目录指定的位置。发布前和发布后均用固定版本的 sing-box 读取该批二进制规则，逐对核对换位服务及随父项移动的子服务。只有普通继承项且域名互不重叠时才自动通过。精确域名与后缀相交、出现无法判定的正则或涉及保护项时，工作流会停止并指出待复核的服务。

「新增平台」的显示顺序与匹配优先级分别校验。升级 1,164 项的正式副本时会保留原先 V2ex 在 Yadro 前的显示顺序。新装 1,166 项的正式模板时 Yadro 在 V2ex 前面。两种布局的旧选择器、成员和标签都必须保持不变，新增的 Suno 与石头科技可以独立选择。相同批次的路由和 DNS 顺序完全一致。以后增加的普通服务在这一分类中按 ID 排列，已有项保持相对顺序。

## 在哪里选

| 想做什么 | 操作 |
| --- | --- |
| 核心关闭时查看全部出站 | **配置 → 分流规则 · 全量平台出站 → 编辑 → 出站设置**。前面是原有组，随后是按分类排列的独立选择器。展开后能看到原有组、内置直连与阻断、动态订阅引用。 |
| 查看远程文件 | 顶部 **规则集** 搜索微信或 YouTube。编辑时能看到「远程下载」「二进制」和 `.srs` 地址。在副本的路由设置和 DNS 设置里核对绑定。 |
| 确认最终成员 | 对副本用 **生成配置并查看**。订阅引用在生成时展开，数量取决于本机有效节点和筛选条件。 |
| 即时切换出口 | 使用副本启动后进 **概览 → 底部控制器**，展开任一服务。选择对该组后续连接生效，DNS 仍按已生成的配置查询。 |
| 让 DNS 也跟着直连或拦截 | 副本运行时点 **概览 → 平台出站目录**，搜索后选「直连」或「拦截」，复核「待保存」再保存。下次启动该副本时路由和 DNS 一起更新。该目录是配套脚本提供的辅助入口。 |

### 每个平台能选什么

- **具体节点**来自本机基础组的订阅，保留其筛选条件。不预设节点数、地区或协议，不额外创建 HY2。
- **原有出站组**包括基础配置已有的选择组和测速组。标准配置有节点选择、自动选择、全球直连、全球拦截、漏网之鱼、GLOBAL。选「漏网之鱼」表示跟随该组当前出口。选「GLOBAL」只引用该组，不会切换整个客户端的运行模式。多个平台跟随同一组时，改那个组会同时影响它们。
- **固定直连和阻断**用 `direct`、`block`。它们不随「全球直连」「全球拦截」组里的选择改变。辅助目录的「直连」同时用本地 DNS，「拦截」同时让域名返回 NXDOMAIN。指定具体节点或原有组时用远程 DNS，因为原有组随时可以切换。
- **关闭此项**只在辅助目录提供，含义是继续匹配后续规则。168 个可选安全控制只提供继续匹配和拦截。安全控制不会伪装成可切节点的平台。
- 原生控制器改出口不会撤销已有 DNS 拦截。要放行默认拦截的项，需在辅助目录同步调整方向。改过的组名带有 `〔数字〕`，防止旧的选择缓存覆盖新决定。订阅更新后指定的节点或组消失，会提示失效，暂时使用默认代理组。设置按副本 ID 只保存在本机。

### 按地区自动与手动选择

新版把 `www.ocbc.com` 和 iFAST 官网引用的 `secure.fundsupermart.com` 交给「金融出海 · 海外金融网站入口」。这两个完整主机默认用原代理和远程 DNS，已有手选继续生效。OCBC 旧版由海外地区组处理。此次调整不改变 `fsm.global` 及其子域的分流。

规则模式下，支持「按地区自动」的平台默认按[已复核的服务范围](https://github.com/Ghostdehole/routing-rules/blob/main/policies/regional.json)分流。例如宏碁中国站 `acer.com.cn` 直连并使用本地 DNS，全球下载站 `global-download.acer.com` 走代理并使用远程 DNS。其余域名继续按原规则匹配。

在 **概览 → 平台出站目录** 中选节点、原有组、直连或拦截，点「保存选择」，下次生成时该平台的手选也适用于这些已复核域名。「默认节点」明确跟随原代理组。要清除该平台的手选，选「按地区自动」后保存。「关闭此项」会跳过该平台，继续匹配。底部控制器只能切换已命中该选择器的流量，无法改写更早的地区规则或 DNS。

同一域名命中多个平台时，按原顺序取第一个启用的平台。例如 Webex 保持自动时，单独改 Cisco 不会改变 Webex 中国站。手选不能越过更早的仿冒、广告和手动拒绝规则。即使 `adidas.cn` 直连，`sa.adidas.cn` 仍由国内应用广告增强拦截。

## 在本机安装

### 准备配置与备份

1. 先导入自己的订阅，确认基础组引用了想用的全部订阅。检查引用订阅的组是否使用相同的包含、排除条件。需要屏蔽套餐到期、余额提示时，仅在基础副本中排除已核实的提示条目。遇到重名节点，脚本会用 GUI 内存中的订阅 ID、节点 ID、类型和名称，还原每个组的成员与顺序。即使两组引用顺序相反，或测速组只引用一个订阅，也应保留各自的目标。无法核实身份时会停止生成。
2. 使用普通 GUI 配置，保留内置直连、阻断、代理组、本机 Clash API、缓存文件、全局与直连模式、插入点、`Local-DNS` 和经现有代理组转发的 `Remote-DNS`。最终 DNS 必须选 `Remote-DNS`，确保未命中的 A、AAAA 请求也走原代理。最终 DNS 冲突时，工具会停止并保留原配置。原有规则集应全部是 HTTPS 远程二进制。已有自定义脚本、混入或正在使用 FakeIP 时，另建合适的基础配置。
3. 找到包含 `profiles.yaml` 和 `user.yaml` 的数据目录。**正在靠电脑代理上网时先只做草稿**。退出 GUI 可能同时关闭核心。正式写入前，确认可退出，保存编辑，从托盘退出 GUI，核对文件未变并在本机加密备份 `profiles.yaml`、`rulesets.yaml`。原来没有规则库时记录该情况。不要分享个人草稿、备份或生成后的 JSON。

### 生成两份草稿

使用 Node.js 22 或以上版本和 npm。已解压桌面模板时在含有 `native.cjs` 的目录从 `npm ci` 开始。下面是 Windows PowerShell 示例，便携版请将 `$gui` 换成自己的数据目录。

**首次生成和升级都建议传入 `--index`。** 生成前下载[扩展索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json)，保留原文件供生成和离线核对。仓库中的[防护快照](protection-seed.json)和[顶栏清单](rulesets.yaml)是同一批次的静态示例，分片数量可能已变化。安装时使用本次按索引生成的两份草稿。

```powershell
git clone --depth 1 https://github.com/Ghostdehole/routing-rules.git
Set-Location .\routing-rules\clients\gui-for-singbox
npm ci --ignore-scripts --no-audit --no-fund
$gui = Join-Path $env:LOCALAPPDATA 'GUI.for.SingBox'
$draft = Join-Path $env:LOCALAPPDATA ('routing-rules-draft-' + [guid]::NewGuid().ToString('N'))
$index = Join-Path $env:TEMP ('routing-protection-' + [guid]::NewGuid().ToString('N') + '.json')
Invoke-WebRequest 'https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/index.json' -OutFile $index -ErrorAction Stop
node .\native.cjs --index "$index" "$gui" "$draft"
if ($LASTEXITCODE -ne 0) { throw '请检查上方提示，停止导入。' }
node .\native.cjs --check "$draft"
if ($LASTEXITCODE -ne 0) { throw '草稿未通过检查，请保留原配置。' }
Write-Output $draft
```

首次使用时，默认复制当前选中的配置。也可在命令末尾加原配置序号，从 1 开始。支持已识别的旧 95 组原生副本。先按旧模板逐项核对平台组、订阅、远程文件、路由和 DNS 顺序。手工添加的专属订阅或修改过的绑定需要复核。新副本有独立的配置 ID 和缓存 ID。原配置和其他副本保留。

**已有全量副本时**，包括尚未接入地区规则的 1,160 或 1,161 项版本，选用下面的升级命令替换上面的生成命令。工具仅向新的外部草稿目录写入。默认选中项必须是唯一的全量副本。升级会核对旧版脚本和现有绑定，保留配置 ID、缓存 ID、订阅引用、已保存的平台选择、原有选择器及相对顺序。地区规则不会增加平台选择器。遇到本机定制或不认识的版本会停止。

如果旧工具报「无法识别原有全量副本」，先保留原件。取最新通过验收的整套模板，确认 `desktop.json` 包含 `migrations` 且 `migrations.staged` 等于 `template_sha256.current`。再用相同的原始数据生成新草稿。仍然失败时请核对版本和本地修改，不要手工换位、删除配置或跳过检查。[正式目录回归](test_published_migrations.py)会从公开数据重建两份旧目录并核对摘要，验证直接升级、连续升级、换行符、私改拒绝和两份 YAML 回读。

```powershell
node .\native.cjs --upgrade --index "$index" "$gui" "$draft"
if ($LASTEXITCODE -ne 0) { throw '未完成升级，请保留原配置。' }
node .\native.cjs --check "$draft"
if ($LASTEXITCODE -ne 0) { throw '升级草稿未通过检查，请保留原配置。' }
```

### 核对分片增减

升级会在顶栏补登记新分片。若 PRO 从 7 片减到 6 片，旧顶栏的 `global-pro-007.srs` 在更新时可能返回 404。请核对升级报告，下列字段只在有对应记录时显示。

- `removedShards` 列出从草稿顶栏移除的旧登记。工具只移除能确认由模板生成、未经改动且所有保留副本都没有引用的多余防护分片。磁盘上的旧文件和缓存原样保留。
- `retainedShards` 列出保留项及原因。遇到共享引用、手工改动、冲突或引用不明时，先核对相关副本。保留项仍启用时，「更新全部」可能继续请求旧地址。不要按编号批量删除记录或文件。

首次创建全量副本时，工具会保留原有登记。若 `--check` 明确提示仍有未引用的旧防护分片，请先确认草稿中只有一个全量副本，并从 `profiles.yaml` 核对其序号（从 1 开始）。草稿没有 `user.yaml`，需显式指定序号。用同一索引把首份草稿升级到另一个新目录，检查通过后再安装第二份草稿。以下命令中的 `$nextDraft` 是新的外部目录路径，`$copyNumber` 是核实的序号。

```powershell
node .\native.cjs --upgrade --index "$index" "$draft" "$nextDraft" "$copyNumber"
if ($LASTEXITCODE -ne 0) { throw '未完成草稿升级，请保留原配置。' }
node .\native.cjs --check "$nextDraft"
if ($LASTEXITCODE -ne 0) { throw '新草稿未通过检查，请保留原配置。' }
```

要确认本次生成的配置引用了哪些分片，请按[离线核对](#离线核对)检查生成的 JSON。实际加载情况需另查核心运行状态。

### 安装、更新与恢复

1. 新装只追加一个副本，升级只替换已选全量副本。比对每条原有配置和顶栏规则库。若原文件又被修改，请从新状态重新生成。遇到报错、重名、筛选冲突或缺项时停止写入。
2. 保持 GUI 退出，将**草稿里的两份文件** `profiles.yaml` 和 `rulesets.yaml` 一并应用到数据目录。不要用仓库里的公共清单覆盖个人库。运行下面的离线检查，再按原设置打开 GUI。不要为验收擅自启动代理。
3. 顶部「规则集」可按需更新文件。「更新全部」也会更新其他已启用的项目。**顶栏下载和核心缓存相互独立**。核心的基础规则按 `1d` 更新，防护在生成配置时选定同一批次。首次启动仍需要下载远程二进制，实际耗时取决于网络与节点解析。
4. 需要使用时再选择全量副本，以「规则」模式运行。已在透明代理网络时，保持桌面核心关闭可避免两套代理同时接管。全局和直连模式仍由原配置处理。
5. 回退时可以切回原配置。要撤销文件导入，先确认没有需要保留的新修改，退出 GUI，恢复两份备份。原来没有规则库时只移走这次新增的清单。按导入记录清理本次新增的缓存，保留其他数据。

## 防护与优先级

精简脚本只有在手动启用子服务后，才将它排到对应总组之前。适用于哔哩哔哩国际版 CDN、Dola、字节跳动海外 AI、阿里云国际业务的两个子组、myTV SUPER 和 Verisign PKI。Dola 与字节 AI 重合时优先使用 Dola。关闭子服务后继续匹配其余规则，单独关闭父组不会删除子服务。全量副本沿用原有的[优先级表](precedence.json)。

例如总组选代理、阿里云国际子组选直连时，命中子组的连接与 DNS 都跟随子组。这里描述的是手选效果，模板不会自动替你切换到直连。更新远程 SRS 只刷新名单，旧精简脚本需要更新脚本本身才会采用新的顺序。

| 规则模式下的请求 | 实际处理 |
| --- | --- |
| 微信、国内音视频、校园和教育服务 | 微信优先于北信科与学习通。保留仓库规定的保护位置，优先于通用广告。 |
| 国内公共 DNS 的域名和 IP | 例如 `dns.alidns.com`、`doh.pub`、`223.5.5.5` 和 `119.29.29.29` 直连。对应域名用已有 `Local-DNS`。 |
| 海外公共 DNS 的域名和 IP | 例如 `dns.google`、`cloudflare-dns.com`、`1.1.1.1` 和 `8.8.8.8` 走原代理组。对应域名用已有 `Remote-DNS`。 |
| 其余 TCP 或 UDP 853 | 微信、前段私网与教育 IP、已知解析器先匹配。其他 853 走代理，早于自定义直连、北信科和学习通的域名规则。例如仅凭 `www.bistu.edu.cn` 连接 853 时走代理，如果已先匹配教育 IP 则直连。普通 HTTPS 443 仍按常规分流。Firefox 金丝雀继续返回 NXDOMAIN。 |
| 活跃仿冒 | 只匹配完整主机名，在可手选的 Taboola 出站前独立拦截。即使手选 Taboola 直连或命中广告例外，仿冒保护仍然有效。 |
| PRO + TIF Mini + 秋风 | 只加载仓库已合并去重的分片。国内、海外两份广告例外仅抵消对应过滤命中，继续匹配后续平台，不强制直连。拒绝时路由和 DNS 同步处理。 |
| 国内应用广告增强 | 全量副本另外引用远程 `ads-cn-extra.srs`，在三合一之后、基础广告之前独立拦截。即使三合一降级或基础广告关闭，这组仍生效。 |

如果旧副本里找不到 `rr.ads-cn-extra.names`，只刷新已有规则无法补上缺失的引用。请按上文用新版模板升级副本。规则模式下，`cm.bilibili.com`、`dataflow.biliapi.com` 和 `apm-misaka.biliapi.net` 拒绝连接，DNS 返回 NXDOMAIN。保留子域 `video.cm.bilibili.com`、正常视频、账号和支付入口。点击被拦后，页面内嵌的广告卡片仍可能显示。

全量目录按启用后的首次匹配检查。中国大陆的华硕、英特尔、AMD、微软下载、高通授时及汇丰银行服务优先遵循已核实的国内规则。港澳台地址可先命中当地规则。其他独立服务仍可选择出站。不同客户端的自定义选择、可选开关和兜底出口会影响实际结果。

全局和直连模式先于以上规则。分流公共 DNS 连接只能决定解析器的访问路径，无法检查客户端加密查询内的域名。不要为此改动系统 DNS、路由器或原厂 ADG。

桌面发布包按同一批扩展索引生成防护快照和顶栏清单。安装时指定的 `--index` 优先。省略该参数时，新副本使用随包快照，升级会优先保留旧副本已有的快照。安装索引比发布包新时，按实际索引核对分片数和有效期。

生成全量配置时，GUI 通过 `HttpGet` 读取公开索引，核对仓库地址、批次摘要和有效期。只缓存公开批次、分片数和时间。刷新失败沿用已核验快照，不延长有效期。TIF 过期后下一次生成只用 PRO 与秋风，仿冒包独立到期停用。旧版无快照副本首次刷新失败时只用保守备用组合。

顶栏是稳定远程链接。防护文件在同一次生成中固定到同一发布标签，避免把不同日期的过滤包和白名单混用。运行期间不会自行重启核心或热切换分片。长时间持续运行时，需在方便时重新生成并应用来切换防护批次。用户主动关闭的安全项与原平台选择仍按副本保存。

只在全量副本移除确定为原厂默认的 `Category-Ads`、`GeoIP-CN` 两条回退及文件引用，防止重复广告过滤和重复中国 IP。保留原有直连、阻断、测速和漏网之鱼组。对 7 个已被前序覆盖的仓库分组，桌面验证逐批对照实际二进制。若主动关闭上层服务，生成器会恢复相应后备匹配。旧副本共用的顶栏记录保留。

## 历史示例（1,161 个出站）

请按当批 desktop.json 和平台目录核对实际数量，下列数字仅用于说明计算方式。

| 数据 | 本版处理 |
| --- | --- |
| [基础策略](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json) | 95 项中，微信、自定义直连、北信科、超星学习通固定直连并保留优先级。其余 91 项各有独立选择器。 |
| [平台目录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json) | 1,238 项中有 1,070 个可调服务，另有 168 个单独的安全控制。91 + 1,070 = 1,161 个平台出站。 |
| 规则与 DNS | 1,220 个域名集（含国内增强和 5 份地区规则）、18 个 IP 集、2 个端口集，共 1,240 份基础 SRS。算入 STUN、仿冒与带例外过滤，默认有 1,243 条路由和 1,222 条 DNS 策略。原有规则和手选产生的交集条件另计。 |
| 防护文件 | 以 9 片三合一、1 片仿冒、2 份例外和 7 份备用（6 片 PRO、1 片秋风）为例，顶栏模板登记 1,259 项。三合一与仿冒均有效时，核心引用其中 1,252 项。备用包与三合一互斥。以本批 `desktop.json` 和扩展索引为准。 |

[分类表](families.json)决定显示顺序，[匹配顺序修正](precedence.json)解决主平台遮住子服务的问题。Steam 商店、社区、大陆下载、全球下载各自独立。Google、Gmail、YouTube 和 YouTube Music 可以使用不同出口。微信优先于教育与广告。Taboola 在通用广告规则之前独立匹配，仍默认拦截。微软证书组包含 `www.microsoft.com`，检验微软主站时请区分具体主机名。

## 离线核对

保持同一提交的整个模板目录。检查工具只在本机读数据，不会启动核心。首次导入、尚未自定义时执行以下检查。

```powershell
node .\native.cjs --check "$gui"
node .\native.cjs --check "$gui" ".\SHA256SUMS" "$index"
node .\check-profile.cjs --index "$index" ".\generated.json"
& (Join-Path $gui 'sing-box\sing-box.exe') check -c ".\generated.json"
```

- 第一行核对两份清单、出站成员、路由与 DNS 顺序、已下载的 SRS 标头。草稿中的 `missing` 表示该目录下还没下载的文件数。
- 第二行可选。全部下载后使用同批次的 [feeds 校验清单](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/SHA256SUMS) 和扩展索引。比较 `registered`、`downloaded`、`sha256Verified` 并确认 `missing` 为零。只统计当前模板负责的文件。 若安装快照与索引的分片不一致，请按该批索引升级副本并检查新草稿。
- 后两行针对「生成配置并查看」导出的完整 JSON。按实际路径替换文件名。`--index` 必须对应生成时的防护标签，用于核对有效期、分片总数、远程二进制及路由和 DNS 引用。若 GUI 刚刷新到另一批次，请核实该标签的公开索引后重查。省略索引仅检查结构，无法证明分片齐全。再让本机核心检查语法。生成文件含私人信息，检查后妥善清理。已在目录做过自定义时，数量和标签可能改变，请用核心检查并按实际选择复核。

| 现象 | 处理 |
| --- | --- |
| 顶部「规则集」为空，或仍只有少数组 | 核对数据目录、导入的两份清单和副本名称。请在全量副本的编辑器里检查，旧配置不会自动升级。 |
| 看不到辅助目录 | 确认当前使用全量副本、缓存 ID 独立、脚本接口可用。在当前副本生成配置后，核心运行期间从概览进入。 |
| 节点数偏少或存在公告 | 核对基础组引用的订阅和筛选条件。同名节点只在生成结果里编号。若订阅元数据缺失或与实际节点对不上，请更新订阅或为不同订阅设置各自的名称前缀。 |
| 顶栏旧分片返回 404 | 先对照本批索引。分片已撤下时，用 `--upgrade --index` 生成草稿并[核对分片增减](#核对分片增减)。分片仍在索引中时，按同批标签检查发布文件和下载路径。 |
| 下载远程文件失败 | 先核实代理节点域名能否解析、远程 DNS 是否可用、原有下载路径能否访问 `raw.githubusercontent.com` 及其他继承的规则源。避免下载依赖尚未初始化的规则。 |
| 只想使用精简脚本 | [on-generate.js](on-generate.js) 单独粘贴仅提供当批运行时基础组，不会填充原生编辑器或规则库。用 `node check-profile.cjs --compact "generated.json"` 检查。全量副本已内嵌生成脚本，无需重复粘贴。 |

## 可复核的测试

在地区规则齐全的批次中，发布前和桌面端验收会反编译当前引用的远程 SRS。检查遍历去重后的完整域名和后缀，各测试原名与一个未占用的模拟子域。每个正则都要有实际匹配的合成正例。结果中的 `replay.all_names` 分列原名、模拟子域、受长度限制的子域和正则正例次数。整个过程不访问这些网站。

手选出站不会绕过已启用的广告和仿冒防护。地区回放会单列当批被过滤的采集样本，检查自动和手选都拒绝，再去掉测试副本中的扩展过滤层，验证原有出站绑定仍在。被拦截的样本不计入成功连接数。

默认选择下，完整目录允许由更具体的服务先匹配。路由与 DNS 的命中顺序须一致，实际方向还要符合启用相同防护的精简策略。手选平台另行回放。这里的统计不含未启用的扩展、纯 IP、端口以及正则表达式可能生成的全部字符串。

[桌面工作流](../../.github/workflows/gui-for-singbox.yml)只读校验正式版、feeds 校验清单、扩展索引与固定版本的 GUI 生成器。三版核心在 CI 中使用隔离的模拟出口。先验防护优先级和 DNS，再独立验证所有选择器。某个选择器有可用节点，不代表被安全规则拦下的主机也能访问。测试只用本地响应，不访问危险站点。

验收程序下载固定标签的订阅索引、校验清单和防护 SRS 时，GitHub Raw 连接失败或读取中断会改用 [GitHub Contents API](https://docs.github.com/en/rest/repos/contents#get-repository-content) 读取原标签的同一文件，再失败则最后重试一次 Raw。每个文件仍按原批次校验，超限、摘要错误或全部下载失败都会中止。这个备用路径仅用于验收，用户的远程订阅地址保持原样。

发布前在仓库根目录运行 `python3 -B clients/gui-for-singbox/edition.py --check .`，核对构建区的策略、目录、设备规则包、客户端与扩展索引。主策略只允许同一连续默认代理域名段内的调序。可选目录自动接收普通新增项，已有选择器保持原顺序。升级会用当前模板重建并认证前版，拒绝跨段移动、替换地址和陌生脚本。`desktop.json` 的 `template_sha256` 记录当前模板和各个已验证历史版本的脚本摘要，统一使用 LF、去掉末尾空白并保留空的初始防护快照。

上游增加域名可能改变目录排名。例如小米国际业务从第 203 位移到第 206 位，需检查它跨过的三个组。普通 GeoSite 与已有的 `@!cn` 国际业务组先核对已审定义，再用 sing-box 回读当批 SRS，比较每对服务及其前置子服务。完整主机、父子域名和可无损展开的后缀表达式都纳入比较。没有交集就自动通过。遇到真实重叠、未审核的固定端点、拒绝规则变动或无法证明安全的表达式时，发布会暂停，现有模板继续可用。

本地上面的命令只读规则文件，不启动代理。Actions 在发布前另用 sing-box 1.14.11 和回环测试服务验证候选包，覆盖每个审定品牌在不同自动首组下的 TCP 出口和 DNS，以及独立手选后的结果。测试请求不发往这些网站。发布后的桌面工作流将公开资产、源码提交和规则构建运行号一并核对。仅测试旧包兼容的记录不代表新规则已经生效。

本机不允许启动代理时只做静态核对。维护者可给 `verify.py` 加 `--check-only`，不启用监听器或代理服务。加 `--from-dir` 可用离线发布快照，包含发布元数据、5 项正式资产、feeds 索引和校验清单，以及 `extensions/` 下的索引、校验清单和所需 SRS。验收地区规则时加 `--require-reviewed`，避免把旧批次兼容检查当作新版验收。发布模板还须提供五个历史检出目录，回放旧 95 组、1,160 组和三个 1,161 组版本，包括接入国内增强和地区规则前的版本。不要把私人数据目录传给测试。

- GUI.for.SingBox 1.29.0 的[规则库下载逻辑](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/stores/rulesets.ts#L118-L177)、[远程与本地规则集处理](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/utils/generator.ts#L252-L279)、[配置生成顺序](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/utils/generator.ts#L477-L509)、[原生代理组](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/GroupsController.vue)、[首页的控制器按钮](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/index.vue#L149-L165)、[中文按钮名称](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/lang/locale/zh.ts#L391-L397)和[概览扩展位置](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/OverView.vue)。
- sing-box 的[选择器](https://sing-box.sagernet.org/en/docs/configuration/outbound/selector/)和[远程规则集](https://sing-box.sagernet.org/configuration/rule-set/)。
