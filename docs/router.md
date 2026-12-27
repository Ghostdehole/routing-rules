# 分流订阅和验证

适用于中国大陆网络。清单记录域名、IP、端口和优先级，客户端仍须自行绑定实际节点。

## 从一条链接开始

1. 读取 [feeds/index.json](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/index.json)。保留其中的 `canonical_tag`、`feed_tag`、`pinned` 和 `data`。一次更新只解析一次浮动入口。
2. 在 `pinned` 后拼接 `SHA256SUMS`，核对索引的 `client_checksums_sha256`。从同一版本读取 `manifest.json` 和 `catalog.json`。逐文件核对摘要，要求清单、目录和索引的核心版本一致。
3. 按稳定 ID 保留手工选择。版本不符、路径不可信、出站缺失或内核不兼容时停止切换，保留已验证的当前配置。
4. 开发者使用 `data` 加 `feed-SHA256SUMS` 校验 `data_checksums_sha256`。批量数据是 Release 附件。地区、平台、端口的扩展证据在 `scenario-sources.json` 和 `scenario-records.jsonl.gz`。固定标签可复现，浮动链接适合交互查阅。

| 使用目的 | feeds 相对路径 | 使用方法 |
| --- | --- | --- |
| PassWall2 | [外置适配说明](native.md) | 日常下载预编译 SRS，Xray 按需取同一发布的 DAT |
| GUI.for.SingBox 桌面端 | [全量原生规则库与配置副本](../clients/gui-for-singbox/README.md) | 按服务选原有组、直连、拦截或个人节点。沿用桌面 DNS，无需操作路由器 |
| sing-box 单组 | `sing-box/PfWechat.srs`、`sing-box/PfWechat.json` | 任选二进制或可读源格式，规则集与动作分别绑定 |
| 精细分流 | `policy.json`、`sing-box.json`、`dns.json` | 这是片段。为 `direct`、`proxy`、`hy2` 绑定现有出站，规则文件路径相对于 feeds 的根目录 |
| 严格选项 | `strict.json`、`strict-policy.json` | 同时拒绝海外 STUN 和已分类的海外 UDP 443。默认关闭这两项 |
| Mihomo | `mihomo/rules.yaml`、`mihomo/rule-providers.yaml` | 前者为有顺序的活动模板，后者为全部可选规则源。域名和 IP 各自使用 MRS，残余文本必须一起引入 |
| Clash、Stash | `clash/rules.yaml`、`stash/rules.yaml` | 通用 classical YAML。支持 MRS 的版本可选用 Mihomo 模板并复核残余表达式 |
| Surge、Shadowrocket、Loon | `surge/rules.conf`、`shadowrocket/rules.conf`、`loon/rules.conf` | 合并到现有配置，映射 PROXY 策略。兼容的共享列表位于 `classical/*.list` |
| Quantumult X | `quantumult-x/rules.conf`、`quantumult-x/*.list` | 使用原生 HOST、HOST-SUFFIX、HOST-KEYWORD、IP-CIDR、IP6-CIDR 和 force-policy |
| V2Ray、Xray | 正式版 `geosite.dat`、`geoip.dat`，可选 `v2ray-routing/*.json` | 新增场景可加载 JSON，替换 SELECT_OUTBOUND。域名与 IP 以两条独立规则表示 |
| Egern | `egern/*.yaml` | 继续使用原有目录 |
| PAC | `pac/proxy.pac` | 设置本地代理地址。只查域名哈希表和标签后缀，不主动解析 IP。拒绝地址是不可用的本地端口，浏览器行为需自行核验 |

模板用 JSON 语法表达 YAML，便于无损机器读取。客户端无法完整表达的正则保留在原始 JSON、SRS 和兼容的 Mihomo 规则中。[完整覆盖清单](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/format-coverage.json) 记录分组级空缺。[片段限制](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/portable-coverage.json) 记录有序模板使用的部分匹配。模板中的部分列表放在 `portable/`，不会冒充完整目录中的对应组。没有本机应用验证的客户端只承诺对应语法和集合检查。

### 锁定整套模板或跟随更新

上表中七个有序模板和 Mihomo 全部提供器清单默认跟随 `feeds` 更新。直接从固定标签下载模板，里面的子文件仍指向滚动分支。

要固定所有子链接，可以在主分支 [Refresh routing rules](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml?query=branch%3Amain) **发布成功**的运行页下载 `pinned-templates-运行号-尝试次数`，保留 7 天。请核对 `templates.json` 中的 `feed_tag` 与同批 `release.json` 的 `refs.feed`。模板不含规则文件，长期离线复现仍需自行保存该批快照。未完成发布的候选不可直接订阅。

