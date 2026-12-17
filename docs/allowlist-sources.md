# 广告误拦排查与资料来源

2026 年 12 月 17 日核查。下列 108 个链接分为业务证据、规则与文档、项目、案例和官网资源。若多个页面来自同一维护者或镜像，来源仍只算一家。官网资源证据表仅列本次采用的 29 个首页，具体 HTML 标签可查 [asset-evidence.json](../policies/asset-evidence.json)。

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
| [Apple 企业网络要求](https://support.apple.com/en-us/101555) | 选取 Apple 账户及相关服务主机，保留原有 Apple 地区分流和隐私中继策略。 |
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

## 国内网页资源证据（19）

| 入口 | 引用的已审核主机 |
|---|---|
| [meeting.tencent.com](https://meeting.tencent.com/) | `cdn.meeting.tencent.com` |
| [pan.baidu.com](https://pan.baidu.com/) | `nd-static.bdstatic.com` |
| [pay.weixin.qq.com](https://pay.weixin.qq.com/) | `gtimg.wechatpay.cn`、`wx.gtimg.com` |
| [weixin.qq.com](https://weixin.qq.com/) | `res.wxqcloud.qq.com.cn` |
| [www.163.com](https://www.163.com/) | `nimg.ws.126.net`、`static.ws.126.net` |
| [www.alipay.com](https://www.alipay.com/) | `gw.alipayobjects.com`、`mdn.alipayobjects.com`、`img.alicdn.com` |
| [www.aliyun.com](https://www.aliyun.com/) | `cloud-assets.alicdn.com`、`gw.alicdn.com`、`img.alicdn.com`、`website.alyasset.com` |
| [www.chaoxing.com](https://www.chaoxing.com/) | `pan-yz.chaoxing.com` |
| [www.cnki.net](https://www.cnki.net/) | `login.cnki.net`、`piccache.cnki.net` |
| [www.doubao.com](https://www.doubao.com/) | `lf-flow-web-cdn.doubao.com` |
| [www.feishu.cn](https://www.feishu.cn/) | `sf3-scmcdn-cn.feishucdn.com` |
| [www.iqiyi.com](https://www.iqiyi.com/) | `static.iqiyi.com` |
| [www.jd.com](https://www.jd.com/) | `m.360buyimg.com`、`misc.360buyimg.com`、`static.360buyimg.com`、`storage.360buyimg.com` |
| [www.qq.com](https://www.qq.com/) | `inews.gtimg.com`、`mat1.gtimg.com` |
| [www.taobao.com](https://www.taobao.com/) | `g.alicdn.com` |
| [www.wps.cn](https://www.wps.cn/) | `ee.wpscdn.cn`、`global-volc.wpscdn.cn`、`kdocs-om.wpscdn.cn`、`qn.cache.wpscdn.cn`、`volcengine-kdocs-cache.wpscdn.cn` |
| [www.xiaohongshu.com](https://www.xiaohongshu.com/) | `fe-static.xhscdn.com`、`fe-video-qc.xhscdn.com`、`picasso-static.xiaohongshu.com` |
| [www.youku.com](https://www.youku.com/) | `m.ykimg.com`、`gw.alicdn.com`、`img.alicdn.com` |
| [www.zhihu.com](https://www.zhihu.com/) | `pic2.zhimg.com`、`pic3.zhimg.com`、`pica.zhimg.com`、`static.zhihu.com` |

## 海外网页资源证据（10）

| 入口 | 引用的已审核主机 |
|---|---|
| [openai.com](https://openai.com/) | `cdn.openai.com` |
| [steamcommunity.com](https://steamcommunity.com/) | `community.fastly.steamstatic.com`、`shared.fastly.steamstatic.com` |
| [store.steampowered.com](https://store.steampowered.com/) | `store.fastly.steamstatic.com`、`shared.fastly.steamstatic.com`、`cdn.fastly.steamstatic.com` |
| [www.apple.com](https://www.apple.com/) | `is1-ssl.mzstatic.com` |
| [www.dropbox.com](https://www.dropbox.com/) | `cfl.dropboxstatic.com`、`fjord.dropboxstatic.com` |
| [www.figma.com](https://www.figma.com/) | `static.figma.com` |
| [www.jetbrains.com](https://www.jetbrains.com/) | `resources.jetbrains.com` |
| [www.microsoft.com](https://www.microsoft.com/) | `assets.onestore.ms`、`c.s-microsoft.com`、`img-prod-cms-rt-microsoft-com.akamaized.net` |
| [www.notion.com](https://www.notion.com/) | `app.notion.com` |
| [www.zoom.com](https://www.zoom.com/) | `st1.zoom.us`、`us01ccistatic.zoom.us` |

## 查询边界

Codeberg 和 OpenWrt 论坛的部分页面受自动访问限制。OpenWrt 部分只采用公开软件包文档。检索 X、知乎、Chiphell、Hostloc、吾爱破解、爱快论坛及 Brave、Cloudflare 社区时，未取得足以核实本次域名的独立材料。论坛、社交媒体和检索摘要不能证明某个域名安全。GitLab、Gitee 的项目、镜像和移动仓库须按维护者和上游再次去重。

涉及 IPRoyal 的直接依据来自其官网、公开图片和规则文件本身。没有把论坛里的相似案例算作该站点的误报证明。2026 年 12 月 17 日从 46 个公开首页中取得 41 份可解析的资源引用，再人工筛选。对不可访问的页面不作风险判断。
