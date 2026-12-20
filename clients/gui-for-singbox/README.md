# GUI.for.SingBox · 1,160 个独立平台出站

[给 AI 的安装要求](AI.md) · [按分类查看全部出站](families.json) · [远程二进制清单](rulesets.yaml) · [桌面验证](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml)

在 **GUI.for.SingBox 1.29.0** 里，YouTube 可以固定用一个节点，GitHub 交给自动选择，Steam 大陆下载保持直连，Steam 商店和社区各自选出口。每一项都能在软件自带的出站设置里找到。按平台归类显示，匹配时优先照顾具体服务。

推荐运行 [native.cjs](native.cjs)，在本机新建 **分流规则 · 全量平台出站**。沿用自己的订阅、原有出站组和 DNS，原配置留在原处。无需提供个人配置给第三方，也无需连接路由器。

## 在哪里选

| 想做什么 | 操作 |
| --- | --- |
| 核心关闭时查看全部出站 | **配置 → 分流规则 · 全量平台出站 → 编辑 → 出站设置**。前面是原有组，随后是 71 个分类下的独立选择器。展开后能看到原有组、内置直连与阻断、动态订阅引用。 |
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

## 在本机安装

### 准备配置与备份

1. 先导入自己的订阅，确认基础组引用了想用的全部订阅。检查引用订阅的组是否使用相同的包含、排除条件。需要屏蔽套餐到期、余额提示时，仅在基础副本中排除已核实的提示条目。
2. 使用普通 GUI 配置，保留内置直连、阻断、代理组、本机 Clash API、缓存文件、全局与直连模式、插入点、`Local-DNS` 和经现有代理组转发的 `Remote-DNS`。原有规则集应全部是 HTTPS 远程二进制。已有自定义脚本、混入或正在使用 FakeIP 时，另建合适的基础配置。
3. 找到包含 `profiles.yaml` 和 `user.yaml` 的数据目录。**正在靠电脑代理上网时先只做草稿**。退出 GUI 可能同时关闭核心。正式写入前，确认可退出，保存编辑，从托盘退出 GUI，核对文件未变并在本机加密备份 `profiles.yaml`、`rulesets.yaml`。原来没有规则库时记录该情况。不要分享个人草稿、备份或生成后的 JSON。

### 生成两份草稿

使用 Node.js 22 或以上版本和 npm。已解压桌面模板时在含有 `native.cjs` 的目录从 `npm ci` 开始。下面是 Windows PowerShell 示例，便携版请将 `$gui` 换成自己的数据目录。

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

默认复制当前选中的配置。要指定其他配置，可把生成命令改为 `node .\native.cjs "$gui" "$draft" 2`，序号按 `profiles.yaml` 从 1 开始。工具只在软件目录外生成新草稿。可从已识别的旧 95 组原生副本迁移，旧副本和原配置都保留。遇到脚本不匹配时选择原始基础配置。新副本有独立的配置 ID 和缓存 ID，不复制旧的运行时选择记录。

### 安装、更新与恢复

1. 核对草稿中的原配置和规则库仍在，只新增一份副本。生成后若又编辑过原文件，请从新状态重新生成。遇到报错、重名、筛选冲突或缺项时停止写入。
2. 保持 GUI 退出，将**草稿里的两份文件** `profiles.yaml` 和 `rulesets.yaml` 一并应用到数据目录。不要用仓库里的公共清单覆盖个人库。运行下面的离线检查，再按原设置打开 GUI。不要为验收擅自启动代理。
3. 在顶部「规则集」按需下载二进制文件。「更新全部」也会更新其他已启用项目。使用副本时，核心另行下载同地址的远程规则，按 `1d` 检查更新。**GUI 的下载缓存与核心缓存独立**。首次启动需要访问大量远程地址，下载耗时、DNS 和网络可达性都会影响启动。后续规则内容自动更新，平台结构和模板脚本需单独升级。
4. 需要使用时再选择全量副本，以「规则」模式运行。已在透明代理网络时，保持桌面核心关闭可避免两套代理同时接管。全局和直连模式仍由原配置处理。
5. 回退时可以切回原配置。要撤销文件导入，先确认没有需要保留的新修改，退出 GUI，恢复两份备份。原来没有规则库时只移走这次新增的清单。按导入记录清理本次新增的缓存，保留其他数据。

## 1,160 组是怎么来的

