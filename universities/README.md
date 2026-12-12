# 中国大陆高校目录

按教育部学校标识码记录 2026 年 6 月 17 日名单内的 3,196 所普通和成人高校。学校名称、所在地和办学层次来自两份正式名单。名单的复核方法、镜像和摘要见 [来源记录](roster-source.json)。[教育部公告](https://hudong.moe.gov.cn/jyb_xxgk/s5743/s5744/202606/t20260618_1441074.html)

## 查询一所学校

打开[覆盖概览](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.md)查看各栏目和各省份的计数。下载[逐校 JSON](https://github.com/Ghostdehole/routing-rules/releases/latest/download/universities-coverage.json)，搜索中文校名或学校代码。例如，以下命令在已经下载的报告中查看北信科的证据。

```sh
jq '.schools[] | select(.name == "北京信息科技大学") | .services' universities-coverage.json
```

| 状态 | 含义 | 对分流的影响 |
|---|---|---|
| `documented` | 来源已明确指认学校或服务，可查引用和核验日期 | 已核实的主机、学校专属域名范围或公网地址可进入教育直连 |
| `corroborated` | 学校名称与教育部名册对应，同一个精确的 `.edu.cn` 官方主页有两份目录交叉印证 | 仅收录该主机 |
| `candidate_only` | 官网目录提供了候选地址，还缺少佐证 | 只在报告中展示 |
| `unverified` | 该栏目缺少归属证据 | 继续使用现有通用分流 |

教务和在线课程分开记录。统一认证和校园 VPN 通过学校发布的使用说明与已核实的校域建立关联，报告中的 `covered_by` 表示现有学校规则已覆盖该服务。校园 IP 只收录能确认归属的公网 IPv4 或 IPv6，单次 DNS 响应、共享 CDN、整个教育网地址段均不足以确认学校归属。

## 更新和恢复

目录检查优先访问教育部发展规划司，连接失败或出现明文跳转时改用[教育部公告总目录](https://hudong.moe.gov.cn/jyb_xxgk/s5743/s5744/)，核对发布日期和文章编号。两份附件分别核对文件摘要或逐行标准化后的学校记录摘要。两个教育部域名只算一个来源。目录内容不符、学校记录变化或未知跨站跳转会暂停发布。

图书馆从[北京大学图书馆新版常用链接](https://www.lib.pku.edu.cn/lffw/jzg/gyfw/74b8e6e7d6c74e2780c4eb7c8a79fb4a.htm)核对。旧网址只用于识别历史快照，下载成功且内容通过检查后才更换来源及核验日期。

每天北京时间 09:27 由 GitHub Actions 调度。构建会核实名册、归并来源、生成覆盖报告和客户端成品、检查实际编译的 SRS，再公布完整发行版。教育部发布新版名单或出现异常缩减时需要复核。如果暂时读不到已核验的一手目录，可携带原核验日期沿用快照。构建或校验失败时已有发行版继续可用。

路由器继续订阅现有成品。核验和去重在构建机完成，逐校报告和来源快照供开发者查询。校园是否要求认证或 VPN 取决于学校自己的访问政策，覆盖报告不测试账号或登录可用性。
