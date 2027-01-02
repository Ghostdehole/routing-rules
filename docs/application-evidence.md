# 应用主机的分流依据

2027-01-02 复核了原有 33 个应用主机。28 个走代理，5 个走直连，包括 Chatbox 大陆站的两个主机、贵州广电官网及两个移动门户。另有 7 个 NI 软件主机、[85 个网站、应用和资源入口](#网站与工程软件入口)按地区规则绑定，另为[9 个已设平台的主机](#关闭单独平台时的域名规则)补充低优先级的完整名称。[GitHub Actions 存储](github-actions-storage.md)新增 120 个完整主机。

以上增补只匹配完整主机名，作用于路由和 DNS。下文另列按桶域名匹配的 OSS 地域规则。下表的业务用途来自公开资料，方向和分组由本项目确定。接入地域不能证明实际计算位置、CDN 节点或可用性。

[贵州广电](https://www.gzcbn.com/gywm2)披露了在贵州经营的通信业务，[公司公告](https://www.gzcbn.com/newsinfo/6884092.html)也列出省内宽带与移动通信。仅 `www.gzcbn.com` 进入大陆完整主机表，默认命中 `PfDomesticRegion`。其他子域和集团境外业务单独判断。

## 分流样本与实际网页

[公开网页清单](../policies/public-pages.json)记录人工复核用的 HTTPS 地址。在仓库根目录运行 `python -m routing_rules.checks.public_pages` 可离线列出路径和预期方向。CI 校验主机、方向和路径格式，不会从海外批量探活或根据网络超时删除规则。

例如，中信证券的[跨境理财通](https://wealth.citics.com/wm/wmct/index.html)应请求完整路径。[华侨银行集团导航](https://www.ocbc.com/group/gateway)与 iFAST 引用的图片主机要分开检查。若图片发生跳转，还需核对目的地址和实际图片内容。路由测试里的合成子域只用于验证匹配范围。相关官网能打开，不代表原地址已恢复，收到 HTTP 错误页也不能算业务通过。

## 云文件与网络服务

2026-12-30 为 [优先级清单](../policies/precedence.json)增加了 26 个境外主机，为[境内清单](../policies/mainland-services.json)增加了 2 个主机。另用 42 个已有服务验证路由。下面的主机只按完整名称增加分流条件，不改变广告例外、威胁拦截或整个平台的出站。

| 服务 | 方向与核查范围 |
| --- | --- |
| Box | [授权](https://developer.box.com/guides/tooling/postman)用 `account.box.com`。[文件业务](https://developer.box.com/guides/api-calls/allowing-domain-access)用 `api.box.com`、`upload.box.com`、`dl.boxcloud.com` 和 `public.boxcloud.com`。预览检查 `dl2` 到 `dl20` 共 19 个编号主机及[前端组件](https://developer.box.com/guides/embed/ui-elements/installation)的 `cdn01.boxcdn.net`。这 25 个入口先按域名代理，保留企业区及其他 CDN 名称原有判断。 |
| Box 的已有入口 | `app.box.com` 和 `upload.app.box.com` 已按域名代理。开启可选短链接拦截时，前者的上游后缀会同时影响上传。重度严格回放只接受 `short-links` 造成的这两处拒绝。普通预设必须仍能按域名代理。 |
| 书库与同步 | [清墨官网](https://lightink.zhendong.ltd/index.html)披露运营主体及备案，[隐私政策](https://lightink.zhendong.ltd/contract/privacy.html)说明境内存储范围。[公开 Android 发行包](https://github.com/octopusring/Light-Ink/releases/tag/v1.28.0)中有官网及 API 的 HTTPS 地址。据此仅给 `lightink.zhendong.ltd` 和 `api.lightink.zhendong.ltd` 增加直连。静态字符串不能证明其他系统实际使用了该 API。未覆盖同域的其他存储或遥测主机。[坚果云 WebDAV](https://blog.jianguoyun.com/en/what-is-webdav-zotero-file-sync-for-pdf-attachments/)独立回放。 |
| 串流 | [Moonlight iOS](https://github.com/moonlight-stream/moonlight-ios/blob/adb8372cd374f923b32e4070fb4476aedcc2618a/Limelight/Stream/Connection.h)的 `ios.conntest.moonlight-stream.org` 是诊断入口，按域名代理。代理路径的测试无法证明本地端口可从公网访问。另测 [STUN 调用](https://github.com/The-Fried-Fish/VoidLink-previously-moonlight-zwm/blob/db856af65135586110b374e85c60fe37271f49a8/VoidLink/Network/MDNSManager.m)用的 `stun.moonlight-stream.org`，普通配置代理，严格防泄露配置拒绝。不得连带拦截微信音视频。 |
| 共享服务 | [Apple 网络清单](https://support.apple.com/en-us/101555)、[阿里云公共 NTP](https://help.aliyun.com/zh/ecs/user-guide/alibaba-cloud-ntp-server/) 和 [NTP Pool](https://www.ntppool.org/zh/zone/cn)用于 UDP 123 回放。按照 [3GPP TS 23.003](https://www.etsi.org/deliver/etsi_ts/123000_123099/123003/18.07.00_60/ts_123003v180700p.pdf) 生成运营商域名测试 UDP 500、4500，并与 [AT&T](https://www.att.com/support/article/wireless/KM1114459/) 对照。合成名称只测优先级，不能证明当地开通了无线局域网通话。 |

安装包核查只读公开发布资产 `lightink-1.28.0+302-android.apk`，SHA-256 为 `dcb5427bb908082bd0b03d61c6e7c352d55db4f4e0e9570daf45f9ccb199783d`。CI 不下载或运行这个包。[回放样本](../policies/public-services.json)逐行标明来源。厂商网站、条款、定位服务、云盘授权都按各自角色验证。仅有同名、图标、可配置服务器或共享服务不能推出专用域名。严格模式的 `bypass-strict` 可拒绝 `shadowlaunch.com`，日常配置不继承这个动作。

## 如何读分组

[应用主机清单](../policies/app-endpoints.json)为 30 个主机保留原有平台绑定。两个移动官网优先使用独立的直连入口。平台[排定顺序](../routing_rules/core/platforms.py)后，[绑定逻辑](../routing_rules/policy/app_endpoints.py)将 `full:` 条件写入 `default` 组和清单指定的 `selector` 组，保留两者原有顺序。一个主机写入两个组仍只计一次。

- `default` 是常规策略的代理组。`selector` 是排在它前面的细分选项。启用该选项或使用全量桌面模板时，应先命中细分组。表中的“—”表示这一项沿用 `default`，没有单列细分组。
- [核心策略](../routing_rules/policy/routing.py)已将 `PfAppleIntelligence` 提前启用，因此 `cp4.cloudflare.com` 在常规策略中也先命中它。启用相关服务扩展时，另按下文核对扩展分片。
- 表中代理方向对应默认配置下的远程 DNS。手选时要核对首个命中组，才能确认所选平台仍然生效。仅检查最终方向为代理，会漏掉被父组或 `Final` 提前接管的情况。

## OSS 公网双栈入口

[阿里云地域表](https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints)分别列出普通公网、内网和双栈地址。[桶域名格式](https://help.aliyun.com/zh/oss/user-guide/access-oss-via-bucket-domain-name)会在地域端点前加桶名。2026-12-29 核对了两个境外双栈入口，按各自普通公网入口的出站处理。

| 地域 | 已有的普通公网入口 | 新增的地域后缀 |
|---|---|---|
| 香港 | `oss-cn-hongkong.aliyuncs.com` | `cn-hongkong.oss.aliyuncs.com` |
| 法兰克福 | `oss-eu-central-1.aliyuncs.com` | `eu-central-1.oss.aliyuncs.com` |

两条[地域规则](../routing_rules/policy/oss_regions.py)分别匹配端点及其全部子域，覆盖该地域内不同租户的桶。路由和 DNS 默认跟随 `PfAlibabaIntl`，启用 `PfAliyunIntl` 后优先跟随子组。更早的安全拦截继续有效。桌面端单独核对两个端点和两个合成桶，不计入完整主机样本的小计。

该调整不改内网入口、中国内地地域、IP 或 IPv6 开关。[非内地加速](https://help.aliyun.com/zh/oss/user-guide/transfer-acceleration)可以使用自定义域名指向 CNAME 目标，仅凭目标名无法确定客户端请求名。这里不改该选项，也不放行任何桶。

## 阿里云百炼

| 完整主机名 | 公开资料能确认的用途 | `default` | `selector` | 依据 |
| --- | --- | --- | --- | --- |
| `cn-hongkong.dashscope.aliyuncs.com` | 中国香港 DashScope 接入 | `PfAlibabaIntl` | `PfAliyunIntl` | [百炼地域表](https://help.aliyun.com/zh/model-studio/regions) |
| `dashscope-intl.aliyuncs.com` | 新加坡 DashScope 接入 | `PfAlibabaIntl` | `PfAliyunIntl` | [百炼地域表](https://help.aliyun.com/zh/model-studio/regions) |
| `dashscope-us.aliyuncs.com` | 美国弗吉尼亚 DashScope 接入 | `PfAlibabaIntl` | `PfAliyunIntl` | [百炼地域表](https://help.aliyun.com/zh/model-studio/regions) |
| `trial.ap-southeast-1.maas.aliyuncs.com` | 新加坡模型试用 | `PfAlibabaIntl` | `PfAliyunIntl` | [百炼地域表](https://help.aliyun.com/zh/model-studio/regions) |
| `trial.cn-hongkong.maas.aliyuncs.com` | 中国香港模型试用 | `PfAlibabaIntl` | `PfAliyunIntl` | [百炼地域表](https://help.aliyun.com/zh/model-studio/regions) |
| `coding-intl.dashscope.aliyuncs.com` | 新加坡 Coding Plan 编程套餐 | `PfAlibabaIntl` | `PfAliyunIntl` | [套餐接入地址](https://www.alibabacloud.com/help/en/model-studio/base-url) |
| `token-plan.ap-southeast-1.maas.aliyuncs.com` | 新加坡 Token Plan 编程套餐 | `PfAlibabaIntl` | `PfAliyunIntl` | [套餐接入地址](https://www.alibabacloud.com/help/en/model-studio/base-url) |

百炼按接入地域和产品分别列出主机。[北京 DashScope 与北京试用入口](https://help.aliyun.com/zh/model-studio/regions)仍按大陆方向回放。工作空间的公网和 [VPC 私网域名](https://help.aliyun.com/zh/model-studio/access-model-studio-through-privatelink)可共用同一个 `{RegionId}.maas.aliyuncs.com` 后缀。将整个地域、`maas.aliyuncs.com` 或 `aliyuncs.com` 切到代理，会连带匹配其他租户和私网连接。

## 券商、银行与香港公共入口

[公开入口策略](../policies/public-web.json)单独维护入口与依赖。默认匹配在安全过滤之后、品牌和地区汇总之前。域名规则覆盖同一主机的所有 HTTPS 路径，无法区分官网、同主机登录页与交易页。切换直连会让该主机看到本地出口。需要固定登录地区时，请为该组指定适合自己的节点。

| 分组 | 默认方向 | 范围与核对依据 |
| --- | --- | --- |
| `PfCiticsHk` | 直连 | [中信证券香港](https://www.citics.com.hk/)的 `citics.com.hk` 根域及子域。保留中信证券内地站及中信集团其他站点原有边界。 |
| `PfHkFinanceWeb` | 直连 | 仅[中银香港](https://www.bochk.com/)、[招银国际](https://www.cmbi.com.hk/)、[招商永隆](https://www.cmbwinglungbank.com/)、[中信银行国际](https://www.cncbinternational.com/)、[中信建投国际](https://www.csci.hk/)和[汇丰香港](https://www.hsbc.com.hk/)这六个完整主机，以及下列 11 个经逐站复核的银行官网。 |
| `PfHkPublicWeb` | 直连 | [金管局](https://www.hkma.gov.hk/)和[智方便](https://www.iamsmart.gov.hk/)的官网主机。 |
| `PfHkMobileWeb` | 直连 | 仅移动国际与中国移动香港下表所列两个官网入口。保留国际业务接口、测速、私隐政策与其他业务原出口。 |
| `PfFutuWeb` | 沿用默认代理 | [富途香港](https://www.futuhk.com/)官网及页面引用的脚本、图片和样式主机 `static.futunn.com`、`blogimg.futunn.com`、`cdn.futustatic.com`，以及官网请求的 `www.futuhkapp.com`、`www.futunn.com`。资源主机可能被同品牌其他页面共用。未扩大到独立认证、报告接口或 CDN IP。 |
| `PfFinanceWeb` | 沿用默认代理 | [iFAST Global Bank](https://www.ifastgb.com/)官网、图标与页面数据（`static.ifastgb.com`、`communication-app.ifastgb.com`），以及 [MQL5](https://www.mql5.com/)和页面引用的图片、脚本与样式（`c.mql5.com`），另含[渣打全球官网](https://www.sc.com/)、[华侨银行集团导航](https://www.ocbc.com/group/gateway)和 iFAST 页面曾引用的图片主机 `secure.fundsupermart.com`。同一主机承载多个市场，保留代理和远程 DNS。 |

[华侨银行集团](https://www.ocbc.com/group/about-us/international-network)的完整主机 `www.ocbc.com` 只在 `PfFinanceWeb` 中声明。香港站 `www.ocbc.com.hk`、个人和企业网银的其他主机保留原有匹配。iFAST 公开页面的部分图片经 `secure.fundsupermart.com` 跳转到 [FSM Global](https://fsm.global/sg/global-investor) 所在的 `fsm.global`，后者保留原有策略。前一主机也可能承载账户服务。测试时分别核实跳转前后的 TLS、最终内容类型和图片解码结果，不把跳转状态或错误页计为图片加载成功。

[香港金管局的银行联系方式](https://www.hkma.gov.hk/eng/smart-consumers/account-opening/contact-details-of-banks/)用于核对官网身份。另核实了[交银香港](https://www.bankcomm.com.hk/)、[创兴](https://www.chbank.com/)、[集友](https://www.chiyubank.com/)、[花旗香港](https://www.citibank.com.hk/)、[大新](https://www.dahsing.com/)、[富邦香港](https://www.fubonbank.com.hk/)、[东亚](https://www.hkbea.com/)、[工银亚洲](https://www.icbcasia.com/)、[南洋商业银行](https://www.ncb.com.hk/)、[大众银行香港](https://www.publicbank.com.hk/)和[上海商业银行](https://www.shacombank.com.hk/)。两轮线路对照均确认直连可获得有效证书及页面或同站跳转。仅新增列表中的完整主机，独立网银、认证、支付、API 及共享静态资源主机均不随之调整。同一主机下的所有 URL 路径使用相同出站。

回归还覆盖中信香港官网列出的 iTrade 入口 `webtrade.citics.com.hk`，由已有中信香港后缀匹配。测试公开入口和所属分组，不提交登录或交易请求。网站返回 403、字体文件 404、浏览器限制跨源请求时，分别记录，不能据此自动扩大直连或广告例外。

[招商证券国际](https://www.cmschina.com.hk/)与招银国际是不同的机构，前者不随招银国际切换。

用独立选择器选择经验证可用的出口。仓库不携带任何人的节点。访问受阻时同时检查页面跳转、脚本、样式、字体与图片。对照同一 IP 的 TLS 结果，区分解析、链路、证书与网站验证。访问网站根路径返回 403 无法证明实际图片链接也受阻。页面可见也无法证明已登录业务或全部资源可用。

[陆金所官网](https://www.lufax.com/about/aboutus.html)的广告例外仅覆盖完整主机 `www.lufax.com`，脚本主机 `static.lufaxcdn.com` 仍经原有国内域名策略分流，无需广告例外。广告例外无法跳过独立威胁检查。公开观测不触发自动增删，验证在离线语料上完成。

2027 年 1 月 1 日核查[爱奇艺首页](https://www.iqiyi.com/)时，`static-s.iqiyi.com` 的广告命中同时拦截了普通图标。按网页实际引用复核了`/lequ/` 下的三个追剧图标和一张列表背景，均返回 200 和 SVG 图像类型。仅排除这个完整主机的广告命中，继续使用原有国内视频分流。HTTPS 按域名分流无法区分同主机的图片路径，部分推广素材也可能恢复显示。子域、独立广告主机、国际版和威胁情报保持原优先级。

## 中国移动香港与中国移动国际

两个 www 门户优先命中 `PfHkMobileWeb`。这个独立组关闭时才回到下表的国际业务分组。其余两项始终遵循原有分组。

| 完整主机名 | 公开资料能确认的用途 | `default` | `selector` | 依据 |
| --- | --- | --- | --- | --- |
| `omniapi.hk.chinamobile.com` | 中国移动香港发布的本地储值卡指南 | `PfOverseasRegion` | `PfChinamobileIntl` | [储值卡指南（PDF）](https://omniapi.hk.chinamobile.com/upload/images/omni-channel-service-console/preferential/2023-10-17/ORIGINAL_20231017124707_C6gWM5RD_0x0.pdf) |
| `www.hk.chinamobile.com` | 中国移动香港官网及储值卡增值入口 | `PfOverseasRegion` | `PfChinamobileIntl` | [增值教学（PDF）](https://www.hk.chinamobile.com/upload/onlineshop/2025-12-10/Prepaid-Top-Up-Tutorial-SC.pdf) |
| `protocol.verification.hk.chinamobile.com` | 中国移动香港的私隐政策声明页 | `PfOverseasRegion` | `PfChinamobileIntl` | [私隐政策](https://protocol.verification.hk.chinamobile.com/resources/html/traditional/privacy.html) |
| `www.cmi.chinamobile.com` | 中国移动国际发布的公司总部资料 | `PfOverseasRegion` | `PfChinamobileIntl` | [总部资料（PDF）](https://www.cmi.chinamobile.com/pdf/CMIs_headquarters.pdf) |

上述文档分别支持香港和国际业务归属。指南、政策页和总部资料无法证明同名主机上的每个接口都用于充值或认证，也不能用来推断地址归属。因此保留大陆业务的已有分流，不扩到整个 `chinamobile.com`。

## GitHub Copilot

只检查“是否走代理”会漏掉出站选错的问题。例如，给 GitHub、Azure 与 GitHub Copilot 选择不同节点后，部分实时请求可能仍跟随 Azure。依据 [GitHub 官方网络清单](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)，`PfGithubCopilot` 在通用平台前匹配以下精确名称。

| 用途 | 主机 | 本次变化 |
| --- | --- | --- |
| 补全建议 | `copilot-proxy.githubusercontent.com` | 保留 |
| 公开代码比对 | `origin-tracker.githubusercontent.com` | 新增 |
| 用量报告下载 | `copilot-reports.github.com` | 新增 |
| 安全 WebSocket 实时连接 | `production-copilot-host-westus.webpubsub.azure.com` | 保留 |
| 安全 WebSocket 实时连接 | `production-copilot-host-austriaeast.webpubsub.azure.com` | 新增 |
| 安全 WebSocket 实时连接 | `production-copilot-host-centralus-02.webpubsub.azure.com` | 新增 |
| 安全 WebSocket 实时连接 | `production-copilot-host-centralus.webpubsub.azure.com` | 新增 |
| 安全 WebSocket 实时连接 | `production-copilot-host-eastasia.webpubsub.azure.com` | 新增 |
| 安全 WebSocket 实时连接 | `production-copilot-host-westus3.webpubsub.azure.com` | 新增 |
| 安全 WebSocket 实时连接 | `production-copilot-host.webpubsub.azure.com` | 新增 |

这 8 个新增主机共用一份厂商文档。共享租户、其他报告下载后备地址和用户自建域名没有并入。没有扩大广告例外，也没有改变联网地区。选用 `ai-copilot` 时，扩展在通用 GitHub 扩展之前处理。单独启用 `dev-github` 时，路由和 DNS 均按 `PfGithubCopilot` → `dev-github` → `PfGithub` 的顺序匹配。这样 GitHub 的宽后缀不会覆盖手选的 Copilot 出站。

## 登录、云服务、更新和通知

| 完整主机名 | 公开资料能确认的用途 | `default` | `selector` | 依据 |
| --- | --- | --- | --- | --- |
| `open.tapapis.com` | TapTap 海外区登录授权后的账号资料查询 | `PfOverseasRegion` | — | [TapTap OAuth 文档](https://developer.taptap.cn/docs/en/sdk/taptap-login/taptap-oauth/) |
| `cp4.cloudflare.com` | Apple 私有云计算（Private Cloud Compute） | `PfApple` | `PfAppleIntelligence` | [Apple 网络要求](https://support.apple.com/en-us/101555) |
| `clientconfig.microsoftonline-p.net` | Microsoft 365 全球版必需的配置端点，列在第 56 组 | `PfMicrosoft` | — | [Microsoft 365 端点表](https://learn.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges) |
| `login.windows-ppe.net` | Outlook 移动版可选认证端点，列在第 96 组 | `PfMicrosoft` | — | [Microsoft 365 端点表](https://learn.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges) |
| `partnerservices.getmicrosoftkey.com` | Office 移动版可选端点，列在第 114 组 | `PfMicrosoft` | — | [Microsoft 365 端点表](https://learn.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges) |
| `prod-global-autodetect.acompli.net` | Outlook 邮箱账户检测 | `PfMicrosoft` | — | [Office 网络请求表](https://learn.microsoft.com/en-us/microsoft-365/enterprise/network-requests-in-office-2016-for-mac) |
| `api.aadrm.de` | Edge 同步所用的德国租户 Azure 信息保护端点 | `PfAzure` | — | [Edge 端点表](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-security-endpoints) |
| `login.minecrafteduservices.com` | Minecraft Education 登录主机 | `PfXbox` | `PfMojang` | [教育版管理指南](https://edusupport.minecraft.net/hc/en-us/articles/360047118992-FAQ-IT-Admin-Guide) |
| `gitforwindows.org` | Git for Windows 默认更新脚本从 `/latest-tag.txt` 读取版本标签 | `PfOverseasRegion` | — | [固定版本更新脚本](https://github.com/git-for-windows/build-extra/blob/3fb69e9a24b8399075d9cd5086cdbf9e6b0c8a44/git-extra/git-update-git-for-windows) |
| `ntfy.sh` | ntfy 官方公共通知服务 | `PfOverseasRegion` | — | [ntfy 集成说明](https://docs.ntfy.sh/integrations/) |
| `signalcaptchas.org` | Signal 客户端的验证码页面 | `PfDomainsWorld` | `PfSignal` | [iOS](https://github.com/signalapp/Signal-iOS/blob/0ea898eb41ac77a1cb3ed97a394f33645fd06c22/SignalServiceKit/Environment/TSConstants.swift#L190-L191) · [Android](https://github.com/signalapp/Signal-Android/blob/6e825c64f55780806626e746415d22646af3f366/app/build.gradle.kts#L308-L309) · [桌面端](https://github.com/signalapp/Signal-Desktop/blob/1b0f205b9acb6282e16eaaca960da6d01c88fbf5/config/production.json#L10-L11) |

- TapTap 按登录区域区分接口。[大陆入口](https://developer.taptap.cn/docs/sdk/taptap-login/taptap-oauth/) `open.tapapis.cn` 继续直连。海外区只匹配 `open.tapapis.com`，不包含同级日志主机。Apple 的依据也只支持表中指定的 Cloudflare 主机，不能推及其他客户。
- 微软按产品、可选功能和租户区域列出地址。第 114 组仅说明移动版 Office 用途，不能据主机名认定为必需的激活服务。德国租户的规则不覆盖中国租户。Minecraft Education 仅补登录主机，保留发现服务及其他子域各自的匹配结果。
- Git for Windows 的版本查询与后续发行附件下载分开判断。`gitforwindows.org` 不覆盖 GitHub 的下载主机。`ntfy.sh` 也不覆盖其子域或自托管通知服务。
- Signal 三端的配置共同确认了验证码主机。三份记录来自同一项目，只计一个来源。这里只引用主机名和用途，未移植客户端代码。仅匹配 `signalcaptchas.org`，不扩展到子域，也不据此推断消息或通话依赖该主机。

在 `balanced`、`balanced-cn`、`balanced-strict`、`heavy-strict` 四种回放方案中，以下四组共 11 个新增代理主机的路由和 DNS 都应先命中对应扩展的已登记分片。

| 完整主机名 | 扩展 |
| --- | --- |
| [GitHub Copilot 的 8 个新增主机](#github-copilot) | [`ai-copilot`](../policies/extension-services.json) |
| `open.tapapis.com` | [`games-taptap-global`](../policies/extension-games.json) |
| `cp4.cloudflare.com` | [`apple-intelligence`](../policies/extension-services.json) |
| `signalcaptchas.org` | [`im-signal`](../policies/extension-network.json) |

## Chatbox 大陆站

[大陆服务清单](../policies/mainland-services.json)通过[精确主机登记](../routing_rules/mainland/registry.py)单独处理以下两项。二者应先命中 `PfDomesticRegion`，走直连和本地 DNS。

| 完整主机名 | 用途与依据 |
| --- | --- |
| `chatbox.run` | [官方中文指南](https://chatboxai.app/zh/guide/getting-started/choose-provider)指向的[中国站](https://chatbox.run/)。 |
| `download-cdn.chatbox.run` | [中国站更新日志](https://chatbox.run/changelog)列出的下载主机。与[国际站更新日志](https://chatboxai.app/zh/help-center/changelog)中的 `download.chatboxai.app` 分开处理。 |

中国站和国际站的下载链接只能证明分发入口有别。[请求地址池](https://github.com/chatboxai/chatbox/blob/e552f139abf78471aded3b1dfadcffbaed42de83/src/shared/request/chatboxai_pool.ts)还包含 `api.chatbox.run`。[更新检查代码](https://github.com/chatboxai/chatbox/blob/e552f139abf78471aded3b1dfadcffbaed42de83/src/main/app-updater.ts)也会使用多个候选地址。因此不把 `chatbox.run` 写成后缀。公开样本中的五个 API 主机保留 `observe`，不固定方向。国际站、网页版和国际下载入口保留 `proxy` 预期。

## 小组增量和重复选择

`games-taptap-global` 原来只有 `taptap.io` 后缀。增加精确主机 `open.tapapis.com` 后总量翻倍。为保留通用的规模保护，[扩展差异检查](../routing_rules/extensions/reports.py)会核对两版文件的 SHA-256、长度、条数、分片、默认状态和出站选项。只有这一次完整匹配的增量可以通过。后续同规模的其他翻倍仍需重新审核。[回归测试](../tests/security/test_taptap_growth.py)使用实际的客户端序列化器，并检验篡改和逆向变化。

`ai-copilot` 从 5 项增至 13 项，使用同一套增量检查。两项原始遥测仍不进入该扩展，原有 5 项全部保留。见[增量与反例](../tests/security/test_copilot_growth.py)。

`PfSignal` 和 `im-signal` 都包含原有的 8 个后缀和新增的验证码主机。支持同时选择两者的客户端应[检查别名冲突](../tests/test_signal_alias.py)，避免一个选择掩盖另一个。原始 `geosite:signal` 只有前 8 项，仍独立处理。这个关联不增加路由器的可选策略位，也不默认启用扩展。

## NI 软件更新和腾讯会议

[地区规则](../policies/precedence.json)把 NI 的官网、安装与更新入口归入 `PfOverseasRegion`。`ni.com` 和 `www.ni.com` 用于网站和在线服务，`conduit-locator.ni.com`、`conduit.ni.com`、`download.ni.com`、`delta.ni.com` 和 `ftp.ni.com` 用于[包管理和软件更新](https://www.ni.com/en/support/security/configuring-software-and-hardware-firewalls-to-support-national-.html)。只匹配这 7 个完整主机名。机构自己的许可服务器、共享资源和其他子域继续按原规则处理。把应用主机写入明确的分组，可避免校园版等到 IP 判断才决定下载出口。

[路由与 DNS 检查](../policies/route-dns-cases.json)还覆盖[腾讯会议网络指引](https://meeting.tencent.com/support/topic/1929/)列出的境内与海外入口以及[桌面更新源](sources.md)。`route_only` 的样本用于核对方向，不能自动放行广告。企业版的媒体地址表不能替代个人用户的实时线路验证。

## 网站与工程软件入口

有些主机原先只在最后一步走代理。若客户端先查到一个匹配国内地址段的 IP，这个请求可能提前改走直连。原有入口中 54 项、Box 和 Moonlight 的 26 项、香港数字银行和行情资源的 5 项，共 [85 个完整主机](sources.md#在地址判断前匹配的服务入口)，现在先命中 `PfOverseasRegion`。实际出口沿用该组的选择。NI 主机和应用主机另计，已有的 `ntfy.sh` 不重复计入。

2027-01-02 复核了[富融银行](https://www.fusionbank.com/)、[livi bank](https://www.livibank.com/)和[平安数字银行](https://www.pingandb.com/)。[平安原网址](https://www.paob.com.hk/)会跳转，原入口继续按香港地区分流。新站只匹配完整的 `www` 主机。[招商证券国际](https://www.cmschina.com.hk/)首页使用 `services1.aastocks.com` 获取行情，图表来自 `webchart.aastocks.com`。只收录这两个资源主机，其他租户、登录子域和共享 IP 沿用原规则。

复核时分别看 TLS、跳转目标、网页正文和图片。服务端可对脚本返回 403 或验证页，根路径也可能不提供内容。页面可用性证据与离线分流检查分开记录。不会据一次探测自动换区、删除规则或绕过证书校验。

原有入口中的 51 个是[公开检查表](../policies/public-services.json)中的网站或应用接口，另 3 个来自 [Altium 网络要求](https://www.altium.com/documentation/knowledge-base/altium-designer/network-requirements-for-altium-designer-installation-and-update)。下表把涉及的 10 个安装与认证主机放在一起，便于区分新旧客户端。

| 环节 | 完整主机 |
| --- | --- |
| 登录与浏览器授权等待 | `auth.altium.com`、`actionwait.altium.com` |
| 在线安装、包清单与下载 | `install.altium.com`、`installation.altium.com`、`vaultinstallation.api.altium.com`、`vaultinstall.altium.com` |
| 扩展与更新 | `appregistry.api.altium.com`、`prd-v3.altium.com` |
| 旧版注册与安装 | `appregistry.live.altium.com`、`vaultinstallation.live.altium.com` |

补充资料用于说明具体用途。仅在主机名相同的范围内采用，登录后的其他接口、下载跳转、共享 CDN、客户自建服务器和内网传输均分别判断。

- 工程设计与安装　[auth.altium.com、www.altium.com](https://www.altium.com/documentation/knowledge-base/altium-365/altium-365-and-altium-designer-network-requirements)、[live.altium.com](https://www.altium.com/documentation/knowledge-base/altium-designer/reset-change-password)、[www.altium365.com](https://www.altium.com/documentation/altium-365/viewers/standalone-viewer)、[www.opendesign.com](https://www.opendesign.com/guestfiles/oda_file_converter)。
- 运营商与旅行通信　[account.t-mobile.com](https://www.t-mobile.com/privacy-center/privacy-rights-request/self-serve-consumer)、[dito.ph](https://dito.ph/sim-registration)、[mobile.lebara.com](https://www.lebara.co.uk/en/terms-and-conditions.html?country=gb&language=en-GB)、[one.nz](https://one.nz/using-self-service/)、[saily.com](https://saily.com/legal/terms-of-service/)、[www.ctm.net](https://www.ctm.net/static/2023/2/1/da41c638-b09b-4948-8650-5cc8fb1a2745.pdf#page=4)、[www.dito.ph](https://dito.ph/terms-and-conditions)、[www.lebara.com](https://www.lebara.com/partner-info#page=20)、[www.redteago.com](https://www.redteamobile.com/resource/pdf/CompanyProfile.pdf#page=5)、[www.t-mobile.com](https://www.t-mobile.com/apps)。
- 开源软件与网络工具　[gpac.io](https://gpac.io/about/)、[www.realvnc.com](https://www.realvnc.com/en/connect/download/viewer/)。
- 区域产品　[www.gl-inet.com](https://www.gl-inet.com/pages/shipping-policy)。
- 银行与金融服务　[gomoney.global](https://privacy.gomoney.global/)、[www.elebank.com](https://www.elebank.com/en-hk/about-us)、[www.hangseng.com](https://www.hangseng.com/en-hk/home/)、[www.welab.bank](https://www.welab.bank/zh/legal/terms-and-conditions/)。
- 身份核验、邮政与金融工具　[backpack.exchange](https://backpack.exchange/official-links)、[idnow.io](https://idnow.io/solutions/identity-verification/)、[postident.deutschepost.de](https://www.deutschepost.de/dam/jcr%3A47023f13-8912-469a-ab56-a7c5d29f01fc/dp-postident-sst-easyconnect-guide.pdf#page=5)、[www.deutschepost.de](https://www.deutschepost.de/de/p/postident/geschaeftskunden/faq.html)、[www.metatrader5.com](https://www.metatrader5.com/en/trading-platform/web-trading/how-to-connect)、[www.tronlink.org](https://www.tronlink.org/download/privacy.html)。

同一主机可以承载多地区页面，身份核验也可能有独立的服务条款。保留 [国泰航空](https://www.cathaypacific.com/cx/sc_CN/book-a-trip.html)、[杜比](https://www.dolby.com/zh-cn/experience/qq-music/)、[瑞昱](https://www.realtek.com/Sales/ContactUs?cate_id=499&menu_id=851)、[AdsPower 两个站点](https://www.adspower.com/blog/recognize-adspower-official-site-channels)、[Ether.fi 的网站和应用](https://www.ether.fi/legal/terms-of-use)、[九安帮助站](https://doc.juancloud.com/)及[倒数日](https://daysmatter.com/android?lang=zh_hans)的原判断路径。这 9 个主机仍接受误拦与解析一致性检查。只核实到网页用途时，不能推断该软件的所有连接。

## 关闭单独平台时的域名规则

同一主机在桌面和校园版中可能已由单独平台接管。未启用对应平台时，下列 9 个主机仍按明确的域名规则去往海外出口。`PfDomainsWorld` 为这 9 个主机提供精确的备用匹配，排在已有平台和专用扩展之后、地址段判断之前。例如，关闭单独的测速平台后，启用测速扩展的 `balanced`、`balanced-cn`、`balanced-strict` 和 `heavy-strict` 仍会把 `www.speedtest.net` 交给 `speedtest-001`。其余三套通用方案使用 `PfDomainsWorld`。保留当前节点和手选结果。核验时分别关闭、单选及同时打开这些平台，再检查域名解析方向。

- 使用 .app 域名的应用入口（`PfGoogleRegistryTld`）　[api.day.app](https://api.day.app/)、[backpack.app](https://backpack.app/)、[chatboxai.app](https://chatboxai.app/)、[docs.picsew.app](https://docs.picsew.app/legal/privacy/)、[download.chatboxai.app](https://chatboxai.app/zh/help-center/changelog)、[scriptable.app](https://scriptable.app/)、[web.chatboxai.app](https://chatboxai.app/en)。
- 客户支持（`PfAmplitude`）　[gethelp.amplitude.com](https://amplitude.com/msa)。
- 测速入口（`PfSpeedtest`）　[www.speedtest.net](https://github.com/v2fly/domain-list-community/blob/2c22408bf551d648cad456c14499ca7a508e8952/data/ookla-speedtest#L14)。

仅覆盖上面列出的完整主机名。保留 Chatbox 中国站和国内下载的直连、Amplitude 数据采集域的过滤判断及测速服务的单独选择，不改写自建推送地址。

## 怎样复核

[公开服务样本](../policies/public-services.json)只用于离线回归，不生成路由、DNS 规则或广告例外。上述 33 个应用主机均以 `scope: endpoint` 登记。[多方案检查](../routing_rules/checks/public_services.py)要求 30 个代理样本的证据链接与应用清单逐项一致。Chatbox 的两项直连和贵州广电官网均应先命中 `PfDomesticRegion`。每项都要核对路由与 DNS 的首个命中组和方向。`observe` 仍检查意外拒绝和路由与 DNS 的一致性。

[手选回放](../routing_rules/policy/replay.py)分别验证单选和同时选择多个分组时的命中关系。[全量桌面回放](../clients/gui-for-singbox/domain_replay.py)按同批样本检查自动分流，并对 30 个已有平台绑定核对手选组和两个门户的后备组。旧批次中单独出现的 `ntfy.sh` 网站样本不触发整套新检查。

精确分流不授予过滤豁免。遇到冲突应按[扩展保护检查](../routing_rules/extensions/protection.py)核对具体命中和原有保护范围。可对照[清单边界测试](../tests/test_app_endpoints.py)、[分流回放测试](../tests/test_app_replay.py)、[扩展冲突测试](../tests/test_app_extensions.py)和[桌面首命中测试](../clients/gui-for-singbox/test_app_endpoints.py)复核。