| 数据 | 本版处理 |
| --- | --- |
| [基础策略](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json) | 95 项中，微信、自定义直连、北信科、超星学习通固定直连并保留优先级。其余 91 项各有独立选择器。 |
| [平台目录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json) | 1,237 项中有 1,069 个可调服务，另有 168 个单独的安全控制。91 + 1,069 = 1,160 个平台出站。 |
| 规则与 DNS | 1,219 个域名集、19 个 IP 集和 2 个端口集，合计 1,240 份远程 SRS。再加一条 STUN 协议匹配，共新增 1,241 条路由和 1,219 条 DNS 规则。用户原有组与文件另计。 |

[分类表](families.json)决定显示顺序，[匹配顺序修正](precedence.json)解决主平台遮住子服务的问题。Steam 商店、社区、大陆下载、全球下载各自独立。Google、Gmail、YouTube 和 YouTube Music 可以使用不同出口。微信优先于教育与广告。Taboola 在通用广告规则之前独立匹配，仍默认拦截。微软证书组包含 `www.microsoft.com`，检验微软主站时请区分具体主机名。

## 离线核对

保持同一提交的整个模板目录。检查工具只在本机读数据，不会启动核心。首次导入、尚未自定义时执行以下检查。

```powershell
node .\native.cjs --check "$gui"
node .\native.cjs --check "$gui" ".\SHA256SUMS"
node .\check-profile.cjs ".\generated.json"
& (Join-Path $gui 'sing-box\sing-box.exe') check -c ".\generated.json"
```

- 第一行核对两份清单、出站成员、路由与 DNS 顺序、已下载的 SRS 标头。草稿中的 `missing` 表示该目录下还没下载的文件数。
- 第二行可选。全部下载后使用对应批次的 [feeds 校验清单](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/SHA256SUMS)，核对 `registered`、`downloaded` 和 `sha256Verified`。Release 根目录同名清单校验的是另一批资产。跨日更新时先确认批次。
- 后两行针对「生成配置并查看」导出的完整 JSON。按实际路径替换文件名。先核对 1,160 个独立选择器、动态节点、优先级与远程规则，再让本机核心检查语法。生成文件含私人信息，检查后妥善清理。已在目录做过自定义时，数量和标签可能改变，请用核心检查并按实际选择复核。

| 现象 | 处理 |
| --- | --- |
| 顶部「规则集」为空，或仍只有少数组 | 核对数据目录、导入的两份清单和副本名称。请在全量副本的编辑器里检查，旧配置不会自动升级。 |
| 看不到辅助目录 | 确认当前使用全量副本、缓存 ID 独立、脚本接口可用。在当前副本生成配置后，核心运行期间从概览进入。 |
| 节点数偏少或存在公告 | 核对基础组引用的订阅和筛选条件。同名节点只在生成结果里编号。 |
| 下载远程文件失败 | 先核实代理节点域名能否解析、远程 DNS 是否可用、原有下载路径能否访问 `raw.githubusercontent.com` 及其他继承的规则源。避免下载依赖尚未初始化的规则。 |
| 只想使用精简脚本 | [on-generate.js](on-generate.js) 单独粘贴仅提供 95 组运行时基础版，不会填充原生编辑器或规则库。用 `node check-profile.cjs --compact "generated.json"` 检查。全量副本已内嵌生成脚本，无需重复粘贴。 |

## 可复核的测试

[桌面工作流](../../.github/workflows/gui-for-singbox.yml)只读校验正式 Release、对应 feeds 摘要和固定版本的 GUI 生成器源码。模拟多种订阅规模，逐组检查所有候选、路由、DNS、切换及重启记忆。sing-box 1.14.7、1.14.9 和 1.14.10 从隔离回环服务读取发布的二进制数据。1.14.10 还为每个平台选择一个可独立命中的样本，核对 1,160 个不同的测试出口和 DNS 结果。如果上游变动导致某个服务被前序规则完全遮挡，测试会报错。每组一个样本不代表所有域名均已联网测试。

- GUI.for.SingBox 1.29.0 的[规则库下载逻辑](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/stores/rulesets.ts#L118-L177)、[远程与本地规则集处理](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/utils/generator.ts#L252-L279)、[配置生成顺序](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/utils/generator.ts#L477-L509)、[原生代理组](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/GroupsController.vue)、[首页的控制器按钮](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/index.vue#L149-L165)、[中文按钮名称](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/lang/locale/zh.ts#L391-L397)和[概览扩展位置](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/OverView.vue)。
- sing-box 的[选择器](https://sing-box.sagernet.org/en/docs/configuration/outbound/selector/)和[远程规则集](https://sing-box.sagernet.org/configuration/rule-set/)。
