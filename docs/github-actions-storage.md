# GitHub Actions 存储主机的匹配范围

2026-12-29 复核了 GitHub Actions 使用的 Azure Blob 存储主机。`PfGithub` 与可选的 `dev-github` 在原有 20 个完整主机之外，各补入 120 个完整主机。两组引用相同的主机，合计仍是 140 个不同名称。此项调整不修改原始 `geosite.dat`，不增加 Azure 地址段、共享后缀或过滤例外。

## 为什么平台位置不应随存储写法变化

上游把 20 个精确主机合并为 1 条表达式时，若直接用条数排序，GitHub 会提前越过原有服务。平台目录对已审核的两种写法按相同权重排序，同位置同权重时 GitHub 排在 Gemini 等同组服务之后。构建仍逐个核对 140 个存储账号。权重只用于排序，不改变可匹配的主机。

## 为什么社区文件从 58 条变为 39 条

[V2Fly 早期变更](https://github.com/v2fly/domain-list-community/pull/3542)考虑到 Azure Blob 由不同租户共用，移除了整个 `blob.core.windows.net` 后缀，改列编号 0–19 的 20 个主机。[社区来源登记](../sources/extensions.json)中的 `origins.dlc.reviewed_commit` 对应[原审核文件](https://github.com/v2fly/domain-list-community/blob/51adeaf86cb21c3a32963d9f4a42e2e3d29f7f9c/data/github)。它与[旧批扩展原件](https://github.com/v2fly/domain-list-community/blob/3a53715eba601416e75ec5b656bf8ca2f7d08dcb/data/github)内容相同。

随着 Actions 增加存储账号，[PR #4537](https://github.com/v2fly/domain-list-community/pull/4537)将这 20 个 `full:` 项替换为下面一条正则。[提交 2a35279](https://github.com/v2fly/domain-list-community/commit/2a3527922cb4c694635361a0859d45b136a6311b)保留了其余 38 条记录。有效行数扣除空行和注释，仍包含引用和带属性的条目。

```text
regexp:^productionresultssa\d+\.blob\.core\.windows\.net$
```

| 社区文件 | 有效行数 | 文件 SHA-256 |
| --- | ---: | --- |
| 原审核记录 `community.github` | 58 | `549a8bf61fd4a673a59e0a0f8794e66e5228d6a8bc759c6f4888a287e728ccc2` |
| [正则版本](https://github.com/v2fly/domain-list-community/blob/2a3527922cb4c694635361a0859d45b136a6311b/data/github) | 39 | `e36e5c7d80fa45472b9a3d897ca99a772882d277da22b80e0eadc501d6aeb114` |

[存储主机校验](../routing_rules/policy/github_actions.py)只接受两种已审形式。涉及 `productionresultssa` 的记录要么恰好是原来的 20 个精确项，要么只有上面这一条正则。扩展读取 `data/github` 时先按原大小写比较，避免把 `\D` 转成 `\d`。只在后一种情形下，将这一条还原为编号 0–19 的 20 个精确项，再按原有 58 条基准检查规模。原件和原始摘要保留。混用两种形式、增加属性或改写正则均须重新审核。

## 另外 120 个主机来自哪里

[GitHub Actions 网络要求](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)列出任务摘要、日志、工作流产物和缓存传输需要使用 Azure Blob。文档中的通配范围描述网络需求。[Azure 存储账号说明](https://learn.microsoft.com/en-us/azure/storage/common/storage-account-overview)表明每个账号有独立的名称空间，不能据此把整个平台都归给 GitHub。

具体名称按[已登记的 GitHub Meta 输入](../sources/registry.json)交叉确认。[官方接口](https://api.github.com/meta)的 [REST 说明](https://docs.github.com/en/rest/meta/meta)可用于核对字段含义。只查看同批 `github-meta.json` 中 `domains.actions` 的完整主机名。下表中的编号按十进制写入 `productionresultssa<N>.blob.core.windows.net`，不补前导零。

| 编号范围（含两端） | 名称数 | 处理方式 |
| --- | ---: | --- |
| 0–19 | 20 | 保留原社区精确项 |
| 30–49 | 20 | 向两个服务组各补入 20 个精确项 |
| 100–199 | 100 | 向两个服务组各补入 100 个精确项 |

离线复核使用批次 `rules-202612290344-793bd214f2b6` 的 [核心清单](https://github.com/Ghostdehole/routing-rules/releases/download/rules-202612290344-793bd214f2b6/manifest.json)。其中 `github-meta.json` 为 181,699 字节，SHA-256 为 `35909e234003dc1dbcc693dc54403ddb36c44cfe37034eca4bc2f59ae171379e`。离线文件与清单摘要一致，提取并去重的 140 个名称与表中集合逐项相符。后续复核须使用各自批次的输入，核对名称集合和差异。GitHub Meta 会更新，不能用当前在线响应替换历史批次。

[核心构建](../routing_rules/core/platforms.py)要求这 140 个主机在当批 `domains.actions` 中各出现一次。缺项或重复会触发复核，新增名称不会自动进入规则。编号 20–29、50–99、200 以上以及带前导零的形式没有本次清单佐证。该补充也不匹配附加子域或相似名称。清单缺项不能证明主机不存在。

核心平台排定顺序后，若 GeoSite 的 GitHub 标签仍含旧版 20 个精确项，`PfGithub` 保留 `geosite:github` 并追加 120 个 `full:` 项。若标签已改用上面的正则，生成平台规则时用 140 个完整主机替换该正则，保留标签其余条件。两种路径都不回写 DAT。路由器的原生包保留 `geosite:github` 的同值二进制映射，单纯保留该映射不启用任何规则。单独引用原始标签的自定义规则仍按上游语义匹配，可能包含以上清单外的编号。仅修改平台出站不需要另加自定义标签。[核心检查](../routing_rules/checks/check.py)逐项核对这 140 个名称的首组为 `PfGithub`。

## 如何核对组内数量

旧批 [`dev-github` 声明](../policies/extension-services.json)引用社区 `github` 标签。[扩展分组逻辑](../routing_rules/extensions/catalog.py)略过 2 个 `include:` 和 2 个遥测项。声明中另列的 3 个精确名称已有对应后缀覆盖，合并后不重复计数。

| `dev-github` 组内条件 | 精确主机 | 后缀 | 合计 |
| --- | ---: | ---: | ---: |
| 原审核范围 | 27 | 27 | 54 |
| 补入 120 个完整主机后 | 147 | 27 | 174 |

这里的 54 和 174 只统计该扩展组的匹配条件。[跨批规模检查](../routing_rules/extensions/reports.py)只对这次已审变更调整比较基准。前后两版均须只有 `dev-github-001` 一个分片，组和分片的条数分别符合 54、174，且两版 `sing-box/dev-github-001.json` 的 SHA-256 都与 [`approved_growth` 的记录](../routing_rules/policy/github_actions.py)一致。任一条件不符，仍按原规模门槛检查。差异报告保留实际增量 120。新增项只改变平台归属。与广告或独立威胁源发生冲突时要停下复核，不能据此自动增加放行例外。

复核时还应分别检查平台组和扩展组的完整主机、同级名称与附加子域，并对照路由和 DNS 的首条命中。仅看组内数量不能说明哪些规则实际生效。

## 地址与许可边界

[平台地址计算](../routing_rules/core/platform_ips.py)另取 GitHub Meta 顶层 `web`、`api`、`git` 与 AS36459 的交集，扣除 Pages、Actions、Actions macOS 和 Codespaces 的共享范围。顶层 `actions` 是地址范围，不能拿来替代 `domains.actions` 的主机清单。

V2Fly 社区数据沿用[上游 MIT 许可](https://github.com/v2fly/domain-list-community/blob/2a3527922cb4c694635361a0859d45b136a6311b/LICENSE)，随附[版权与许可声明](../licenses/V2Fly.txt)。GitHub Meta 仅用于核对公开端点事实，使用时遵守 [GitHub API 条款](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#h-api-terms)。社区变更、官方元数据与两组中的重复名称均不增加独立投票。来源及修改说明见 [NOTICES.txt](../NOTICES.txt)。