需要整批复现时，在电脑上取同一次发布的 `release.json`，先核对 GitHub 所列的附件摘要。把 `refs.feed` 对应的完整 Git 标签检出到本地 `snapshot`，保留 `index.json` 和 `SHA256SUMS`。从对应版本的源码根目录运行以下命令，环境变量 `FEED_INDEX_SHA256` 使用该清单的 `refs.feed_index_sha256`。

```sh
python3 -m routing_rules.clients.render_templates snapshot locked --mode pinned --index-sha256 "$FEED_INDEX_SHA256"
python3 -m routing_rules.clients.render_templates snapshot rolling --mode rolling --index-sha256 "$FEED_INDEX_SHA256"
```

两种模式可任选一种，目标目录应为快照之外的新路径。工具离线核验索引、清单、八个模板和每个被引用文件的摘要。固定版把所有子链接绑定到同一 `feed_tag`，并按标签隔离 YAML 提供器缓存。滚动版保留订阅地址。`templates.json` 记录核对过的来源和输出摘要。渲染只生成模板，客户端首次使用仍需下载对应规则。模板在版本封存后生成，不会改写原始快照。

Surge 的有序模板按域名和 IP 分片，域名部分会保留单组支持的 `DOMAIN-WILDCARD`。例如 `a-mihayo.akamaized.net` 可匹配米哈游国服，`-mihayo.akamaized.net` 和 `a-mihayo.akamaized.net.invalid` 不匹配这条通配规则。Shadowrocket 与 Loon 继续使用共享语法，缺失项按 `portable-coverage.json` 的 `classical` 字段查看。Surge 另列 `surge` 差异数。

发布前，Mihomo 的 `-t` 检查配置结构。校验器另用官方 `convert-ruleset` 逐个解码最终 MRS，对照域名及其子域边界、IPv4 和 IPv6 地址并集。配套文本与 YAML 逐项对照源规则，检查有序模板的引用、动作和先后。这些检查不涵盖客户端界面和真实业务流量。

## 匹配策略

- 家庭局域网、回环、CGNAT 和获核实的关键服务主机位于前部。微信保护覆盖消息、长连接、媒体、小程序、支付、通话及 HTTPDNS。三条腾讯 HTTPDNS 单地址有共享用途，未经核实的云主机仍保留为候选。禁止泛放行所有 QQ、整个云网段或所有 UDP。
- 支付、校园和微信等例外在广告拦截前生效。基础广告集使用 GeoSite 与 HaGeZi 交叉验证。可选 `ads-cn-extra` 还需与 anti-AD、国内归属证据交叉，排除原有集合、白名单及父子域冲突。默认关闭。两套大广告规则均在 sing-box 中匹配，禁止写入 ADG 过滤器目录。保留原有对外兼容下载路径。
- Apple、小米联网检测直连，Google 联网检测经代理。Steam 大陆下载、全球下载、商店和社区可分别选。苹果中国与 Apple Intelligence、微软下载与 OneDrive/Copilot、米哈游国服与国际服、飞书与 Lark 分开处理。海外例外位于大陆通用兜底之前。
- 省市政务、医保、医院、银行、证券、交通、物流、镜像、网盘、云服务、音视频、游戏、IoT 与车机的来源分别列在 [场景定义](../policies/scenarios.json) 及 [地方公共服务](../government/cities.json)。专用云域名仅表示列出的区域和服务，不能推广到全部同集团域名。非大陆 IP 取已知国家或地区的正向并集并扣除大陆、补集及保留地址。所有未命中流量最终经代理。
- 大陆 IP 补集从 BGP 与 APNIC 交集中逐地址扣除已有 CN 和 CN-WITHOUT-BGP。后者只用于排除，禁止作为直连分组。BGP、注册地、主机归属是不同证据。GeoIP 的国家集合按大陆优先去交叠。域名与地址混合的选择器拆成 names 和 ranges，避免 CDN 地址提前决定已识别域名的出站。普通客户端若启用本地解析，须核对 no-resolve 等客户端设置。
- 独立出站按目录的稳定 ID 绑定。候选集只注册不强制覆盖父组。已有上千项可选选择器可以按需启用，下载完整集合并不等于将所有候选项都置于活动列表。
- PAC 不调用 dnsResolve，查询次数只跟域名标签数量相关。IP 字面值、关键字与正则不在该投影内，默认代理，不内置连接失败后的 DIRECT 退路。

