# Diff Report · 发布差异

从 rules-202612152204-91cd7d107ff8 到 rules-202612162203-7ebef3f58de8

| 核心文件 | 旧组数 | 新组数 | 丢失 ID | 原有选择内容变更 |
|---|---:|---:|---:|---:|
| policy.json | 95 | 95 | 0 | 0 |
| catalog.json | 1236 | 1236 | 0 | 0 |

新增启用项为 无。
GeoIP 地址并集一致的分组有 257 个，变动 5 个。中美 IPv4 及 IPv6 交叠分别为 0、0 段。
GeoSite 语义变动 13 组。

| 直链集合 | 新增 | 删除 | SRS 字节一致 |
|---|---:|---:|---|
| ads | 0 | 44 | False |
| education-direct | 0 | 0 | True |
| cn-supplement | 0 | 32 | False |

旧版启用组及候选组的比较忽略重新编号，完整哈希与顺序另见 JSON。
下表列出代表样本命中变化，分组改变时实际出口可以相同。

| 样本 | 旧核心 | 新核心 | 有效策略 | 有效策略 出站 |
|---|---|---|---|---|
| captive.apple.com | PfDomesticRegion | PfDomesticRegion | net-check-cn | direct |
| connect.rom.miui.com | PfDomainsCn | PfDomainsCn | net-check-cn | direct |
| stun.qq.com | PfDomesticRegion | PfDomesticRegion | rtc-cn | direct |
| stun.miwifi.com | PfDomainsCn | PfDomainsCn | rtc-cn | direct |
| stun.cloudflare.com | PfCloudflare | PfCloudflare | rtc-world | proxy |
| turn.cloudflare.com | PfCloudflare | PfCloudflare | rtc-world | proxy |
| stun.l.google.com | PfGoogle | PfGoogle | rtc-world | proxy |
| stun.services.mozilla.com | PfDomainsWorld | PfDomainsWorld | rtc-world | proxy |
| dns.google | PfGoogle | PfGoogle | dns-public-world | reject |
| doh.pub | PfDomesticRegion | PfDomesticRegion | dns-public-cn | reject |
| use-application-dns.net | Default | Default | firefox-canary | reject |
| www.gov.cn | PfDomesticRegion | PfDomesticRegion | gov-social-cn | direct |
| www.taobao.com | PfDomainsCn | PfDomainsCn | shopping-cn | direct |
| open.weixin.qq.com.example.invalid | Default | Default | Final | proxy |
| cn.example.invalid | Default | Default | Final | proxy |
| unknown.routing-rules.invalid | Default | Default | Final | proxy |
| www.12306.cn | PfDomesticRegion | PfDomesticRegion | gov-social-cn | direct |
| www.bankofbeijing.com.cn | PfDomesticRegion | PfDomesticRegion | bank-cn | direct |
| www.sse.com.cn | PfDomesticRegion | PfDomesticRegion | securities-cn | direct |
| www.pumch.cn | PfDomainsCn | PfDomainsCn | hospitals-cn | direct |
| www.cnki.net | PfDomesticRegion | PfDomesticRegion | academic-cn | direct |
| ieeexplore.ieee.org | PfDomainsWorld | PfDomainsWorld | academic-ieee | proxy |
| mirrors.ustc.edu.cn | PfDomesticRegion | PfDomesticRegion | education-direct | direct |
| zwdt.sh.gov.cn | PfDomesticRegion | PfDomesticRegion | gov-city-cn | direct |
| jtgl.beijing.gov.cn | PfDomesticRegion | PfDomesticRegion | gov-city-cn | direct |
| wsbs.sz.gov.cn | PfDomesticRegion | PfDomesticRegion | gov-city-cn | direct |
| www.nyu.edu | Default | Default | Final | proxy |
| shanghai.nyu.edu | PfDomesticRegion | PfDomesticRegion | education-direct | direct |
| www.douyin.com | PfDomesticRegion | PfDomesticRegion | video-cn | direct |
| www.bilibili.com | PfDomesticRegion | PfDomesticRegion | video-cn | direct |
| www.iqiyi.com | PfDomainsCn | PfDomainsCn | video-cn | direct |
| www.miguvideo.com | PfDomainsCn | PfDomainsCn | sport-cn | direct |
| chat.deepseek.com | PfDomesticRegion | PfDomesticRegion | ai-cn | direct |
| apple-relay.apple.com | PfApple | PfApple | PfAppleIntelligence | proxy |
| www.apple.com.cn | PfDomesticRegion | PfDomesticRegion | apple-cn | direct |
| download.microsoft.com | PfDomesticRegion | PfDomesticRegion | microsoft-download-cn | direct |
| officecdn.microsoft.com | PfDomesticRegion | PfDomesticRegion | microsoft-download-cn | direct |
| www.feishu.cn | PfDomainsCn | PfDomainsCn | feishu-cn | direct |
| www.tesla.cn | PfDomesticRegion | PfDomesticRegion | tesla-cn | direct |
| ys.mihoyo.com | PfDomesticRegion | PfDomesticRegion | game-mihoyo-cn | direct |
| game.163.com | PfDomainsCn | PfDomainsCn | game-netease-cn | direct |
| gamesafe.qq.com | PfDomesticRegion | PfDomesticRegion | anticheat-cn | direct |
| store.steampowered.com | PfSteam | PfSteam | PfSteamStore | proxy |
| steamcommunity.com | PfSteam | PfSteam | PfSteamCommunity | proxy |
| www.sony.com.hk | PfDomainsWorld | PfDomainsWorld | hong-kong | proxy |
| www.example.mo | Default | Default | macao | proxy |
| www.example.tw | Default | Default | taiwan | proxy |
| adnxs.com.example.invalid | Default | Default | Final | proxy |
| stun.qq.com.example.invalid | Default | Default | Final | proxy |
| demo.oss-cn-beijing.aliyuncs.com | PfDomainsCn | PfDomainsCn | oss-cn | direct |
| demo.cos.ap-shanghai.myqcloud.com | PfDomesticRegion | PfDomesticRegion | cos-cn | direct |
| pan.baidu.com | PfDomesticRegion | PfDomesticRegion | storage-cn | direct |
| iot.mi.com | PfDomainsCn | PfDomainsCn | home-cn | direct |
| www.xiaopeng.com | PfDomesticRegion | PfDomesticRegion | auto-cn | direct |
| ntp.aliyun.com | PfDomesticRegion | PfDomesticRegion | ntp-cn | direct |
| www.alipay.com | PfDomainsCn | PfDomainsCn | payment-cn | direct |
| www.paypal.com | PfDomainsWorld | PfDomainsWorld | payments-global | proxy |
