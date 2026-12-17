# 搜索广告与视频推荐的网络层边界

## 为什么仍有广告卡片

服务端可以把推广和正常结果一起返回。以 360 搜索为例，匿名请求一个公开结果页时，原始 HTML 中已有多个标为广告的区块。投放方会变化，样本不能证明其他用户看到的广告来自同一主机。仅阻止广告跳转仍会显示卡片。搜索排序、标题里的软件名称和赞助商官网都不能单独作为封禁依据。

B 站首页的推荐接口和图片服务承载正常视频。公开样本能确认正常视频依赖这些接口，不能据此认定某张截图中的图片由哪个主机提供。可参考 [AdGuard 的具体页面过滤规则](https://github.com/AdguardTeam/AdguardFilters/blob/3f533c390e2c249b9c625aa630bdc6aacaad6a31/ChineseFilter/sections/specific.txt#L2417-L2419) 和 [AdGuard Home 的能力说明](https://adguard-dns.io/kb/zh-CN/adguard-home/faq/)。本项目不解密 HTTPS、不安装插件、不屏蔽主站、共享 CDN 或登录接口来消除卡片。

## 如何核验

- [业务样本](../policies/search-services.json)按精确主机验证百度、360 搜索、搜狗、神马、头条、中国搜索、夸克、必应、微信和 B 站。中文及国际入口沿用原来的直连或代理。360 导航保持原样。
- 对比国内广告增强与仿冒防护开启时的四种组合。包括不叠加扩展广告包、三合一、独立 PRO 与 TIF Mini 及秋风、Pro++ 与 TIF Medium。逐主机核对路由与 DNS 是否一致，保留 3 个已核实的 B 站广告或上报主机拦截。结果见扩展分支 `coverage.json` 中的 `search_services`。
- 对 [百度推广](https://tg.baidu.com/m/wiki/help/12185.html)、[必应 UET](https://help.ads.microsoft.com/apex/index/3/en/56686)、神马广告图片与混合用途的搜索建议接口，只记录当次实际结果。发现额外直接封禁证据后单独审查。普通搜索失败时先定位受影响的具体请求。

## 公开白名单

[清单](../sources/allowlists.json)记录原始维护者、许可、文档、版本、指纹、格式和家族。[日更核对](https://github.com/Ghostdehole/routing-rules/blob/extensions/allowlists.json)只公开项目状态、摘要和本地已有主机的对照结果。[AdGuard DNS 语法](https://adguard-dns.io/kb/general/dns-filtering-syntax/)中的例外可能覆盖子域。此处只按精确主机对照，不继承后缀、优先级或第三方脚本。浏览器路径、页面来源、资源类型、通配符和复杂表达式不转换为主机级豁免。

1. 对活动项目先确定同一次提交，验证该提交的许可证后再取已审阅的文件。归档项目使用冻结指纹。许可发生变化时隔离，下载失败或文件数量突变时尝试复核过的固定版本。两者都失败时标出缺失，不更改现有例外。
2. 内容相同、行序不同以及同一维护家族不会产生额外票数。仅观察的来源不能升级为独立证据。与 [PRO 冲突报告](https://github.com/Ghostdehole/routing-rules/blob/extensions/ad-review.json) 对照，有多方信号也不能自动放行。
3. 查明受影响的正常功能，按[原始业务证据](allowlist-sources.md)补入固定策略。例外只应用于广告判断，保留威胁情报、仿冒防护、用户拒绝项及原来的出站。设备只下载成品，无须把外部白名单导入 AdGuard Home。