## DNS 与 WebRTC

单组订阅页、Quantumult X 规则和整套模板使用同一通用默认档。默认 `dns-public-cn` 和 `dns-public-world` 都拒绝。若明确选择允许加密 DNS，国内公共解析器直连，海外公共解析器和未识别的 853 端口走默认代理。设备的自选档位独立生效。

回归中的 `default` 和 `strict` 直接读取对应交付配置。严格模式只额外拒绝海外 STUN 和已分类的海外 UDP 443。国内广告增强分别在 `extra-ads` 与 `strict-extra-ads` 测试，关闭增强层仍保留基础广告拦截。`allow-doh` 单独核对关闭公共加密 DNS 拦截和 Firefox 金丝雀的行为。

适用范围为经透明代理接管的 LAN 客户端。保留路由器自身 ADG 和校园认证直连。节点域名需在设备上按完整主机名建立直连引导，禁止把节点的整个托管域列为直连。不要把管理员订阅或服务器地址传给构建器。

| 项目 | 默认 | 可选 |
| --- | --- | --- |
| 路由器收到的客户端 DNS | 只将明确直连的名字送到 `127.0.0.1:3053`。拒绝域名本地答复 NXDOMAIN，其余均经代理向两个远程 DoH 解析 | 两路同时失败返回失败，不送 ADG，不从系统解析器兜底 |
| 公共 DoH、DoT、DoQ | 拦截已列出的公网解析器域名、专用 IP 与 TCP/UDP 853 | 关闭拦截时，海外公共解析器仍经代理。国内明确选择的终端自定义 DNS 会绕过 ADG，按需评估 |
| Firefox | `use-application-dns.net` 返回 NXDOMAIN | 可关闭。浏览器强制启用 DoH 时仍需端点控制 |
| 国内 STUN | 微信、QQ 和小米已列出的服务优先直连 | 不存在全局 UDP 直连例外 |
| 海外 STUN/TURN | `rtc-world` 走代理，未归属的 STUN 协议和 3478、5349、19302 至 19309 端口也按代理处理 | `rtc-world-reject` 配合拒绝动作及端口保护。Mozilla 旧主机仅为历史兼容 |
| UDP 443 | 不额外阻断 | 仅在海外匹配项内拒绝 UDP 443。国内判定保留直连。未分类默认代理。这个开关也会影响同一海外目标上的其他 UDP 443 应用 |

端口文件在 `network/`，必须保留协议和端口的交集。不要把独立的 `udp-443.srs` 绑定到全局拒绝。需要单独的开关时使用下列命令生成本地片段。模板也可用于其他系统的适配器。缺少密钥、节点及防火墙保护时不能直接投入使用。

命令在本地读取已核验的 `export/clients` 及同版的 `export/data`。只渲染片段时，数据目录仅需 `SHA256SUMS` 与 `scenario-sources.json`，可用 `--data` 指定。请先核对固定标签与索引。工具会复核两份摘要清单、目录、策略和被引用的 SRS。它不连接路由器。省略开关得到默认策略，其余开关为 `--extra-ads`、`--allow-encrypted-dns` 与 `--disable-firefox-canary`。

```sh
python3 -m routing_rules.clients.render_profile export/clients --reject-foreign-stun --block-foreign-quic > local-fragment.json
```

出站配置无法阻止透明代理服务停机后防火墙被撤销。设备上的验证必须包括转发规则、硬件加速、代理崩溃和 WAN 旁路。未知私有 DoH、共享 HTTPS、ECH、客户端 VPN、非标准 TURN 及 UDP 直连字面地址不能仅靠公开名单保证完全识别。需要系统或浏览器策略配合。[设备验收与恢复](router-verification.md) 将这些边界分别列出。

## 更新与回退

