# 软件、跟踪和风险防护

[工信部通报、终端规则和待核项目](miit.md) · [全部可选主机与逐项引用](../policies/optional-controls.json)

## 怎样读安全包与业务重合数

每次构建在 Actions 摘要列出 TIF Mini、Medium 和活跃仿冒各自命中的业务名称数。检查范围包含核心路由中非拒绝、非个人可选组的全部完整域名和后缀根名，按名称去重。关键词、正则、IP 与未列出的子域不计入这张表。三包分别启用，命中时要求路由和 DNS 的第一条决定都来自该包且都拒绝。三包可重合，不能直接相加。Medium 单独测试不代表日常已开启。

`ad-review.json` 里的 `security_overlap` 只核对已有精确例外证据与待审 PRO 名称。新表独立检查业务名称，单列广告复核范围外的命中。每包摘要使用去重命中名称按字典序排列、每行一个且以 LF 结束的 UTF-8 内容计算 SHA-256。重合只提示复核，不能据此判断站点恶意或自动放行。全程离线，不访问这些站点。

## 软件控制

**先选具体链路，再考虑整个网站。** 所有软件控制默认沿用现有规则。产品入口、流量重定向和分发主机分别列出。安装程序中的推广行为不能推导出被安装软件的所有业务都是风险流量。选择 WPS 组件、金山安装组件、看图王入口时也可能影响正常下载或云服务。保留 WPS 主站、微信、支付、Windows Update 和共享 CDN。仅凭域名无法分辨同一主机下的标准下载和推广按钮。浏览器可以另外使用 [uBlock Origin 按钮规则](../templates/download-buttons.ubo.txt)。

## 广告豁免和 B 站

[查阅本次白名单的业务证据、维护项目、论坛和排查方法](allowlist-sources.md)。资料目录与自动更新使用的上游清单分开维护。

国内和海外业务入口分别列在 [ad-guards.json](../policies/ad-guards.json)，由维护者按用途选择，未对用户设备做访问记录采集。地区用于维护清单，不能据此选择出站。每片可容纳 2,048 个主机。存放时优先按记录地区分片，满片后把超出的部分按名称排序放入另一片。两片共用，总量超过 4,096 时拒绝发布，不截断条目。威胁名单只会取消例外，不能腾出名额绕过上限。每个主机必须精确匹配。例外不包含其下级域名、通配符、IP 段或整个共享 CDN。之前的同程静态资源和教育、微信保护继续独立生效。

启用组合、PRO、PRO++ 或秋风时，配套的两份二进制条件只从这些广告判断中排除指定主机，之后继续匹配原有平台、用户节点和 DNS。构建先扣除 TIF Mini 仍会命中的主机，活跃仿冒、显式拦截、严格防绕过和加密 DNS 控制独立判断。主广告包和国内加强包在构建时查冲突，新的父后缀冲突会中止发布。

### 首次命中的规则生效

路由与 DNS 依照同一份有序规则生成。下表列出与广告相关的域名判断，省略独立的 IP 和传输协议规则。设备的微信、校园网和其他既有高优先级服务继续沿用原顺序。

| 先后 | 判断范围 | 生效方式 |
|---|---|---|
| 1 | 微信、国内通话及已有前置规则 | 保留既有直连、代理或协议管控，例外不改变这些选择 |
| 2 | 手动开启的软件拦截 | 先于广告包，手动关闭后继续后面的规则 |
| 3 | 已开启的活跃仿冒、独立威胁与安全包 | 命中仍拦截，广告例外不参与 |
| 4 | 三合一或单选广告包 | 仅在广告命中且未命中精确例外时拦截，三合一中的 TIF Mini 始终有效 |
| 5 | 国内广告增强、基础广告 | 构建时分别处理例外，B 站广告与正常内容按主机区分 |
| 6 | 后续平台、地区与兜底 | 沿用出站选择。未识别域名继续走代理和远程 DNS |

不能将广告例外单独设为 DIRECT 或放在规则首行。CI 会检查顺序、两套投影、手动开关和组合包。若客户端只能读取正向拦截列表，发布时会移除和精确主机重叠的父后缀，补回已确认的采集子域及被合并的 TIF Mini 子域，再逐条核对威胁覆盖。此类客户端无法表达所有未具名子域的差集，具体范围见 `ad-exceptions.json`。

