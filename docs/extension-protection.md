# 扩展广告例外与威胁判断

## 生成包含前置条件的配置

只订阅一份广告拦截文件会丢失前置条件。已有同一版核心目录和扩展直链目录时，可在仓库根目录离线生成一份 sing-box 路由及 DNS 片段。把示例路径改成实际路径，输出目录须为新目录。

~~~bash
python3 -m routing_rules.extensions.cli render \
  --core .cache/core --direct .cache/edition/direct \
  --preset balanced --choose phishing-active=reject \
  --slot ads-cn-extra=reject --out .cache/selection
(cd .cache/selection && sha256sum --check --quiet SHA256SUMS)
~~~

`balanced` 选择 PRO、TIF Mini、秋风合并包。示例另选活跃仿冒和国内广告增强。检查 `selection.json` 的实际选择、时效警告和核心版本。在现有客户端绑定出口、DNS 和入口，验证完整配置后再切换。校验失败时保留原配置。

如需手工组合，请使用同一版索引和所有选定分片，核对每份文件的路径、长度、SHA-256 与来源。每个广告分片都要使用两份精确例外。

1. 独立威胁和用户明确选择的安全控制单独判断。广告例外不能跳过这些检查，不能新增直连或代理动作。
2. 保留核心 `PfLocalDirect` 在广告前对同程五个精确主机的动作，分别为 `file.40017.cn`、`js.40017.cn`、`pic3.40017.cn`、`pic4.40017.cn`、`pic5.40017.cn`。不要放行整个 `40017.cn`。若独立威胁与这些主机冲突，先停用新组合并复核。
3. `balanced-combined`、`global-pro`、`global-pro-plus`、`cn-app-lite` 按“命中分片，且未命中国内精确例外，且未命中海外精确例外”拒绝。其余请求继续原有分流。路由和 DNS 使用相同条件。组合包在生成例外前已剔除 TIF Mini 命中的主机。
4. Mihomo 使用 `mrs-providers.yaml` 中对应的提供器和 `examples/<组名>.mihomo.yaml` 中的 AND 规则。两份例外依次为 `ad-guard-cn` 和 `ad-guard-world`。文件位置见 `groups.balanced-combined.ad_guards`，顺序、作用域或摘要不符时停止导入。
5. 只支持正向匹配时，使用 `.conf` 或 `selections.json` 中指向 `shared/` 的广告分片。其他文本格式按 `positive_ad_files` 查找。文件与本批订阅逐字节一致。原始文件用于核对，勿同时导入。正向规则无法从后缀中只扣除一个主机，可能少拦部分未单列的子域，逐片差异见包内 `ad-exceptions.json`。

## 多租户服务的复核范围

2026-12-21 发布输入中，`mesh-ddns`、`dev-github`、`dev-gitlab` 的部分业务后缀覆盖了更具体的威胁条目。对照 `sources/extensions.json`、服务声明、当日 DLC 输入和威胁源，限定以下范围。

| 业务组 | 经复核的多租户后缀 |
|---|---|
| `mesh-ddns` | `camdvr.org`、`ddns.net`、`dpdns.org`、`duckdns.org`、`giize.com`、`hopto.org`、`mysynology.net`、`ooguy.com`、`serveirc.com`、`sytes.net` |
| `dev-github` | `github.io` |
| `dev-gitlab` | `gitlab.io` |

只有业务组和后缀同时匹配时，HaGeZi TIF Mini、Medium 及 PhishDestroy 活跃仿冒源中的具体子域才可保留。前两者沿用上游后缀匹配，仿冒源仅匹配精确主机并保留其自带例外。服务根域、业务探针、关键主机及其上级、另一个受保护业务使用的后缀继续受保护。普通广告源不获得这项权限。新来源、服务组或后缀需要独立复核。

`coverage.json` 的 `service_conflicts` 按去重前的来源行统计。保留项按 DDNS、Pages 分列，暂缓项按服务根域、关键主机及上级、其他业务冲突分列。上游例外与人工暂缓单独记录。Mini 和 Medium 高度重叠，不可相加计数。列入威胁源不等于已确认恶意，复核无需访问目标。

TIF 按上游修改时间计算 72 小时，活跃仿冒按来源文件提交时间计算 48 小时。重新生成配置时跳过过期威胁源，过期的合并包回退到 PRO 和秋风。已加载的静态配置不会自动撤销，需定期重新生成并校验。

## 对照告警

只在本机处理脱敏的 UTF-8 CSV，表头为 `vendor,host,category`。下例中的摘要来自可信发布清单对扩展 `index.json` 的记录。直链目录要有该索引、全部域名分片 JSON 和两份精确例外 JSON。

~~~bash
python3 -m routing_rules.security.security_events .cache/alerts.csv \
  --compare .cache/edition/direct --index-sha256 "$INDEX_SHA256"
~~~

输出区分可用与过期的候选命中，跳过 IP 过滤包。结果只反映所给快照，不能据此判定设备上已启用哪些规则。
