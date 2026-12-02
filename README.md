# Routing Rules

为 PassWall2、sing-box 和其他兼容客户端提供可订阅的全球域名、IP 地址库及直连补集。每个版本附带可选平台目录、数据来源和 SHA-256 校验值。[查看最新版本](https://github.com/Ghostdehole/routing-rules/releases/latest)

## 订阅文件

| 文件 | 用途 |
| --- | --- |
| [geosite.dat](https://github.com/Ghostdehole/routing-rules/releases/latest/download/geosite.dat) | 完整的 Loyalsoldier 域名库，字节与该版本上游相同，包含服务、企业、地域和带属性的子集 |
| [geoip.dat](https://github.com/Ghostdehole/routing-rules/releases/latest/download/geoip.dat) | V2Ray 格式全球国家、地区、服务商和私有地址；国家数据来自 DB-IP Lite，中国大陆采用运营商公布路由 |
| [education-direct.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/education-direct.srs) | 北京信息科技大学、超星学习通独立直连规则，可设置高于共享 CDN 的优先级 |
| [cn-supplement.srs](https://github.com/Ghostdehole/routing-rules/releases/latest/download/cn-supplement.srs) | 自定义、教育域名及多源核对后补入的国内域名和 IP 段 |
| [policy.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json) | 常用平台、独立出站选项、匹配顺序；含 Steam 大陆下载和 Steam 全球下载 |
| [catalog.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json) | 可以按需启用的长尾服务、Steam 商店及社区；每组独立 ID，按 rank 排序 |
| [tag-index.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/tag-index.json) | 全部 GeoSite 标签的用途，包括平台映射、地域和组合分类 |
| [manifest.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/manifest.json) | 版本、各项输入的 URL 与哈希、规模、待核实域名和可校验的产物摘要 |

点击文件名可下载最新版。需要可重复的安装或回滚时，请在 [Releases](https://github.com/Ghostdehole/routing-rules/releases) 选定一个标签，从同一版本下载全部所需文件和 `SHA256SUMS`。在该目录运行 `sha256sum -c SHA256SUMS` 前应下齐清单中的文件。SHA-256 检查传输完整性，来源以本仓库和上游发布账户为准。

## 如何分流

1. 对自定义及教育服务设置前置直连。独立教育集收录经过核对的域名和公开主机地址，以及 GeoSite 的整组超星规则。域名后缀按完整标签匹配。
2. 优先处理已明确区分国内、国际的服务分支。TikTok、哔哩哔哩国际版、国内外 Steam 下载分别匹配。Steam 全球商店、登录及社区继续采用各自的平台策略。共享 CDN 的同一主机可能同时承载多类内容。
3. 常用全球平台各有选择，其余已识别的平台可在目录中按需启用。按服务细分后再匹配集团、跨业务平台和共享云服务。YouTube 有独立出站建议，具体端点、协议支持及带宽由订阅端决定。
4. 国内域名和已核实的国内 IP 直连。未知目的地可设置海外代理兜底。仅能看到 IP 的连接、同域多业务以及未公布的新域名仍有判定边界。

## 国内增量如何核验

数据构建保留原始 GeoSite 的精确、后缀、正则与关键词含义。Felix Yan 的大陆、Apple 和 Google 表均纳入来源清单。主表中新出现、尚未覆盖的域名须另有独立来源方可自动加入。机构官网的相关证据列于 [域名证据](domains/independent-evidence.json)。Apple、Google 和带中国属性的具体服务按平台规则处理；待核实项可在发布清单查看。

IP 补集先求 APNIC 中国分配记录与运营商 BGP 前缀的交集，再扣除现有 CN 地址空间。IPv4 与 IPv6 独立计算。APNIC 反映初始登记，BGP 反映网络通告，两项均有地域判定局限。

## 自动更新与复现

GitHub Actions 每天 UTC 01:27（北京时间 09:27）运行，也可在 **Actions → Refresh routing rules → Run workflow** 手动运行。GeoSite 跟踪发布版本，DB-IP Lite 每月更新，运营商和服务商数据按各自的更新周期读取。新域名标签按类型与子集自动映射，发布清单显示与上一版的变化。

工作流固定 sing-box 编译器版本与校验值，校验上游发布摘要、类别数量、样例、所有可选平台的匹配优先级及上一版规模。全部检查通过后上传草稿，逐个比对 GitHub 端 SHA-256，再发布整版。失败时原有最新版仍可使用。

本地需 Python 3.11+ 和 sing-box 1.14.7。运行 `python scripts/build.py --sing-box /path/to/sing-box`。再次构建同一输入可用 `--cached`，并以 `--previous previous-manifest.json` 对比前一版。`.cache/` 保留各次输入的本地快照，`dist/` 为本次产物。

## 数据来源

全球国家数据经转换与区域替换。IP Geolocation by [DB-IP](https://db-ip.com)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。网页应用使用该数据时，应在显示结果的页面链接到 DB-IP。其他输入和条款见 [来源说明](NOTICES.txt)、[许可证原文](licenses/) 和各版本的 manifest。