### 域名和证据范围

同一站点的多个业务子域被广告后缀误拦时，可单独审核[广告后缀例外](../policies/ad-suffixes.json)。`domain_suffix` 按完整 DNS 标签匹配。现已覆盖 `iproyal.com` 本身及任意层子域，包括 [官方图片示例](https://iproyal.com/blog/curl-download-file/) 使用的 `cms.iproyal.com` 和首页图片主机 `cdn-apid.iproyal.com`。相似拼写 `notiproyal.com` 和其他域下的 `iproyal.com.example.org` 均不匹配。

构建先从各广告源剔除命中的主域和子域，再去重并合并 TIF Mini，之后生成各客户端的单文件和组合包。这样纯正向格式也能生效。后缀不会写成无条件 DIRECT，也不会在合并后抵消独立的威胁、仿冒或防绕过规则。发布的 `ad-review.json` 包含后缀和各源剔除计数。精确主机仍需使用带条件的模板或已扣除冲突的客户端订阅。

[已审核的静态资源](../policies/asset-evidence.json)保留引用页面、资源主机和 HTML 标签，[服务文档](../policies/essential-endpoints.json)补充认证与下载端点。构建不访问用户浏览历史，不根据网页第三方脚本、论坛回帖或热度榜自动放行。

腾讯会议与 VooV 只采用已核实的企业登录子区，Apple 推送、应用验证和 Windows 更新下载也各自限定子区。Apple 商店图片、拼多多商品图片、电子发烧友图片和 BugSnag 网页只按主机匹配。不会扩大到 `mzstatic.com`、`pinduoduo.com` 或 `bugsnag.com` 全域。BugSnag 的 [三种上报端点](https://docs.bugsnag.com/security/responsible-disclosure/) 不在例外内，同域不同网址路径无法用 DNS 区分。

[服务端点证据表](allowlist-sources.md)说明哪些完整主机名可以跳过广告规则。Creative Cloud 文件、Acrobat Sign NA2、Acrobat AI 授权和 Marketo 回调应继续走 `PfAdobe`。桌面和路由预设同时检查首条命中、出站方向与 DNS。Twilio 视频的 `sdkgw.us1.twilio.com` 用于信令，不影响事件上报主机 `eventgw.twilio.com` 的拦截。

小米国际推送只采纳官方列明的四个服务端 API。沿用平台分流，登记时使用的地理标签不会决定出口。头条授权、搜狗输入法、荣耀内容提交和陌陌公会页面也仅按完整主机名处理。未据此放开广告投放、公共解析或共享静态域名。独立威胁与仿冒规则仍能拒绝同名主机。严格预设另有设备过滤选项，小米、荣耀和头条这五项只允许被对应的 native-xiaomi、native-huawei 或 native-tiktok-extended 拦截，普通广告分片误伤会让检查失败。

Mailchimp 只为 `us14.admin.mailchimp.com` 设置精确广告例外。[服务状态](https://status.mailchimp.com/)列出 US14 管理后台，[受众列表文档](https://mailchimp.com/developer/marketing/api/lists/get)给出对应的后台地址格式。[AdGuard 的兼容性记录](https://github.com/AdguardTeam/AdguardFilters/blob/1e2386d43409556bd10786b25ad3869b4cc7c074/BaseFilter/sections/allowlist.txt#L3981)仅作旁证。其他数据中心和下级主机不继承该例外。TIF Mini 命中该主机或覆盖它的后缀时，构建会剔除这条例外。独立威胁与活跃仿冒仍按原策略拦截。仅支持正向列表的格式无法保留全部隐含子域，差异见 `ad-exceptions.json`。

高校只复用[校园导航证据](../universities/campus-references.json)中逐校查验过的公开官网、图书馆、教务和学习平台主机。认证和 VPN 仍须另有直接证据。没有按院校名猜测域名或放行整个 `edu.cn`。发布时用 `ad-review.json` 的 `guarded` 统计精确条件总量，用 `corrected` 查看各过滤包实际相交的主机，二者有重叠，不能相加。

国内广告加强开关精确处理 [B 站三个主机](../policies/bilibili-ads.json)。`cm.bilibili.com` 承载广告点击，`dataflow.biliapi.com` 和 `apm-misaka.biliapi.net` 用于统计与网络采样。两条遥测规则不计作两种新广告。常规登录、支付、直播、弹幕和媒体 CDN 保持原路径。`data.bilibili.com` 有[用户反馈操作失效记录](https://github.com/uBlockOrigin/uAssets/issues/29273)，不整站封锁。P2P 调度和 STUN 与广告分开处理。

浏览器可按需订阅 [B 站网页过滤器](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/browser/bilibili.ubo.txt)。它用广告卡片和路径选择器补充域名分流，不向 ADG 写入数据。HTTPS 下的同域接口、App 信息流和视频内口播无法仅凭 DNS 区分。网页结构变更可能影响隐藏效果。

选规则时先区分「不想用的产品」与「存在风险的具体地址」。两者都能单独拦截，下载站整站和统计平台尤其容易影响正常功能。任何产品出现在目录中都不表示产品或公司被认定为恶意。

## 从哪里选择

在装有配套独立视图的 LuCI 打开「服务 → 平台出站目录」，选择「软件与安全」。新目录只提供「沿用现有规则」和「拦截」。可以按品牌、产品、用途、域名搜索。每项都能展开查看域名条件，「含子域」包括根域和子域。保存前切到「本次修改」确认范围，恢复时改回「沿用现有规则」。已有 PRO、TIF 和秋风仍然有效，撤销单项不会成为强制放行。

| 系列 | 项数 | 用途与范围 |
| --- | ---: | --- |
| `PfOptQihoo*` | 16 | 分开处理 360 官网、软件、浏览器、驱动、导航、推广、统计和下载主机。保留共享根域。 |
| `PfOptNav*` | 13 | 分开处理 2345 导航、联盟、浏览器、好压、看图、输入法、文件与静态资源。 |
| `PfOptTool*` | 16 | 按产品控制工具、压缩、驱动、应用商店、下载软件等入口。 |
| `PfOptPua*` | 5 | 先小范围处理下载分发、统计、推广素材主机。分发主机也可能服务普通下载。 |
| `PfOptDepot*` | 23 | 独立下载站和厂商下载子站。只有完全不用该站时才考虑整站拦截。 |
| `PfOptStat*` | 19 | 网页统计、会话回放、网页指纹、归因与链接 IP 记录服务。 |
| `PfOptMobile*` | 16 | 移动 SDK、渠道安装、电视与流媒体统计。可能影响深链接。 |
| `PfOptDiag*` | 9 | 系统和应用遥测、异常上报。关闭上报可能影响故障分析。 |
| `PfOptAd*` | 16 | 分平台广告增强。复用已有广告或遥测标记时仅纳入逐条通过约束的精确主机。 |
| `PfOptDesk*` | 11 | 桌面软件和分发主机。推广跳转、壁纸、阅读器、清理工具与下载组件分开选择。 |
| `PfOptStore*` | 17 | 14 个商店应用相关独立站点及安装登记、落地页、搜索跳转。保留 Microsoft Store 公共域名。 |
| `PfOptAddon*` | 6 | 扩展相关搜索、配置和上传主机。共享托管仅按已披露的完整主机名匹配。 |
| `PfOptAlert*` | 1 | [火绒公开通报](https://huorong.cn/document/info/classroom/1888)中的两个历史仿冒下载主机。用于自选防护，不断言当前归属。 |

目录来自[分类和来源](../policies/optional-controls.json)。每次构建还会检查同源、重复项、命名、允许的后缀范围与优先级。所有条目均为正向的额外限制，不能把新规则用作直连例外。宽泛的统计服务可能已命中默认广告包。此类重叠不计作新的独立威胁发现。

**按需加载**。发布后依照 [扩展验证与下载流程](extensions.md) 固定配套核心与扩展版本，再选择需要的项。以下示例只创建本地文件，不会应用到路由器。输出目录必须不存在。

```sh
python3 -m routing_rules.extensions.cli render --core .cache/core --direct .cache/edition/direct \
  --slot PfOptPuaDown=reject --slot PfOptStatBaidu=reject \
  --choose phishing-active=reject --out .cache/selected-security
```

`feeds` 分支的 `security/controls.json` 提供每组各客户端的实际文件路径。二进制编译后，CI 核对路由器包内对象摘要，用两版 sing-box 逐组解码，再同时打开全部软件选择验证每个域名的路由和 DNS。默认不激活这些选择。打开整站与其子站两个选项时，精确链路先于整站；两者都拦截。

## 威胁与隐私分级

各类独立包存放在 `extensions` 分支，分片名和有效期以该版 `index.json` 为准。与平台目录的 168 个可选控制项分开计数。配套 LuCI 的三合一开关仍只控制原组合。

链接 IP 记录选项只使用 [PhishIndex 自有资料](https://github.com/PhishIndex/phishindex-blocklist/tree/1732847ef2434ae4ff283e18cd85f746ca858c37)中 51 个精确主机。该文件由作者手工维护，最后变动于 2026 年 7 月 23 日。固定版本，更新时重新核查，避免把整片免费托管域、短链接平台和第三方混合库都列为恶意。此项不隐藏客户端 IP，也无法阻止其他普通网站记录连接。

| 可选包 | 建议 |
|---|---|
| `balanced-combined` | 保留 PRO、TIF Mini、秋风组合，按域名覆盖关系去重。 |
| `phishing-active` | [PhishDestroy](https://github.com/phishdestroy/destroylist) Primary Content 的精确主机。只读取同次提交的 `dns/content_active.txt` 与 `allow/allowlist.json`，不导入 Community。名单中的排除只作用于该包，绝不生成放行规则。按文件最后变动时间计算，8 小时建议刷新，48 小时后重新生成时剔除。 |
| `threat-mini`、`threat-medium`、`gateway-threat-ipv4` | 按需选择威胁域名强度，恶意 IP 单独开关。保护共享边缘、代理解析、微信及联机端点。动态 IP 有重分配风险。 |
| `fraud`、`badware-hoster`、`popup` | 欺诈、风险托管和弹窗。托管平台可能同时承载正常内容。 |
| `short-links`、`dynamic-hosts`、`betting-mini` | 短链接、动态域名、博彩分别选择。短链接和 DDNS 具有正常用途，可能影响分享、自建服务及远程访问。 |
| `doh-names`、`doh-ip`、`bypass-strict` | 加密解析与旁路管理。严格档可能干扰 VPN 和自建网络，不能代替防火墙。 |
| `global-pro`、`global-pro-plus`、`cn-app-lite`、`native-*` | 广告与设备遥测分级，设备包按实际终端选。 |

[HaGeZi](https://github.com/hagezi/dns-blocklists) 各档和设备包属于同源。安全研究、镜像、上游再聚合、同一个终端反复命中都不能各计一个独立来源。所有时效均以源文件为准。已在内核中加载的静态文件不能自动撤销，渲染时才应用失效策略。新快照不完整、校验不通过或突变时保持上一次有效发布。

### 如何核对不同防护包的重合度

每次构建在扩展的 `coverage.md` 中列出分包与三合一组合的重合范围。`coverage.json` 的 `filter_coverage` 保存逐包统计。只重读本次编译的域名和 IPv4 分片，核对清单摘要与微信独立检查的总条数。报告不会给路由器增加额外规则或下载。

- `outside_reference` 表示基准组合尚未完全覆盖的本包条件数。例如精确主机已经被基准中的父域后缀覆盖时计 0，反过来仅有一个精确主机不能覆盖整个后缀。一条后缀可匹配不止一台主机。
- `exclusive_with_reference` 为真表示不能和原三合一同时选择。需要更高强度时替换对应组件，保留其他组件。短链和动态域名即使增量很大，也应先考虑正常分享与组网需求。
- `union_conditions` 合并同一匹配范围内的重复条件，再消除冗余后缀、精确主机并归并 IPv4 区间。统计包含互斥档位，只用于比较。单独的产品开关和原有业务分流不计入。数值不代表独立威胁、网站数或设备运行条数。

## 哪些可以放行

[网站证据](../policies/cn-web.json)只含公开页面来源、精确主机、用途和资源角色。指向其他网站的普通链接、本机 DNS 超时或下载失败都不能单独证明应放行。不会按解析 IP 或共享 CDN 给整站放行。

- 63 个已知正常入口用于预防误拦，29 个确认的大陆服务主机进入直连补充。广告校验不允许扩大到父域，遇到冲突需要复核。
- 同程首页的 `file`、`js`、`pic3`、`pic4`、`pic5` 五个 `40017.cn` 资源主机按完整主机名优先直连。兄弟域名仍受原过滤约束。后续如有威胁源命中这五项则阻止发布并复核。
- 收录的公开首页及其 HTML 引用只证明当时观察到了链接。外链、预连接提示和实际嵌入的脚本、图片分别记录，不能据此保证交易流程或软件内容安全。

### 仅在指定来源暂缓的条件

2026 年 12 月 16 日至 17 日按普通入口与嵌入资源分别回放候选域名包时，发现以下冲突。它们单独记录在过滤器统计的 `review_held` 和覆盖报告中，不进入直连或放行表。

| 可选包 | 暂缓的条件 | 依据及边界 |
|---|---|---|
| `phishing-active` | 精确主机 `store.steamchina.queniuam.com` | [蒸汽平台](https://store.steamchina.com/)的同一个落地页引用该主机的 7 个样式、10 个脚本和 108 张图片。[登录页](https://store.steamchina.com/login/)也出现其样式资源。共享内容可有路径级风险，域名规则无法仅封单个文件。不据此信任其父域、子域或其他来源。 |
| `badware-hoster` | 后缀 `126.com` | [网易邮箱](https://mail.163.com/)的连接提示引用 `passport.126.com` 和 `scanlogin.mail.126.com`。整后缀会影响邮箱登录。在合并前去除这一条，保留同一来源更具体的子域条件。 |
| `bypass-strict` | 后缀 `iproyal.com` | [IPRoyal 首页](https://iproyal.com/)的两组图片会被同一条整站条件覆盖。仅从 HaGeZi 的 `adblock/doh-vpn-proxy-bypass.txt` 暂缓这条父域条件。后续若上游另列具体子域，仍按独立条件处理。DoH、TIF 和仿冒包不受此项影响。 |

脚本先绑定来源、文件、匹配类型和内容，再进行去重。若其他威胁包独立收录这些主机，仍按该包策略处理。只在原始来源中看到的其他高风险 CDN 维持原判。

## 「高速下载」按钮

域名规则无法区分同一主机的 URL 路径、按钮和安装包内容。需要时可把[独立浏览器规则](../templates/download-buttons.ubo.txt)的内容粘贴到支持程序化元素过滤的 [uBlock Origin 的 My filters](https://github.com/gorhill/uBlock/wiki/Dashboard:-My-filters)，点「应用更改」。也可在发布后使用 `feeds/browser/download-buttons.ubo.txt`。撤销时删除对应两条再应用。

这组过滤限于列出的 12 个站点或子站，按[按钮文字](https://github.com/gorhill/uBlock/wiki/Procedural-cosmetic-filters)或输入按钮的值隐藏。图片、画布、非标准文案、自动跳转和内嵌安装器可能不适用。**没有自动点击、重写地址或下载文件**。浏览器规则不能放进 ADG 的 DNS 过滤列表。

## 安全软件和事件核对

[公开来源审计](../sources/security-audit.json)记录了 Talos、Volexity、ESET、Microsoft、HaGeZi NRD 和 NoCoin 的文件版本、许可指针和汇总统计。仅用可核实的主机名做离线比对。历史指标、已过期事件、广泛使用的共享 IP、新注册高熵域名和单独文件哈希保留在审计层。报告中重合的条目不得重复加权。未抓取终端私有病毒库或上传浏览记录。来源的发布日期和样本覆盖范围随快照变化。

如需核对本地厂商告警，手工整理 UTF-8 CSV 放在被 Git 忽略的 `local-events/` 下。仅支持以下三列，避免填写用户名、私有主机名、路径、完整 URL 或任何令牌。国际域名使用 ASCII 形式。无需关闭终端防护，更不需要重访告警网站。

```csv
厂商,域名,类别
火绒,example.org,恶意网址拦截
```

```sh
python3 -m routing_rules.security.security_events local-events/events.csv
```

脚本只读取指定 CSV，在本机输出合并后的复核建议。重复记录、厂商别名不会变成独立证据；没有自动放行、封禁或公开上传。不接受原始厂商数据库。域名过滤覆盖不了漏洞修复、文件扫描、证书校验、进程防护和登录安全，请保留终端安全防护。

## 本地告警与发布名单交叉核对

已备妥[通过验证的扩展目录](extensions.md)时，可以同时检查所有域名过滤包。请从经核验的发行清单取出对应 `index.json` 的 SHA-256，保存在环境变量 `INDEX_SHA256`。只在电脑运行，使用本地绝对路径或当前目录下的路径。无需在路由器下载额外文件。

```sh
python3 -m routing_rules.security.security_events local-events/events.csv \
  --compare .cache/edition/direct --index-sha256 "$INDEX_SHA256"
```

程序不做 DNS 查询或在线信誉查询。它核对索引、每片 JSON 的 SHA-256 和条件数量，分别匹配精确主机与带子域的条件。缺文件、索引不匹配或分片损坏时中止，避免把未能核查误读为没有命中。

- `candidate_filters` 表示本地快照中包含该主机的包。三合一与组成部分会重复，同一包族只表示一次信号。此结果不能说明设备已启用该包。
- `stale_filters` 记录按上游文件时间失效或时钟异常的命中。`time_warnings` 还会标出到期前需要刷新的条目。
- `reviewed_web_host` 标记这份源码中已有的精确网站保护，供核对误杀。若与威胁源冲突应复审。脚本不更改分流。
- 只给主机名时跳过 IP 包，不为补地址而访问告警网址。输出仍含输入的主机名，应留在本地。

## 其他来源的处理

| 来源 | 本轮处理和原因 |
|---|---|
| [火绒公开仿冒软件分析](https://huorong.cn/document/tech/vir_report/2067)、[冒用品牌通报](https://huorong.cn/document/info/classroom/1958) | 用于区分假站、正常托管与被替换的文件。文件伪装和静默捆绑仍需终端检测。 |
| [Microsoft Defender SmartScreen](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-smartscreen)、[微步在线](https://passport.threatbook.cn/agreement) | 按产品和服务的使用界面处理，不抓取产品私有数据。可通过上述脱敏 CSV 在本地核对。 |
| [Google Safe Browsing](https://developers.google.com/safe-browsing/terms)、[VirusTotal](https://docs.virustotal.com/reference/public-vs-premium-api)、[OpenPhish](https://openphish.com/terms.html) | 服务、配额和再使用条款各异。本仓库不调用这些 API，不提交用户网址或重新发布查询结果。 |
| [abuse.ch](https://abuse.ch/terms-of-use/)、[Feodo Tracker](https://feodotracker.abuse.ch/faq/) | 各项目分开评估。URLhaus 和 ThreatFox 不直接重发。Feodo 的 FAQ 记录其数据集已空，不用失效或激进版本填充。 |
| [DNSBunker 的说明](https://github.com/DNSBunker/CTI/blob/d158811c8e3eb31d32a2c32f91a42273a217e1c7/README.md)与[同一版本许可](https://github.com/DNSBunker/CTI/blob/d158811c8e3eb31d32a2c32f91a42273a217e1c7/LICENSE.md) | README 标为 CC0，许可文件对名单和数据写明 GPL-3.0-or-later。待澄清后再评估，不导入。 |
| [Phishing.Database 的当日分片](https://github.com/Phishing-Database/Phishing.Database/tree/bafa969a5db5980e2b920b3fa07f4a7344554761/phishing-domains-ACTIVE-today) | 2026-12-16 核对的 `phishing-domains-ACTIVE-today1.txt` 只有一个换行符。仅说明此分片不能作为新鲜来源，不外推至整个项目。 |
| [PhishIndex 数据来源](https://github.com/PhishIndex/phishindex-blocklist/tree/1732847ef2434ae4ff283e18cd85f746ca858c37) | 自有手工 IP 记录服务名单单独核对。混合恶意域名表引用 Destroylist 等其他项目，不作为第二份独立证据。 |
