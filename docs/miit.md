# 工信部通报与终端可选规则

[最新抓取状态](https://github.com/Ghostdehole/routing-rules/tree/feeds/security/miit) · [逐条来源](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/security/miit/records.json) · [终端规则索引](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/security/terminal/index.json)

每天随主工作流检查工信部网站的 APP 用户权益和防范治理电信网络诈骗两个栏目。核验文章、批次、附件地址、摘要及行数。源站不可用、旧附件变更或出现无法解析的新表格时，沿用最近核验记录，待核条目和日期写入报告。任务只访问公开通报，不访问被通报软件的站点。

| 数据 | 允许使用的范围 |
| --- | --- |
| APP、SDK 权益通报 | 留存名称、主体、版本和原文中的问题。仅供核查。不同批次、同名应用和后续版本分开看。 |
| 涉诈通报 | 独立记录通报日期和处置情况。只有官方表内给出明确 Android 包名和主体、未过期且未命中后续处置的条目，才进入可选的 `miit-fraud-android`。生成时按 180 天窗口更新。 |
| 更正与处置 | 核对包名及名称和主体组合，更新下一次编译结果。核验材料不全时保留原始出处，避免将同名应用一并屏蔽。 |
| Windows 进程 | `hp-media-windows` 只匹配用户可选的 `HPMediaNetwork.exe` 进程名。该项独立于工信部数据，见 [HP 广告说明](https://www.hp.com/us-en/privacy/hp-advertising.html)。不屏蔽 Windows 更新、驱动或 HP 整站。 |

首批核验包括 2025、2026 年权益通报 524 行，2026 年涉诈通报 129 行，另有处置记录 25 行。每行代表一次记录，同一应用可以重复出现。例见[第八批权益通报](https://wap.miit.gov.cn/jgsj/xgj/APPqhyhqyzxzzxd/tzgg/art/2026/art_09706c7d061348c899224a2eaa3529df.html)和[第四批涉诈通报](https://www.miit.gov.cn/gyhxxhb/jgsj/wlaqglj/ffzldxwlzpy1/art/2026/art_f708e39a0e964c158be79091ee1cad24.html)。[已核实底稿](../sources/miit/reviewed.json) · [不同发布页间的差异](../sources/miit/discrepancies.json)

## 收录和核验日期

“最新已收录通报”取该栏目的最新公告日期。“最近完整核验”只有该栏目抓取成功且没有待核项时才会更新。较早的待核记录不会阻止新批次入库。例如 [第九批权益通报](https://wap.miit.gov.cn/jgsj/xgj/APPqhyhqyzxzzxd/tzgg/art/2026/art_4e8eef7bd92d4556974d7a8addfc550f.html) 的 41 条记录已收录时，第八批仍有一个发布页待核。

2026 年 12 月 29 日复核第八批的三个发布页。[服务监督页](https://www.miit.gov.cn/jgsj/xgj/fwjd/art/2026/art_33ba2590eb024b3d886723feb6f22a2a.html)和上述第八批专栏的 34 行附件逐字节相同。[新闻稿附件](https://wap.miit.gov.cn/xwfb/gxdt/sjdt/art/2026/art_92120dbc526e484dbf04b213fb99d1f0.html)在第 2 页第 18 行的主体字段不同，继续留空。三页合计只统计 34 行。复核决定绑定到[当次历史账本](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds-202612290344-793bd214f2b6-ef79ca6c3633f612/security/miit/records.json)的完整摘要，后续即使网址相同，若再次出现替换，仍须重新复核。

## 如何使用

终端组默认关闭，只在能识别应用包名或本机进程的终端客户端按需启用。sing-box 可在本机导入 SRS，Mihomo 需开启进程识别并使用 classical 规则。确认客户端权限和实际命中情况。订阅更新失败的离线客户端需检查索引日期，避免继续使用过期条目。路由器无法从转发的连接识别手机应用或电脑进程，终端组不会写入路由器、ADG 或通用域名拦截表。

下载器推广、浏览器扩展和软件组件使用[逐项审核的主机选择](../policies/optional-controls.json)，默认继续匹配原规则。优先核对[火绒安全披露的行为和证据](https://www.huorong.cn/document/tech/vir_report/1858)。只有应用名称而缺乏独立专用主机证据的线索（如鲨鱼看图、AdvSC32、WinSC），保留为待核项目。不会用软件名猜域名，也不会将微软商店、浏览器扩展商店、银行、学校或整家办公软件厂商列为恶意站点。网关无法仅靠域名区分同站点的「高速下载」和普通下载按钮。
