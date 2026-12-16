# 云端预编译与内核选择

## 怎么订阅

从 [稳定索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json) 读取一次 `canonical_tag`、`feed_tag`、`pinned` 和 `data`。后续文件使用这次读到的两个固定地址。先核对 `data + SHA256SUMS` 的摘要是否等于 `data_checksums_sha256`，再逐项核对清单。客户端目录的校验根为 `client_checksums_sha256`。不要在一次更新中反复读取 latest。

| 用途 | 固定路径 | 说明 |
| --- | --- | --- |
| 单独订阅某个平台 | `pinned + catalog.json` | 每个组的 `files.srs`、`mrs-domain`、`mrs-ipcidr` 及 `mrs-residual` 按实际存在的字段读取。所有分片需保持相同出站。 |
| PassWall2 外置适配 | `data + router.tar.gz` | `router-manifest.json` 记录版本、附件摘要、长度和布局摘要。原有 SRS 组全部保留。 |
| GeoSite / GeoIP 离线 SRS | `data + geodata-srs.tar.gz` | 提供完整原始标签、属性子集和 CIDR。包含索引、许可说明及逐文件校验。 |
| GeoSite / GeoIP 离线 MRS | `data + geodata-mrs.tar.gz` | 解包后按 `rule-providers.yaml` 指向同目录本地文件。需自行指定路由动作。 |
| Xray | `router-manifest.json → legacy → geosite.dat / geoip.dat` | 仅按需下载两项各自的 `url`。核对 `bytes`、`sha256` 及 `native.dat_sha256`。两项必须属于同一核心版本。 |
| 覆盖统计 | `data + native-coverage.json` | 区分原始标签、属性、二进制、文本配套与路由器复用数。 |
| 可选防护与服务 | [独立扩展](extensions.md) | 按同一核心版本的扩展索引取选定的分片。未明确启用的包不参与分流。 |

## 路由器使用边界

- 保持原有 7 项订阅资源和 17 项核心发布。外置更新器核对全部元数据，日常只获取所需的配置、预编译 SRS 和已选扩展。升级原包并不会让旧更新器自动具有这项能力。
- `layout.json` 的 `selectors` 将原有 `geosite-…`、`geoip-…` 名称映射到同一归档内的 SHA-256 对象。映射仅提供数据。是否使用、规则顺序、出口和 DNS 仍由所选策略决定。 `native-selectors.json` 供离线核对。
- 目录中的每个可用 Geo 标签和常用 PassWall2 锚点都需具备非空来源。额外自定义标签缺失时，更新器应停止激活，保留当前版本。不得借用其他版本的文件、生成空规则或扩大到父标签。
- 仅把指定的常用别名装进路由器包。未选的全球地址库、原始广告库等放在离线归档。内置保护策略、可选规则和无条件直连是不同用途。不要将整份 GeoSite、所有国家地址或广告库当成一个出站。
- 运行时不需要 GeoView 把 DAT 转换为 SRS。保留上游组件便于原生功能使用。Xray 的 DAT 是独立兼容入口，无法单靠 DAT 复刻 sing-box 的 DNS 故障策略、协议嗅探和可选规则，切换前需验证目标配置。
- 不导入 ADG 过滤器，不更改路由器的 IPv6 开关。

## 验证方法

```sh
python3 -m routing_rules.checks.check_native dist export
python3 -m routing_rules.checks.validate dist export
```

Actions 使用官方 sing-box 1.14.9 编译，1.14.7 独立反编译并逐项复核。Mihomo 的 `domain` 与 `ipcidr` 分别编译及回读，正则和关键词使用 `classical` 文本配套。`only_classical` 明列只含这类表达式的原始属性子集。用空二进制或更宽的域名后缀填补这些条目会改变分流结果。

校验涵盖原始两份 DAT 的来源摘要、标签属性、非空校验、对象摘要、归档成员、全部 SRS 的两版内核加载、Mihomo 本地提供器以及 Xray 原生配置。CI 不通过海外网络可达性删除国内域名。原始数据和衍生包沿用各自的许可及署名。
