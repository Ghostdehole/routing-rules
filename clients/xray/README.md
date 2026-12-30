# Xray 精确广告例外

[下载验证过的分片](https://github.com/Ghostdehole/routing-rules/actions/workflows/xray-guards.yml) · [生成代码与离线测试](https://github.com/Ghostdehole/routing-rules/tree/main/clients/xray)

适用于可以导入 Xray 原生 JSON、保留 `regexp:` 条件并自行管理更新的客户端。所有组默认关闭。官方内核用 `run -test` 校验每个完整片段。未启动代理，也未测试每个前端是否会改写规则。

## 适用情况

有些广告规则覆盖整个域名后缀，例外只保护一个完整主机。假设广告后缀是 `example.org`，仅 `login.example.org` 获准例外。普通正向列表无法表示这个差集，只能舍弃过宽的后缀。这里保留同批正向片已有的精确名称和子域，再在原片内补入符合 Go 正则语法的子域条件。这样保留登录主机，`other.example.org` 和 `child.login.example.org` 仍然匹配广告。输入须为规范的 ASCII DNS 主机名，不含末尾根点。对不支持的结构或超过复杂度的例外，构建会失败。

例外只减去广告拒绝条件。原有业务出站、独立仿冒与威胁防护、DNS 策略仍由使用者的主配置决定。这个包不改 `geosite.dat`、`geoip.dat`、PassWall2、电脑配置或订阅。它也不提供节点。

## 如何替换

1. 在最近成功的主线运行中下载 `xray-guarded-*` 附件。核对 `manifest.json` 的 `refs.canonical` 与所用规则批次，核对 `SHA256SUMS`。同名文件不可跨批次混用。
2. 按原配置选择下面的方案。仅替换相应的 `shared/v2ray-routing/<分片名>.json`。对应的新文件在 `v2ray-routing/`。每个文件只有一条路由条件，保留 `SELECT_OUTBOUND` 占位符。导入时用原广告拒绝出站替换它，保留原来规则的位置、匹配范围及客户端已有的入站限制。不要叠加旧片、原始未减例外片或全局优先拒绝规则。
3. 保留业务保护和独立仿冒防护。先对完整配置执行 `xray run -test -c config.json`，再使用客户端自己的安全切换流程。导入时若丢弃正则、重排或无法核对出站，请继续使用原方案。

| 方案 | 对应组 |
|---|---|
| PRO、TIF Mini 与秋风合并版 | `balanced-combined`，须检查有效期 |
| 不含 Mini 的组合 | `global-pro` 与 `cn-app-lite` |
| 单选 | `global-pro`、`global-pro-plus` 或 `cn-app-lite` |

**离线片段不会自行到期。** 日常更新时取同批完整分片。核对 `manifest.json` 中 `profiles.balanced-combined.validity.expires_utc`。到时停止使用整个合并组，改用清单指定的两个后备组。生成时过期的批次会省略合并组并标记 `omitted`。无法按时替换的客户端应从一开始选不含 Mini 的方案。更新失败可继续使用已经验证且仍有效的旧包。

## 在仓库中自行生成

准备 Python 3.12、官方 Xray 和同一发行版的 `release.json`。从 GitHub 的该附件元数据取得 SHA-256，核对后从 `refs.extensions` 所指的固定标签取出完整扩展目录。使用新的输出目录。以下示例中的环境变量由调用者填写。

```sh
python3 -B -m unittest discover -s clients/xray
python3 -B clients/xray/project.py --release release.json --sha256 "$RELEASE_SHA256" \
  --extensions "$EXTENSIONS_DIR" --xray "$XRAY_BIN" --out xray-checked
(cd xray-checked && sha256sum -c SHA256SUMS --quiet)
```

生成器核对发布回执、扩展索引、逐件校验和、两份精确例外、原始 sing-box 条件、Xray 原片、正向片和损失记录。输出保留本批 `NOTICES.txt` 与 `licenses/`。分片为可编辑的原生规则文本，除说明的正则补充及序列化外保持原条件语义。原始输入由 `manifest.json` 的 `refs` 固定，修改版的具体生成器提交可查对应 Actions 运行。继续分发时一并保留适用的来源、许可、修改说明及相应源码。
