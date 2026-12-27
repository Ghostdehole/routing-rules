# Quantumult X 分流规则的完整性

以下 22 项记录初次差异核验时的结果。分组和上游表达式会变动。当前可用文件、精确匹配差异和跨端共同子集见[本期 Quantumult X 目录](https://github.com/Ghostdehole/routing-rules/tree/feeds/subscriptions)。旧案例见[基准表达式](format-baseline.json)。

### 可以完整订阅的 9 个组

| 平台 | 规则组 ID | 等价依据 |
| --- | --- | --- |
| Okaapps | PfOkaapps | 所有命中主机都位于原有后缀 okaapps.com 下。 |
| Cavporn | PfCavporn | 展开为 cav102.com 至 cav119.com 的 18 个后缀，分别包含裸域和各级子域。 |
| Bilibili2 | PfBilibili2 | 展开为 bilibili301.xyz 至 bilibili312.xyz 的 12 个后缀。 |
| Hotstar | PfHotstar | 精确匹配 hses.akamaized.net 以及 hses1 至 hses7 的同级主机，共 8 项。 |
| Disney+ | PfDisney | 包含与 Hotstar 相同的八个精确主机。例如 hses8 和 hses1 的子域均被排除。 |
| Speedtest | PfSpeedtest | 地区码正则的所有结果都命中同组的 ooklaserver.net 后缀。 |
| PCCW | PfPccw | CDN 编号无论多长，匹配主机都在同组的 nowe.com 后缀下。 |
| Google | PfGoogle | 同组已有 googlevideo.com 与 xn--ngstr-lra8j.com 两个后缀，分别涵盖两条表达式。 |
| Alphabet | PfAlphabet | 同组已有上述两个后缀。 |

### 仍缺完整 Quantumult X 表示的 13 个组

“剩余”表示同组去重及等价转换后仍缺的原始表达式数。某个平台大类和子服务的匹配范围可以不同。

| 平台 | 规则组 ID | 剩余 | 具体限制 |
| --- | --- | ---: | --- |
| JavDB | PfJavdb | 1 | 主域里允许连续任意位数字，使用星号还会接受字母。 |
| Viu | PfViu | 1 | ewcdn 之后只允许一串数字。本组没有 PCCW 组的整个 nowe.com 后缀。 |
| Google Play | PfGooglePlay | 1 | 同组涵盖国际化域名后缀，googlevideo.com 下仍需同时约束多个地区、编号与字符位置。 |
| Vimeo | PfVimeo | 1 | Akamai 共享域下只有连续数字开头的一种 vod-adaptive 主机匹配。 |
| KinoPub | PfKinopub | 1 | cdntogo.net 下同时限制单词字符、static 和数字编号。 |
| OpenAI 与 ChatGPT | PfOpenai | 1 | Azure 共享域下需要精确识别异步连接的主机结构和数字尾码。 |
| Netflix | PfNetflix | 4 | AWS 共享域下有四组独立的主机前缀与层级，整个 amazonaws.com 会包含其他客户。 |
| Epic Games | PfEpicgames | 2 | Akamai 的十个精确主机可表示。腾讯云共享域上的两个下载命名模式仍包含任意长度数字。 |
| Amazon Web Services | PfAws | 3 | 具有编号与后缀组合的三组权威 DNS 子域，均排除对应裸域。 |
| Amazon | PfAmazon | 3 | 与 AWS 相同，组内没有可涵盖这些权威域名的原生后缀或关键词。 |
| 已标注中国区域 | PfDomesticRegion | 5 | 涉及 AWS DNS 子域、Akamai 和 Google 地区主机。 |
| 国内域名补充 | PfDomainsCn | 4 | 已有 cn 后缀涵盖一条 AWS 中国表达式。其他 AWS、Akamai、Google 地区主机仍需精确识别。 |
| 海外域名补充 | PfDomainsWorld | 21 | 同时含任意长度数字、跨标签匹配及超过初次核验时每条 512 项预算的有限枚举。 |

以 AWS 为例，x.awsdns-00.com 和 a.b.awsdns-00.com 都应匹配，awsdns-00.com 应排除。使用后缀会额外命中裸域。开发者确认 HOST-WILDCARD 支持星号和问号，公开示例没有规定星号跨多个点号的行为，本次也没有 iOS 设备对这一边界做原生对照。保留这项差异，可以避免错误归属其他域名。[Quantumult X 开发者配置示例](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf) · [开发者在 App Store 的版本记录](https://apps.apple.com/us/app/quantumult-x/id1443988620)

当前构建保留原始域名、关键词与 IP 类型。对于正则，只有能在[单条 120,000 项的预算](../routing_rules/clients/feeds_quantumult.py)内严格展开，或能证明同一组的原生条件已涵盖所有结果，才会发布完整组。[共同子集](../routing_rules/clients/subscriptions.py)累计展开超过 300,000 项时会暂停构建并要求复核。HTTP URL 重写和域名分流检查的对象不同。依赖这些完整分组的用户可选支持域名正则的原生格式，例如 sing-box SRS 或 Egern YAML。[各客户端订阅格式](feeds.md)
