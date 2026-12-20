# GUI.for.SingBox 全量平台出站 · 给 AI 的操作说明

## 可以直接复制给助手

> 请按 [routing-rules 的全量原生指南](https://github.com/Ghostdehole/routing-rules/tree/main/clients/gui-for-singbox) 使用本机订阅创建「分流规则 · 全量平台出站」配置副本。每个平台和子服务各有独立的中文选择器，按相关性排在一起。每组须能选全部有效节点、内置 direct、block 和原有组，包括自动选择、漏网之鱼。顶部规则集和副本中的规则都使用可更新的远程二进制。先本机备份，再离线验证，保留原配置、当前选择、订阅和代理开关。未经我另外授权，不启动或停止核心，不切换配置，不重启软件，不改路由器。不要上传我的配置。

## 先分清四种对象

| 数据 | 正确做法 |
| --- | --- |
| 平台出站 | 按 [分类表](families.json) 的服务 ID 建独立 `selector`。本版有 71 类、1,160 项。关联的服务相邻显示，路由与 DNS 均按策略顺序。 |
| 组内候选 | 对每一组比较集合，必须包含筛选后的全部订阅节点、所有原有选择组和测速组、内置 `direct` 与 `block`，各出现一次。拒绝循环引用。原有组数量、节点数量以本机为准。 |
| 路由和 DNS | 每项域名、IP 或端口规则指向自己的平台。固定直连、基础协议等按策略处理。顶栏为 `Http + binary`，副本内为 `remote + binary + 1d`。 |
| 可选安全控制 | 168 项只允许继续匹配或拦截，默认关闭。微信、北信科、超星和自定义直连保持固定保护。 |

[policy.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/policy.json) 中的 `outbound` 是初始方向。95 个基础 ID 扣除 4 项保护，再加 [catalog.json](https://github.com/Ghostdehole/routing-rules/releases/latest/download/catalog.json) 的 1,069 个服务，得到 1,160 个出站。不要停在 95 组，不要把全部规则直接绑到节点选择或全球直连，不要按文件数或方向数建组。不要新增 HY2 或移除订阅里原有的节点。

## 操作顺序

1. 读[完整指南](README.md)与[最近一次桌面验证](https://github.com/Ghostdehole/routing-rules/actions/workflows/gui-for-singbox.yml)。使用同一提交的整个客户端目录。不要只下载单个脚本。原生适配基于 1.29.0，其他版本先复核数据结构。
2. 本机只读确认进程、当前配置、代理状态、订阅引用和筛选条件。不要在输出中展示订阅 URL、密钥、节点地址或原始配置。如果用户正在靠该代理上网，只在外部目录生成草稿，不得擅自退出或覆盖文件。
3. 在模板目录用 `npm ci --ignore-scripts --no-audit --no-fund` 安装锁定依赖。用 `node native.cjs "数据目录" "新草稿目录"` 复制所选配置，也可在末尾追加从 1 开始的原配置序号。支持已识别的旧版 95 组原生副本。若发现不支持的脚本、混入、FakeIP、不同订阅筛选或重复导入，停止写入并说明。
4. 对草稿执行 `node native.cjs --check "新草稿目录"`。确认仅新增一个副本、ID 和缓存 ID 独立、原有记录保留。取得写入授权并确认 GUI 已退出、备份能还原、输入没有变化后，同时安装**草稿里的** `profiles.yaml` 和 `rulesets.yaml`。不要覆盖整个数据目录，不改 `user.yaml`、订阅、系统代理或缓存数据库。任一失败只回退本次写入。
5. 对安装目录再跑一次 `--check`。本版应新增 1,240 个远程 SRS 定义、1,241 条路由、1,219 条 DNS 规则。库中的已有同源记录可复用，不能简单相加。文件下载完后用同一批 [feeds 清单](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/SHA256SUMS) 作为 `--check` 最后一个参数校验。区分已登记、已下载、已验哈希和已运行四种状态。
6. 对副本第一次生成的完整 JSON 执行 `node check-profile.cjs "generated.json"` 和 `sing-box check -c "generated.json"`。本机静态检查不要求开启代理。不要把用户配置交给会启动隔离内核的 `verify.py`。示例和截图里的节点数不可作为其他人的预期值。
7. 汇报副本名称、每组的真实节点数与原有组数、独立出站数、规则文件数、检查结果、原选择和核心状态。清楚标明哪些仅在隔离环境验证过。未经明确授权，停在静态检查完成的状态。

## 验收时实际检查这些位置

- 核心关闭时在「配置 → 分流规则 · 全量平台出站 → 编辑 → 出站设置」查看原生组。顶部「规则集」要有远程 `.srs`。只粘贴 [on-generate.js](on-generate.js) 会得到精简运行时模板，只复制 [rulesets.yaml](rulesets.yaml) 缺少出站与路由。
- Google、Gmail、YouTube、YouTube Music 各自独立。Steam 主组、商店、社区、大陆下载、全球下载分开。改变其中一个，其他服务仍保持原选择。用实际首条命中验证，不能按编辑器里的排列猜测优先级。
- 在用户明确许可启动后，才到「概览 → 控制器」实际切换。测试直连、阻断、原自动选择、漏网之鱼和两个不同节点。多数原有组可再次改选，不能根据名称把它当固定直连或拦截。
- 控制器只切换流量出口。要改变域名解析方向，在「概览 → 平台出站目录」保存「直连」或「拦截」，下次生成时核对本地 DNS 或 NXDOMAIN。选择动态组或具体节点时仍使用原有远程 DNS。核心首次下载与顶栏缓存互相独立，禁止把顶栏文件齐全当作联网启动成功。
