# 来源、用途与核验方法

[返回首页](../README.md) · [域名与地址](#网络与平台) · [服务证据](#校园政务和日常服务) · [广告与安全](#广告与安全) · [公开白名单](#公开白名单) · [调查范围](#调查与许可)

想查某条规则为什么出现，先看它属于哪一组，再查对应的原始记录。需要复现某一天的结果时，先从[发布清单](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json)确定同一版的文件和提交。这里列的是资料入口，具体输入以对应版本的记录为准。

| 问题 | 可以查到什么 |
| --- | --- |
| 这版实际用了哪些文件 | [核心清单](https://github.com/Ghostdehole/routing-rules/releases/latest/download/manifest.json)中的 `sources` 提供 URL、大小和 SHA-256。[客户端输入](https://github.com/Ghostdehole/routing-rules/releases/latest/download/provenance.json)记录派生文件与源版本。 |
| 这条规则属于哪个服务 | [场景来源](https://github.com/Ghostdehole/routing-rules/releases/latest/download/scenario-sources.json)、[分组目录](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/catalog.json)与[地址证据](https://github.com/Ghostdehole/routing-rules/releases/latest/download/platform-coverage.json)记录分组、来源及共享 IP 限制。 |
| 哪些数据真正进了扩展包 | [分包定义](../sources/extensions.json)标注上游、文件和授权。[当期扩展索引](https://github.com/Ghostdehole/routing-rules/releases/latest/download/extensions-index.json)标注版本、分片和校验值。 |
| 哪些上游本轮访问失败 | [白名单获取状态](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/allowlists.json)、[工信部记录](https://github.com/Ghostdehole/routing-rules/tree/feeds/security/miit)和[构建记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)可区分新下载、沿用快照、归档和待复核。 |

## 网络与平台

[石头科技的 11 个品牌后缀](https://github.com/v2fly/domain-list-community/blob/1562aa1665db6f69a959bbe9b737bc3999f4fea0/data/roborock#L1-L11)中，两个 `.cn` 后缀有国内标注。[中国站与商城说明](https://files.roborock.com/iot/doc/85409c7a9dfa48eaae22c1cf10c36f64.html)列出 `cn.roborock.com` 和 `mall.roborock.com`。[国内加速清单](https://github.com/felixonmars/dnsmasq-china-list/blob/cec9ce1eb38bc8feced1282cf494a82e4e8b1e5f/accelerated-domains.china.conf#L74123-L74150)与前一批国内规则均收录 `roborock.com` 和 `rockrobo.com`。这四个后缀保持直连，其他七个保留品牌默认出口。历史产物仅用于核对旧方向，不作独立投票。

[OSS 地域表](https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints)与[桶域名格式](https://help.aliyun.com/zh/oss/user-guide/access-oss-via-bucket-domain-name)用于核对[香港、法兰克福双栈入口](application-evidence.md#oss-公网双栈入口)。两页均由阿里云发布，按同一来源计算。只采用对应的公网地域标识和命名规则。

[GitHub Copilot 网络清单](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)提供实时 WebSocket、公开代码比对和用量报告的完整主机名。它和 GitHub Meta 均来自 GitHub，不作两份独立来源计票。

[应用服务核验表](application-evidence.md)列出 33 个应用主机的公开出处。其中 [30 个主机](../policies/app-endpoints.json)绑定到已有平台，两个移动官网优先采用[独立网站策略](../policies/public-web.json)，[3 个国内主机](../policies/mainland-services.json)直连。另有 7 个 NI 主机按[地区规则](../policies/precedence.json)绑定到海外业务组。[回放样本](../policies/public-services.json)不会自动改变路由或授予广告例外。

Signal 的 [iOS](https://github.com/signalapp/Signal-iOS/blob/0ea898eb41ac77a1cb3ed97a394f33645fd06c22/SignalServiceKit/Environment/TSConstants.swift#L190-L191)、[Android](https://github.com/signalapp/Signal-Android/blob/6e825c64f55780806626e746415d22646af3f366/app/build.gradle.kts#L308-L309) 和[桌面端](https://github.com/signalapp/Signal-Desktop/blob/1b0f205b9acb6282e16eaaca960da6d01c88fbf5/config/production.json#L10-L11)配置都列出验证码主机 `signalcaptchas.org`。三端同源，只引用这一事实，不移植代码或重复计票。常规默认组为 `PfDomainsWorld`，手选组为 `PfSignal`，[消息服务扩展](../policies/extension-network.json)为 `im-signal`。三处均只匹配该完整主机。

| 来源 | 实际用途与边界 |
| --- | --- |
| [Loyalsoldier/v2ray-rules-dat](https://github.com/Loyalsoldier/v2ray-rules-dat) | 直接输入。按正式发布校验并原样保留 `geosite.dat`，只在下游转换各客户端需要的格式。 |
| [V2Fly/domain-list-community](https://github.com/v2fly/domain-list-community) | 直接读取标签、属性和平台分类。扩展包另记录实际使用的社区标签。 |
| [Loyalsoldier/domain-list-custom](https://github.com/Loyalsoldier/domain-list-custom) · [GFWList](https://github.com/gfwlist/gfwlist) | 间接来源。随 GeoSite 上游进入，不能再作为独立佐证计票。 |
| [felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list) | 大陆主表、Apple 和 Google 中国服务候选。新增直连需对照[独立域名证据](../domains/independent-evidence.json)。 |
| [Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip) · [gaoyifan/china-operator-ip](https://github.com/gaoyifan/china-operator-ip) | 使用大陆已宣告地址、私有地址及独立的 Tor 资料。禁止将 `CN-WITHOUT-BGP` 扩入大陆直连。 |
| [APNIC 分配记录](https://ftp.apnic.net/stats/apnic/delegated-apnic-latest) · [DB-IP Country Lite](https://db-ip.com/db/download/ip-to-country-lite) | APNIC 分配与运营商 BGP 求交后补缺。DB-IP 提供全球国家及地区数据，扣除大陆路由重叠部分，IPv4 与 IPv6 分开处理。 |
| [Misaka chnroutes2](https://github.com/misakaio/chnroutes2) | 仅生成可选的大陆 IPv4 交集。两个授权说明和修改范围见[交集记录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/cn-bgp-provenance.json)。 |
| [SagerNet/sing-geosite](https://github.com/SagerNet/sing-geosite) · [SagerNet/sing-geoip](https://github.com/SagerNet/sing-geoip) | 记录官方二进制索引，核对文件和对象摘要。保留[核验记录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/sagernet-provenance.json)。平台 SRS 由本仓库按统一来源生成或复用。 |
| [IANA IPv4](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xml) · [IANA IPv6](https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xml) | 记录特殊用途地址的协议语义，不推断地理归属。[原始数据记录](https://github.com/Ghostdehole/routing-rules/releases/latest/download/iana-provenance.json) |
| [ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks) · [GitHub Meta](https://api.github.com/meta) · [GitLab.com 文档](https://docs.gitlab.com/user/gitlab_com/) | 自治系统前缀辅助核验平台归属。GitHub 官方 Web、API 和 Git 范围与 AS36459 交叉核对。另用同批 `github-meta.json` 的 `domains.actions` 核对 [Actions 存储主机](github-actions-storage.md)。`PfGithub` 与可选的 `dev-github` 共用同一份清单，在原有 20 个之外另补 120 个完整主机，不扩大 Azure 后缀或地址段。GitLab 官方资料保留[来向和去向](https://github.com/Ghostdehole/routing-rules/releases/latest/download/gitlab-provenance.json)，不能把出站地址当作用户访问地址。 |
| [Google 服务地址](https://www.gstatic.com/ipranges/goog.json) · [Google Cloud](https://www.gstatic.com/ipranges/cloud.json) · [Telegram 官方 CIDR](https://core.telegram.org/resources/cidr.txt) | Google 服务组扣除云租户范围。Telegram 使用官方公布的专用前缀。 |
| [AWS](https://ip-ranges.amazonaws.com/ip-ranges.json) · [Fastly](https://api.fastly.com/public-ip-list) · [Cloudflare](https://www.cloudflare.com/ips/) [IPv4](https://www.cloudflare.com/ips-v4) / [IPv6](https://www.cloudflare.com/ips-v6) | 区分 CDN、服务商和共享基础设施。不能把共享边缘地址当作某个网站的独占地址。 |

## 在地址判断前匹配的服务入口

另有 [9 个单独平台关闭时仍需按域名识别的入口](application-evidence.md#关闭单独平台时的域名规则)。它们在 `PfDomainsWorld` 中保留已有的平台优先级。

[优先级清单](../policies/precedence.json)中以 `entry-` 开头的记录只绑定完整主机名。下表的 85 个入口沿用代理方向，统一先匹配已有的 `PfOverseasRegion`。规则不指定具体节点，实际出口由该组的设置决定。表中链接用来确认站点或接口用途，分流方向由本项目决定。华侨银行集团网站和 iFAST 的图片入口由[海外金融网站入口](application-evidence.md#券商银行与香港公共入口)管理。另见[分流边界与补充依据](application-evidence.md#网站与工程软件入口)。

| 类别 | 主机数 | 网站或网络要求 |
| --- | ---: | --- |
| Box 授权、文件传输与预览 | 25 | [授权地址](https://developer.box.com/guides/tooling/postman)、[文件与预览域名表](https://developer.box.com/guides/api-calls/allowing-domain-access)、[预览组件](https://developer.box.com/guides/embed/ui-elements/installation) |
| Moonlight iOS 诊断 | 1 | [上游连接测试主机](https://github.com/moonlight-stream/moonlight-ios/blob/adb8372cd374f923b32e4070fb4476aedcc2618a/Limelight/Stream/Connection.h) |
| 工程设计与安装 | 14 | [Altium 安装、更新与验证](https://www.altium.com/documentation/knowledge-base/altium-designer/network-requirements-for-altium-designer-installation-and-update)、[live.altium.com](https://live.altium.com/)、[www.altium.com](https://www.altium.com/)、[www.altium365.com](https://www.altium365.com/)、[www.opendesign.com](https://www.opendesign.com/) |
| 工具和安装程序 | 8 | [7-zip.org](https://7-zip.org/download.html)、[bitsum.com](https://bitsum.com/)、[www.7-zip.org](https://www.7-zip.org/download.html)、[www.bluetoothgoodies.com](https://www.bluetoothgoodies.com/)、[www.hibitsoft.ir](https://www.hibitsoft.ir/)、[www.rarlab.com](https://www.rarlab.com/download.htm)、[www.voidtools.com](https://www.voidtools.com/)、[www.win-rar.com](https://www.win-rar.com/start.html) |
| 运营商与旅行通信 | 10 | [account.t-mobile.com](https://account.t-mobile.com/)、[dito.ph](https://dito.ph/)、[mobile.lebara.com](https://mobile.lebara.com/)、[one.nz](https://one.nz/)、[saily.com](https://saily.com/)、[www.ctm.net](https://www.ctm.net/)、[www.dito.ph](https://www.dito.ph/)、[www.lebara.com](https://www.lebara.com/)、[www.redteago.com](https://www.redteago.com/)、[www.t-mobile.com](https://www.t-mobile.com/) |
| 软件、网络工具与游戏 | 5 | [gpac.io](https://gpac.io/)、[localsend.org](https://localsend.org/)、[moonlight-stream.org](https://moonlight-stream.org/)、[sybogames.com](https://sybogames.com/)、[www.realvnc.com](https://www.realvnc.com/) |
| 区域产品 | 2 | [www.awesun.com](https://www.awesun.com/)、[www.gl-inet.com](https://www.gl-inet.com/) |
| 银行与金融服务 | 7 | [bank.za.group](https://bank.za.group/)、[gomoney.global](https://gomoney.global/)、[mox.com](https://mox.com/)、[neverless.com](https://neverless.com/)、[www.elebank.com](https://www.elebank.com/)、[www.hangseng.com](https://www.hangseng.com/)、[www.welab.bank](https://www.welab.bank/) |
| 身份核验、邮政与金融工具 | 8 | [backpack.exchange](https://backpack.exchange/)、[idnow.io](https://idnow.io/)、[postident.deutschepost.de](https://postident.deutschepost.de/)、[www.deutschepost.de](https://www.deutschepost.de/)、[www.identity.tm](https://www.identity.tm/)、[www.metatrader5.com](https://www.metatrader5.com/)、[www.tronlink.org](https://www.tronlink.org/)、[www.webid-solutions.de](https://www.webid-solutions.de/) |
| 香港数字银行 | 3 | [富融银行](https://www.fusionbank.com/)、[livi bank](https://www.livibank.com/)、[平安数字银行](https://www.pingandb.com/)（[原入口](https://www.paob.com.hk/)跳转到新主机） |
| 证券行情与图表 | 2 | [招商证券国际首页](https://www.cmschina.com.hk/)引用的 `services1.aastocks.com` 行情接口和 `webchart.aastocks.com` 图表 |

[公开服务回归表](../policies/public-services.json)逐项标注依据。资源类样本可追溯到页面，例如[中信证券香港](https://www.citics.com.hk/)的行情组件、[任天堂](https://www.nintendo.com/us/)的素材和 [IPRoyal](https://iproyal.com/) 的图片。样本仅供验证，不能自动生成广告例外。

## 校园、政务和日常服务

### 分地区服务的判定

这些记录只使用公开的服务归属和域名事实。固定策略由人工复查，按主机名核验出站和 DNS，不把解析得到的共享 IP 写进直连，也不把新增的分流样本自动加入广告白名单。

| 服务 | 判定与依据 |
|---|---|
| NI 软件与驱动 | [官网与下载入口](https://www.ni.com/en/support/downloads/software-products/download.package-manager.html)及[网络要求](https://www.ni.com/en/support/security/configuring-software-and-hardware-firewalls-to-support-national-.html)。只匹配官网和包管理、更新服务的 7 个完整主机名，走海外业务组。机构自建的批量许可证服务、共享图片域和地址段不继承该选择。下载用的 `ftp.ni.com` 仍按主机名匹配，没有新增端口规则。 |
| 腾讯会议 | [网络指引](https://meeting.tencent.com/support/topic/1929/)用于回放登录、信令、媒体、更新和备用主机。境内入口保留直连，微信授权保留原有保护。共享下载域只检查方向，个人用户不套用企业媒体 IP 表。 |
| 桌面更新 | [PowerToys 扩展目录](https://github.com/microsoft/PowerToys/blob/3f1f71a756d6d266ae296989dc00d2208ab79870/src/modules/cmdpal/Microsoft.CmdPal.Common/ExtensionGallery/Services/ExtensionGalleryService.cs#L14-L17)、[Notepad++ 更新](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/066c93ac06e2f8d59c5e5f442e60d8306b603163/PowerEditor/src/resource.h#L28-L33)、[安装包下载来源](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/066c93ac06e2f8d59c5e5f442e60d8306b603163/PowerEditor/src/resource.h#L33-L34)、[qBittorrent 双更新源](https://github.com/qbittorrent/qBittorrent/blob/63f379494f2a95a49a977b235e5f48f06e883877/src/gui/programupdater.cpp#L70-L90)及[搜索插件更新](https://github.com/qbittorrent/qBittorrent/blob/63f379494f2a95a49a977b235e5f48f06e883877/src/base/search/searchpluginmanager.cpp#L90-L93)用于回放。没有据此把 `aka.ms` 或 GitHub 共享站点绑定到单一软件。 |
| VooV Meeting | [腾讯会议网络指引](https://meeting.tencent.com/support/topic/1929/)将 `*.voovmeeting.com` 列为海外版专用域，并单列根域。保留境内会议入口和其他腾讯业务的原有选择。 |
| AlipayHK | [香港钱包网站条款](https://www.alipayhk.com/zh/terms-and-conditions/)明确网站的服务地区。只覆盖 `alipayhk.com` 和 `www.alipayhk.com`，保留内地支付宝的分流。 |
| ByteSIM | [服务条款](https://bytesim.com/pages/terms-of-use)、[品牌介绍](https://bytesim.com/zh-hans-cn/blogs/esim/what-is-bytesim)和[联系方式](https://bytesim.com/zh-hans-cn/pages/contact-us)指向同一国际旅行服务，仅核对主站及 www 入口。 |
| IPRoyal 网站与图片 | [运营方条款](https://iproyal.com/terms-of-service/)和 [www 入口](https://www.iproyal.com/)确认归属。[官方文档](https://iproyal.com/blog/curl-download-file/)列出 [CMS 图片](https://cms.iproyal.com/uploads/IPR_Web_Preview_2845a84108.jpg)，[首页](https://iproyal.com/)还引用[地区图标](https://cdn-apid.iproyal.com/assets/flags/us.svg)。这四个精确主机优先于 IP 兜底。 |
| IPRoyal 服务入口 | 同一首页链接[文档](https://docs.iproyal.com/)、[帮助](https://help.iproyal.com/)、[服务状态](https://status.iproyal.com/)、[信任中心](https://trust.iproyal.com/)与[控制台](https://dashboard.iproyal.com/)。这些第一方链接用于判断主机归属，不能证明账号服务可用。九个主机按完整名称分流，广告例外按域名后缀生效。其他子域继续按各自的路由规则处理。 |
| 考试与教学 | [百分智考试服务云平台](https://www.bfzks.com/)标注江西金太阳教育研究有限公司，见[教学平台对照](https://aimarking.five-plus-one.com/platforms/)。 |
| 社区与工具 | [蓝狐社区](https://www.bluefoxforum.com/app/)与[应用商店](https://apps.apple.com/cn/app/id6748054611)标注相同的深圳运营主体。[鲸鱼 AI 助手](https://www.aiwhaler.com/)与[运营方](https://www.queke.top/)互相核对。[数码荔枝](https://www.lizhi.io/cn)的运营主体说明与 [dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)的归类一致。 |
| 数字教育 | [桂师云平台](https://www.guishiyun.com/)所用域名与[主体备案记录](https://www.beiancx.com/guishiyun.com.html)一致。[广西师范大学对出版社的报道](https://news.gxnu.edu.cn/2026/1116/c1330a353507/page.htm)确认平台归属。仅纳入已验证的 www 主机。 |
| 国内 AI | [边界 AI 门户](https://www.yyai8.com/)跳转到[主站](https://yyai8.com/)，网站运营方与[应用商店的开发者信息](https://apps.apple.com/cn/app/id6742443580)吻合。两个公开入口均按完整主机名匹配。 |
| 硬件工具 | [白眼开发者主页](https://epcdiy.org/)有境内备案信息，[工具介绍](https://www.mefcl.com/baiyan.html)指向同一站点。只收录主页，其他接口单独核查。 |
| 系统工具 | [Edgeless 项目](https://github.com/EdgelessPE)和[官方日志](https://wiki.edgeless.top/v2/global/log.html)提供项目与境内域名的依据。分别核查[官网](https://home.edgeless.top/)、[下载站](https://down.edgeless.top/)和[网页文件站](https://zfile.edgeless.top/)。同一团队的材料只算一个来源。 |

[境内入口](../policies/mainland-services.json)只匹配完整主机。[海外入口](../policies/precedence.json)使用已有的海外业务出口，优先于宽泛的国内集合。域名归属不保证某项业务可用，金融等服务仍需遵守运营方的适用地区与账户要求。[小米社区例外](allowlist-sources.md)只影响广告判定。

### 机构目录与基础服务

| 来源 | 用途 |
| --- | --- |
| [教育部高校名单](https://hudong.moe.gov.cn/jyb_xxgk/s5743/s5744/202606/t20260618_1441074.html) · [名册来源与快照](../universities/roster-source.json) | 确定学校标识码、名称和范围。名单收录与七项服务是否核实分开统计。 |
| [教育部直属院校](https://hudong.moe.gov.cn/jyb_zzjg/moe_347/) · [省级目录](../universities/provincial-websites.json) · [教育部门与高校目录](../universities/reviewed-directories.json) | 具名官网精确主机的一手依据，保留日期和证据。 |
| [高校主页候选](https://huggingface.co/datasets/XUEHANGAI/GlobalUniversityHomePages) · [ROR](https://ror.org/) · [中国高校之窗](https://www.gx211.cn/gxmd/gx-bj.html) · [河南省阳光高考平台](https://www.gaokao.haedu.cn/) · [Wikidata](https://www.wikidata.org/wiki/Property:P10472) | 以校名、标识码、主机名交叉确认。[候选](../universities/homepage-leads.json)、[ROR 记录](../universities/ror-websites.json)和[补充核验](../universities/website-crosschecks.json)区分待核实项与实际采用项。 |
| [高校公开导航](../universities/campus-references.json) · [北大图书馆等目录](../universities/public-directories.json) · [逐校依据](../universities/evidence.json) | 认证、教务、图书馆、VPN、校园地址和学习服务各自留证。学校共用的 CDN 和运营商地址不能推断为校属网段。 |
| [CARSI 成员](https://www.carsi.edu.cn/IdPlist.html) · [成员记录](../universities/federation.json) | 仅记录成员和日期，不据此将认证或 VPN 列为已核实。[逐校核验标准](../universities/README.md) |
| [国家政务服务平台](https://gjzwfw.www.gov.cn/) · [国务院](https://www.gov.cn/) · [部门与地区窗口](../government/windows.json) | 政务直连只收录有明确导航证据的主机。[政务服务](../government/services.json)、[城市](../government/cities.json)、[行业机构](../government/industry.json)各自留有来源。[待核线索](../government/hypotheses.json)单独记录。 |
| [国内服务](../policies/mainland-services.json) · [网站样本](../policies/cn-web.json) · [教育](../policies/education.json) · [微信](../policies/wechat.json) | 人工复核的国内服务和直连保护，按[优先级](../policies/precedence.json)和[路由与 DNS 样本](../policies/route-dns-cases.json)检查实际命中方向。 |
| [平台与子服务](../policies/subservices.json) · [平台扩展](../policies/extension-services.json) · [游戏](../policies/extension-games.json) · [网络](../policies/extension-network.json) | 记录官方服务范围、应用归属与子服务选择。结合[组网和协议](../policies/network.json)、[可选出站](../policies/extension-slots.json)和[场景回归](../policies/scenarios.json)核对先后关系。 |

## 广告与安全

| 来源 | 用途 |
| --- | --- |
| [GeoSite](https://github.com/Loyalsoldier/v2ray-rules-dat) · [HaGeZi](https://github.com/hagezi/dns-blocklists) | [基础广告](../policies/ads.json)要求 `category-ads-all` 与 Multi LIGHT 相交。PRO、PRO++、TIF、设备遥测、绕过防护等按[具体文件](../sources/extensions.json)分包。 |
| [anti-AD](https://github.com/privacy-protection-tools/anti-AD) · [秋风 AWAvenue](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) | anti-AD 用于额外的国内广告交叉核对。秋风选用可在 DNS 层表达的部分，两者独立于基础广告。 |
| [PhishDestroy](https://github.com/phishdestroy/destroylist) · [PhishIndex](https://github.com/PhishIndex/phishindex-blocklist) | 前者只取活跃内容主机，减去同版例外与保护项并检查有效期。后者仅用于可选的 IP 记录器精确主机，两个包作用范围不同。 |
| [工信部用户权益](https://wap.miit.gov.cn/jgsj/xgj/APPqhyhqyzxzzxd/tzgg/index.html) · [反诈通报](https://www.miit.gov.cn/gyhxxhb/jgsj/wlaqglj/ffzldxwlzpy1/index.html) | [逐批记录](../sources/miit/reviewed.json)含文章、附件与摘要，另列[差异](../sources/miit/discrepancies.json)。风险记录与网络封锁分开，[终端规则](miit.md)需要额外证据。 |
| [火绒安全技术报告](https://www.huorong.cn/document/tech/vir_report/1858) · [软件与下载站逐项依据](../policies/optional-controls.json) | 复核推广、下载器、跟踪与产品主站的边界。新闻、用户反馈或上榜记录本身不足以封禁整个品牌。 |
| [Cisco Talos](https://github.com/Cisco-Talos/IOCs) · [Volexity](https://github.com/volexity/threat-intel) · [Microsoft](https://github.com/microsoft/mstic) · [ESET](https://github.com/eset/malware-ioc) · [HaGeZi NRD](https://github.com/hagezi/nrd) · [NoCoin](https://github.com/hoshsadiq/adblock-nocoin-list) | [安全来源审计](../sources/security-audit.json)逐项区分佐证、过期、历史与背景资料。不会把历史样本整表转成拦截规则。 |
| [厂商文档](../policies/essential-endpoints.json) · [网页静态资源](../policies/asset-evidence.json) · [搜索与视频](../policies/search-services.json) · [B 站专项](../policies/bilibili-ads.json) | 核对登录、支付、搜索、图片和媒体接口。[网络层边界](search-ads.md)解释为什么同页的广告卡片可能依旧显示。 |
| [精确主机](../policies/ad-guards.json) · [后缀例外](../policies/ad-suffixes.json) · [最终复核报告](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/ad-review.json) | 只修正广告误判。保留用户选择和正常的路由、DNS 方向，不能覆盖已确认的威胁或仿冒拦截。 |

## 公开白名单

这些项目提供**误拦线索**。表中的文件数仅统计已复核的输入，来源相同的副本归到同一组。日更时核验文件与许可，只将候选交给复核流程。表中归档项不再定期获取。逐文件路径、用途、授权凭据和固定版本见[来源登记](../sources/allowlists.json)，运行时状态见[本期报告](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/allowlists.json)。

<details>
<summary>展开逐项目清单，查看原始链接、更新方式与许可记录</summary>

| 项目 | 同源组 | 文件数 | 获取方式 | 许可记录 |
| --- | --- | ---: | --- | --- |
| [045200/ad-filter](https://github.com/045200/ad-filter) | `goodbyeads` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-3e27c01191fb.txt) |
| [217heidai/adblockfilters](https://github.com/217heidai/adblockfilters) | `cn-filter` | 1 | 每日核对 | [GPL-3.0](../licenses/allowlists/gpl-3.0-3972dc9744f6.txt) |
| [8680/GOODBYEADS](https://github.com/8680/GOODBYEADS) | `goodbyeads` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-3e27c01191fb.txt) |
| [abclq/home-dns-adblock](https://github.com/abclq/home-dns-adblock) | `cn-filter` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-565755ddffb6.txt) |
| [AdguardTeam/AdguardFilters](https://github.com/AdguardTeam/AdguardFilters) | `adguard` | 5 | 每日核对 | [GPL-3.0](../licenses/allowlists/gpl-3.0-3972dc9744f6.txt) |
| [AdguardTeam/AdGuardSDNSFilter](https://github.com/AdguardTeam/AdGuardSDNSFilter) | `adguard` | 1 | 每日核对 | [GPL-3.0](../licenses/allowlists/gpl-3.0-589ed823e9a8.txt) |
| [aidenmitchell/dns-allowlists](https://github.com/aidenmitchell/dns-allowlists) | `dns-allowlists` | 2 | 每日核对 | [GPL-3.0](../licenses/allowlists/gpl-3.0-3972dc9744f6.txt) |
| [anudeepND/whitelist](https://github.com/anudeepND/whitelist) | `pihole` | 3 | 定版归档 | [MIT](../licenses/allowlists/mit-83db4f05b33a.txt) |
| [badmojr/1Hosts](https://github.com/badmojr/1Hosts) | `1hosts` | 2 | 每日核对 | [MPL-2.0](../licenses/allowlists/mpl-2.0-1f256ecad192.txt) |
| [BlueSkyXN/AdGuardHomeRules](https://github.com/BlueSkyXN/AdGuardHomeRules) | `cn-filter` | 1 | 每日核对 | [Apache-2.0](../licenses/allowlists/apache-2.0-c71d239df917.txt) |
| [celenityy/BadBlock](https://gitlab.com/celenityy/BadBlock) | `hagezi` | 19 | 每日核对 | [GPL-3.0](../licenses/allowlists/gpl-3.0-3972dc9744f6.txt) |
| [GoodnessJSON/PiHole-Whitelist](https://github.com/GoodnessJSON/PiHole-Whitelist) | `pihole` | 3 | 每日核对 | [MIT](../licenses/allowlists/mit-3bed3331b704.txt) |
| [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | `hagezi` | 4 | 每日核对 | [GPL-3.0](../licenses/allowlists/gpl-3.0-3972dc9744f6.txt) |
| [liuzq2002/shiyi](https://github.com/liuzq2002/shiyi) | `goodbyeads` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-d741203ef6bf.txt) |
| [m2aadhil/magentatv-whitelist](https://github.com/m2aadhil/magentatv-whitelist) | `tv-exact` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-f9a9581ce58c.txt) |
| [m2aadhil/twitch-whitelist](https://github.com/m2aadhil/twitch-whitelist) | `tv-exact` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-f9a9581ce58c.txt) |
| [miaoermua/AdguardFilter](https://github.com/miaoermua/AdguardFilter) | `cn-filter` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-864a5b086f54.txt) |
| [neodevpro/neodevhost](https://github.com/neodevpro/neodevhost) | `neodev` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-42755ef18ca0.txt) |
| [network-security-toolkit/dns-allowlists](https://github.com/network-security-toolkit/dns-allowlists) | `dns-allowlists` | 1 | 每日核对 | [GPL-3.0](../licenses/allowlists/gpl-3.0-3972dc9744f6.txt) |
| [Okazakee/tv-dns-blocklist](https://github.com/Okazakee/tv-dns-blocklist) | `tv-dns` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-9df162169e7a.txt) |
| [privacy-protection-tools/anti-AD](https://github.com/privacy-protection-tools/anti-AD) | `anti-ad` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-e38459549a64.txt) |
| [qq5460168/666](https://github.com/qq5460168/666) | `goodbyeads` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-6f8ba5616e7a.txt) |
| [shiqianwei0508/Adhosts-block](https://github.com/shiqianwei0508/Adhosts-block) | `cn-filter` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-f8926453a40f.txt) |
| [swetoast/adguardhome-lists](https://github.com/swetoast/adguardhome-lists) | `adguard-helpers` | 1 | 每日核对 | [CC-BY-4.0](../licenses/allowlists/cc-by-4.0-cc1f8a83a5f5.txt) |
| [TheSmashy/O365Whitlist](https://github.com/TheSmashy/O365Whitlist) | `office` | 2 | 每日核对 | [MIT](../licenses/allowlists/mit-30eae4d1531a.txt) |
| [tsutsman/tsutsman-pihole-whitelist](https://github.com/tsutsman/tsutsman-pihole-whitelist) | `pihole-devices` | 8 | 每日核对 | [MIT](../licenses/allowlists/mit-75486ea0af93.txt) |
| [Ultimate-Hosts-Blacklist/whitelist](https://github.com/Ultimate-Hosts-Blacklist/whitelist) | `ultimate` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-840395d19970.txt) |
| [websheriff/DNS-Whitelist](https://github.com/websheriff/DNS-Whitelist) | `pihole` | 3 | 每日核对 | [MIT](../licenses/allowlists/mit-3bed3331b704.txt) |
| [xiaolei7172/ADS](https://github.com/xiaolei7172/ADS) | `goodbyeads` | 1 | 每日核对 | [MIT](../licenses/allowlists/mit-e1f21bf4cb52.txt) |

</details>

## 调查与许可

- [基础来源调查](source-discovery.md)和[逐项记录](../sources/discovery.json)列出项目主页、维护状态、用途与取舍。分类包括直接输入、间接来源、独立订阅、候选、镜像与历史资料。
- [扩展审查](../sources/extension-review.json)按项目记录许可、提交、原始文件及同源关系。`reviews` 说明审查时允许的范围，`edges` 标明来源继承关系。是否实际启用请查[分包定义](../sources/extensions.json)与当期清单。
- [误拦资料与原文链接](allowlist-sources.md)按厂商文档、兼容性案例、国内外网页证据和论坛反馈列出。GitHub、GitLab、Codeberg、Gitee 是托管与发现渠道。V2EX、Reddit、Telegram、X、LINUX DO 和 EasyList Forum 的帖子只用于寻找可核实的线索。
- [核心来源登记](../sources/registry.json)和[本地自定义直连](../domains/direct.txt)区分上游与站点自定义内容。目录来源、规则作者与软件作者分别署名。构建使用的 [sing-box](https://github.com/SagerNet/sing-box)、[Mihomo](https://github.com/MetaCubeX/mihomo) 等工具见[构建工具记录](../routing_rules/delivery/toolchain.py)。
- 分发或修改前请查看 [NOTICES.txt](../NOTICES.txt)、[许可原文](../licenses/)、[客户端署名](https://github.com/Ghostdehole/routing-rules/releases/latest/download/feed-NOTICES.txt)和[扩展署名](https://github.com/Ghostdehole/routing-rules/releases/latest/download/extensions-NOTICES.txt)。同一项目中不同文件的使用条件可能不同。

新增来源时，请同步写明原始发布者、实际使用的文件、取得方式、复核时间、许可、同源关系和影响的规则组。[维护流程](maintenance.md)列出了更新与验收步骤。
