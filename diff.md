# Diff Report · 发布差异

从 rules-202612162203-0dc93c1c76d9 到 rules-202612172205-df0059cb3b54

| 核心文件 | 旧组数 | 新组数 | 丢失 ID | 原有选择内容变更 |
|---|---:|---:|---:|---:|
| policy.json | 95 | 95 | 0 | 1 |
| catalog.json | 1236 | 1236 | 0 | 0 |

新增启用项为 无。
GeoIP 地址并集一致的分组有 261 个，变动 1 个。中美 IPv4 及 IPv6 交叠分别为 0、0 段。
GeoSite 语义变动 47 组。

| 直链集合 | 新增 | 删除 | SRS 字节一致 |
|---|---:|---:|---|
| ads | 0 | 10 | False |
| education-direct | 0 | 0 | True |
| cn-supplement | 0 | 0 | True |

PfAdobe 从 260 条缩减到 129 条。逐条核实了移除的 131 个完整主机名，全部仍由原有后缀覆盖。

## 两版有效策略回放

按配置和完整查询去重后，可比较 675 项，其中 DNS 290 项。首个命中组或动作变化 0 项，其中动作变化 0 项。新增样本 0 项，移出样本 0 项。
回放使用仓库配置。设备自选节点、在线请求和真实出口需另外验收。

## 核心组变化

默认平台样本中，核心命中变化 10 项。另有 57 项当前有效策略与本版核心不同，单独记录在 `current_overlays`。这两种比较可能涉及同一主机。是否改变最终动作以上面的跨版回放为准。
启用组及候选组的比较忽略重新编号，完整哈希与顺序见 JSON。

| 样本 | 旧核心 | 新核心 | 当前有效策略 | 当前动作 |
|---|---|---|---|---|
| connect.rom.miui.com | PfDomainsCn | PfDomesticRegion | net-check-cn | direct |
| stun.miwifi.com | PfDomainsCn | PfDomesticRegion | rtc-cn | direct |
| www.taobao.com | PfDomainsCn | PfDomesticRegion | shopping-cn | direct |
| www.iqiyi.com | PfDomainsCn | PfDomesticRegion | video-cn | direct |
| www.miguvideo.com | PfDomainsCn | PfDomesticRegion | sport-cn | direct |
| www.feishu.cn | PfDomainsCn | PfDomesticRegion | feishu-cn | direct |
| game.163.com | PfDomainsCn | PfDomesticRegion | game-netease-cn | direct |
| demo.oss-cn-beijing.aliyuncs.com | PfDomainsCn | PfDomesticRegion | oss-cn | direct |
| iot.mi.com | PfDomainsCn | PfDomesticRegion | home-cn | direct |
| www.alipay.com | PfDomainsCn | PfDomesticRegion | payment-cn | direct |
