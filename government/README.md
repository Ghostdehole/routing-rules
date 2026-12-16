# 政务服务窗口样本

[windows.json](windows.json) 记录 2026-12-12 核对的国家政务服务平台公开窗口，用于离线检查分流。它包含 **76 个有公开导航链接的服务窗口和 4 个门户候选**。这里只统计公开入口。能命中直连规则不代表在线办事、登录或缴费流程已验证。

## 为什么部门数量会有三个数字

| 公开出处 | 观察结果 | 台账如何处理 |
|---|---|---|
| [国家政务服务平台首页](https://gjzwfw.www.gov.cn/) | 顶层说明写 43 个部门 | 仅作口径对照，不能据此识别具体是哪 43 家 |
| [部门切换导航](https://gjzwfw.www.gov.cn/col/col610/index.html) | 44 个具名部门及对应的公开分站链接 | 按链接记录主机名，标为 `service` |
| [直通国务院部门服务](https://gjzwfw.www.gov.cn/fwmh/item/index.do) | 内嵌栏目说明写 46 个部门，选择“全部事项”后展示的部门名册也有 46 家 | 只证明该部门被列出，不据此推断办事主机 |
| [地方切换导航](https://gjzwfw.www.gov.cn/col/col611/index.html) | 31 个省级地区和新疆生产建设兵团均有分站，另列 6 个跨地区专区 | 32 个地方分站计入 `region`，跨地区专区不重复充当省级窗口 |

对部门名去掉“中华人民共和国”前缀，将“人力资源社会保障部”对应到“人力资源和社会保障部”后，部门导航与全部事项名册共有 42 家。两边合计 48 家不同部门，不能按网页说明直接截取前 43 家。

- 退役军人事务部、国家税务总局在导航中有入口，本次未在全部事项名册中找到。保留导航证据。
- 国家国防科技工业局、国家矿山安全监察局出现在全部事项名册中，本次在导航中没有找到对应链接。两者门户来源为[中国政府网国务院部门网站目录](https://www.gov.cn/home/2023-03/29/content_5748953.htm)。
- 国家密码管理局、国家事业单位登记管理局也只在全部事项名册中找到。分别参考[国家密码管理局门户](https://www.nca.gov.cn/)与[深圳市委编办通知](https://www.szsbb.gov.cn/sydwdjgl/tzgg/content/mpost_1576277.html)、[黄石市机构编制网公告](https://www.hbsbb.gov.cn/hsbb/col138/10835.html)。后者记录的是事业单位在线业务门户。

上述四个门户候选标为 `portal`。它们和有分站链接的窗口分开统计，不替代国家平台的具体办理入口。引用的页面可能随时间调整，应按核对日期理解。

## 数据与复核口径

- `as_of` 是人工核对日期。新一轮报告的构建时间不能代替这个日期。更新时先对照两个导航和“全部事项”部门名册，记录新增、改名、消失及来源冲突，保留稳定的 `id`。
- 每行的 `sources` 按文件顶部的来源表查找。首项提供主机的公开依据。若包含 `department-list`，只说明部门出现在事项名册。不同栏目可能属于同一发布方，不按链接数计算独立佐证。
- `host` 只保留精确主机。部分原始链接使用 HTTP，摘取主机名不保证支持 HTTPS，也不建议通过明文连接提交信息。没有可靠入口依据时，使用 `host: null` 和 `scope: unknown`。
- 样本不包含个人办事记录、内部地址及推测的专属 IP。未核实的 IPv4 和 IPv6 不能从门户域名或单次 DNS 结果推断。名单变动和规则变化应分别报告，样本不直接写入直连策略。

## 发布前验证

[主规则构建](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)对默认策略执行离线回放。政务、公共服务与行业已知样本必须在开启和关闭广告过滤时都直连。另检查有依据的高校官网和易混淆的平台边界。随后运行的[订阅构建](https://github.com/Ghostdehole/routing-rules/actions/workflows/feeds.yml)逐一核对同版主规则、订阅与官方来源。进入该次构建即可查看摘要，登录 GitHub 后可下载 `mainland-report` 附件，保留 30 天。所有检查随规则发布执行。

可单独订阅 [gov-direct.srs](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-direct.srs)。只导出官方导航明确列出且两种广告模式下都命中通用国内直连规则的服务窗口。主规则已覆盖这些地址，无需在路由器重复添加。

[services.json](services.json) 将常用的办事、教育、就业、医疗等公开服务与窗口分开登记。首批共 45 个公开样本，覆盖 22 类。引用按原始发布者和业务语境审查。同一公告的转发、多条链接或不同镜像不能证明数据相互独立。[hypotheses.json](hypotheses.json) 仅用于回归测试，检查上级域、子域、相似主机和伪后缀。已复核的 `www.ciiczhaopin.com` 精确例外及两份出处单独写入[正式规则](../policies/mainland-services.json)。

| 附件 | 内容 |
|---|---|
| `gov-coverage.md` | 样本数量、目录变动、待复核主机、业务回归及地址差集摘要 |
| `gov-coverage.json` | 每条记录的来源、证据日期、命中动作、关闭广告后的结果、官方分类、业务例外和缺口 |
| `source-lock.json` | 正式版标签、订阅标签、编译器、来源、提交及哈希、共同上游说明 |
| `source-diff.json` | 逐组结构差异、CN 域名覆盖、IPv4 和 IPv6 归一化区间计数、Misaka 与 felixonmars 旁证 |
| `SHA256SUMS` | 上述四份报告的校验清单 |

[industry.json](industry.json) 另列 39 个国内行业主机，覆盖银行、支付、物流、电信、出行、视频、办公、人工智能和软件镜像等 13 类。政府窗口、公共服务、行业分别统计。高校另按正式版的教育部名册汇总，只有存在文档或交叉佐证的官网主机及已声明的根域才参与离线回放，不推导二级业务地址。

未映射分组会额外与父组和广告集合对照。对可按字面解释的域名，去重后分别回放广告组开启和关闭时的首条规则与出站动作。每个后缀只取一个代表，关键词和正则不生成主机。报告只输出汇总，不把“未命中拒绝”判成“广告漏拦”。

## 边界和失败处理

1. 输入锁定到同一次正式发布与其稳定订阅。校验订阅标签、两份校验清单、同版 manifest，按索引固定两个官方归档，检查每份 SRS 的长度、Git blob 与文件头。按内容去重解码。官方的 [sing-geosite](https://github.com/SagerNet/sing-geosite) 和 [sing-geoip](https://github.com/SagerNet/sing-geoip) 仅用于比较。原始差集与二进制文件不随报告上传。
2. 比较同名标签和同名属性，`@!cn` 与 `@cn` 分开。域名比较保留匹配类型与前导点，正则和关键词只按表达式比较。IPv4、IPv6 分开按地址集合比较，计数用十进制字符串保存以免丢失精度。`unmapped` 指没有准确的对应组，`unsupported` 表示比较器未能解释该数据，后者会使任务失败。
3. [Misaka chnroutes2](https://github.com/misakaio/chnroutes2) 的 IPv4 观测与 [felixonmars](https://github.com/felixonmars/dnsmasq-china-list) 的三张域名表均按已发布版本取数。上游重合见[规划的来源分析](../docs/mainland-upgrade-plan.md)。不能把交集直接认定为真实出口或 IP 归属。不同源之间不采用多数投票。
4. 每日只对照两个公开导航页面，不访问台账中每个服务。发现变化列出差异，目录不可用时保留已审样本并标记不可用。不会把一次网络错误当成入口撤销。其他公开引证保留人工核验日期。当前只比较域名阶段的默认策略，设备上的自选节点、解析器、浏览器、仅有 IP 的连接与业务全程需要另验。
5. 主规则回归失败会保留上一正式版。主规则发布成功后才构建订阅，订阅阶段若遇到核心来源下载失败、版本混用、完整性错误或关键回归失败，稳定订阅仍指向上一份成功结果。这时两者可能暂时不同版，离线复核须选择匹配的快照。路由器只消费正式成品，不读取比对报告或抓取上游。报告的 `source-diff.json` 提供未映射分组的固定提交链接和 SHA-256，供复核，不自动合并或拦截。

## 本地复核

使用 Python 3.11+ 和 sing-box 1.14.7。在仓库根目录运行以下命令，替换编译器的本地路径。

```sh
python -m unittest discover -s tests -t . -p 'audit_test_mainland_*.py'
python -m routing_rules.mainland.audit --check-candidate dist
python -m routing_rules.mainland.audit --sing-box /path/to/sing-box --refresh-directory
python -m routing_rules.mainland.audit --sing-box /path/to/sing-box --offline
```

报告生成于 `.cache/mainland/report/`，原始差集仅写入 `.cache/mainland/local-only/`。离线复核使用上次下载的同版输入，不会刷新网页。缺少或损坏输入时须恢复匹配的完整快照。观察测试和正式发布测试使用不同文件名前缀。
