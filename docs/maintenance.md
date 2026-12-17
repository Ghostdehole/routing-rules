# 固定策略与动态数据

## 从哪里接手

先看 `git status --short --branch`、近期提交与改动，再核对[工作流](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml)和[发布清单](https://github.com/Ghostdehole/routing-rules/releases/latest/download/release.json)。发布清单与设备当前加载版本要分别核实。设备的现场记录保存在 GL-MT3600BE-Notes。续做时先查未验收项，避免重复已做的部署。不要把配置快照当作当前运行状态。

| 生命周期 | 维护内容 | 如何变更 |
|---|---|---|
| 固定策略 | [策略](../policies/)、[自定义直连](../domains/direct.txt)、客户端模板 | 有意修改、审查优先级与正反样本、随源码提交 |
| 复核过的证据 | [独立证据](../domains/independent-evidence.json)、高校、政务、来源清单、授权说明 | 保存来源、范围与必要的快照或指纹。调整采信条件时复核许可证与镜像关系 |
| 动态数据 | 当天上游域名与 IP、公开白名单线索、广告与威胁情报、工信部通报、目录更新 | 只写构建区。上游不可用时按来源策略使用有凭据的快照、标记复核或中止发布。海外 CI 不以访问失败删除境内域名 |
| 发布成品 | `feeds`、`extensions` 与同次 Release | CI 去重、交叉校验、官方内核编译、校验 SHA-256 后发布。源码保留在 `main`，长尾按客户端归档 |

[路径清单](../sources/lifecycle.json)在仓库内定义固定输入和构建区。CI 在核心、客户端与扩展构建前后分别核对固定文件的内容与文件名，发现增删改即中止。这样仍可以通过正常代码审查更新固定策略。日常构建不会把外部数据写回策略。手动复核时，在同一检出中分别运行 `python -m routing_rules.checks.lifecycle snapshot .cache/fixed.json` 和 `python -m routing_rules.checks.lifecycle check .cache/fixed.json`。

## 哪些行为需要验证

1. 检查自定义直连、微信、北信科与超星、广告与跟踪的先后，以及实际路由、DNS、专用端口和微信保护。私网与协议保护有专门顺序。具体服务先于覆盖面更大的平台组。已知海外联网检测、海外与未知域名不能回落国内 DNS。中国大陆补集继续限定 APNIC 与 BGP 交集，排除 CN-WITHOUT-BGP。
2. [广告例外](allowlist-sources.md)只能豁免广告误判。保留手选阻断、活跃仿冒、威胁情报、用户节点和原有 DNS 方向。指定后缀按标签边界匹配，混合用途主机逐项核实。搜索推广、视频推荐和正常图片同源时保留正常内容。360 导航维持原设置。
3. 跑 `python -m unittest discover -s tests -t .`、真实客户端、独立微信和路由与 DNS 一致性检查。对照同次发布的覆盖率、差异、例外命中和降级来源。客户端无法表达的条件记在报告，禁止无提示地扩大匹配。
4. 现有 Actions 北京时间 13:30 计划启动。设备从 14:00 查验，错过后开机补查，稍后重试。直连失败再经代理，校验或健康检查失败保留上次可用版本。设备使用云端原生 SRS，Xray 按需取 DAT。大名单不写 ADG。
5. 需要实机操作时先在电脑验证加密备份。保留原包、用户节点、微信、校园守护、登录方式、双 TProxy、ADG 和已关闭的 IPv6。按用户日常登录入口验收。临时校验使用内存盘，结束清理设备临时文件。把版本、结果、未测项目、回退和下一步写入 Notes，勿披露凭据。
