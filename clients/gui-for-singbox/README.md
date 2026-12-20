# GUI.for.SingBox · 远程规则与独立平台出站

[给 AI 的操作说明](AI.md) · [原生导入工具](native.cjs) · [远程二进制清单](rulesets.yaml) · [桌面验证记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml)

想让 YouTube 使用节点 A，GitHub 使用节点 B，Steam 大陆下载走直连？推荐下面的**原生导入**。它沿用自己的订阅，给每个平台建一个独立的中文选择器。订阅里有多少个符合筛选条件的节点，每个平台就能选多少个。无需提供订阅地址给第三方，也不需要修改路由器。

## 在软件哪里看

| 想做什么 | GUI.for.SingBox 1.29.0 中的入口 |
| --- | --- |
| 看规则文件、地址和更新时间 | 顶部 **规则集**，搜索微信、Google、YouTube 等。编辑其中一项能看到「远程下载」「二进制」和 `.srs` 地址。 |
| 看规则绑到了哪个出站 | **配置 → 分流规则 · 平台出站 → 编辑**，分别查「出站设置」「路由设置」「DNS设置」。这三页显示原生导入的基础配置。 |
| 保持代理关闭，查看最终结果 | 在配置副本上选 **生成配置并查看**。核对生成后的 JSON，包含目录自选项。 |
| 给某个平台换代理节点 | 使用副本启动核心后，在 **概览 → 底部「控制器」** 展开相应代理组。只改变该组后续连接的出口。 |
| 单独启用 Gmail、YouTube Music、Steam 社区或改直连、拦截 | 副本运行时点 **概览 → 平台出站目录**。这是脚本提供的扩展弹窗。保存后下次启动该副本时一并更新路由与 DNS。 |

核心关闭时可以看原生规则集、编辑配置、生成并检查 JSON。运行时才会显示控制器及扩展入口。**换代理节点**可直接用控制器。**改变分流方向**请用平台目录，以便同步修改 DNS。保留微信等固定直连组的初始选择。

## 首次接入 · 推荐原生导入

### 1. 准备一个普通 GUI 配置

- 在「订阅」先导入自己的节点。在「配置」确认代理组引用整份订阅。若只引用几个节点，可选范围就只有这几个。引用订阅的组需要相同的包含、排除条件。对套餐到期、余额等提示条目，先在独立基础副本上确认并精确排除。
- 使用普通 GUI 配置，保留内置直连、阻断、代理组、本机 Clash API、缓存文件、全局与直连模式、插入点、`Local-DNS` 和经现有代理组转发的 `Remote-DNS`。有自定义脚本、混入、已启用的 FakeIP 或订阅接管的配置，请先另建合适的基础配置。
- 确认软件数据目录。它包含 `profiles.yaml` 和 `user.yaml`，已有规则库时还会有 `rulesets.yaml`。便携版请按实际位置填写。保存工作后从托盘彻底退出 GUI。在本机受保护的目录备份即将写入的 `profiles.yaml`、`rulesets.yaml`，记录原先没有的文件。**不要分享备份、个人草稿或生成后的 JSON。**

### 2. 本机生成两份草稿

安装 Node.js 22 或以上版本并使用 npm。下载仓库后进入 `clients/gui-for-singbox`。以下为 Windows PowerShell 示例，`$gui` 应直接指向含有上述 YAML 文件的目录。

```powershell
git clone --depth 1 https://github.com/Ghostdehole/routing-rules.git
Set-Location .\routing-rules\clients\gui-for-singbox
npm ci --ignore-scripts --no-audit --no-fund
$gui = Join-Path $env:LOCALAPPDATA 'GUI.for.SingBox'
$draft = Join-Path $env:LOCALAPPDATA ('routing-rules-draft-' + [guid]::NewGuid().ToString('N'))
node .\native.cjs "$gui" "$draft"
if ($LASTEXITCODE -ne 0) { throw '请检查上方提示，停止导入。' }
node .\native.cjs --check "$draft"
Write-Output $draft
```

已解压桌面模板时直接在包含 `native.cjs` 的目录打开 PowerShell，从 `npm ci` 开始。默认复制当前选中的配置。要指定另一个基础配置，可在最后一行末尾加上它在 `profiles.yaml` 中从 1 开始的序号。工具只在软件目录外新建草稿，既不会启动核心，也不会修改 `user.yaml`、现有配置或订阅。

| 草稿 | 作用 |
| --- | --- |
| `profiles.yaml` | 保留全部原配置，在末尾添加「分流规则 · 平台出站」副本。副本使用独立 ID 和缓存 ID，内含远程 SRS、出站组、路由、DNS 和配套脚本。 |
| `rulesets.yaml` | 保留原生规则库已有条目，合入 174 个远程二进制项目。已存在且匹配的项目沿用原有下载记录。 |

### 3. 核对后安装

