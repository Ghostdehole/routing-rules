# 在 Egern 中订阅平台规则

在发布目录中找到服务的 `files.egern`，把相对路径接到稳定订阅前缀后。Egern 的外部 YAML 将精确域名、含子域的后缀、关键词、域名正则、IPv4 与 IPv6 分别保存在六类列表中。任一条件命中都会选择该条规则指定的策略。[订阅目录](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/catalog.json) · [Egern 官方规则手册](https://egernapp.com/docs/configuration/rules/)

例如，先在 Egern 建好名为 `美国视频` 的策略组，并在其中选好节点。将下面一项加入已有配置的 `rules` 列表，放在宽泛的平台规则和默认规则前。[官方配置示例](https://egernapp.com/docs/configuration/example/)

```yaml
rules:
  - rule_set:
      match: "https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYoutube.yaml"
      policy: "美国视频"
      update_interval: 86400
```

Steam 大陆下载使用 `PfSteamDownloadCn`，可绑定 `DIRECT`。全球下载使用 `PfSteamDownloadWorld`，可以单独选策略；大陆下载应排在全球下载之前。文件本身不指定策略或强制跳过 DNS 解析。

源规则能等价转换时才导出整个组。域名正则保留为 `domain_regex_set`，源引擎的 ASCII 数字和单词字符语义会转成显式字符范围。遇到尚未验证能等价表达的正则，目录会省略该组的 Egern 文件，其他原生格式仍可查阅。验证依据为官方格式和导出测试，未在 iOS 真机录入或测试实际请求命中。
## 核验记录

2026 年 12 月 4 日，独立 JavaScript YAML 解析器读回 Windows 验收样本的 1,163 个规则组，逐组核对 251,700 条成员记录，含 198 条域名正则成员。该批次早于新增的大陆 BGP 交集订阅。每日构建也会核对当次发布的每个 Egern 文件与规范规则集合；iOS 客户端实际导入与流量命中尚待验证。
