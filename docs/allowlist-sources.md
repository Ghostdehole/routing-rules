# 广告误拦排查与资料来源

2027 年 1 月 1 日复核陆金所公开站点和爱奇艺首页图标。下列表格首列列出 343 个不同网址，来自同一维护者或镜像的页面只算一个来源。共在 172 个首页中采纳 307 个不重复资源主机，具体标签见 [asset-evidence.json](../policies/asset-evidence.json)。高校官网和图书馆等端点另见[逐校导航证据](../universities/campus-references.json)。

## 服务入口的广告误拦修正

下表列出[按服务逐项核准的完整主机名](../policies/essential-endpoints.json)及其依据。例外只排除广告命中，不改出站和 DNS，亦不覆盖独立的威胁、仿冒或用户主动选择的设备过滤。单个主机不会放行整个品牌、云存储或共享 CDN。

支持逻辑取反的客户端仍按完整主机名保护。仅支持正向列表的格式需要去掉相交的拦截后缀，无法重建全部未知子域。发布时在 `ad-exceptions.json` 记录这项损失，保留原有子规则，并从 [已知采集入口](../policies/collection-services.json) 恢复被父后缀覆盖的腾讯推送日志、Amplitude 采集及回放子域。只在原父域已经拦截时执行。依据包括已有 GeoSite 的 `category-ads-all`、[Amplitude 的 ads 和 telemetry 双标记](https://github.com/v2fly/domain-list-community/blob/2c22408bf551d648cad456c14499ca7a508e8952/data/amplitude)和[回放 SDK 文档](https://github.com/amplitude/Amplitude-TypeScript/blob/e3d6c6d7a511284a13d29334f630eb10f26d217e/packages/session-replay-browser/README.md#L266)。

| 公开资料 | 本次核验范围 |
| --- | --- |
| [平安陆金所官方介绍](https://www.lufax.com/about/aboutus.html) | 只对官网完整主机 `www.lufax.com` 排除广告层误报。根域、其他子域、独立威胁与仿冒防护仍按原规则处理。 |
| [阿里云 HTTPDNS 请求结构](https://help.aliyun.com/zh/document_detail/435292.html) | 仅采纳管理接口 `httpdns-api.aliyuncs.com`。[官方 SDK](https://github.com/aliyun/alibabacloud-python-sdk/blob/06c7849b036522cfca5734a9d1f8eef1383f3dab/httpdns-20160201/alibabacloud_httpdns20160201/client.py#L22-L65) 将杭州端点用于 `AddDomain`，与文档同源。[客户端单域名解析](https://help.aliyun.com/zh/document_detail/52679.html)另有接入方式。父域、子域及其他 HTTPDNS 主机不继承例外。 |
| [Zoho 数据中心清单](https://www.zoho.com/analytics/help/zohoanalytics-ip-address.html) | 只保护本次命中广告表的三个报表入口 `analytics.zoho.com`、`analytics.zoho.eu`、`analytics.zoho.in`。逻辑取反只豁免这三个完整主机。仅支持正向列表时，移除相交的广告后缀会使部分子域失去该后缀的拦截，详见上文。其他数据中心和同名服务不在本次例外中。 |
| [Zoho 报表操作指南](https://help.zoho.com/portal/en/kb/partner-support-solutions-tbs/solutions/zoho-analytics-partner-support-solutions/articles/multi-currency-financial-reports-from-multiple-zoho-books-organizations-in-zoho-analytics) | 欧洲区工作区和导入操作的补充证据。与上行同源。其他采集和营销主机仍按原策略判断。 |
| [河海大学研究生院](https://gs.hhu.edu.cn/2026/0227/c3624a323181/page.htm) | 商学院官网 |
| [北京建筑大学](https://chxy.bucea.edu.cn/xwgg/xyxw/e5de4a55e50845dc93924ac7e07d5edc.htm) | 校内新闻 |
| [苏州市人民政府](https://www.suzhou.gov.cn/szsrmzf/zwgg/202512/c357e36dc6b446df947c384292513a5c.shtml) | 人才申报和注册 |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/zh/users/overview/) | 安装资源，仅限专用存储桶 |
| [小米应用发布](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1134) | 开发者发布与版本查询 |
| [小米推送](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1559) | 推送服务端接口，独立设备过滤仍由用户选择 |
| [小米集团年度报告](https://ir.mi.com/static-files/8ca09a6f-2cbc-45fd-a359-3b0f8fdc869a) | 隐私说明入口，见第 134 页 |
| [WPS 开放平台](https://open.wps.cn/documents/app-integration-dev/guide/isv-app/debug) | 软件更新 |
| [华为游戏多媒体引擎](https://developer.huawei.com/consumer/cn/doc/games-guides/games-gamemme-faq-0000002304632344) | 接入必需的路由及解析服务，排除统计端点 |
| [华为 AppGallery Connect 认证](https://developer.huawei.com/consumer/cn/doc/APPGallery-connect-References/clouddb-obtaintoken-rest-0000001446607602/) | 令牌接口 |
| [华为 AppGallery Connect 地区网关](https://developer.huawei.com/consumer/en/doc/appgallery-connect-Guides/agc-common-faq-0000001063210244/) | 海外集群的主备网关，保留原有出口选择 |
| [腾讯移动推送广州集群](https://cloud.tencent.com/document/product/548/107695) | 消息推送接入 |
| [腾讯移动推送新加坡集群](https://cloud.tencent.com/document/product/548/36652) | 消息推送接入 |
| [宝塔面板官方文档](https://docs.bt.cn/user-guide/config/panel-settings) | 面板下载节点 |
| [融云小程序 IMLib](https://docs.rongcloud.cn/miniprogram-imlib/request-domain) | 旧版接入导航 |
| [Yandex Contest](https://admin.contest.yandex.ru/docs/en/contest/restrict-access) | 竞赛资源入口 |
| [Amplitude SDK 文档](https://amplitude.com/docs/sdks) | 仅限裸域，另保留采集和会话回放子域 |
| [小米国际消息推送](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1696) | 仅采纳文档列出的 fr、idmb、ru 和 sgp 四个 API 主机。各地区的注册、反馈及其他子域分别审查。 |
| [小米云服务](https://www.mi.com/c/experience/3.html) | 查找设备和云笔记登录入口 |
| [BugSnag 官方组织](https://github.com/bugsnag) | 仅限[设置说明](https://github.com/bugsnag/bugsnag-go/blob/a0d9fa9945ee1cc6d61da94e4249c79bd5871d5b/configuration.go#L19)中的裸域 `bugsnag.com` |
| [BugSnag 官方数据访问工具](https://github.com/bugsnag/bugsnag-api-ruby) | 仅增加 `api.bugsnag.com` 数据查询入口 |
| [Mailchimp 服务状态](https://status.mailchimp.com/) | 官方列出 US14 Admin，与下面的后台地址格式交叉核对。 |
| [Adobe 服务网络要求](https://helpx.adobe.com/business/enterprise/manage-services/configure-services/network-endpoints.html) | Creative Cloud 资源库只采纳 `assets.adobe.com`。 |
| [Acrobat Sign 系统要求](https://helpx.adobe.com/si/sign/web/system-level-resources/system-requirements.html) | 仅采纳 NA2 网页签名入口 `secure.na2.adobesign.com`，不扩展到整个数据中心或其子域。 |
| [Acrobat 服务端点](https://www.adobe.com/devnet-docs/acrobatetk/tools/AdminGuide/endpoints.html) | `dc-genai-access-provisioning-api.adobe.io` 用于Acrobat 生成式 AI 授权与用量服务。 |
| [Marketo 授权回调](https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/log-in-using-oauth-2-0) | `app.marketo.com` 用于Marketo 与 Salesforce 授权回调。 |
| [Twilio 视频网络要求](https://www.twilio.com/docs/video/ip-addresses) | `sdkgw.us1.twilio.com` 用于Twilio Video 所需 WSS 信令，保留事件上报过滤。 |
| [Amplitude 支持服务](https://amplitude.com/msa) | `amplitude.zendesk.com` 用于Amplitude 支持政策、`gethelp.amplitude.com` 用于Amplitude 帮助中心。 |
| [IBM 工作区登录](https://www.ibm.com/docs/en/planning-analytics/2.1.0?topic=cloud-planning-analytics-workspace) | `www.planning-analytics.cloud.ibm.com` 用于IBM Planning Analytics 工作区登录入口。 |
| [头条账号授权](https://open.douyin.com/platform/resource/docs/develop/permission/toutiao-or-xigua/OAuth2.0/) | `open.snssdk.com` 用于头条 OAuth 账号授权。 |
| [搜狗输入法开发者信息](https://apps.apple.com/cn/app/id917670924) | `shouji.sogou.com` 用于搜狗手机输入法官网和隐私政策。 |
| [荣耀搜索内容接口](https://developer.honor.com/doc/guides/101382) | `honorsearch-drcn.hiboard.hihonorcloud.com` 用于荣耀搜索内容提供方批量提交接口。 |
| [陌陌公会帮助](https://www.immomo.com/help?action=detail&column_id=111510918902&id=111842447514) | `live-api.immomo.com` 用于陌陌直播公会入驻指引。 |
| [Mailchimp 受众列表 API](https://mailchimp.com/developer/marketing/api/lists/get) | `web_id` 说明给出 `{dc}.admin.mailchimp.com` 的成员管理路径。只采纳 `us14.admin.mailchimp.com`。 |
| [AdGuard 兼容性例外](https://github.com/AdguardTeam/AdguardFilters/blob/1e2386d43409556bd10786b25ad3869b4cc7c074/BaseFilter/sections/allowlist.txt#L3981) | 独立维护者对管理后台的兼容性记录。未采用其父域例外，也未将其视为 HaGeZi 的安全结论。 |
| [Honeybadger 官方组织](https://github.com/honeybadger-io) | 裸域和 www |
| [Honeybadger 区域说明](https://docs.honeybadger.io/resources/data-residency/) | 文档、状态页及美国和欧洲控制台 |
| [Crownpeak 开发者中心](https://developer.crownpeak.com/) | 只覆盖 developer 和 www |
| [Crownpeak 支持入口](https://support.crownpeak.com/) | 客户支持页面，跳转至新品牌站点 |

BugSnag 的错误、会话、构建上报与[性能采集](https://github.com/bugsnag/bugsnag-js-performance/blob/84c14b2acc1a3263893b9e0ccfa247f7752ae1d5/packages/core/lib/core.ts#L95)使用独立的子域。原广告包覆盖这些子域时，纯正向订阅也必须保留对应的后缀，覆盖项目专属的 `*.otlp.bugsnag.com`。构建会核对实际导出的后缀和例外报告，避免仅保留采集入口的裸域。

只支持正向列表时，移除整条后缀会丢失该后缀原本覆盖的请求。若只有子域得到批准，构建会把未获批准的父域本身保留为精确匹配，并在 `ad-exceptions.json` 中以 `apex_retained` 标出。未知子域仍有表达能力损失。例如 `gs.statcounter.com` 可以查看报表，`statcounter.com` 的原始拦截和[计数脚本及图片请求](https://statcounter.com/support/faq/304-how-can-i-make-statcounter-compliant-with-the-w3c-validator/)则分别保留。

当原始拦截已覆盖父域时，还会保留 [Honeybadger 上报端点](https://docs.honeybadger.io/lib/javascript/reference/configuration/)及其[浏览器脚本](https://docs.honeybadger.io/lib/javascript/integration/browser/)、[Amplitude 用户画像接口](https://amplitude.com/docs/apis/analytics/user-profile)，以及 [GeoSite 广告分类](https://github.com/Loyalsoldier/v2ray-rules-dat/releases/tag/202612262203)中单列的 `echidna.honeybadger.io` 和 `wco.crownpeak.com`。这些信息用于缩小例外范围，不增加独立票数。没有对应拦截时不会新建拒绝规则。

[Crownpeak SDK](https://github.com/Crownpeak/DXM-SDK-Core/blob/ad0164cb3ca0ca54c22c87fc4f9397e1ddbfc5bf/src/common/cmsField.ts#L64-L77) 会加载 `snippet.omm.crownpeak.com` 的脚本，[AdAway](https://github.com/AdAway/adaway.github.io/blob/40757f166b5d1534e67400b5b93f5c822ae84319/hosts.txt#L3294-L3295) 单列该主机。上版订阅已拦截这个 WCO 脚本分支。仅当原始广告规则覆盖整个 `crownpeak.com`，且为保护已审核的业务主机而移除该后缀时，纯正向订阅才恢复这个分支及其子域。保留裸域和 `wco.crownpeak.com` 的原有判断，不扩大到整个 `omm.crownpeak.com`。

## 新增误拦复核与搜索回归

### 运营商号码认证

- [阿里云号码认证 SDK 常见问题](https://help.aliyun.com/zh/pnvs/support/faq-sdk)和[心动 SDK 接入文档](https://sdk-docs.xindong.com/guide/guide_android_config)均列出联通 5G 取号接口 `enrichgw.10010.com`。仅在广告过滤中排除此完整主机名。手机号码认证通常需要相应 SIM 卡的移动数据，Wi-Fi 回放只能核验域名策略。
- [联通认证服务隐私政策](https://msv6.wosms.cn/html/oauth/privacy-policy.html)和[用户协议](https://msv6.wosms.cn/html/oauth/service-agreement.html)使用 `msv6.wosms.cn`。仅保护协议所在主机，避免增强广告包通过上级后缀阻断用户查看条款。
- [联通在线手机号一键登录协议](https://hs.wosms.cn/protocol/protocol1.html)和 [1688 的第三方 SDK 信息说明](https://terms.alicdn.com/legal-agreement/terms/privacy_sdk_description/20250521194510428/20250521194510428.html)都将 `hs.wosms.cn` 用作协议阅读入口。高强度广告包中的父域规则会连带拦下这个页面，故仅为该完整主机增加广告例外。并无证据表明取号本身依赖这个主机。
- 这些记录均不豁免威胁或仿冒名单，不改变普通网站的出口。`auth.wosms.cn` 同时提供[统一匿名标识服务](https://auth.wosms.cn/html/oauth/protocol_uaid.html)，保留复核。`wosms.cn`、`10010.com` 和 `cmpassport.com` 均无全站豁免。

### 既有业务证据

| 原始证据 | 用途 |
|---|---|
| [小米 Android 17 适配指南](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2297) | 开发者公告和刷机指南指向 `web.vip.miui.com`。只对该完整主机豁免普通广告拦截，保留威胁检查和原有分流。 |
| [小米 Android 14 适配资源](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1720) | 同一厂商较早的社区公告，佐证用途的延续性，按同一来源计。 |
| [美洽帮助中心](https://www.meiqia.com/help/article/ticket-reply/) | 官网与支持文档曾由根域、www 两个主机提供。 |
| [美洽单点登录](https://www.meiqia.com/help/article/single_sign_on/) | 网站登录入口，仅纳入 app 主机。 |
| [Sider 账号帮助](https://sider.ai/help-center/faqs/sider-account-issue) | 发现与 TIF Medium 的重合，保持待核状态，未加入例外。 |
| [Statcounter 公开统计](https://gs.statcounter.com/faq) | 仅保护公开报表主机 gs，保留数据采集端的原有策略。 |
| [百度推广说明](https://tg.baidu.com/m/wiki/help/12185.html) | 搜索页和广告跳转分别验证。 |
| [360 搜索推广](https://e.360.cn/static/help/list.html?n=5-1) | 只取搜索与图片服务样本。 |
| [搜狗帮助](https://help.sogou.com/h5/pages/help/result) | 搜索结果和正常业务入口。 |
| [神马服务](https://so.m.sm.cn/service) | 移动搜索，混合用途建议接口只观察。 |
| [头条搜索](https://www.oceanengine.com/faq/toutiao-guanggao-jieda.html) | 区分页面入口和商业内容。 |
| [中国搜索](https://www.chinaso.com/wyss/index.html) | 网页和移动搜索。 |
| [夸克](https://www.quark.cn/documents/help/know-the-ui) | 产品入口与搜索服务。 |
| [必应中国](https://cn.bing.com/) | 国内入口。 |
| [必应搜索说明](https://support.microsoft.com/en-us/bing/how-bing-delivers-search-results) | 全球入口与归因服务分别验证。 |
| [哔哩哔哩](https://www.bilibili.com/) | 只保护首页、推荐、直播接口和共享静态资源。 |

公开清单及许可见 [sources/allowlists.json](../sources/allowlists.json)。美洽和 Sider 的最初线索分别来自 qq5460168/666 与 217heidai/adblockfilters。公开报表误拦亦见 [AdGuard DNS 原始反馈](https://github.com/AdguardTeam/AdGuardSDNSFilter/issues/1499)。采信理由为服务方业务证据，未继承整站豁免或上游优先级。其余搜索样本见[验收范围](search-ads.md)。

## 如何核对

- **判断网站是否应受保护**。先查 [官网或厂商文档](../policies/essential-endpoints.json)，再查资源主机与实际出错请求。论坛反馈只提供线索。多份名单引用同一个父源，只算一次。
- **判断拦截层**。区分 DNS 拒答、代理连接失败、上游 HTTP 错误、浏览器插件和页面自身的故障。首页返回 200 不能证明静态资源可用。
- **选择范围**。已核实的单独站点可申请[后缀例外](../policies/ad-suffixes.json)，覆盖根和各层子域。共享 CDN、混合用途平台和统计服务均逐主机评审。只给图片主机加入精确例外时，同级广告主机仍可独立拦截。具体适用条件见[广告和安全策略](security.md#广告豁免和-b-站)。
- **发布前复查**。先在广告源剔除审核通过的域名后缀，再合入独立威胁来源。构建检查相似域、深层子域、DNS、原有出站、精确广告主机与虚构的独立威胁命中。已启用的单独控制和其他软件的拦截不受此设置支配。每版附带的 `ad-review.json` 记录当版判定。

本页是调查目录。自动构建仅使用仓库明示的输入和人工审核的数据，不抓取论坛、跟踪用户访问或自动扩大权限。候选项目、镜像与历史仓库不获得投票权。未从他人清单批量复制域名。具体版本、许可和依赖链以[原始来源目录](../sources/discovery.json)、[核心输入](../sources/registry.json)、[扩展来源与文件](../sources/extensions.json)、[逐项许可和同源关系](../sources/extension-review.json)、[独立安全来源](../sources/security-audit.json)及 [NOTICES](../NOTICES.txt) 为准。

## 本次直接依据（8）

| 入口 | 用途和范围 |
|---|---|
| [IPRoyal 首页](https://iproyal.com/) | 公开 HTML 中的两组图片域名。用页面实际资源对比修复前后结果。 |
| [IPRoyal 图片下载文档](https://iproyal.com/blog/curl-download-file/) | 发布商给出的 CMS 图片示例。 |
| [IPRoyal 图片抓取示例](https://iproyal.com/blog/scrape-images-from-websites/) | 用于核实 CMS 主机用途。同一站点的多个页面按同一来源处理。 |
| [IPRoyal 服务说明](https://docs.iproyal.com/proxies/datacenter/api) | 官网提供 API 服务，单个域名的 DNS 结果仍需实测。 |
| [Microsoft 365 网络要求](https://learn.microsoft.com/zh-cn/microsoft-365/enterprise/urls-and-ip-address-ranges) | 选取账户、身份验证、办公和更新所需的精确端点。未采用通配符、遥测和整段地址。 |
| [Apple 企业网络要求](https://support.apple.com/en-us/101555) | 核实设备推送、应用验证、证书、更新与静态资源，保留原有 Apple 地区分流。 |
| [GitHub Copilot 网络要求](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) | 选取服务端点和下载主机，排除遥测与来源跟踪。 |
| [OpenAI 网络要求](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps) | 复核已有的登录、上传和图片主机，未按整个云服务商放行。 |

## 过滤源与规则语义（12）

| 入口 | 用途和范围 |
|---|---|
| [HaGeZi DNS Blocklists](https://github.com/hagezi/dns-blocklists) | 核对 PRO、PRO++、TIF 和严格包的关系，各包属于同一维护体系。 |
| [HaGeZi FAQ](https://github.com/hagezi/dns-blocklists/blob/main/FAQ.md) | 排查过滤强度、误报与报告路径。 |
| [HaGeZi 旁路阻断源](https://github.com/hagezi/dns-blocklists/blob/main/adblock/doh-vpn-proxy-bypass.txt) | 分别复核整站条件和具体子域。只读取规则文本，不访问命中站点。 |
| [秋风广告规则](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/releases) | 国内 App 广告源。与镜像、订阅转换版合并计源。 |
| [anti-AD 人工裁决](https://github.com/privacy-protection-tools/anti-AD/blob/master/discretion/README.md) | 国内误报处理和维护边界。 |
| [Public Suffix List](https://publicsuffix.org/list/) | 判断共享托管与公共后缀边界的参考。此轮只批准单个已核对的根域。 |
| [sing-box 无头规则](https://sing-box.sagernet.org/configuration/rule-set/headless-rule/) | 核对二进制规则集支持的条件。 |
| [AdGuard DNS 语法](https://adguard-dns.io/kb/general/dns-filtering-syntax/) | 区分整域、精确主机和 DNS 例外。无 ADG 写入。 |
| [Pi-hole 域名表](https://docs.pi-hole.net/database/domain-database/) | 比较精确、正则和允许列表的语义。 |
| [OpenWrt adblock 文档](https://github.com/openwrt/packages/blob/master/net/adblock/README.md) | 核对路由器端处理方式。无需额外安装服务。 |
| [AdGuard Home 配置](https://github.com/AdguardTeam/Adguardhome/wiki/Configuration) | 区分 DNS 过滤与浏览器过滤层。 |
| [AdGuard Home 主机规则说明](https://github.com/AdguardTeam/Adguardhome/wiki/Hosts-Blocklists) | 查阅 hosts 和过滤列表边界。 |

## 候选项目与镜像（20）

| 入口 | 用途和范围 |
|---|---|
| [GitHub · AdGuard DNS 构建](https://github.com/AdguardTeam/AdGuardSDNSFilter/blob/master/configuration.json) | 查依赖和上游复用。 |
| [GitHub · AdGuard DNS 排除项](https://github.com/AdguardTeam/AdGuardSDNSFilter/blob/master/Filters/exclusions.txt) | 查例外语境，逐项另行核实。 |
| [GitHub · AdGuard HostlistsRegistry](https://github.com/AdguardTeam/HostlistsRegistry) | 发现维护者和原始列表，不另算来源。 |
| [GitHub · StevenBlack hosts](https://github.com/StevenBlack/hosts/blob/master/readme.md) | 聚合列表，检查原始来源。 |
| [GitHub · AdAway](https://github.com/AdAway/adaway.github.io) | hosts 规则和移动端问题线索。 |
| [GitHub · Brave 兼容修复](https://github.com/brave/adblock-lists/blob/master/brave-unbreak.txt) | 仅供浏览器端误伤分类参考。 |
| [GitHub · uBlock Origin uAssets](https://github.com/uBlockOrigin/uAssets) | 网页级过滤、兼容问题及修复记录。 |
| [GitHub · 217heidai](https://github.com/217heidai/adblockfilters) | 合并规则只作对照，追溯原始维护者。 |
| [GitHub · ACL4SSR](https://github.com/acl4ssr/acl4ssr) | 参考分流和广告类别。 |
| [GitHub · anudeepND whitelist](https://github.com/anudeepND/whitelist) | 历史参考，不能证明每条主机今天都适合放行。 |
| [GitLab · NoTrack](https://gitlab.com/quidsup/notrack) | 参考过滤架构。 |
| [GitLab · NoTrack Blocklists](https://gitlab.com/quidsup/notrack-blocklists) | 与 NoTrack 同一来源体系。 |
| [GitLab · Ntrk Tracker Radar](https://gitlab.com/quidsup/ntrk-tracker-radar) | 跟踪器识别线索，与同作者名单分开评估用途。 |
| [GitLab · lightswitch05 hosts](https://gitlab.com/lightswitch05/hosts) | 候选名单，须核对原始仓库与再分发条件。 |
| [GitLab · EasyMosDNS 相关项目](https://gitlab.com/unadoy/easymosdns) | 配置与分流参考，不据此判定域名安全。 |
| [GitLab · phishing-filter 相关项目](https://gitlab.com/qstarnik/phishing-filter) | 仿冒列表项目定位，不能当作允许名单。 |
| [Gitee · felixonmars](https://gitee.com/felixonmars/dnsmasq-china-list/blob/master/google.china.conf) | 境内 DNS 路由对照。同源镜像不另计。 |
| [Gitee · ydsjxy-adblock](https://gitee.com/xiong-yuanjiu/ydsjxy-adblock/blob/main/README.md) | 国内广告列表线索，未直接导入。 |
| [Gitee · AdGuardHome 技术文档](https://gitee.com/convergers/AdGuardHome/blob/master/AGHTechDoc.md) | 与原项目核对，镜像只算一个来源。 |
| [GitHub · Cats-Team AdRules 讨论](https://github.com/Cats-Team/AdRules/discussions) | 查国内应用误伤和反馈路径。 |

## 兼容性与误报处理（13）

| 入口 | 用途和范围 |
|---|---|
| [AdGuard 过滤政策](https://adguard.com/kb/general/ad-filtering/filter-policy/) | 判断必要功能与遥测的边界。 |
| [AdGuard DNS 已知问题](https://adguard-dns.io/kb/private-dns/solving-problems/known-issues/) | 核实已知故障，避免误归因。 |
| [AdGuard 页面显示故障](https://adguard.com/en/support/adguard_for_windows/common_issues/display_incorrectly.html) | 区分 DNS 阻断和页面元素隐藏。 |
| [AdGuard 兼容性项目](https://github.com/AdguardTeam/CompatibilityIssues) | 软件冲突排查。 |
| [EasyList](https://easylist.to/) | 追溯 EasyPrivacy、列表维护和误报入口。 |
| [uBlock Origin 日志工具](https://github.com/gorhill/uBlock/wiki/The-logger) | 核对具体请求、过滤器及执行层。 |
| [Firefox 网站异常报告](https://support.mozilla.org/en-US/kb/report-breakage-due-blocking) | 检查浏览器跟踪保护影响。 |
| [Brave Shields 调试](https://github.com/brave/brave-browser/wiki/Shields-Debugging-Guide) | 比较浏览器规则与 DNS 拦截。 |
| [Pi-hole 正则说明](https://docs.pi-hole.net/regex/overview/) | 检查匹配边界。 |
| [oisd 误报提交入口](https://oisd.nl/report) | 查询上游的误报处置方式。未提交工单。 |
| [Quad9 FAQ](https://docs.quad9.net/FAQs/) | 检查安全解析器是否报告误拦。 |
| [Control D 误报处理](https://docs.controld.com/docs/false-positive-handling) | 比较误报排查方法。 |
| [Cloudflare Gateway 测试文档](https://developers.cloudflare.com/cloudflare-one/traffic-controls/dns-policies/test-dns-filtering/) | 了解 DNS 策略测试方式。 |

## 中文社区与公告（9）

| 入口 | 用途和范围 |
|---|---|
| [V2EX · AdGuard Home](https://www.v2ex.com/t/1045020) | 国内环境的反馈与配置实例。 |
| [V2EX · DNS 黑名单讨论](https://www.v2ex.com/t/1068186) | 名单差异和应用误拦线索。 |
| [恩山 · 家庭 DNS 和代理](https://www.right.com.cn/forum/thread-8355510-1-1.html) | 多层路由器 DNS 的故障排查。 |
| [恩山 · anti-AD 讨论](https://www.right.com.cn/forum/thread-2675790-1-1.html) | 用户经验，需另查原始规则。 |
| [Linux DO · DNS 黑名单](https://linux.do/t/topic/525680) | 过滤强度与误杀反馈。 |
| [少数派 · AdGuard Home](https://sspai.com/post/63088) | 排查操作流程。 |
| [NodeSeek · 图床无法加载](https://www.nodeseek.com/post-1123798-1) | 图片加载故障案例，成因需单独核对。 |
| [Telegram · 秋风官方频道](https://t.me/s/awavenueadsrule) | 跟踪作者说明。和 GitHub 版本共享来源。 |
| [Telegram · AdGuard 消息](https://t.me/s/AdGuardcn?before=845) | 查阅公告，不把频道消息转成规则。 |

## 国际社区与论坛（10）

| 入口 | 用途和范围 |
|---|---|
| [Reddit · r/pihole CDN 误拦讨论](https://www.reddit.com/r/pihole/comments/1ygf4bj/noticed_a_patterned_of_blocked_cdn_subdomains/) | 同一服务的静态子域可能独立受影响。 |
| [Reddit · r/Adguard 图片问题](https://www.reddit.com/r/Adguard/comments/1pjp4js/adguard_blocking_some_images/) | 浏览器与 DNS 分层排查。 |
| [Reddit · r/nextdns 白名单讨论](https://www.reddit.com/r/nextdns/comments/1qjc5os/how_to_whitelist_websites/) | 了解域名级例外与客户端配置。 |
| [Pi-hole Discourse · 常见例外](https://discourse.pi-hole.net/t/commonly-whitelisted-domains/212) | 社区清单只提供复核候选。 |
| [Pi-hole Discourse · CNAME](https://discourse.pi-hole.net/t/cname-block-list/28369) | 查别名链拦截与查询日志。 |
| [NextDNS · 图片加载失败](https://help.nextdns.io/t/60h4xdw/images-failing-to-load-on-a-specific-site) | 查静态资源误拦，不能推断与 IPRoyal 同源。 |
| [NextDNS · 白名单未生效](https://help.nextdns.io/t/h7ypz92/allowlist-is-not-working-properly) | 查多层过滤和设备设置。 |
| [NextDNS · 威胁源误报反馈](https://help.nextdns.io/t/h7yjc6q/false-positive-beepx-app-blocked-by-threat-intelligence-feeds) | 威胁标记另行处理。 |
| [EasyList Forum](https://forums.lanik.us/easy-faq) | 列表维护规则和反馈路径。 |
| [Information Security Stack Exchange](https://security.stackexchange.com/questions/165382/should-entire-domains-always-be-blacklisted/165386) | 整站封锁及共享域风险讨论。 |

## 厂商补充文档（7）

| 入口 | 用途和范围 |
|---|---|
| [腾讯会议防火墙配置](https://meeting.tencent.com/support/topic/1929/) | 核实登录、静态资源及会议信令域名，避免动态 IP 固化。 |
| [Docker Desktop 允许列表](https://docs.docker.com/desktop/enterprise/allow-list/) | 核实镜像下载和认证，排除故障上报。 |
| [GitLab.com 服务说明](https://docs.gitlab.com/user/gitlab_com/) | 核实 Registry 与分发端点。 |
| [GitHub 托管运行器](https://docs.github.com/en/enterprise-cloud%40latest/actions/reference/runners/github-hosted-runners) | 核实发行、包与容器下载主机。 |
| [Figma 网络设置](https://help.figma.com/hc/en-us/articles/19424714305943-Adjust-your-network-settings) | 结合官网引用核对静态资源。 |
| [Steam 防火墙帮助](https://help.steampowered.com/en/faqs/view/66C8-4FF1-8470-B666) | 客户端连通性参考。下载节点与账号、联机分开处理。 |
| [JetBrains Air 网络文档](https://www.jetbrains.com/help/air/environment-network-access.html) | 特定产品适用范围，未推广至整个厂商。 |

## 业务端点补充（22）

| 入口 | 核对内容 |
|---|---|
| [京东商品图片](https://opendoc.jd.com/shop/newisv/docs/dataSource/image) | 选取开放文档列出的两个图片主机。 |
| [腾讯云 WorkBuddy](https://cloud.tencent.com/document/product/1831/134363) | 核实编程助手、微信认证和专用下载主机。 |
| [Visual Studio Code](https://code.visualstudio.com/docs/setup/network) | 核实更新、下载与设置同步。排除遥测和试验服务。 |
| [Claude Code](https://code.claude.com/docs/en/network-config) | 选取登录、验证、文档与工具下载。 |
| [Microsoft 365 网络要求英文版](https://learn.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges) | 补充 Office、身份验证、Teams 和文件同步。与中文版同源。 |
| [Windows 11 系统端点](https://learn.microsoft.com/en-us/windows/privacy/manage-windows-11-endpoints) | 信任列表与 OneNote 资源。 |
| [Epic 游戏启动器](https://www.epicgames.com/help/c-36624475/a15422130) | 登录、商店、好友、账户授权和下载。不纳入事件上报。 |
| [BugSnag 服务说明](https://docs.bugsnag.com/security/responsible-disclosure/) | 区分帮助、主页、控制台和三类上报服务。 |
| [Signal 网络要求](https://support.signal.org/hc/en-us/articles/360007320291-Firewall-and-Internet-settings) | 通话中继和分享链接。保留海外 STUN 选择。 |
| [OneDrive 个人版](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports) | 文件、照片、登录与同步。排除崩溃上报和遥测。 |
| [Dropbox 官方域名](https://help.dropbox.com/security/official-domains) | 文件传输、验证码和文件签署。排除试验、邮件跟踪和共享云服务父域。 |
| [Cargo 注册表](https://doc.rust-lang.org/cargo/reference/registry-index.html) | 确认官方软件包索引主机。 |
| [Firefox 自动连接说明](https://support.mozilla.org/en-US/kb/how-stop-firefox-making-automatic-connections) | 账号、扩展和联网检测。不改变 DoH 策略。 |
| [Sentry 登录](https://sentry.io/auth/login/) | 核实登录入口。错误采集端点另行判断。 |
| [Sentry 文档](https://docs.sentry.io/) | 精确保护文档入口。 |
| [Altmetric 开发文档](https://docs.altmetric.com/explorer-api/getting-started/) | 学术研究产品说明。 |
| [Altmetric 主页](https://www.altmetric.com/) | 核实研究工具页面。 |
| [Amplitude 登录](https://app.amplitude.com/login) | 只核实网页入口。 |
| [Amplitude 文档](https://www.amplitude.com/docs/) | 只核实文档主机。 |
| [Amplitude 状态](https://status.amplitude.com/) | 只核实服务状态页面。 |
| [GitHub 服务说明](https://docs.github.com/en/copilot/reference/allowlist-reference) | 核实 Copilot、头像和网页资源。与同平台其他文档同源。 |
| [Windows 传递优化](https://learn.microsoft.com/en-us/windows/deployment/update/waas-delivery-optimization-setup) | 只保护更新下载子区，未豁免整个微软域。 |

## 交叉核查与排障案例（11）

| 入口 | 核对内容 |
|---|---|
| [GitHub · 秋风规则反馈](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/issues/197#issuecomment-3828509501) | 拼多多图片加载问题线索。另查官网实际图片引用。 |
| [GitHub · 秋风维护记录](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/main/assets/README_Update.md) | 追踪历史误杀修正。与该项目讨论区同源。 |
| [GitHub · AdGuard Home 聚合实践](https://github.com/Sheep-Yang-Sheep/adguard-home-rules) | 比对误拦案例，未导入第三方允许列表、解析旁路和日志主机。 |
| [GitLab · BadBlock 版本记录](https://gitlab.com/celenityy/BadBlock/-/releases/24April2025v1) | 仅登记候选版本页。页面正文未能核实。 |
| [V2EX · DNS 排错](https://www.v2ex.com/t/1164563) | 核查本地解析、多级上游与转发规则。 |
| [V2EX · B 站页面提示](https://www.v2ex.com/t/883406) | 区分浏览器内容过滤和 DNS 拦截。 |
| [V2EX · 对象存储滥用讨论](https://www.v2ex.com/t/1137419) | 不豁免公有云或共享存储整个域。 |
| [Linux DO · AdGuard](https://linux.do/t/topic/110835) | 只参考按服务排障的方法。 |
| [Reddit · App Store 图片](https://www.reddit.com/r/nextdns/comments/1ahdz4i) | 结合 Apple 网络要求与官网资源核查图片主机。 |
| [Reddit · 嵌入视频](https://www.reddit.com/r/pihole/comments/ele7es) | 网站和嵌入媒体往往使用不同域名。 |
| [Pi-hole 社区 · 图片缺失](https://discourse.pi-hole.net/t/cannot-get-all-images-to-show-on-drudgereport/47456) | 对照资源标签、域名和实际命中条件。 |

## 国内网页资源证据（107）

| 入口 | 核实的精确资源主机 |
|---|---|
| [chat.deepseek.com](https://chat.deepseek.com/) | `fe-static.deepseek.com` |
| [cloud.189.cn](https://cloud.189.cn/) | `cloud.dlife.cn` |
| [cloud.tencent.com](https://cloud.tencent.com/) | `cloudcache.tencent-cloud.com` |
| [consumer.huawei.com](https://consumer.huawei.com/) | `consumer-img.huawei.com` |
| [docs.qq.com](https://docs.qq.com/) | `docs.gtimg.com`、`docs.idqqimg.com` |
| [game.163.com](https://game.163.com/) | `nie.res.netease.com` |
| [game.qq.com](https://game.qq.com/) | `game.gtimg.cn`、`ossweb-img.qq.com`、`vm.gtimg.cn` |
| [gitcode.com](https://gitcode.com/) | `ai-cdn-static.gitcode.com`、`cdn-static.gitcode.com` |
| [gitee.com](https://gitee.com/) | `e-assets.gitee.com` |
| [home.mi.com](https://home.mi.com/) | `cdn.web-global.fds.api.mi-img.com`、`font.sec.miui.com` |
| [mail.126.com](https://mail.126.com/) | `mimg.127.net`、`urswebzj.nosdn.127.net` |
| [mail.163.com](https://mail.163.com/) | `mimg.127.net`、`urswebzj.nosdn.127.net` |
| [map.baidu.com](https://map.baidu.com/) | `map-mobile-static.cdn.bcebos.com`、`webmap0.bdimg.com`、`webmap1.bdimg.com` |
| [meeting.tencent.com](https://meeting.tencent.com/) | `cdn.meeting.tencent.com` |
| [mooc1.chaoxing.com](https://mooc1.chaoxing.com/) | `mooc-res2.chaoxing.com`、`p.ananas.chaoxing.com` |
| [movie.douban.com](https://movie.douban.com/) | `asset.doubanio.com`、`img2.doubanio.com`、`img3.doubanio.com`、`img9.doubanio.com` |
| [mp.weixin.qq.com](https://mp.weixin.qq.com/) | `captcha.gtimg.com` |
| [music.163.com](https://music.163.com/) | `s1.music.126.net`、`s2.music.126.net`、`s3.music.126.net` |
| [open.alipay.com](https://open.alipay.com/) | `gw.alipayobjects.com`、`mdn.alipayobjects.com` |
| [open.bigmodel.cn](https://open.bigmodel.cn/) | `static.bigmodel.cn` |
| [open.feishu.cn](https://open.feishu.cn/) | `lf-package-cn.feishucdn.com` |
| [pan.baidu.com](https://pan.baidu.com/) | `nd-static.bdstatic.com` |
| [pay.weixin.qq.com](https://pay.weixin.qq.com/) | `gtimg.wechatpay.cn`、`wx.gtimg.com` |
| [platform.deepseek.com](https://platform.deepseek.com/) | `fe-static.deepseek.com` |
| [segmentfault.com](https://segmentfault.com/) | `avatar-static.segmentfault.com`、`image-static.segmentfault.com`、`static.geetest.com`、`static.segmentfault.com` |
| [sr.mihoyo.com](https://sr.mihoyo.com/) | `webstatic.mihoyo.com` |
| [tv.cctv.com](https://tv.cctv.com/) | `p1.img.cctvpic.com`、`p2.img.cctvpic.com`、`p3.img.cctvpic.com`、`p4.img.cctvpic.com`、`p5.img.cctvpic.com`、`r.img.cctvpic.com` |
| [v.qq.com](https://v.qq.com/) | `puui.qpic.cn`、`tv.puui.qpic.cn`、`vfiles.gtimg.cn` |
| [weixin.qq.com](https://weixin.qq.com/) | `res.wxqcloud.qq.com.cn` |
| [work.weixin.qq.com](https://work.weixin.qq.com/) | `wwcdn.weixin.qq.com` |
| [www.12333.gov.cn](https://www.12333.gov.cn/) | `downloads.12333.gov.cn`、`gov.govwza.cn` |
| [www.123pan.com](https://www.123pan.com/) | `statics.123957.com` |
| [www.163.com](https://www.163.com/) | `nimg.ws.126.net`、`static.ws.126.net` |
| [www.alipay.com](https://www.alipay.com/) | `gw.alipayobjects.com`、`img.alicdn.com`、`mdn.alipayobjects.com` |
| [www.aliyun.com](https://www.aliyun.com/) | `cloud-assets.alicdn.com`、`gw.alicdn.com`、`img.alicdn.com`、`website.alyasset.com` |
| [www.biligame.com](https://www.biligame.com/) | `static.hdslb.com` |
| [www.boc.cn](https://www.boc.cn/) | `pic.bankofchina.com`、`www.bankofchina.com` |
| [www.cctv.com](https://www.cctv.com/) | `js.player.cntv.cn` |
| [www.chaoxing.com](https://www.chaoxing.com/) | `noteyd.chaoxing.com`、`pan-yz.chaoxing.com` |
| [www.chinatax.gov.cn](https://www.chinatax.gov.cn/) | `api.govwza.cn`、`gov.govwza.cn` |
| [www.chsi.com.cn](https://www.chsi.com.cn/) | `t1.chei.com.cn`、`t2.chei.com.cn`、`t3.chei.com.cn`、`t4.chei.com.cn` |
| [www.cmbchina.com](https://www.cmbchina.com/) | `images.cmbchina.com`、`s3gw.cmbimg.cn`、`wwwcdn.cmbimg.cn` |
| [www.cnblogs.com](https://www.cnblogs.com/) | `assets.cnblogs.com`、`cdn-www.cnblogs.com`、`img2024.cnblogs.com`、`pic.cnblogs.com` |
| [www.cnki.net](https://www.cnki.net/) | `login.cnki.net`、`piccache.cnki.net` |
| [www.cqvip.com](https://www.cqvip.com/) | `filev3.cqvip.com` |
| [www.csdn.net](https://www.csdn.net/) | `g.csdnimg.cn`、`i-avatar.csdnimg.cn`、`img-home.csdnimg.cn`、`profile-avatar.csdnimg.cn` |
| [www.dianping.com](https://www.dianping.com/) | `s0.meituan.net` |
| [www.dingtalk.com](https://www.dingtalk.com/) | `cloud.video.taobao.com` |
| [www.dji.com](https://www.dji.com/) | `www-cdn.djiits.com` |
| [www.douban.com](https://www.douban.com/) | `asset.doubanio.com`、`img3.doubanio.com`、`img9.doubanio.com` |
| [www.doubao.com](https://www.doubao.com/) | `lf-flow-web-cdn.doubao.com` |
| [www.douyu.com](https://www.douyu.com/) | `apic.douyucdn.cn`、`rpic.douyucdn.cn`、`shark.douyucdn.cn`、`shark2.douyucdn.cn` |
| [www.elecfans.com](https://www.elecfans.com/) | `file.elecfans.com`、`file1.elecfans.com`、`skin.elecfans.com`、`staticbbs.elecfans.com` |
| [www.feishu.cn](https://www.feishu.cn/) | `sf3-scmcdn-cn.feishucdn.com` |
| [www.gdzwfw.gov.cn](https://www.gdzwfw.gov.cn/) | `static.gdzwfw.gov.cn` |
| [www.geely.com](https://www.geely.com/) | `dm30webimages.geely.com`、`webapi.amap.com` |
| [www.gov.cn](https://www.gov.cn/) | `user.www.gov.cn`、`wza.www.gov.cn` |
| [www.huaweicloud.com](https://www.huaweicloud.com/) | `portal.hc-cdn.com`、`res-static.hc-cdn.cn`、`res-video.hc-cdn.com` |
| [www.icbc.com.cn](https://www.icbc.com.cn/) | `v.icbc.com.cn` |
| [www.icourse163.org](https://www.icourse163.org/) | `acstatic-dun.126.net`、`edu-cms.nosdn.127.net`、`edu-image.nosdn.127.net`、`mc.stu.126.net`、`mooc-image.nosdn.127.net` |
| [www.iqiyi.com](https://www.iqiyi.com/) | `static.iqiyi.com`、`static-s.iqiyi.com`（首页普通图标和背景与部分推广图共用，仅对该完整主机排除广告命中） |
| [www.jd.com](https://www.jd.com/) | `m.360buyimg.com`、`misc.360buyimg.com`、`static.360buyimg.com`、`storage.360buyimg.com` |
| [www.jlc.com](https://www.jlc.com/) | `pbt-pub.jlc.com`、`static.jlc.com` |
| [www.kimi.com](https://www.kimi.com/) | `statics.moonshot.cn` |
| [www.kugou.com](https://www.kugou.com/) | `login-user.kugou.com`、`staticssl.kugou.com` |
| [www.kuwo.cn](https://www.kuwo.cn/) | `h5s.kuwo.cn`、`h5static.kuwo.cn`、`kwimg1.kuwo.cn`、`kwimg2.kuwo.cn`、`kwimg3.kuwo.cn`、`kwimg4.kuwo.cn` |
| [www.lenovo.com.cn](https://www.lenovo.com.cn/) | `m1.lefile.cn`、`m2.lefile.cn`、`m7.lefile.cn`、`p3.lefile.cn`、`p4.lefile.cn` |
| [www.ly.com](https://www.ly.com/) | `m.elongstatic.com`、`pavo.elongstatic.com` |
| [www.meituan.com](https://www.meituan.com/) | `img.meituan.net`、`p0.meituan.net`、`s3plus.meituan.net` |
| [www.mgtv.com](https://www.mgtv.com/) | `img.mgtv.com`、`static.hitv.com` |
| [www.nio.cn](https://www.nio.cn/) | `cdn-public.nio.com` |
| [www.openatom.org](https://www.openatom.org/) | `file.oafimg.cn`、`res.oafimg.cn` |
| [www.oschina.net](https://www.oschina.net/) | `static.oschina.net` |
| [www.pinduoduo.com](https://www.pinduoduo.com/) | `cdn.pinduoduo.com`、`images.pinduoduo.com` |
| [www.qiniu.com](https://www.qiniu.com/) | `static.qiniu.com`、`www-static.qbox.me` |
| [www.qq.com](https://www.qq.com/) | `inews.gtimg.com`、`mat1.gtimg.com` |
| [www.qunar.com](https://www.qunar.com/) | `common.qunarzz.com`、`q.qunarzz.com` |
| [www.shanghai.gov.cn](https://www.shanghai.gov.cn/) | `cdn.shanghai.gov.cn` |
| [www.smartedu.cn](https://www.smartedu.cn/) | `cdncs.ykt.cbern.com.cn`、`topic.ykt.cbern.com.cn` |
| [www.smzdm.com](https://www.smzdm.com/) | `res.smzdm.com`、`static.smzdm.com`、`y.zdmimg.com` |
| [www.suning.com](https://www.suning.com/) | `image1.suning.cn`、`image2.suning.cn`、`image3.suning.cn`、`image4.suning.cn`、`image5.suning.cn`、`res.suning.cn` |
| [www.szlcsc.com](https://www.szlcsc.com/) | `alimg.szlcsc.com`、`static.szlcsc.com`、`wsimg.szlcsc.com` |
| [www.taobao.com](https://www.taobao.com/) | `g.alicdn.com` |
| [www.tesla.cn](https://www.tesla.cn/) | `assets-tcl.tesla.com` |
| [www.toutiao.com](https://www.toutiao.com/) | `sf3-cdn-tos.douyinstatic.com` |
| [www.vip.com](https://www.vip.com/) | `captcha.vip.com`、`shop.vipstatic.com` |
| [www.vivo.com.cn](https://www.vivo.com.cn/) | `portalstatic-cn.vivo.com`、`wwwresstatic.vivo.com.cn` |
| [www.vmall.com](https://www.vmall.com/) | `res.vmallres.com` |
| [www.volcengine.com](https://www.volcengine.com/) | `portal.volccdn.com` |
| [www.wanfangdata.com.cn](https://www.wanfangdata.com.cn/) | `cdn.login.wanfangdata.com.cn`、`cdn.w.wanfangdata.com.cn`、`ipv6.wanfangdata.com.cn` |
| [www.wanmei.com](https://www.wanmei.com/) | `static.games.wanmei.com` |
| [www.wechat.com](https://www.wechat.com/) | `newres.wechat.com`、`sgnewres.wechat.com` |
| [www.wegame.com.cn](https://www.wegame.com.cn/) | `wegame.gtimg.com` |
| [www.wps.cn](https://www.wps.cn/) | `ee.wpscdn.cn`、`global-volc.wpscdn.cn`、`kdocs-om.wpscdn.cn`、`qn.cache.wpscdn.cn`、`volcengine-kdocs-cache.wpscdn.cn` |
| [www.xiamenair.com](https://www.xiamenair.com/) | `rescms.xiamenair.cn` |
| [www.xiaohongshu.com](https://www.xiaohongshu.com/) | `fe-static.xhscdn.com`、`fe-video-qc.xhscdn.com`、`picasso-static.xiaohongshu.com` |
| [www.xiaopeng.com](https://www.xiaopeng.com/) | `s.xiaopeng.com`、`xps01.xiaopeng.com` |
| [www.ximalaya.com](https://www.ximalaya.com/) | `imagev2.xmcdn.com`、`s1.xmcdn.com` |
| [www.xuetangx.com](https://www.xuetangx.com/) | `fe-static-yuketang.yuketang.cn`、`proxt-cdn.xuetangx.com` |
| [www.xuexi.cn](https://www.xuexi.cn/) | `long-term-cache.xuexi.cn` |
| [www.youku.com](https://www.youku.com/) | `gw.alicdn.com`、`img.alicdn.com`、`m.ykimg.com` |
| [www.zhihu.com](https://www.zhihu.com/) | `pic2.zhimg.com`、`pic3.zhimg.com`、`pica.zhimg.com`、`static.zhihu.com` |
| [www.zhihuishu.com](https://www.zhihuishu.com/) | `assets.zhihuishu.com`、`base2.zhihuishu.com`、`file.zhihuishu.com`、`image.zhihuishu.com` |
| [www.zto.com](https://www.zto.com/) | `api.map.baidu.com`、`fscdn.zto.com` |
| [ys.mihoyo.com](https://ys.mihoyo.com/) | `webstatic.mihoyo.com` |
| [yuanbao.tencent.com](https://yuanbao.tencent.com/) | `static.yuanbao.tencent.com` |
| [yz.chsi.com.cn](https://yz.chsi.com.cn/) | `t1.chei.com.cn`、`t2.chei.com.cn`、`t3.chei.com.cn` |

## 海外网页资源证据（65）

| 入口 | 核实的精确资源主机 |
|---|---|
| [arxiv.org](https://arxiv.org/) | `static.arxiv.org` |
| [developer.android.com](https://developer.android.com/) | `www.gstatic.com` |
| [docs.gl-inet.com](https://docs.gl-inet.com/) | `static.gl-inet.com` |
| [docs.stripe.com](https://docs.stripe.com/) | `b.stripecdn.com` |
| [en.wikipedia.org](https://en.wikipedia.org/) | `thumb.wikimedia.org` |
| [gemini.google.com](https://gemini.google.com/) | `gemini.gstatic.com` |
| [genshin.hoyoverse.com](https://genshin.hoyoverse.com/) | `webstatic.hoyoverse.com` |
| [go.dev](https://go.dev/) | `fonts.googleapis.com` |
| [help.openai.com](https://help.openai.com/) | `help-center-cdn.oaistatic.com` |
| [huggingface.co](https://huggingface.co/) | `cdn-avatars.huggingface.co` |
| [linear.app](https://linear.app/) | `static.linear.app`、`webassets.linear.app` |
| [open.spotify.com](https://open.spotify.com/) | `charts-images.scdn.co`、`encore.scdn.co`、`i.scdn.co`、`open.spotifycdn.com`、`pickasso.spotifycdn.com` |
| [openai.com](https://openai.com/) | `cdn.openai.com` |
| [platform.claude.com](https://platform.claude.com/) | `js.hcaptcha.com` |
| [pypi.org](https://pypi.org/) | `pypi-camo.freetls.fastly.net` |
| [slack.com](https://slack.com/) | `a.slack-edge.com` |
| [stackexchange.com](https://stackexchange.com/) | `i.sstatic.net` |
| [steamcommunity.com](https://steamcommunity.com/) | `community.fastly.steamstatic.com`、`shared.fastly.steamstatic.com` |
| [store.steampowered.com](https://store.steampowered.com/) | `cdn.fastly.steamstatic.com`、`shared.fastly.steamstatic.com`、`store.fastly.steamstatic.com` |
| [stripe.com](https://stripe.com/) | `assets.stripeassets.com`、`b.stripecdn.com`、`images.stripeassets.com` |
| [superuser.com](https://superuser.com/) | `i.sstatic.net` |
| [support.apple.com](https://support.apple.com/) | `km.support.apple.com` |
| [ubuntu.com](https://ubuntu.com/) | `assets.ubuntu.com` |
| [vercel.com](https://vercel.com/) | `assets.vercel.com` |
| [www.airbnb.com](https://www.airbnb.com/) | `a0.muscache.com` |
| [www.anthropic.com](https://www.anthropic.com/) | `assets.claude.com` |
| [www.apple.com](https://www.apple.com/) | `is1-ssl.mzstatic.com` |
| [www.atlassian.com](https://www.atlassian.com/) | `ds-cdn.prod-east.frontend.public.atl-paas.net`、`wac-web.prod-east.frontend.public.atl-paas.net` |
| [www.blizzard.com](https://www.blizzard.com/) | `blz-contentstack-images.akamaized.net`、`navbar.blizzard.com` |
| [www.crossref.org](https://www.crossref.org/) | `assets.crossref.org` |
| [www.disneyplus.com](https://www.disneyplus.com/) | `disney.images.edge.bamgrid.com`、`static-assets.bamgrid.com`、`vod-bgc-na-east-1.media.dssott.com` |
| [www.dropbox.com](https://www.dropbox.com/) | `cfl.dropboxstatic.com`、`fjord.dropboxstatic.com` |
| [www.ea.com](https://www.ea.com/) | `drop-assets.ea.com` |
| [www.facebook.com](https://www.facebook.com/) | `static.xx.fbcdn.net` |
| [www.figma.com](https://www.figma.com/) | `static.figma.com` |
| [www.gl-inet.com](https://www.gl-inet.com/) | `static.gl-inet.com` |
| [www.gog.com](https://www.gog.com/) | `images.gog-statics.com`、`images.gog.com`、`menu-static.gog-statics.com`、`store-static-modular.gog-statics.com` |
| [www.hoyoverse.com](https://www.hoyoverse.com/) | `webstatic.hoyoverse.com` |
| [www.instagram.com](https://www.instagram.com/) | `static.cdninstagram.com` |
| [www.jetbrains.com](https://www.jetbrains.com/) | `resources.jetbrains.com` |
| [www.kaggle.com](https://www.kaggle.com/) | `apis.google.com` |
| [www.larksuite.com](https://www.larksuite.com/) | `lf-package-sg.larksuitecdn.com`、`p16-hera-overseas.larksuitecdn.com`、`sf16-sg.larksuitecdn.com` |
| [www.linkedin.com](https://www.linkedin.com/) | `static.licdn.com` |
| [www.microsoft.com](https://www.microsoft.com/) | `assets.onestore.ms`、`c.s-microsoft.com`、`cdn-dynmedia-1.microsoft.com`、`img-prod-cms-rt-microsoft-com.akamaized.net`、`uhf.microsoft.com` |
| [www.netflix.com](https://www.netflix.com/) | `assets.nflxext.com`、`help.nflxext.com` |
| [www.ni.com](https://www.ni.com/) | `ni.scene7.com` |
| [www.nintendo.com](https://www.nintendo.com/) | `assets.nintendo.com` |
| [www.notion.com](https://www.notion.com/) | `app.notion.com` |
| [www.overleaf.com](https://www.overleaf.com/) | `cdn.overleaf.com` |
| [www.pinterest.com](https://www.pinterest.com/) | `s.pinimg.com` |
| [www.playstation.com](https://www.playstation.com/) | `gmedia.playstation.com` |
| [www.primevideo.com](https://www.primevideo.com/) | `m.media-amazon.com` |
| [www.roblox.com](https://www.roblox.com/) | `cdn.foundation.roblox.com`、`css.rbxcdn.com`、`images.rbxcdn.com`、`js.rbxcdn.com` |
| [www.shopify.com](https://www.shopify.com/) | `shopify-assets.shopifycdn.com` |
| [www.st.com](https://www.st.com/) | `assets.st.com` |
| [www.steamdeck.com](https://www.steamdeck.com/) | `cdn.fastly.steamstatic.com` |
| [www.ti.com](https://www.ti.com/) | `dam.ti.com` |
| [www.tiktok.com](https://www.tiktok.com/) | `sf16-website-login.neutral.tiktokcdn-eu.com` |
| [www.twitch.tv](https://www.twitch.tv/) | `assets.twitch.tv` |
| [www.videolan.org](https://www.videolan.org/) | `images.videolan.org` |
| [www.whatsapp.com](https://www.whatsapp.com/) | `scontent.whatsapp.net`、`static.whatsapp.net` |
| [www.wiley.com](https://www.wiley.com/) | `assets.prod.webflow.wiley.com`、`assets.wiley.com` |
| [www.xbox.com](https://www.xbox.com/) | `assets-xbxweb.xbox.com`、`assets.xboxservices.com`、`cms-assets.xboxservices.com` |
| [www.zoom.com](https://www.zoom.com/) | `st1.zoom.us`、`us01ccistatic.zoom.us` |
| [x.com](https://x.com/) | `abs.twimg.com` |

## 查询边界

Codeberg 和 OpenWrt 论坛的部分页面受自动访问限制。OpenWrt 部分只采用公开软件包文档。检索 X、知乎、Chiphell、Hostloc、吾爱破解、爱快论坛及 Brave、Cloudflare 社区时，未取得足以核实本次域名的独立材料。论坛、社交媒体和检索摘要不能证明某个域名安全。GitLab、Gitee 的项目、镜像和移动仓库须按维护者和上游再次去重。

涉及 IPRoyal 的直接依据来自其官网、公开图片和规则文件本身。没有把论坛里的相似案例算作该站点的误报证明。第一批检查 46 个公开首页，本轮从 379 个国内外公开首页中取得 253 份含资源引用的结果，人工选择其中 145 个页面。两轮有交集，按首页地址去重。脚本不会执行站内脚本或自动访问引用资源，不可访问也不代表存在风险。
