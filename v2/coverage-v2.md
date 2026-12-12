# Coverage Report · 中国大陆场景覆盖

核心版本 rules-202612112204-4011ab1c203b

| 格式 | 完整分组数 |
|---|---:|
| sing-box | 1229 |
| srs | 1229 |
| mihomo | 1229 |
| classical | 1212 |
| classical-yaml | 1212 |
| quantumult-x | 1212 |
| v2ray-routing | 1229 |
| egern | 1229 |

独立场景共 60 组。MRS 有 1227 份域名文件和 20 份 IP 文件，另有 26 组需同时订阅残余文本。
路由回放 664 项，其中微信 393 项。 可选大陆广告补集 978 条，默认关闭。

## 教育与公共服务

高校名单共 3196 所，有可路由官网证据的 2739 所，全部必需项覆盖 3 所。各项按有相应来源的学校计数。

| 字段 | 学校数 |
|---|---:|
| authentication | 36 |
| teaching | 246 |
| library | 454 |
| vpn | 145 |
| official | 1585 |
| ipv4 | 6 |
| ipv6 | 14 |
| routed_homepages | 2739 |
| all_required | 3 |

原政务窗口明细 76 条。新增场景独立核算，不将所有 .gov.cn 视作逐站核实。

## 需要保留原始格式的分组

以下分组的部分表达式不能等价迁移。完整匹配优先使用 SRS 或 Mihomo 配套规则。

- PfDomesticRegion · quantumult-x, classical
- PfJavdb · quantumult-x, classical
- PfViu · quantumult-x, classical
- PfGooglePlay · quantumult-x, classical
- PfVimeo · quantumult-x, classical
- PfKinopub · quantumult-x, classical
- PfNetflix · quantumult-x, classical
- PfOpenai · quantumult-x, classical
- PfEpicgames · quantumult-x, classical
- PfAws · quantumult-x, classical
- PfAmazon · quantumult-x, classical
- PfDomainsCn · quantumult-x, classical
- PfDomainsWorld · quantumult-x, classical
- game-mihoyo-cn · quantumult-x, classical
- games-cn · quantumult-x, classical
- ai-global · quantumult-x, classical
- non-mainland · quantumult-x, classical

## 证据边界

状态按源文件、静态证据和离线回放统计。真实出口、应用通话、原生客户端与路由器故障恢复留给实机验收。
没有独占地址证据的服务保持域名模式，区域分配和共享 CDN 地址不代表某个 App 的独占 IP。
