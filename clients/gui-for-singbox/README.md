# GUI.for.SingBox · 每个平台单独选节点

[复制完整脚本](https://raw.githubusercontent.com/Ghostdehole/routing-rules/main/clients/gui-for-singbox/on-generate.js) · [交给 AI 配置](AI.md) · [查看桌面测试](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml)

想让 YouTube 用节点 A、GitHub 用节点 B，同时让 Steam 大陆下载直连？只需把一份脚本放进自己的**配置副本**。它使用这份配置已经引用的订阅，每次生成时重新读取节点，不附带任何人的订阅、节点或路由器地址。

| 你要做什么 | 在哪里操作 |
| --- | --- |
| 给已启用的平台换一个代理节点 | 核心运行后，点软件自带的 **首页底部 → 控制器**。展开 YouTube、GitHub 等代理组，选中节点。只影响该组的新连接。 |
| 给 Gmail、YouTube Music、Steam 社区等增加独立出站 | 该副本的核心运行时，在**首页概览顶部**点「平台出站目录」。这是脚本通过 GUI 扩展接口添加的弹窗。 |
| 在直连、代理、拦截或继续匹配之间切换 | 在扩展目录更改，点「保存选择」。下次启动或重启该副本的核心时，路由和 DNS 一起生成。 |
| 只检查配置，保持代理关闭 | 在配置副本上用「生成配置并查看」，核对完整 JSON。无需启动核心。 |

**两个界面显示的内容不同。** 编辑配置中的「出站」保存着原始订阅组。新增选择器在生成阶段写入最终配置，静态编辑页不会多出一排平台。核心停止时，首页会显示配置卡片和「启动核心」，控制器和目录入口都不显示。平时换节点直接用原生「控制器」。原生切换只改变流量出口，无法改写已生成的 DNS 规则，请勿在这里把直连或拦截组改成代理。

## 首次接入

以 GUI.for.SingBox 1.29.0 的普通 GUI 配置为例。已有的透明代理、系统代理和 TUN 可能互相影响。只想检查时请一直保持核心关闭，留意软件的自动启动与自动设置系统代理选项。

1. 在「订阅」确认已导入自己的节点。在「配置」对现用配置使用「复制并粘贴」，给副本起一个好认的名字，保留原配置。已有自定义脚本时请另建一个干净副本，避免覆盖。
2. 编辑副本，检查原代理组或自动选择组是否引用了**整份订阅**。脚本使用这些组实际包含的节点并尊重筛选条件。多个组里同一个节点只算一次。套餐到期、剩余流量等提示若被供应商写成节点，请在副本相应的组中精确排除提示条目。
3. 保留内置直连和阻断出站、本机 Clash API、普通本地 DNS 与经代理的远程 DNS。脚本默认读取 `Local-DNS`、`Remote-DNS` 及远程 DNS 的 `detour`。标签有差异时只在脚本开头改为已有名称。建议启用缓存文件并为副本设置唯一的缓存 ID，方便保留手选节点。
4. 打开副本的「混入和脚本 → 脚本操作」，将[脚本原文](https://raw.githubusercontent.com/Ghostdehole/routing-rules/main/clients/gui-for-singbox/on-generate.js)全文粘贴并保存。只需这一个文件，不必安装插件、改软件或导入路由器文件。
5. 用「生成配置并查看」核对 `谷歌 · YouTube` 和 `开发 · GitHub`，两者应是两个 `selector`，各自含有完整的候选节点。下面的离线检查还能逐条验证所有绑定。
6. 仅在你决定使用代理后，选择该副本并启动核心，使用「规则」模式。确认规则能下载后，在原生「控制器」的各组中分别选择节点。若界面隐藏了部分成员，清空组内筛选并检查「展示不可用节点」选项。

**回退**　回到原配置即可。脚本只挂在副本上。要移除该功能，确认已切回原配置后，移除副本中的脚本即可，无需删除订阅或改路由器。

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
| 规则与 DNS | 初始读取 174 个二进制 SRS，另有一条 STUN 协议匹配，共 175 条路由、153 条域名 DNS 规则。以上均为本脚本新增数量。 |

每条平台规则指向自己的选择器。域名和 IP 可共用同一平台，基础协议和地区兜底按策略处理。微信优先于教育和广告。仅「规则」模式匹配这些新增规则，保留原有的嗅探、DNS 接管、全局和直连模式入口以及未命中的最终出口。远程 DNS 沿用原有代理路径，单独换平台节点不会让解析流量跟随每个节点。接入前请确认副本的默认 DNS、初始代理组和规则下载路径符合自己的网络环境。

**更新边界**　每个远程 SRS 使用本仓库 `feeds` 的稳定地址，更新间隔为一天，由客户端负责。平台清单、显示名和匹配顺序保存在脚本中，不在线执行新的 JavaScript。正式规则更新后，独立的桌面测试会比对发布文件与脚本。若平台结构有变，请查看验证结果并在副本中替换脚本。路由器上的个人节点、广告增强包、DNS 地址和开关不会被复制到桌面。

## 无需启动代理的检查

首次生成、还没改过目录时，把完整 JSON 保存在本机受保护的临时目录。将 [check-profile.cjs](check-profile.cjs) 和 [on-generate.js](on-generate.js) 放在同一目录，用 Node.js 22 或更高版本运行。第二条命令使用已有的 sing-box 可执行文件。

```powershell
node .\check-profile.cjs ".\generated.json"
.\sing-box.exe check -c ".\generated.json"
```

第一步检查所有平台的成员、默认方向、规则集地址、优先级和 DNS 绑定。可在文件名后加一个自己核实的节点数作为额外断言。第二步检查内核能否解析配置。两步都不会切换代理。生成配置可能包含密钥，请留在本机，检查后妥善清理。完成目录定制后基础数量会变化，此时使用内核检查并按实际选择核对。

| 现象 | 处理 |
| --- | --- |
| 只有「节点选择」等原有组 | 核对当前副本、脚本是否完整以及最终 JSON。运行时请在原生「代理组」查看。 |
| 目录没有出现 | 核心关闭时属于正常现象。运行时检查是否选中了该副本、是否共用了缓存 ID，并确认 GUI 版本提供扩展接口。 |
| 节点数量偏少、重复或有公告 | 核对原始订阅和各组的包含、排除条件。同名节点只在生成结果中编号，保留原订阅。 |
| 启用了 FakeIP 或远程 DNS 没有代理出口 | 模板会停止生成。请用另一个普通 DNS 配置副本，不要在当前配置上强行移除这些设置。 |
| 首次下载规则失败 | 检查该副本能否经既有下载路径访问 `raw.githubusercontent.com`。不要把下载请求绑回需要这些规则才能初始化的出站。 |

## 验证范围与源码

[独立桌面工作流](../../.github/workflows/gui-for-singbox.yml)只读校验正式 Release 与对应的 feeds 校验和。它使用模拟订阅、隔离浏览器和回环流量，运行 sing-box 1.14.7、1.14.9、1.14.10，检查真实选择器、路由和 DNS、切换及重启记忆。工作流不会改写发布资产。界面测试只覆盖脚本弹窗，无法替代本机 GUI 与真实节点的联网验收。

- GUI.for.SingBox 1.29.0 的[配置生成顺序](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/utils/generator.ts#L477-L509)、[原生代理组](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/GroupsController.vue)、[首页的控制器按钮](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/index.vue#L149-L165)、[中文按钮名称](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/lang/locale/zh.ts#L391-L397)和[概览扩展位置](https://github.com/GUI-for-Cores/GUI.for.SingBox/blob/v1.29.0/frontend/src/views/HomeView/components/OverView.vue)。
- sing-box 的[选择器](https://sing-box.sagernet.org/en/docs/configuration/outbound/selector/)和[远程规则集](https://sing-box.sagernet.org/configuration/rule-set/)。