1. 确认命令成功、两个文件齐全、原配置数量正确且只新增一个副本。遇到重名、筛选冲突或半成品时停止，不覆盖任何文件。
2. 保持 GUI 退出，确认生成后没有修改过源文件。将 **草稿中的两个 YAML 文件**一并复制到软件数据目录。仓库中的 [rulesets.yaml](rulesets.yaml) 是纯公共清单，单独复制它不会创建平台出站，还可能覆盖原规则库。
3. 确认没有开启启动时自动运行核心，再打开 GUI。原配置应保持选中。「规则集」首次可点「更新全部」下载文件，这也会更新其他已启用的规则。原生配置里已绑定好这些地址，无需再次逐个添加。
4. 对**副本**使用「生成配置并查看」，执行下方离线检查。确认 YouTube、Google、GitHub 各有自己的选择器。需要使用代理时再自行选择副本并以「规则」模式启动。若电脑已在透明代理网络内，先保持核心关闭，避免叠加接管流量。
5. 原生编辑器展示基础项。扩展弹窗的更改在生成阶段生效，最终结果以生成后的配置为准。请保留模板管理的组名、规则 ID、引用和顺序，绑定缺失时脚本会停止生成。

**恢复**　平时切回原配置即可。需要撤销本次文件导入时，请先从托盘退出 GUI，确认没有需要保留的新修改，再还原备份。原来没有规则库时，只移走本次新增的规则库文件，保留其他数据。验证结束后妥善清理私人草稿。

### 仅想粘贴脚本时