- 先读取同一正式发布的 `release.json`，核对同批次的两个分支索引和附件名。直接订阅时按客户端目录选择。
- [预编译标签映射](native.md)读取已校验包内的 layout.selectors，日常跳过两份 DAT。单独准备 Xray 时才下载它们。
- 路由器包位于本次索引 data 指向的发布，文件名为 router.tar.gz。清单中的 passwall 字段提供各个独立文件的固定地址。路由器只获取本仓库发布的去重成品，不在设备上汇总和转码。
- 下载先直连，再使用已经验证的路由器代理重试。校验失败的内容不得复用。传输失败、双源都失败、标签混用、容量不足、签名或散列不符、规则不完整时，保持现有目录与出站选择，等下次更新。所有临时文件只放在 `/tmp`。完整校验通过才允许切换，保留最近一次可用版本以便重启后恢复。
- 包内 `layout.json` 将相对路径指向 `objects/<sha256>`。先校验外层摘要和清单，拒绝绝对路径、穿越、链接、重复成员和超限，再校验各对象。可参考 [只读包验证器](../routing_rules/delivery/router_package.py)。包内不执行安装脚本。
- 不得在更新、故障回退和恢复出厂验证中修改 IPv6 代理开关。IPv6 数据可随订阅保留。本仓库不写防火墙，不修改网络加速。

## 构建与发布

需要 Python 3.12、Node、Go 和 GitHub CLI。GitHub Actions 使用固定版本和校验摘要。x86-64 的 Linux 及 Windows 可使用官方工具安装器。GeoSite 保持上游正式文件的原始字节，GeoIP 由 V2Fly 官方 CLI 生成。格式与证据的分工见 [来源目录](../sources/registry.json)。

```sh
python3 -m pip install --no-deps --only-binary=:all: --require-hashes -r universities/requirements.txt
python3 -m pip install --no-deps --only-binary=:all: --require-hashes -r sources/miit/requirements.txt  # Ubuntu 24.04 x86-64
python3 -m routing_rules.delivery.toolchain
python3 -m unittest discover -s tests -t . -p 'test_*.py'
python3 -m unittest discover -s tests -t . -p 'audit_test_mainland_*.py'
export GITHUB_REPOSITORY=Ghostdehole/routing-rules
tag=$(python3 -m routing_rules.delivery.canonical_latest)
python3 -m routing_rules.delivery.baseline "$tag" --download
args=()
if [[ -f previous-miit.json ]]; then args+=(--previous previous-miit.json); fi
python3 -m routing_rules.security.miit "${args[@]}" --output .cache/miit.json
python3 -m routing_rules.education.roster --check-source
python3 -m routing_rules.education.directory --refresh
python3 -m routing_rules.education.public_directories --refresh
python3 -m routing_rules.education.ror --refresh
python3 -m routing_rules.education.federation
python3 -m routing_rules.education.crosscheck
python3 -m routing_rules.core.build --previous previous-manifest.json --previous-ads previous-release/ads.json --sing-box "$PWD/.cache/p2tools/sing-box"
python3 -m routing_rules.mainland.audit --check-candidate dist --candidate-compiler "$PWD/.cache/p2tools/sing-box"
python3 -m routing_rules.clients.feeds dist export --miit .cache/miit.json --previous previous-release --sing-box "$PWD/.cache/p2tools/sing-box"
python3 -m routing_rules.checks.feeds_check export --canonical dist --sing-box "$PWD/.cache/p2tools/sing-box"
python3 -m routing_rules.checks.validate dist export
python3 -m routing_rules.checks.check_wechat export
```

首次构建需要上一次已验证的正式发布。重新构建时使用空的输出目录。main 保存生成器、证据、测试和模板，feeds 与 extensions 保存订阅成品。每天北京时间 06:53 计划构建，SagerNet 对照、微信回归、客户端校验和整版只读预演通过后才发布。高校和工信部来源不可达时保留核验快照并披露日期，不凭海外 CI 的网络可达性删除国内域名。

[配套更新器](https://github.com/Ghostdehole/gl-inet-onescript/blob/master/router/mt3600be/personal/rules/check-scheduled.sh)以 GitHub 的 `published_at` 划分每日批次，从北京时间 06:53 起至次日 06:53 前。当天 14:00 首查，未就绪时约 14:15、14:30 重试，之后整点补查。开机时若未到 14:00，只补上一批次。错过旧版且新一批已发布时，保留现用规则至 14:00。检查成功后记录批次和当前规则指针，避免重复下载。

[发布记录](https://github.com/Ghostdehole/routing-rules/actions/workflows/rules.yml) · [差异报告](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/diff.md) · [覆盖报告](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/coverage.md) · [官方 sing-box 规则集](https://sing-box.sagernet.org/configuration/rule-set/) · [Mihomo 格式](https://wiki.metacubex.one/en/config/rule-providers/) · [Firefox 金丝雀](https://support.mozilla.org/en-US/kb/canary-domain-use-application-dnsnet) · [Cloudflare TURN](https://developers.cloudflare.com/realtime/turn/)
