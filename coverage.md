# Coverage Report · 中国大陆场景覆盖

核心版本 rules-202612290344-793bd214f2b6

| 格式 | 完整分组数 |
|---|---:|
| sing-box | 1407 |
| srs | 1407 |
| mihomo | 1407 |
| classical | 1390 |
| classical-yaml | 1390 |
| quantumult-x | 1390 |
| v2ray-routing | 1407 |
| egern | 1407 |

独立场景共 65 组。MRS 有 1405 份域名文件和 20 份 IP 文件，另有 25 组需同时订阅残余文本。
路由回放 3875 项，其中微信 655 项。 可选大陆广告补集 1438 条，默认关闭。

## 教育与公共服务

高校名单共 3196 所，有可路由官网证据的 2738 所，全部必需项覆盖 3 所。各项按有相应来源的学校计数。

| 字段 | 学校数 |
|---|---:|
| authentication | 36 |
| teaching | 246 |
| library | 454 |
| vpn | 145 |
| official | 1585 |
| ipv4 | 6 |
| ipv6 | 14 |
| routed_homepages | 2738 |
| all_required | 3 |

原政务窗口明细 76 条。默认和严格配置分别回放 TCP 443、UDP 443 直连及 DNS 交给 ADG，共 1050 次检查。

政务、公共服务及行业样本 164 个主机，单列城市样本 11 个主机。合并去重后 175 个，回放通过 175 个。未覆盖主机 0 个。主机未知的记录 0 条。只统计目录列明的主机。通用后缀命中不代表已逐站核实或完成在线业务。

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