如果只需要运行时的选择器，可以在「配置」使用「复制并粘贴」，给干净副本设置独立缓存 ID，再把 [on-generate.js 全文](https://raw.githubusercontent.com/Ghostdehole/routing-rules/main/clients/gui-for-singbox/on-generate.js) 放入「混入和脚本 → 脚本操作」。只有在生成最终配置时才会新增平台选择器和远程规则，**顶部「规则集」和静态编辑器不会增加对应条目**。使用原生方案的副本已经内置此脚本，请勿重复添加。

## 目录里怎样选

- 点击分类或直接搜索服务名、别名和策略 ID。默认全部收起。选「待保存」复核后再保存，关闭未保存的弹窗不会应用更改。
- 选「默认节点」时跟随已有代理组。选具体节点后可在原生代理组中单独换节点。「关闭此项」让流量继续匹配后续规则。安全控制项只有继续匹配和拦截两种选择。
- Steam 商店、社区默认跟随 Steam 主组。大陆下载默认直连，全球下载默认使用已有代理组。给社区单独指定出站后，商店不受影响。YouTube 默认跟随现有代理组，已有的 Hysteria2 节点照常可选，脚本不会创建额外的 HY2 出站。
- 目录选择按配置 ID 在本机保存，包含所选节点的标签。改过的组名可能带有 `〔数字〕`，用来避免旧缓存盖过新设置。订阅更新后若找不到所选节点，目录会显示「节点失效」，生成时先用默认代理出口，请重新选择。不同设备间不会自动同步。
- 官方客户端有完整的[脚本接口](https://gui-for-cores.github.io/zh/guide/06-mixin-script)和[扩展接口](https://gui-for-cores.github.io/zh/guide/04-plugins)。目录仅在脚本为当前副本生成配置且相应界面接口可用时注册。切换副本或重新打开软件后，可在当前副本再次生成配置。其他版本请先按下面的步骤验证。

## 为什么默认有 95 组

这里按正式发布的[平台策略](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json)逐个生成选择器。数字描述的是当前目录结构，节点数取决于各自的订阅。一个平台可以有多条域名和 IP 规则。

| 范围 | 本版规模与用途 |
| --- | --- |
| 原生代理组 | 默认新增 95 个独立选择器，原有的代理组仍保留。4 项固定直连保护沿用初始值，建议保持自定义直连、微信、北信科、超星学习通的直连选择。 |
| 扩展目录 | 91 个可调基础组加 [1,237 项可选服务](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json)，共 1,328 项。其中 1,160 项可选出站，另有 168 项安全控制。默认不会一次创建上千个组。 |
| 规则与 DNS | 初始读取 174 个二进制 SRS，另有一条 STUN 协议匹配，共 175 条路由、153 条域名 DNS 规则。以上均为模板新增加的数量，原配置自带的规则集和代理组另计。 |

每条平台规则指向自己的选择器。域名和 IP 可共用同一平台，基础协议和地区兜底按策略处理。微信优先于教育和广告。仅「规则」模式匹配这些新增规则，保留原有的嗅探、DNS 接管、全局和直连模式入口以及未命中的最终出口。远程 DNS 沿用原有代理路径，单独换平台节点不会让解析流量跟随每个节点。接入前请确认副本的默认 DNS、初始代理组和规则下载路径符合自己的网络环境。

## 远程更新如何工作

两个入口使用相同的 `feeds` 稳定地址，各自管理下载和缓存。

- 顶部「规则集」由 GUI 管理。点「更新全部」让 GUI 将二进制文件保存到自己的规则集目录。原生界面对二进制文件只下载并记录时间，不解析其中的条数。
- 副本的 `route.rule_set` 由核心管理。每项都是 `type: remote`、`format: binary`、`update_interval: 1d`。使用副本运行核心时，核心按一天的间隔检查内容更新。仅在顶部更新、停用或删除项目，不会改写副本中的远程定义。
- 平台增减、名称和匹配顺序属于模板结构。独立桌面工作流会在正式规则发布后核对变动。客户端不会下载执行新脚本。若结构变化，先核对新模板和现有选择，在本地备份后再迁移。已有副本时工具会防止重复生成。
- 个人订阅、节点、DNS 地址和防护开关均由本机管理。路由器上的个人节点与可选广告增强包不会被复制到桌面。

## 无需启动代理的检查

**先查 GUI 文件。** 进入模板目录，使用前文的 `$gui`。下面第一项读取两份 YAML、验证绑定和已下载的 SRS 标头，第二项还会校验每个文件内容。脚本不会读取订阅文件、执行用户配置脚本或启动核心。

```powershell
node .\native.cjs --check "$gui"
node .\native.cjs --check "$gui" ".\SHA256SUMS"
```

第二项可选，使用与下载批次一致的 [feeds 校验清单](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/SHA256SUMS)。不要使用 Release 根目录的同名清单。若刚好跨过日更，先确认文件和清单属于同一批。草稿只含绑定，`missing` 表示还没下载到 GUI 缓存的文件数。检查现有安装时，`downloaded` 对应下载数，`sha256Verified` 只有提供清单后才会计数。检查工具不会自动联网或修改任何文件。

**再查生成结果。** 首次生成、还没改过目录时，把完整 JSON 保存在本机受保护的临时目录。将 [check-profile.cjs](check-profile.cjs) 和 [on-generate.js](on-generate.js) 放在同一目录，用 Node.js 22 或更高版本运行。第二条命令使用已有的 sing-box 可执行文件。

```powershell
node .\check-profile.cjs ".\generated.json"
.\sing-box.exe check -c ".\generated.json"
```

第一步检查所有平台的成员、默认方向、规则集地址、优先级和 DNS 绑定。可在文件名后加一个自己核实的节点数作为额外断言。第二步检查内核能否解析配置。两步都不会切换代理。生成配置可能包含密钥，请留在本机，检查后妥善清理。完成目录定制后基础数量会变化，此时使用内核检查并按实际选择核对。

| 现象 | 处理 |
| --- | --- |
| 顶部「规则集」为空 | 检查是否只装了脚本、是否用对数据目录、是否在退出托盘后安装了两份草稿。不要覆盖原有规则库。 |
| 只有「节点选择」等原有组 | 核对当前副本、脚本是否完整以及最终 JSON。运行时请在原生「控制器」查看。 |
| 目录没有出现 | 核心关闭时属于正常现象。运行时检查是否选中了该副本、是否共用了缓存 ID，并确认 GUI 版本提供扩展接口。 |
| 节点数量偏少、重复或有公告 | 核对原始订阅和各组的包含、排除条件。同名节点只在生成结果中编号，保留原订阅。 |
| 启用了 FakeIP 或远程 DNS 没有代理出口 | 模板会停止生成。请用另一个普通 DNS 配置副本，不要在当前配置上强行移除这些设置。 |
| 首次下载规则失败 | 检查该副本能否经既有下载路径访问 `raw.githubusercontent.com`。不要把下载请求绑回需要这些规则才能初始化的出站。 |

## 验证范围与源码

[独立桌面工作流](../../.github/workflows/gui-for-singbox.yml)只读校验正式 Release 与对应的 feeds 校验和。它用固定摘要校验 1.29.0 官方生成器源码，再用模拟订阅验证原生文件及生成结果。测试使用隔离浏览器和回环流量，运行 sing-box 1.14.7、1.14.9、1.14.10，检查真实选择器、路由和 DNS、切换及重启记忆。工作流不会改写发布资产。浏览器测试覆盖扩展弹窗。原生窗口的显示和真实节点的联网情况需在各自设备上单独确认。

- GUI.for.SingBox 1.29.0 的[规则库下载逻辑](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/stores/rulesets.ts#L118-L177)、[远程与本地规则集处理](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/utils/generator.ts#L252-L279)、[配置生成顺序](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/utils/generator.ts#L477-L509)、[原生代理组](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/GroupsController.vue)、[首页的控制器按钮](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/index.vue#L149-L165)、[中文按钮名称](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/lang/locale/zh.ts#L391-L397)和[概览扩展位置](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/OverView.vue)。
- sing-box 的[选择器](https://sing-box.sagernet.org/en/docs/configuration/outbound/selector/)和[远程规则集](https://sing-box.sagernet.org/configuration/rule-set/)。
