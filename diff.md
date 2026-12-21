# Diff Report · 发布差异

从 rules-202612202206-f0ecee61d04d 到 rules-202612202206-229fce76edf2

| 核心文件 | 旧组数 | 新组数 | 丢失 ID | 原有选择内容变更 |
|---|---:|---:|---:|---:|
| policy.json | 95 | 95 | 0 | 0 |
| catalog.json | 1238 | 1238 | 0 | 0 |

新增启用项为 无。
GeoIP 地址并集一致的分组有 262 个，变动 0 个。中美 IPv4 及 IPv6 交叠分别为 0、0 段。
GeoSite 语义变动 0 组。

| 直链集合 | 新增 | 删除 | SRS 字节一致 |
|---|---:|---:|---|
| ads | 0 | 25 | False |
| education-direct | 0 | 0 | True |
| cn-supplement | 0 | 0 | True |

## 两版有效策略回放

按配置和完整查询去重后，可比较 675 项，其中 DNS 290 项。首个命中组或动作变化 6 项，其中动作变化 4 项。新增样本 354 项，移出样本 0 项。
回放使用仓库配置。设备自选节点、在线请求和真实出口需另外验收。

| 配置 | 查询条件 | 原命中与动作 | 新命中与动作 |
|---|---|---|---|
| strict | `{"dns":true,"host":"apm-misaka.biliapi.net"}` | ads-cn-extra · reject | video-cn · adg |
| strict | `{"dns":true,"host":"cm.bilibili.com"}` | ads-cn-extra · reject | video-cn · adg |
| strict | `{"dns":true,"host":"dataflow.biliapi.com"}` | ads-cn-extra · reject | PfAdsSafe · reject |
| strict | `{"host":"apm-misaka.biliapi.net"}` | ads-cn-extra · reject | video-cn · direct |
| strict | `{"host":"cm.bilibili.com"}` | ads-cn-extra · reject | video-cn · direct |
| strict | `{"host":"dataflow.biliapi.com"}` | ads-cn-extra · reject | PfAdsSafe · reject |

## 核心组变化

默认平台样本中，核心命中变化 0 项。另有 57 项当前有效策略与本版核心不同，单独记录在 `current_overlays`。这两种比较可能涉及同一主机。是否改变最终动作以上面的跨版回放为准。
启用组及候选组的比较忽略重新编号，完整哈希与顺序见 JSON。

| 样本 | 旧核心 | 新核心 | 当前有效策略 | 当前动作 |
|---|---|---|---|---|
