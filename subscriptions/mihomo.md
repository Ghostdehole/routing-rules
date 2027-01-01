# Mihomo / Clash Verge Rev

[订阅首页](../README.md) · [机器可读清单](mihomo.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

[精度差异](../parity.json) 逐项记录未表达的条件。原生列保留设备支持的附加匹配。
公共 DNS 建议沿用通用默认配置。开启公共加密 DNS 拦截时，国内与海外组均拒绝。关闭该选项时，国内组直连，海外组走默认代理。设备自选配置独立生效。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| 自定义直连 · PfLocalDirect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLocalDirect.domain.mrs) | 同左 | 0 |
| 微信 · 消息、支付与通话 · PfWechat | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWechat.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWechat.ipcidr.mrs) | 同左 | 0 |
| BISTU · PfEducationBistu | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEducationBistu.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEducationBistu.ipcidr.mrs) | 同左 | 0 |
| 超星学习通 · PfEducationChaoxing | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEducationChaoxing.domain.mrs) | 同左 | 0 |
| 360 · 官网入口 · PfOptQihooHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooHome.domain.mrs) | 同左 | 0 |
| 360 · 安全与极速浏览器 · PfOptQihooBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooBrowser.domain.mrs) | 同左 | 0 |
| 360 · 软件管家与宝库 · PfOptQihooShop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooShop.domain.mrs) | 同左 | 0 |
| 360 · 手机助手 · PfOptQihooMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooMobile.domain.mrs) | 同左 | 0 |
| 360 · 360 压缩 · PfOptQihooZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooZip.domain.mrs) | 同左 | 0 |
| 360 · 驱动大师 · PfOptQihooDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooDriver.domain.mrs) | 同左 | 0 |
| 360 · 重装大师 · PfOptQihooRenew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooRenew.domain.mrs) | 同左 | 0 |
| 360 · 随身及免费 WiFi · PfOptQihooWifi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooWifi.domain.mrs) | 同左 | 0 |
| 360 · 游戏大厅 · PfOptQihooGames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooGames.domain.mrs) | 同左 | 0 |
| 360 · 网址导航 · PfOptQihooHao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooHao.domain.mrs) | 同左 | 0 |
| 360 · 搜索入口 · PfOptQihooSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooSearch.domain.mrs) | 同左 | 0 |
| 360 · 推广联盟 · PfOptQihooUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooUnion.domain.mrs) | 同左 | 0 |
| 360 · 营销平台 · PfOptQihooMarketing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooMarketing.domain.mrs) | 同左 | 0 |
| 360 · 软件分发节点 · PfOptQihooFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooFiles.domain.mrs) | 同左 | 0 |
| 360 · 统计与推广素材 · PfOptQihooStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooStat.domain.mrs) | 同左 | 0 |
| 360 · 安全产品介绍页 · PfOptQihooFront | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptQihooFront.domain.mrs) | 同左 | 0 |
| 2345 · 网址导航 · PfOptNavHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavHome.domain.mrs) | 同左 | 0 |
| 2345 · 推广与积分 · PfOptNavUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavUnion.domain.mrs) | 同左 | 0 |
| 2345 · 加速和手机浏览器 · PfOptNavBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavBrowser.domain.mrs) | 同左 | 0 |
| 2345 · 青鸟浏览器 · PfOptNavBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavBird.domain.mrs) | 同左 | 0 |
| 2345 · 好压 · PfOptNavZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavZip.domain.mrs) | 同左 | 0 |
| 2345 · 看图王 · PfOptNavPic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavPic.domain.mrs) | 同左 | 0 |
| 2345 · 王牌输入法 · PfOptNavInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavInput.domain.mrs) | 同左 | 0 |
| 2345 · PDF 与 OCR 工具 · PfOptNavPdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavPdf.domain.mrs) | 同左 | 0 |
| 2345 · 手机助手与清理 · PfOptNavMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavMobile.domain.mrs) | 同左 | 0 |
| 2345 · 移动产品下载 · PfOptNavFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavFiles.domain.mrs) | 同左 | 0 |
| 2345 · 天气王 · PfOptNavWeather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavWeather.domain.mrs) | 同左 | 0 |
| 2345 · 安全卫士介绍页 · PfOptNavSafe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavSafe.domain.mrs) | 同左 | 0 |
| 2345 · 产品共用 CDN · PfOptNavAsset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptNavAsset.domain.mrs) | 同左 | 0 |
| 软件产品 · 金山毒霸产品页 · PfOptToolKing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolKing.domain.mrs) | 同左 | 0 |
| 软件产品 · 金山 PDF 产品页 · PfOptToolKingpdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolKingpdf.domain.mrs) | 同左 | 0 |
| 软件产品 · 鲁大师入口 · PfOptToolLds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolLds.domain.mrs) | 同左 | 0 |
| 软件产品 · 驱动精灵 · PfOptToolDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolDriver.domain.mrs) | 同左 | 0 |
| 软件产品 · 驱动人生 · PfOptToolDriverlife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolDriverlife.domain.mrs) | 同左 | 0 |
| 软件产品 · 快压入口 · PfOptToolZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolZip.domain.mrs) | 同左 | 0 |
| 软件产品 · 腾讯电脑管家与软件中心 · PfOptToolQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolQq.domain.mrs) | 同左 | 0 |
| 软件产品 · QQ 浏览器 · PfOptToolQb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolQb.domain.mrs) | 同左 | 0 |
| 软件产品 · 腾讯应用宝 · PfOptToolStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolStore.domain.mrs) | 同左 | 0 |
| 软件产品 · 搜狗浏览器与下载入口 · PfOptToolSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolSogou.domain.mrs) | 同左 | 0 |
| 软件产品 · 搜狗输入法产品页 · PfOptToolInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolInput.domain.mrs) | 同左 | 0 |
| 软件产品 · 迅雷产品与分发 · PfOptToolThunder | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolThunder.domain.mrs) | 同左 | 0 |
| 软件产品 · 豌豆荚 · PfOptToolWandou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolWandou.domain.mrs) | 同左 | 0 |
| 软件产品 · PP 助手 · PfOptToolPp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolPp.domain.mrs) | 同左 | 0 |
| 软件产品 · 小米应用商店网页 · PfOptToolMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolMi.domain.mrs) | 同左 | 0 |
| 软件产品 · 常见网址导航 · PfOptToolGuide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptToolGuide.domain.mrs) | 同左 | 0 |
| 下载链路 · 下载之家分发主机 · PfOptPuaDown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptPuaDown.domain.mrs) | 同左 | 0 |
| 下载链路 · PC 下载网素材分发 · PfOptPuaPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptPuaPc.domain.mrs) | 同左 | 0 |
| 下载链路 · 当下软件园资源 · PfOptPuaXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptPuaXia.domain.mrs) | 同左 | 0 |
| 下载链路 · 下载站行为统计 · PfOptPuaStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptPuaStat.domain.mrs) | 同左 | 0 |
| 下载链路 · ZOL 页面推广素材 · PfOptPuaMedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptPuaMedia.domain.mrs) | 同左 | 0 |
| 下载站 · 华军软件园 · PfOptDepotHuajun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotHuajun.domain.mrs) | 同左 | 0 |
| 下载站 · 下载之家 · PfOptDepotZhi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotZhi.domain.mrs) | 同左 | 0 |
| 下载站 · PC 下载网 · PfOptDepotPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotPc.domain.mrs) | 同左 | 0 |
| 下载站 · 188 软件园 · PfOptDepotSoft188 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotSoft188.domain.mrs) | 同左 | 0 |
| 下载站 · 多特软件站 · PfOptDepotDuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotDuo.domain.mrs) | 同左 | 0 |
| 下载站 · 中关村在线下载频道 · PfOptDepotZol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotZol.domain.mrs) | 同左 | 0 |
| 下载站 · 太平洋下载频道 · PfOptDepotPconline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotPconline.domain.mrs) | 同左 | 0 |
| 下载站 · 天极下载 · PfOptDepotYesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotYesky.domain.mrs) | 同左 | 0 |
| 下载站 · 电脑之家下载频道 · PfOptDepotPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotPchome.domain.mrs) | 同左 | 0 |
| 下载站 · 站长之家下载频道 · PfOptDepotChinaz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotChinaz.domain.mrs) | 同左 | 0 |
| 下载站 · PC6 下载站 · PfOptDepotPcsix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotPcsix.domain.mrs) | 同左 | 0 |
| 下载站 · 非凡软件站 · PfOptDepotCrsky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotCrsky.domain.mrs) | 同左 | 0 |
| 下载站 · 绿色资源网 · PfOptDepotCc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotCc.domain.mrs) | 同左 | 0 |
| 下载站 · 系统之家 · PfOptDepotXitong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotXitong.domain.mrs) | 同左 | 0 |
| 下载站 · 当下软件园 · PfOptDepotXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotXia.domain.mrs) | 同左 | 0 |
| 下载站 · 多多软件站 · PfOptDepotDd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotDd.domain.mrs) | 同左 | 0 |
| 下载站 · 当快软件园 · PfOptDepotKuai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotKuai.domain.mrs) | 同左 | 0 |
| 下载站 · 3322 软件站 · PfOptDepotSan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotSan.domain.mrs) | 同左 | 0 |
| 下载站 · 河东下载站 · PfOptDepotHe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotHe.domain.mrs) | 同左 | 0 |
| 下载站 · 下载吧 · PfOptDepotBa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotBa.domain.mrs) | 同左 | 0 |
| 下载站 · 绿盟软件站 · PfOptDepotXd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotXd.domain.mrs) | 同左 | 0 |
| 下载站 · 下载星与相关入口 · PfOptDepotXing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotXing.domain.mrs) | 同左 | 0 |
| 下载站 · 其他下载入口 · PfOptDepotOther | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDepotOther.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 百度统计 · PfOptStatBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatBaidu.domain.mrs) | 同左 | 0 |
| 网页跟踪 · CNZZ 统计 · PfOptStatCnzz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatCnzz.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 51LA 统计脚本 · PfOptStatLa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatLa.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 腾讯分析脚本 · PfOptStatQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatQq.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 页面访问统计 · PfOptStatTrs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatTrs.domain.mrs) | 同左 | 0 |
| 网页跟踪 · Google Analytics · PfOptStatG | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatG.domain.mrs) | 同左 | 0 |
| 网页跟踪 · Google Tag Manager · PfOptStatGtm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatGtm.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 微软 Clarity 录屏 · PfOptStatClarity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatClarity.domain.mrs) | 同左 | 0 |
| 网页跟踪 · Hotjar 热图与回放 · PfOptStatHotjar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatHotjar.domain.mrs) | 同左 | 0 |
| 网页跟踪 · FullStory 回放 · PfOptStatFullstory | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatFullstory.domain.mrs) | 同左 | 0 |
| 网页跟踪 · Mixpanel 事件采集 · PfOptStatMix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatMix.domain.mrs) | 同左 | 0 |
| 网页跟踪 · Segment 事件采集 · PfOptStatSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatSegment.domain.mrs) | 同左 | 0 |
| 网页跟踪 · PostHog 云端采集 · PfOptStatPosthog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatPosthog.domain.mrs) | 同左 | 0 |
| 网页跟踪 · Amplitude 统计 · PfOptStatAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatAmp.domain.mrs) | 同左 | 0 |
| 网页跟踪 · Cloudflare 浏览洞察 · PfOptStatCf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatCf.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 社交广告像素 · PfOptStatFb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatFb.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 广告重定向与竞价 · PfOptStatAds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatAds.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 指纹识别 SDK · PfOptStatFingerprint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatFingerprint.domain.mrs) | 同左 | 0 |
| 网页跟踪 · 链接 IP 记录服务 · PfOptStatLogger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStatLogger.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 友盟统计 · PfOptMobileUmeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileUmeng.domain.mrs) | 同左 | 0 |
| 应用跟踪 · TalkingData 采集 · PfOptMobileTd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileTd.domain.mrs) | 同左 | 0 |
| 应用跟踪 · GrowingIO 云采集 · PfOptMobileGrowing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileGrowing.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 诸葛统计采集 · PfOptMobileZhuge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileZhuge.domain.mrs) | 同左 | 0 |
| 应用跟踪 · Adjust 安装归因 · PfOptMobileAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileAdjust.domain.mrs) | 同左 | 0 |
| 应用跟踪 · AppsFlyer 归因 · PfOptMobileAppsflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileAppsflyer.domain.mrs) | 同左 | 0 |
| 应用跟踪 · Branch 事件与深链 · PfOptMobileBranch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileBranch.domain.mrs) | 同左 | 0 |
| 应用跟踪 · OpenInstall 安装归因 · PfOptMobileInstall | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileInstall.domain.mrs) | 同左 | 0 |
| 应用跟踪 · Kochava 移动归因 · PfOptMobileKochava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileKochava.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 友盟以外的应用统计 · PfOptMobileLog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileLog.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 阿里应用统计 · PfOptMobileAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileAli.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 腾讯应用遥测 · PfOptMobileTencent | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileTencent.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 字节应用遥测 · PfOptMobileByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileByte.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 小米系统遥测 · PfOptMobileMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileMi.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 电视与大屏遥测 · PfOptMobileTv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileTv.domain.mrs) | 同左 | 0 |
| 应用跟踪 · 音视频与社区遥测 · PfOptMobileStream | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptMobileStream.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · 腾讯 Bugly 上报 · PfOptDiagBugly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagBugly.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · 网易崩溃与统计 · PfOptDiagNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagNet.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · Firebase 崩溃与日志 · PfOptDiagCrash | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagCrash.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · Sentry 云端错误上报 · PfOptDiagSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagSentry.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · Windows 诊断上报 · PfOptDiagWin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagWin.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · Azure 应用洞察 · PfOptDiagAzure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagAzure.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · 开发工具遥测 · PfOptDiagDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagDev.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · Mozilla 及雷鸟遥测 · PfOptDiagFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagFirefox.domain.mrs) | 同左 | 0 |
| 诊断与遥测 · AI 服务诊断 · PfOptDiagAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDiagAi.domain.mrs) | 同左 | 0 |
| 平台广告 · 百度广告 · PfOptAdBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdBaidu.domain.mrs) | 同左 | 0 |
| 平台广告 · 字节与穿山甲 · PfOptAdByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdByte.domain.mrs) | 同左 | 0 |
| 平台广告 · 阿里营销 · PfOptAdAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdAli.domain.mrs) | 同左 | 0 |
| 平台广告 · 搜狗广告 · PfOptAdSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdSogou.domain.mrs) | 同左 | 0 |
| 平台广告 · 腾讯广告 · PfOptAdTx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdTx.domain.mrs) | 同左 | 0 |
| 平台广告 · 京东广告 · PfOptAdJd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdJd.domain.mrs) | 同左 | 0 |
| 平台广告 · 小米广告 · PfOptAdXiaomi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdXiaomi.domain.mrs) | 同左 | 0 |
| 平台广告 · 华为广告 · PfOptAdHuawei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdHuawei.domain.mrs) | 同左 | 0 |
| 平台广告 · 新浪广告 · PfOptAdSina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdSina.domain.mrs) | 同左 | 0 |
| 平台广告 · 网易广告 · PfOptAdNetease | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdNetease.domain.mrs) | 同左 | 0 |
| 平台广告 · 快手广告 · PfOptAdKuaishou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdKuaishou.domain.mrs) | 同左 | 0 |
| 平台广告 · 爱奇艺与优酷广告 · PfOptAdVideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdVideo.domain.mrs) | 同左 | 0 |
| 平台广告 · 谷歌广告 · PfOptAdGoogle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdGoogle.domain.mrs) | 同左 | 0 |
| 平台广告 · 微软广告 · PfOptAdMs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdMs.domain.mrs) | 同左 | 0 |
| 平台广告 · Meta 广告 · PfOptAdMeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdMeta.domain.mrs) | 同左 | 0 |
| 平台广告 · Apple 广告 · PfOptAdApple | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAdApple.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 推广结算平台入口 · PfOptDeskBroker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskBroker.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 购物链接重定向 · PfOptDeskRedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskRedirect.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸电脑版入口 · PfOptDeskBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskBird.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸移动版入口 · PfOptDeskBirdapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskBirdapp.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 迅读 PDF 入口 · PfOptDeskReader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskReader.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · GO 垃圾清理入口 · PfOptDeskJunk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskJunk.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 下载器推广配置主机 · PfOptDeskPackage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskPackage.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 重打包软件分发主机 · PfOptDeskLoader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskLoader.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 毒霸安装组件分发主机 · PfOptDeskInstaller | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskInstaller.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · WPS 桌面组件下载主机 · PfOptDeskWpstool | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskWpstool.domain.mrs) | 同左 | 0 |
| 桌面软件与分发 · 浩辰 CAD 看图王官网入口 · PfOptDeskCad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptDeskCad.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · Secure PasswordVault · PfOptStoreVault | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreVault.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · PrivacyKeeper · PfOptStoreKeeper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreKeeper.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · PrivacyBrowse · PfOptStorePrivacy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStorePrivacy.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · SafeBrowse · PfOptStoreBrowse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreBrowse.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · SafeGuard Browser · PfOptStoreGuard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreGuard.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · PrivacyShield Browser · PfOptStoreShield | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreShield.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · StealthGuard · PfOptStoreStealth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreStealth.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · SecuriGuard · PfOptStoreSecuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreSecuri.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · GuardGlider · PfOptStoreGlider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreGlider.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · GuardMate · PfOptStoreMate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreMate.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · NetGuard 同名商店应用站点 · PfOptStoreNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreNet.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · SafeMail · PfOptStoreMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreMail.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · SafeDomain Guardian · PfOptStoreDomain | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreDomain.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · StealthBrowse · PfOptStoreSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreSb.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · 安装登记接口 · PfOptStoreRegister | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreRegister.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · 安装落地页 · PfOptStoreLanding | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreLanding.domain.mrs) | 同左 | 0 |
| 商店应用独立站 · 搜索跳转 · PfOptStoreSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptStoreSearch.domain.mrs) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒 Perplexity 的搜索跳转 · PfOptAddonAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAddonAi.domain.mrs) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒钱包扩展落地页 · PfOptAddonWallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAddonWallet.domain.mrs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 配置服务 · PfOptAddonCtrl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAddonCtrl.domain.mrs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 数据上传 · PfOptAddonReport | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAddonReport.domain.mrs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 新标签页 · PfOptAddonTab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAddonTab.domain.mrs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 仿冒接口 · PfOptAddonSpoof | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAddonSpoof.domain.mrs) | 同左 | 0 |
| 安全通报 · 仿冒火绒下载页 · PfOptAlertClone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOptAlertClone.domain.mrs) | 同左 | 0 |
| 广告与跟踪 · PfAdsSafe | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdsSafe.domain.mrs) | 同左 | 0 |
| Google 联网检测 · PfGoogleConnectivity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleConnectivity.domain.mrs) | 同左 | 0 |
| Microsoft Copilot · PfMicrosoftCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMicrosoftCopilot.domain.mrs) | 同左 | 0 |
| 中信证券香港 · PfCiticsHk | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCiticsHk.domain.mrs) | 同左 | 0 |
| 香港银行与券商官网 · PfHkFinanceWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkFinanceWeb.domain.mrs) | 同左 | 0 |
| 香港公共服务官网 · PfHkPublicWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkPublicWeb.domain.mrs) | 同左 | 0 |
| 移动国际与香港官网 · PfHkMobileWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkMobileWeb.domain.mrs) | 同左 | 0 |
| 富途香港官网与静态资源 · PfFutuWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFutuWeb.domain.mrs) | 同左 | 0 |
| 海外金融网站入口 · PfFinanceWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFinanceWeb.domain.mrs) | 同左 | 0 |
| Steam 大陆下载 · PfSteamDownloadCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteamDownloadCn.domain.mrs) | 同左 | 0 |
| Steam 全球下载 · PfSteamDownloadWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteamDownloadWorld.domain.mrs) | 同左 | 0 |
| bilibili-cdn 国际业务 · PfBilibiliCdnIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBilibiliCdnIntl.domain.mrs) | 同左 | 0 |
| Bilibili 国际版 · PfBilibiliIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBilibiliIntl.domain.mrs) | 同左 | 0 |
| CapCut · PfCapcut | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCapcut.domain.mrs) | 同左 | 0 |
| Google 静态资源 · PfGstatic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGstatic.domain.mrs) | 同左 | 0 |
| HoYoverse · PfHoyoverse | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHoyoverse.domain.mrs) | 同左 | 0 |
| iQIYI 国际版 · PfIqiyiIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIqiyiIntl.domain.mrs) | 同左 | 0 |
| Lark 全球 · PfLarkGlobal | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLarkGlobal.domain.mrs) | 同左 | 0 |
| 腾讯游戏国际 · PfTencentGamesIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTencentGamesIntl.domain.mrs) | 同左 | 0 |
| TikTok · PfTiktok | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTiktok.domain.mrs) | 同左 | 0 |
| Webnovel · PfWebnovel | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWebnovel.domain.mrs) | 同左 | 0 |
| WeTV · PfWetv | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWetv.domain.mrs) | 同左 | 0 |
| Youku 国际版 · PfYoukuIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYoukuIntl.domain.mrs) | 同左 | 0 |
| boc 国际业务 · PfBocIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBocIntl.domain.mrs) | 同左 | 0 |
| dewu 国际业务 · PfDewuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDewuIntl.domain.mrs) | 同左 | 0 |
| eastmoney 国际业务 · PfEastmoneyIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEastmoneyIntl.domain.mrs) | 同左 | 0 |
| ipip 国际业务 · PfIpipIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIpipIntl.domain.mrs) | 同左 | 0 |
| netease 国际业务 · PfNeteaseIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNeteaseIntl.domain.mrs) | 同左 | 0 |
| oppo 国际业务 · PfOppoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOppoIntl.domain.mrs) | 同左 | 0 |
| pingan 国际业务 · PfPinganIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPinganIntl.domain.mrs) | 同左 | 0 |
| vivo 国际业务 · PfVivoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVivoIntl.domain.mrs) | 同左 | 0 |
| xd 国际业务 · PfXdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXdIntl.domain.mrs) | 同左 | 0 |
| ccb 国际业务 · PfCcbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCcbIntl.domain.mrs) | 同左 | 0 |
| chinamobile 国际业务 · PfChinamobileIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChinamobileIntl.domain.mrs) | 同左 | 0 |
| cmb 国际业务 · PfCmbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCmbIntl.domain.mrs) | 同左 | 0 |
| deepin 国际业务 · PfDeepinIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDeepinIntl.domain.mrs) | 同左 | 0 |
| citic 国际业务 · PfCiticIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCiticIntl.domain.mrs) | 同左 | 0 |
| espressif 国际业务 · PfEspressifIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEspressifIntl.domain.mrs) | 同左 | 0 |
| xiaohongshu 国际业务 · PfXiaohongshuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXiaohongshuIntl.domain.mrs) | 同左 | 0 |
| xiaomi 国际业务 · PfXiaomiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXiaomiIntl.domain.mrs) | 同左 | 0 |
| didi 国际业务 · PfDidiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDidiIntl.domain.mrs) | 同左 | 0 |
| dola 国际业务 · PfDola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDola.domain.mrs) | 同左 | 0 |
| jd 国际业务 · PfJdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJdIntl.domain.mrs) | 同左 | 0 |
| chinaunicom 国际业务 · PfChinaunicomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChinaunicomIntl.domain.mrs) | 同左 | 0 |
| ctexcel 国际业务 · PfCtexcel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCtexcel.domain.mrs) | 同左 | 0 |
| kurogames 国际业务 · PfKurogamesIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKurogamesIntl.domain.mrs) | 同左 | 0 |
| hypergryph 国际业务 · PfHypergryphIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHypergryphIntl.domain.mrs) | 同左 | 0 |
| anker 国际业务 · PfAnkerIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAnkerIntl.domain.mrs) | 同左 | 0 |
| auxgroup 国际业务 · PfAuxgroupIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAuxgroupIntl.domain.mrs) | 同左 | 0 |
| bytedance-ai-!cn 国际业务 · PfBytedanceAiCn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBytedanceAiCn.domain.mrs) | 同左 | 0 |
| chinatelecom 国际业务 · PfChinatelecomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChinatelecomIntl.domain.mrs) | 同左 | 0 |
| googlefcm 国际业务 · PfGooglefcmIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGooglefcmIntl.domain.mrs) | 同左 | 0 |
| sina 国际业务 · PfSinaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSinaIntl.domain.mrs) | 同左 | 0 |
| alibabacloud 国际业务 · PfAlibabacloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAlibabacloudIntl.domain.mrs) | 同左 | 0 |
| ctrip 国际业务 · PfCtripIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCtripIntl.domain.mrs) | 同左 | 0 |
| aliyun 国际业务 · PfAliyunIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAliyunIntl.domain.mrs) | 同左 | 0 |
| airchina 国际业务 · PfAirchinaIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAirchinaIntl.domain.mrs) | 同左 | 0 |
| alibaba 国际业务 · PfAlibabaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAlibabaIntl.domain.mrs) | 同左 | 0 |
| huaweicloud 国际业务 · PfHuaweicloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHuaweicloudIntl.domain.mrs) | 同左 | 0 |
| icbc 国际业务 · PfIcbcIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIcbcIntl.domain.mrs) | 同左 | 0 |
| huawei 国际业务 · PfHuaweiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHuaweiIntl.domain.mrs) | 同左 | 0 |
| bytedance 国际业务 · PfBytedanceIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBytedanceIntl.domain.mrs) | 同左 | 0 |
| qcloud 国际业务 · PfQcloudIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQcloudIntl.domain.mrs) | 同左 | 0 |
| tencent 国际业务 · PfTencentIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTencentIntl.domain.mrs) | 同左 | 0 |
| 其他已标注海外业务 · PfOverseasRegion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOverseasRegion.domain.mrs) | 同左 | 0 |
| 已标注中国服务 · PfDomesticRegion | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDomesticRegion.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDomesticRegion.ipcidr.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDomesticRegion.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfDomesticRegion.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfDomesticRegion.ipcidr.mrs) | 0 |
| GitHub · 遥测 · PfGithubTelemetry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGithubTelemetry.domain.mrs) | 同左 | 0 |
| Google Drive · 云端硬盘 · PfGoogleDrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleDrive.domain.mrs) | 同左 | 0 |
| Gmail · 邮箱 · PfGoogleGmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleGmail.domain.mrs) | 同左 | 0 |
| Google Maps · 地图 · PfGoogleMaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleMaps.domain.mrs) | 同左 | 0 |
| Microsoft 365 · 门户与 Office 网页版 · PfMicrosoft365 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMicrosoft365.domain.mrs) | 同左 | 0 |
| YouTube Music · 音乐入口 · PfYoutubeMusic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYoutubeMusic.domain.mrs) | 同左 | 0 |
| Steam 社区 · PfSteamCommunity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteamCommunity.domain.mrs) | 同左 | 0 |
| Steam 商店 · PfSteamStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteamStore.domain.mrs) | 同左 | 0 |
| 0x0 · Pf0x0 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf0x0.domain.mrs) | 同左 | 0 |
| 4pda · Pf4pda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf4pda.domain.mrs) | 同左 | 0 |
| adblockplus · PfAdblockplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdblockplus.domain.mrs) | 同左 | 0 |
| addtoany · PfAddtoany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAddtoany.domain.mrs) | 同左 | 0 |
| anandtech · PfAnandtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAnandtech.domain.mrs) | 同左 | 0 |
| apkcombo · PfApkcombo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfApkcombo.domain.mrs) | 同左 | 0 |
| aptoide · PfAptoide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAptoide.domain.mrs) | 同左 | 0 |
| betterexplained · PfBetterexplained | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBetterexplained.domain.mrs) | 同左 | 0 |
| brilliant · PfBrilliant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBrilliant.domain.mrs) | 同左 | 0 |
| btdig · PfBtdig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBtdig.domain.mrs) | 同左 | 0 |
| casimages · PfCasimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCasimages.domain.mrs) | 同左 | 0 |
| cerebras · PfCerebras | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCerebras.domain.mrs) | 同左 | 0 |
| chatango · PfChatango | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChatango.domain.mrs) | 同左 | 0 |
| chinapower · PfChinapower | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChinapower.domain.mrs) | 同左 | 0 |
| cloudconvert · PfCloudconvert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCloudconvert.domain.mrs) | 同左 | 0 |
| code · PfCode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCode.domain.mrs) | 同左 | 0 |
| codecademy · PfCodecademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCodecademy.domain.mrs) | 同左 | 0 |
| codeforces · PfCodeforces | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCodeforces.domain.mrs) | 同左 | 0 |
| comfy-ui-launcher · PfComfyUiLauncher | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfComfyUiLauncher.domain.mrs) | 同左 | 0 |
| craigslist · PfCraigslist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCraigslist.domain.mrs) | 同左 | 0 |
| cuttly · PfCuttly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCuttly.domain.mrs) | 同左 | 0 |
| decryptipastore · PfDecryptipastore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDecryptipastore.domain.mrs) | 同左 | 0 |
| demonoid · PfDemonoid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDemonoid.domain.mrs) | 同左 | 0 |
| ebuyer · PfEbuyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEbuyer.domain.mrs) | 同左 | 0 |
| egghead · PfEgghead | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEgghead.domain.mrs) | 同左 | 0 |
| electron · PfElectron | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfElectron.domain.mrs) | 同左 | 0 |
| epicbrowser · PfEpicbrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEpicbrowser.domain.mrs) | 同左 | 0 |
| evernote · PfEvernote | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEvernote.domain.mrs) | 同左 | 0 |
| fanfiction · PfFanfiction | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFanfiction.domain.mrs) | 同左 | 0 |
| faststone · PfFaststone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFaststone.domain.mrs) | 同左 | 0 |
| feedly · PfFeedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFeedly.domain.mrs) | 同左 | 0 |
| Figma · PfFigma | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFigma.domain.mrs) | 同左 | 0 |
| fontexplorer · PfFontexplorer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFontexplorer.domain.mrs) | 同左 | 0 |
| fontsinuse · PfFontsinuse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFontsinuse.domain.mrs) | 同左 | 0 |
| freecodecamp · PfFreecodecamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFreecodecamp.domain.mrs) | 同左 | 0 |
| freenode · PfFreenode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFreenode.domain.mrs) | 同左 | 0 |
| gandi · PfGandi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGandi.domain.mrs) | 同左 | 0 |
| gfycat · PfGfycat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGfycat.domain.mrs) | 同左 | 0 |
| glyphs · PfGlyphs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGlyphs.domain.mrs) | 同左 | 0 |
| gofundme · PfGofundme | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGofundme.domain.mrs) | 同左 | 0 |
| gravatar · PfGravatar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGravatar.domain.mrs) | 同左 | 0 |
| groq · PfGroq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGroq.domain.mrs) | 同左 | 0 |
| huanghuagang · PfHuanghuagang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHuanghuagang.domain.mrs) | 同左 | 0 |
| hurricaneelectric · PfHurricaneelectric | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHurricaneelectric.domain.mrs) | 同左 | 0 |
| iina · PfIina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIina.domain.mrs) | 同左 | 0 |
| imagebam · PfImagebam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImagebam.domain.mrs) | 同左 | 0 |
| imagetwist · PfImagetwist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImagetwist.domain.mrs) | 同左 | 0 |
| infrapedia · PfInfrapedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfInfrapedia.domain.mrs) | 同左 | 0 |
| inoreader · PfInoreader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfInoreader.domain.mrs) | 同左 | 0 |
| jiyukobo · PfJiyukobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJiyukobo.domain.mrs) | 同左 | 0 |
| kernel · PfKernel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKernel.domain.mrs) | 同左 | 0 |
| kick · PfKick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKick.domain.mrs) | 同左 | 0 |
| kindle4rss · PfKindle4rss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKindle4rss.domain.mrs) | 同左 | 0 |
| laracasts · PfLaracasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLaracasts.domain.mrs) | 同左 | 0 |
| lavteam · PfLavteam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLavteam.domain.mrs) | 同左 | 0 |
| lifewire · PfLifewire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLifewire.domain.mrs) | 同左 | 0 |
| linotype · PfLinotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLinotype.domain.mrs) | 同左 | 0 |
| linux · PfLinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLinux.domain.mrs) | 同左 | 0 |
| lowiro · PfLowiro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLowiro.domain.mrs) | 同左 | 0 |
| masterclass · PfMasterclass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMasterclass.domain.mrs) | 同左 | 0 |
| metacritic · PfMetacritic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMetacritic.domain.mrs) | 同左 | 0 |
| miraheze · PfMiraheze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMiraheze.domain.mrs) | 同左 | 0 |
| mocha · PfMocha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMocha.domain.mrs) | 同左 | 0 |
| modrinth · PfModrinth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfModrinth.domain.mrs) | 同左 | 0 |
| mytvsuper · PfMytvsuper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMytvsuper.domain.mrs) | 同左 | 0 |
| mzed · PfMzed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMzed.domain.mrs) | 同左 | 0 |
| neuralink · PfNeuralink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNeuralink.domain.mrs) | 同左 | 0 |
| nodejs · PfNodejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNodejs.domain.mrs) | 同左 | 0 |
| opencollective · PfOpencollective | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpencollective.domain.mrs) | 同左 | 0 |
| paskoocheh · PfPaskoocheh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPaskoocheh.domain.mrs) | 同左 | 0 |
| pastebin · PfPastebin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPastebin.domain.mrs) | 同左 | 0 |
| pbs · PfPbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPbs.domain.mrs) | 同左 | 0 |
| pingpe · PfPingpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPingpe.domain.mrs) | 同左 | 0 |
| pixhost · PfPixhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPixhost.domain.mrs) | 同左 | 0 |
| pstorage · PfPstorage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPstorage.domain.mrs) | 同左 | 0 |
| quantil · PfQuantil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQuantil.domain.mrs) | 同左 | 0 |
| reurl · PfReurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfReurl.domain.mrs) | 同左 | 0 |
| rsshub · PfRsshub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRsshub.domain.mrs) | 同左 | 0 |
| setapp · PfSetapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSetapp.domain.mrs) | 同左 | 0 |
| sharethis · PfSharethis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSharethis.domain.mrs) | 同左 | 0 |
| shorturl · PfShorturl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfShorturl.domain.mrs) | 同左 | 0 |
| sitepoint · PfSitepoint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSitepoint.domain.mrs) | 同左 | 0 |
| skillshare · PfSkillshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSkillshare.domain.mrs) | 同左 | 0 |
| smena · PfSmena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSmena.domain.mrs) | 同左 | 0 |
| spacemail · PfSpacemail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpacemail.domain.mrs) | 同左 | 0 |
| starfieldtech · PfStarfieldtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStarfieldtech.domain.mrs) | 同左 | 0 |
| steamunlocked · PfSteamunlocked | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteamunlocked.domain.mrs) | 同左 | 0 |
| steemit · PfSteemit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteemit.domain.mrs) | 同左 | 0 |
| svp · PfSvp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSvp.domain.mrs) | 同左 | 0 |
| taboola · PfTaboola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTaboola.domain.mrs) | 同左 | 0 |
| techtimes · PfTechtimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTechtimes.domain.mrs) | 同左 | 0 |
| temp-mail · PfTempMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTempMail.domain.mrs) | 同左 | 0 |
| theboringcompany · PfTheboringcompany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTheboringcompany.domain.mrs) | 同左 | 0 |
| tidelift · PfTidelift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTidelift.domain.mrs) | 同左 | 0 |
| tinyurl · PfTinyurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTinyurl.domain.mrs) | 同左 | 0 |
| torproject · PfTorproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTorproject.domain.mrs) | 同左 | 0 |
| trustwallet · PfTrustwallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTrustwallet.domain.mrs) | 同左 | 0 |
| trustwave · PfTrustwave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTrustwave.domain.mrs) | 同左 | 0 |
| tsquare · PfTsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTsquare.domain.mrs) | 同左 | 0 |
| tumblr · PfTumblr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTumblr.domain.mrs) | 同左 | 0 |
| tvdb · PfTvdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTvdb.domain.mrs) | 同左 | 0 |
| twca · PfTwca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTwca.domain.mrs) | 同左 | 0 |
| typenetwork · PfTypenetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTypenetwork.domain.mrs) | 同左 | 0 |
| typography · PfTypography | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTypography.domain.mrs) | 同左 | 0 |
| udacity · PfUdacity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUdacity.domain.mrs) | 同左 | 0 |
| vultr · PfVultr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVultr.domain.mrs) | 同左 | 0 |
| w3schools · PfW3schools | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfW3schools.domain.mrs) | 同左 | 0 |
| webtype · PfWebtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWebtype.domain.mrs) | 同左 | 0 |
| wikihow · PfWikihow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWikihow.domain.mrs) | 同左 | 0 |
| windy · PfWindy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWindy.domain.mrs) | 同左 | 0 |
| wish · PfWish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWish.domain.mrs) | 同左 | 0 |
| xdty · PfXdty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXdty.domain.mrs) | 同左 | 0 |
| xingrz · PfXingrz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXingrz.domain.mrs) | 同左 | 0 |
| ynoproject · PfYnoproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYnoproject.domain.mrs) | 同左 | 0 |
| zotero · PfZotero | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZotero.domain.mrs) | 同左 | 0 |
| 4plebs · Pf4plebs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf4plebs.domain.mrs) | 同左 | 0 |
| 7tv · Pf7tv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf7tv.domain.mrs) | 同左 | 0 |
| 928plus · Pf928plus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf928plus.domain.mrs) | 同左 | 0 |
| accuweather · PfAccuweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAccuweather.domain.mrs) | 同左 | 0 |
| actalis · PfActalis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfActalis.domain.mrs) | 同左 | 0 |
| adblock · PfAdblock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdblock.domain.mrs) | 同左 | 0 |
| afp · PfAfp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAfp.domain.mrs) | 同左 | 0 |
| anon-v · PfAnonV | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAnonV.domain.mrs) | 同左 | 0 |
| ap · PfAp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAp.domain.mrs) | 同左 | 0 |
| apa · PfApa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfApa.domain.mrs) | 同左 | 0 |
| apkmirror · PfApkmirror | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfApkmirror.domain.mrs) | 同左 | 0 |
| artstation · PfArtstation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfArtstation.domain.mrs) | 同左 | 0 |
| asproex · PfAsproex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAsproex.domain.mrs) | 同左 | 0 |
| bandcamp · PfBandcamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBandcamp.domain.mrs) | 同左 | 0 |
| bdsmhub · PfBdsmhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBdsmhub.domain.mrs) | 同左 | 0 |
| betboom · PfBetboom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBetboom.domain.mrs) | 同左 | 0 |
| bitflyer · PfBitflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBitflyer.domain.mrs) | 同左 | 0 |
| blurams · PfBlurams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBlurams.domain.mrs) | 同左 | 0 |
| books · PfBooks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBooks.domain.mrs) | 同左 | 0 |
| boomerang · PfBoomerang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBoomerang.domain.mrs) | 同左 | 0 |
| bootstrap · PfBootstrap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBootstrap.domain.mrs) | 同左 | 0 |
| boslife · PfBoslife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBoslife.domain.mrs) | 同左 | 0 |
| boxun · PfBoxun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBoxun.domain.mrs) | 同左 | 0 |
| buymeacoffee · PfBuymeacoffee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBuymeacoffee.domain.mrs) | 同左 | 0 |
| c-span · PfCSpan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCSpan.domain.mrs) | 同左 | 0 |
| camwhores · PfCamwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCamwhores.domain.mrs) | 同左 | 0 |
| catchplay · PfCatchplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCatchplay.domain.mrs) | 同左 | 0 |
| cdn77 · PfCdn77 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCdn77.domain.mrs) | 同左 | 0 |
| ceno · PfCeno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCeno.domain.mrs) | 同左 | 0 |
| certinomis · PfCertinomis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCertinomis.domain.mrs) | 同左 | 0 |
| chegg · PfChegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChegg.domain.mrs) | 同左 | 0 |
| chesscom · PfChesscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChesscom.domain.mrs) | 同左 | 0 |
| citizenlab · PfCitizenlab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCitizenlab.domain.mrs) | 同左 | 0 |
| cloudflare-ipfs · PfCloudflareIpfs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCloudflareIpfs.domain.mrs) | 同左 | 0 |
| cloudinary · PfCloudinary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCloudinary.domain.mrs) | 同左 | 0 |
| cloudns · PfCloudns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCloudns.domain.mrs) | 同左 | 0 |
| codeberg · PfCodeberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCodeberg.domain.mrs) | 同左 | 0 |
| comodo · PfComodo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfComodo.domain.mrs) | 同左 | 0 |
| contentful · PfContentful | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfContentful.domain.mrs) | 同左 | 0 |
| coupang · PfCoupang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCoupang.domain.mrs) | 同左 | 0 |
| csis · PfCsis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCsis.domain.mrs) | 同左 | 0 |
| cuinc · PfCuinc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCuinc.domain.mrs) | 同左 | 0 |
| curseforge · PfCurseforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCurseforge.domain.mrs) | 同左 | 0 |
| cybertrust · PfCybertrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCybertrust.domain.mrs) | 同左 | 0 |
| cylink · PfCylink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCylink.domain.mrs) | 同左 | 0 |
| dandanplay · PfDandanplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDandanplay.domain.mrs) | 同左 | 0 |
| dandanzan · PfDandanzan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDandanzan.domain.mrs) | 同左 | 0 |
| deezer · PfDeezer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDeezer.domain.mrs) | 同左 | 0 |
| deribit · PfDeribit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDeribit.domain.mrs) | 同左 | 0 |
| digitalplayground · PfDigitalplayground | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDigitalplayground.domain.mrs) | 同左 | 0 |
| dmit · PfDmit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDmit.domain.mrs) | 同左 | 0 |
| doi · PfDoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDoi.domain.mrs) | 同左 | 0 |
| dribbble · PfDribbble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDribbble.domain.mrs) | 同左 | 0 |
| duyaoss · PfDuyaoss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDuyaoss.domain.mrs) | 同左 | 0 |
| dw · PfDw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDw.domain.mrs) | 同左 | 0 |
| edx · PfEdx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEdx.domain.mrs) | 同左 | 0 |
| eneba · PfEneba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEneba.domain.mrs) | 同左 | 0 |
| entermediadb · PfEntermediadb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEntermediadb.domain.mrs) | 同左 | 0 |
| fans66 · PfFans66 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFans66.domain.mrs) | 同左 | 0 |
| fastlane · PfFastlane | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFastlane.domain.mrs) | 同左 | 0 |
| filimo · PfFilimo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFilimo.domain.mrs) | 同左 | 0 |
| flatpak · PfFlatpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFlatpak.domain.mrs) | 同左 | 0 |
| flibusta · PfFlibusta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFlibusta.domain.mrs) | 同左 | 0 |
| flowwow · PfFlowwow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFlowwow.domain.mrs) | 同左 | 0 |
| fontawesome · PfFontawesome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFontawesome.domain.mrs) | 同左 | 0 |
| fonts · PfFonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFonts.domain.mrs) | 同左 | 0 |
| forbes · PfForbes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfForbes.domain.mrs) | 同左 | 0 |
| freebuff · PfFreebuff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFreebuff.domain.mrs) | 同左 | 0 |
| fzdm · PfFzdm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFzdm.domain.mrs) | 同左 | 0 |
| ggsel · PfGgsel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGgsel.domain.mrs) | 同左 | 0 |
| giffgaff · PfGiffgaff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGiffgaff.domain.mrs) | 同左 | 0 |
| gitbook · PfGitbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGitbook.domain.mrs) | 同左 | 0 |
| GitHub1s · PfGithub1s | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGithub1s.domain.mrs) | 同左 | 0 |
| globalvoices · PfGlobalvoices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGlobalvoices.domain.mrs) | 同左 | 0 |
| goodreads · PfGoodreads | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoodreads.domain.mrs) | 同左 | 0 |
| goqsystem · PfGoqsystem | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoqsystem.domain.mrs) | 同左 | 0 |
| grafanalabs · PfGrafanalabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGrafanalabs.domain.mrs) | 同左 | 0 |
| habr · PfHabr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHabr.domain.mrs) | 同左 | 0 |
| haveibeenpwned · PfHaveibeenpwned | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHaveibeenpwned.domain.mrs) | 同左 | 0 |
| heyzo · PfHeyzo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHeyzo.domain.mrs) | 同左 | 0 |
| hitun · PfHitun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHitun.domain.mrs) | 同左 | 0 |
| hkgolden · PfHkgolden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkgolden.domain.mrs) | 同左 | 0 |
| hm · PfHm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHm.domain.mrs) | 同左 | 0 |
| homebrew · PfHomebrew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHomebrew.domain.mrs) | 同左 | 0 |
| homedepot · PfHomedepot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHomedepot.domain.mrs) | 同左 | 0 |
| hongkongpost · PfHongkongpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHongkongpost.domain.mrs) | 同左 | 0 |
| hubblephone · PfHubblephone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHubblephone.domain.mrs) | 同左 | 0 |
| humblebundle · PfHumblebundle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHumblebundle.domain.mrs) | 同左 | 0 |
| illgames · PfIllgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIllgames.domain.mrs) | 同左 | 0 |
| illusion · PfIllusion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIllusion.domain.mrs) | 同左 | 0 |
| imageshack · PfImageshack | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImageshack.domain.mrs) | 同左 | 0 |
| imgix · PfImgix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImgix.domain.mrs) | 同左 | 0 |
| isgd · PfIsgd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIsgd.domain.mrs) | 同左 | 0 |
| itchio · PfItchio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfItchio.domain.mrs) | 同左 | 0 |
| ixsystems · PfIxsystems | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIxsystems.domain.mrs) | 同左 | 0 |
| iyf · PfIyf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIyf.domain.mrs) | 同左 | 0 |
| javcc · PfJavcc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJavcc.domain.mrs) | 同左 | 0 |
| javwide · PfJavwide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJavwide.domain.mrs) | 同左 | 0 |
| johren · PfJohren | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJohren.domain.mrs) | 同左 | 0 |
| keybase · PfKeybase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKeybase.domain.mrs) | 同左 | 0 |
| khanacademy · PfKhanacademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKhanacademy.domain.mrs) | 同左 | 0 |
| kingkonglive · PfKingkonglive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKingkonglive.domain.mrs) | 同左 | 0 |
| kodi · PfKodi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKodi.domain.mrs) | 同左 | 0 |
| konachan · PfKonachan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKonachan.domain.mrs) | 同左 | 0 |
| kraken · PfKraken | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKraken.domain.mrs) | 同左 | 0 |
| kubakuba · PfKubakuba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKubakuba.domain.mrs) | 同左 | 0 |
| kubernetes · PfKubernetes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKubernetes.domain.mrs) | 同左 | 0 |
| kucoin · PfKucoin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKucoin.domain.mrs) | 同左 | 0 |
| lantern · PfLantern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLantern.domain.mrs) | 同左 | 0 |
| lethalhardcore · PfLethalhardcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLethalhardcore.domain.mrs) | 同左 | 0 |
| liberapay · PfLiberapay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLiberapay.domain.mrs) | 同左 | 0 |
| librewolf · PfLibrewolf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLibrewolf.domain.mrs) | 同左 | 0 |
| lihkg · PfLihkg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLihkg.domain.mrs) | 同左 | 0 |
| linguee · PfLinguee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLinguee.domain.mrs) | 同左 | 0 |
| linuxdo · PfLinuxdo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLinuxdo.domain.mrs) | 同左 | 0 |
| lisiku · PfLisiku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLisiku.domain.mrs) | 同左 | 0 |
| livejournal · PfLivejournal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLivejournal.domain.mrs) | 同左 | 0 |
| liveperson · PfLiveperson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLiveperson.domain.mrs) | 同左 | 0 |
| localbitcoins · PfLocalbitcoins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLocalbitcoins.domain.mrs) | 同左 | 0 |
| londonreal · PfLondonreal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLondonreal.domain.mrs) | 同左 | 0 |
| ltn · PfLtn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLtn.domain.mrs) | 同左 | 0 |
| manhuagui · PfManhuagui | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfManhuagui.domain.mrs) | 同左 | 0 |
| manoto · PfManoto | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfManoto.domain.mrs) | 同左 | 0 |
| manus · PfManus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfManus.domain.mrs) | 同左 | 0 |
| mapbox · PfMapbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMapbox.domain.mrs) | 同左 | 0 |
| mediascope-ru · PfMediascopeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMediascopeRu.domain.mrs) | 同左 | 0 |
| medium · PfMedium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMedium.domain.mrs) | 同左 | 0 |
| meduza · PfMeduza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMeduza.domain.mrs) | 同左 | 0 |
| mobile01 · PfMobile01 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMobile01.domain.mrs) | 同左 | 0 |
| mongodb · PfMongodb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMongodb.domain.mrs) | 同左 | 0 |
| morisawa · PfMorisawa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMorisawa.domain.mrs) | 同左 | 0 |
| mosmetro · PfMosmetro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMosmetro.domain.mrs) | 同左 | 0 |
| moxing · PfMoxing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMoxing.domain.mrs) | 同左 | 0 |
| msi · PfMsi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMsi.domain.mrs) | 同左 | 0 |
| mubi · PfMubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMubi.domain.mrs) | 同左 | 0 |
| musixmatch · PfMusixmatch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMusixmatch.domain.mrs) | 同左 | 0 |
| mydirtyhobby · PfMydirtyhobby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMydirtyhobby.domain.mrs) | 同左 | 0 |
| myfonts · PfMyfonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMyfonts.domain.mrs) | 同左 | 0 |
| myoffice-ru · PfMyofficeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMyofficeRu.domain.mrs) | 同左 | 0 |
| myradio · PfMyradio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMyradio.domain.mrs) | 同左 | 0 |
| neowin · PfNeowin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNeowin.domain.mrs) | 同左 | 0 |
| newegg · PfNewegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNewegg.domain.mrs) | 同左 | 0 |
| newgrounds · PfNewgrounds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNewgrounds.domain.mrs) | 同左 | 0 |
| nexo · PfNexo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNexo.domain.mrs) | 同左 | 0 |
| nexusmods · PfNexusmods | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNexusmods.domain.mrs) | 同左 | 0 |
| nginx · PfNginx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNginx.domain.mrs) | 同左 | 0 |
| nikkan-gendai · PfNikkanGendai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNikkanGendai.domain.mrs) | 同左 | 0 |
| nist · PfNist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNist.domain.mrs) | 同左 | 0 |
| nordstrom · PfNordstrom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNordstrom.domain.mrs) | 同左 | 0 |
| nordvpn · PfNordvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNordvpn.domain.mrs) | 同左 | 0 |
| nutaku · PfNutaku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNutaku.domain.mrs) | 同左 | 0 |
| nyaa · PfNyaa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNyaa.domain.mrs) | 同左 | 0 |
| okaapps · PfOkaapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOkaapps.domain.mrs) | 同左 | 0 |
| op · PfOp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOp.domain.mrs) | 同左 | 0 |
| openrec · PfOpenrec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenrec.domain.mrs) | 同左 | 0 |
| openweather · PfOpenweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenweather.domain.mrs) | 同左 | 0 |
| openwrt · PfOpenwrt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenwrt.domain.mrs) | 同左 | 0 |
| organicmaps · PfOrganicmaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOrganicmaps.domain.mrs) | 同左 | 0 |
| oskelly · PfOskelly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOskelly.domain.mrs) | 同左 | 0 |
| pagecdn · PfPagecdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPagecdn.domain.mrs) | 同左 | 0 |
| pandanet · PfPandanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPandanet.domain.mrs) | 同左 | 0 |
| paofuyun · PfPaofuyun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPaofuyun.domain.mrs) | 同左 | 0 |
| pawchive · PfPawchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPawchive.domain.mrs) | 同左 | 0 |
| osu · PfOsu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOsu.domain.mrs) | 同左 | 0 |
| peppy · PfPeppy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPeppy.domain.mrs) | 同左 | 0 |
| pinggy · PfPinggy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPinggy.domain.mrs) | 同左 | 0 |
| pingsx · PfPingsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPingsx.domain.mrs) | 同左 | 0 |
| pinkcore · PfPinkcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPinkcore.domain.mrs) | 同左 | 0 |
| playcover · PfPlaycover | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPlaycover.domain.mrs) | 同左 | 0 |
| plutotv · PfPlutotv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPlutotv.domain.mrs) | 同左 | 0 |
| pocketcasts · PfPocketcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPocketcasts.domain.mrs) | 同左 | 0 |
| poe · PfPoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPoe.domain.mrs) | 同左 | 0 |
| polocloud · PfPolocloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPolocloud.domain.mrs) | 同左 | 0 |
| polymer · PfPolymer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPolymer.domain.mrs) | 同左 | 0 |
| pornpros · PfPornpros | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPornpros.domain.mrs) | 同左 | 0 |
| postimages · PfPostimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPostimages.domain.mrs) | 同左 | 0 |
| projectsekai · PfProjectsekai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfProjectsekai.domain.mrs) | 同左 | 0 |
| proquest · PfProquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfProquest.domain.mrs) | 同左 | 0 |
| pubmatic · PfPubmatic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPubmatic.domain.mrs) | 同左 | 0 |
| qt · PfQt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQt.domain.mrs) | 同左 | 0 |
| reabble · PfReabble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfReabble.domain.mrs) | 同左 | 0 |
| realitykings · PfRealitykings | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRealitykings.domain.mrs) | 同左 | 0 |
| realtype · PfRealtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRealtype.domain.mrs) | 同左 | 0 |
| rebrandly · PfRebrandly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRebrandly.domain.mrs) | 同左 | 0 |
| redhat · PfRedhat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRedhat.domain.mrs) | 同左 | 0 |
| redis · PfRedis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRedis.domain.mrs) | 同左 | 0 |
| rthk · PfRthk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRthk.domain.mrs) | 同左 | 0 |
| ruby · PfRuby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRuby.domain.mrs) | 同左 | 0 |
| ruleoflaw · PfRuleoflaw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRuleoflaw.domain.mrs) | 同左 | 0 |
| rumble · PfRumble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRumble.domain.mrs) | 同左 | 0 |
| ruten · PfRuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRuten.domain.mrs) | 同左 | 0 |
| safepal · PfSafepal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSafepal.domain.mrs) | 同左 | 0 |
| scala · PfScala | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfScala.domain.mrs) | 同左 | 0 |
| sciencedirect · PfSciencedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSciencedirect.domain.mrs) | 同左 | 0 |
| scmp · PfScmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfScmp.domain.mrs) | 同左 | 0 |
| sehuatang · PfSehuatang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSehuatang.domain.mrs) | 同左 | 0 |
| servicepipe · PfServicepipe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfServicepipe.domain.mrs) | 同左 | 0 |
| setn · PfSetn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSetn.domain.mrs) | 同左 | 0 |
| shadowsockscom · PfShadowsockscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfShadowsockscom.domain.mrs) | 同左 | 0 |
| shireyishunjian · PfShireyishunjian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfShireyishunjian.domain.mrs) | 同左 | 0 |
| showtimeanytime · PfShowtimeanytime | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfShowtimeanytime.domain.mrs) | 同左 | 0 |
| skyeng · PfSkyeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSkyeng.domain.mrs) | 同左 | 0 |
| smtiaojiaoshi · PfSmtiaojiaoshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSmtiaojiaoshi.domain.mrs) | 同左 | 0 |
| snapcraft · PfSnapcraft | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSnapcraft.domain.mrs) | 同左 | 0 |
| softether · PfSoftether | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSoftether.domain.mrs) | 同左 | 0 |
| sokolov · PfSokolov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSokolov.domain.mrs) | 同左 | 0 |
| sourcehut · PfSourcehut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSourcehut.domain.mrs) | 同左 | 0 |
| soyjakparty · PfSoyjakparty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSoyjakparty.domain.mrs) | 同左 | 0 |
| spaceship · PfSpaceship | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpaceship.domain.mrs) | 同左 | 0 |
| spacex · PfSpacex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpacex.domain.mrs) | 同左 | 0 |
| spiceworks · PfSpiceworks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpiceworks.domain.mrs) | 同左 | 0 |
| squirrelvpn · PfSquirrelvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSquirrelvpn.domain.mrs) | 同左 | 0 |
| sslcom · PfSslcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSslcom.domain.mrs) | 同左 | 0 |
| st · PfSt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSt.domain.mrs) | 同左 | 0 |
| stackpath · PfStackpath | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStackpath.domain.mrs) | 同左 | 0 |
| startpage · PfStartpage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStartpage.domain.mrs) | 同左 | 0 |
| streamable · PfStreamable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStreamable.domain.mrs) | 同左 | 0 |
| subscene · PfSubscene | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSubscene.domain.mrs) | 同左 | 0 |
| suno · PfSuno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSuno.domain.mrs) | 同左 | 0 |
| surflite · PfSurflite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSurflite.domain.mrs) | 同左 | 0 |
| suruga-ya · PfSurugaYa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSurugaYa.domain.mrs) | 同左 | 0 |
| symantec · PfSymantec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSymantec.domain.mrs) | 同左 | 0 |
| techpowerup · PfTechpowerup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTechpowerup.domain.mrs) | 同左 | 0 |
| ted · PfTed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTed.domain.mrs) | 同左 | 0 |
| theinitium · PfTheinitium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTheinitium.domain.mrs) | 同左 | 0 |
| Threads · PfThreads | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfThreads.domain.mrs) | 同左 | 0 |
| tokyo-sports · PfTokyoSports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTokyoSports.domain.mrs) | 同左 | 0 |
| translatewiki · PfTranslatewiki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTranslatewiki.domain.mrs) | 同左 | 0 |
| trello · PfTrello | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTrello.domain.mrs) | 同左 | 0 |
| tube8 · PfTube8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTube8.domain.mrs) | 同左 | 0 |
| typekit · PfTypekit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTypekit.domain.mrs) | 同左 | 0 |
| udemy · PfUdemy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUdemy.domain.mrs) | 同左 | 0 |
| usersdrive · PfUsersdrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUsersdrive.domain.mrs) | 同左 | 0 |
| v8 · PfV8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfV8.domain.mrs) | 同左 | 0 |
| volmoe · PfVolmoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVolmoe.domain.mrs) | 同左 | 0 |
| wallhaven · PfWallhaven | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWallhaven.domain.mrs) | 同左 | 0 |
| watchout · PfWatchout | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWatchout.domain.mrs) | 同左 | 0 |
| whoosh · PfWhoosh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWhoosh.domain.mrs) | 同左 | 0 |
| wikidot · PfWikidot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWikidot.domain.mrs) | 同左 | 0 |
| wise · PfWise | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWise.domain.mrs) | 同左 | 0 |
| wwe · PfWwe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWwe.domain.mrs) | 同左 | 0 |
| wynd · PfWynd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWynd.domain.mrs) | 同左 | 0 |
| yadro · PfYadro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYadro.domain.mrs) | 同左 | 0 |
| ycombinator · PfYcombinator | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYcombinator.domain.mrs) | 同左 | 0 |
| youjizz · PfYoujizz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYoujizz.domain.mrs) | 同左 | 0 |
| z3x-team · PfZ3xTeam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZ3xTeam.domain.mrs) | 同左 | 0 |
| zeplin · PfZeplin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZeplin.domain.mrs) | 同左 | 0 |
| 4chan · Pf4chan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf4chan.domain.mrs) | 同左 | 0 |
| 5ch · Pf5ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf5ch.domain.mrs) | 同左 | 0 |
| acer · PfAcer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAcer.domain.mrs) | 同左 | 0 |
| addthis · PfAddthis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAddthis.domain.mrs) | 同左 | 0 |
| aerogard · PfAerogard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAerogard.domain.mrs) | 同左 | 0 |
| amazontrust · PfAmazontrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAmazontrust.domain.mrs) | 同左 | 0 |
| aparat · PfAparat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAparat.domain.mrs) | 同左 | 0 |
| asobo · PfAsobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAsobo.domain.mrs) | 同左 | 0 |
| aviasales · PfAviasales | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAviasales.domain.mrs) | 同左 | 0 |
| avmoo · PfAvmoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAvmoo.domain.mrs) | 同左 | 0 |
| bamtech · PfBamtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBamtech.domain.mrs) | 同左 | 0 |
| bangumi · PfBangumi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBangumi.domain.mrs) | 同左 | 0 |
| bestchange · PfBestchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBestchange.domain.mrs) | 同左 | 0 |
| bitly · PfBitly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBitly.domain.mrs) | 同左 | 0 |
| bitsquare · PfBitsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBitsquare.domain.mrs) | 同左 | 0 |
| blender · PfBlender | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBlender.domain.mrs) | 同左 | 0 |
| bluearchive · PfBluearchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBluearchive.domain.mrs) | 同左 | 0 |
| bluesky · PfBluesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBluesky.domain.mrs) | 同左 | 0 |
| booking · PfBooking | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBooking.domain.mrs) | 同左 | 0 |
| cavporn · PfCavporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCavporn.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCavporn.residual.list) | 同左 | 0 |
| cdek · PfCdek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCdek.domain.mrs) | 同左 | 0 |
| certum · PfCertum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCertum.domain.mrs) | 同左 | 0 |
| ck101 · PfCk101 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCk101.domain.mrs) | 同左 | 0 |
| clearasil · PfClearasil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfClearasil.domain.mrs) | 同左 | 0 |
| clearbit · PfClearbit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfClearbit.domain.mrs) | 同左 | 0 |
| clips4sale · PfClips4sale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfClips4sale.domain.mrs) | 同左 | 0 |
| clubhouse · PfClubhouse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfClubhouse.domain.mrs) | 同左 | 0 |
| cnbc · PfCnbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCnbc.domain.mrs) | 同左 | 0 |
| cnbeta · PfCnbeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCnbeta.domain.mrs) | 同左 | 0 |
| coinone · PfCoinone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCoinone.domain.mrs) | 同左 | 0 |
| coomer · PfCoomer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCoomer.domain.mrs) | 同左 | 0 |
| costco · PfCostco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCostco.domain.mrs) | 同左 | 0 |
| dailymotion · PfDailymotion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDailymotion.domain.mrs) | 同左 | 0 |
| dart · PfDart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDart.domain.mrs) | 同左 | 0 |
| debian · PfDebian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDebian.domain.mrs) | 同左 | 0 |
| deviantart · PfDeviantart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDeviantart.domain.mrs) | 同左 | 0 |
| discourse · PfDiscourse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDiscourse.domain.mrs) | 同左 | 0 |
| discoveryplus · PfDiscoveryplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDiscoveryplus.domain.mrs) | 同左 | 0 |
| divar · PfDivar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDivar.domain.mrs) | 同左 | 0 |
| dmm-porn · PfDmmPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDmmPorn.domain.mrs) | 同左 | 0 |
| dslreports · PfDslreports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDslreports.domain.mrs) | 同左 | 0 |
| dsn-host · PfDsnHost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDsnHost.domain.mrs) | 同左 | 0 |
| eduhk · PfEduhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEduhk.domain.mrs) | 同左 | 0 |
| elevenlabs · PfElevenlabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfElevenlabs.domain.mrs) | 同左 | 0 |
| embedly · PfEmbedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEmbedly.domain.mrs) | 同左 | 0 |
| escapefromtarkov · PfEscapefromtarkov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEscapefromtarkov.domain.mrs) | 同左 | 0 |
| esri · PfEsri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEsri.domain.mrs) | 同左 | 0 |
| faceit · PfFaceit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFaceit.domain.mrs) | 同左 | 0 |
| fflogs · PfFflogs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFflogs.domain.mrs) | 同左 | 0 |
| fibank · PfFibank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFibank.domain.mrs) | 同左 | 0 |
| flutter · PfFlutter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFlutter.domain.mrs) | 同左 | 0 |
| flyio · PfFlyio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFlyio.domain.mrs) | 同左 | 0 |
| formula1 · PfFormula1 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFormula1.domain.mrs) | 同左 | 0 |
| ftv · PfFtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFtv.domain.mrs) | 同左 | 0 |
| funpay · PfFunpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFunpay.domain.mrs) | 同左 | 0 |
| gamesplanet · PfGamesplanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGamesplanet.domain.mrs) | 同左 | 0 |
| haskell · PfHaskell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHaskell.domain.mrs) | 同左 | 0 |
| hcaptcha · PfHcaptcha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHcaptcha.domain.mrs) | 同左 | 0 |
| hkbu · PfHkbu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkbu.domain.mrs) | 同左 | 0 |
| hkedcity · PfHkedcity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkedcity.domain.mrs) | 同左 | 0 |
| Hugging Face · PfHuggingface | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHuggingface.domain.mrs) | 同左 | 0 |
| icloudprivaterelay · PfIcloudprivaterelay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIcloudprivaterelay.domain.mrs) | 同左 | 0 |
| ideco-ru · PfIdecoRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIdecoRu.domain.mrs) | 同左 | 0 |
| identrust · PfIdentrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIdentrust.domain.mrs) | 同左 | 0 |
| imagecurl · PfImagecurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImagecurl.domain.mrs) | 同左 | 0 |
| imgbb · PfImgbb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImgbb.domain.mrs) | 同左 | 0 |
| imgur · PfImgur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImgur.domain.mrs) | 同左 | 0 |
| infowars · PfInfowars | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfInfowars.domain.mrs) | 同左 | 0 |
| inshot · PfInshot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfInshot.domain.mrs) | 同左 | 0 |
| internet-archive · PfInternetArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfInternetArchive.domain.mrs) | 同左 | 0 |
| jable · PfJable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJable.domain.mrs) | 同左 | 0 |
| java · PfJava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJava.domain.mrs) | 同左 | 0 |
| javbus · PfJavbus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJavbus.domain.mrs) | 同左 | 0 |
| jetbrains-ai · PfJetbrainsAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJetbrainsAi.domain.mrs) | 同左 | 0 |
| jquery · PfJquery | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJquery.domain.mrs) | 同左 | 0 |
| jsdelivr · PfJsdelivr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJsdelivr.domain.mrs) | 同左 | 0 |
| justav · PfJustav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJustav.domain.mrs) | 同左 | 0 |
| kemono · PfKemono | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKemono.domain.mrs) | 同左 | 0 |
| kktv · PfKktv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKktv.domain.mrs) | 同左 | 0 |
| lastpass · PfLastpass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLastpass.domain.mrs) | 同左 | 0 |
| letsencrypt · PfLetsencrypt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLetsencrypt.domain.mrs) | 同左 | 0 |
| lighter · PfLighter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLighter.domain.mrs) | 同左 | 0 |
| localizejs · PfLocalizejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLocalizejs.domain.mrs) | 同左 | 0 |
| louisvuitton · PfLouisvuitton | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLouisvuitton.domain.mrs) | 同左 | 0 |
| mixi · PfMixi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMixi.domain.mrs) | 同左 | 0 |
| mvideo · PfMvideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMvideo.domain.mrs) | 同左 | 0 |
| n26 · PfN26 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfN26.domain.mrs) | 同左 | 0 |
| n3ro · PfN3ro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfN3ro.domain.mrs) | 同左 | 0 |
| netflav · PfNetflav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNetflav.domain.mrs) | 同左 | 0 |
| nexitally · PfNexitally | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNexitally.domain.mrs) | 同左 | 0 |
| nicegram · PfNicegram | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNicegram.domain.mrs) | 同左 | 0 |
| npmjs · PfNpmjs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNpmjs.domain.mrs) | 同左 | 0 |
| nypost · PfNypost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNypost.domain.mrs) | 同左 | 0 |
| ogury · PfOgury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOgury.domain.mrs) | 同左 | 0 |
| playboy · PfPlayboy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPlayboy.domain.mrs) | 同左 | 0 |
| positive-technologies · PfPositiveTechnologies | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPositiveTechnologies.domain.mrs) | 同左 | 0 |
| ptt · PfPtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPtt.domain.mrs) | 同左 | 0 |
| pugpig · PfPugpig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPugpig.domain.mrs) | 同左 | 0 |
| quip · PfQuip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQuip.domain.mrs) | 同左 | 0 |
| radiko · PfRadiko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRadiko.domain.mrs) | 同左 | 0 |
| scaleflex · PfScaleflex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfScaleflex.domain.mrs) | 同左 | 0 |
| scenesource · PfScenesource | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfScenesource.domain.mrs) | 同左 | 0 |
| scp · PfScp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfScp.domain.mrs) | 同左 | 0 |
| secom · PfSecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSecom.domain.mrs) | 同左 | 0 |
| slideshare · PfSlideshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSlideshare.domain.mrs) | 同左 | 0 |
| soundcloud · PfSoundcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSoundcloud.domain.mrs) | 同左 | 0 |
| spankbang · PfSpankbang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpankbang.domain.mrs) | 同左 | 0 |
| ssrcloud · PfSsrcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSsrcloud.domain.mrs) | 同左 | 0 |
| steaminventoryhelper · PfSteaminventoryhelper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteaminventoryhelper.domain.mrs) | 同左 | 0 |
| straitsx · PfStraitsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStraitsx.domain.mrs) | 同左 | 0 |
| strikingly · PfStrikingly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStrikingly.domain.mrs) | 同左 | 0 |
| swag · PfSwag | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSwag.domain.mrs) | 同左 | 0 |
| t2-ru · PfT2Ru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfT2Ru.domain.mrs) | 同左 | 0 |
| tailscale · PfTailscale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTailscale.domain.mrs) | 同左 | 0 |
| target · PfTarget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTarget.domain.mrs) | 同左 | 0 |
| teamspeak · PfTeamspeak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTeamspeak.domain.mrs) | 同左 | 0 |
| telekom · PfTelekom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTelekom.domain.mrs) | 同左 | 0 |
| termux · PfTermux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTermux.domain.mrs) | 同左 | 0 |
| thetype · PfThetype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfThetype.domain.mrs) | 同左 | 0 |
| tidal · PfTidal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTidal.domain.mrs) | 同左 | 0 |
| tokyo-toshokan · PfTokyoToshokan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTokyoToshokan.domain.mrs) | 同左 | 0 |
| tonec · PfTonec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTonec.domain.mrs) | 同左 | 0 |
| tor · PfTor | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTor.domain.mrs) | 同左 | 0 |
| trackernetwork · PfTrackernetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTrackernetwork.domain.mrs) | 同左 | 0 |
| truyen-hentai · PfTruyenHentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTruyenHentai.domain.mrs) | 同左 | 0 |
| twilio · PfTwilio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTwilio.domain.mrs) | 同左 | 0 |
| uber · PfUber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUber.domain.mrs) | 同左 | 0 |
| v2ex · PfV2ex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfV2ex.domain.mrs) | 同左 | 0 |
| v2ray · PfV2ray | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfV2ray.domain.mrs) | 同左 | 0 |
| vpngate · PfVpngate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVpngate.domain.mrs) | 同左 | 0 |
| vrcdn · PfVrcdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVrcdn.domain.mrs) | 同左 | 0 |
| vrchat · PfVrchat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVrchat.domain.mrs) | 同左 | 0 |
| winline · PfWinline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWinline.domain.mrs) | 同左 | 0 |
| wistia · PfWistia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWistia.domain.mrs) | 同左 | 0 |
| youmind · PfYoumind | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYoumind.domain.mrs) | 同左 | 0 |
| zaobao · PfZaobao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZaobao.domain.mrs) | 同左 | 0 |
| Zoom · PfZoom | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZoom.domain.mrs) | 同左 | 0 |
| zynga · PfZynga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZynga.domain.mrs) | 同左 | 0 |
| 2ch · Pf2ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf2ch.domain.mrs) | 同左 | 0 |
| 54647 · Pf54647 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf54647.domain.mrs) | 同左 | 0 |
| abc · PfAbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAbc.domain.mrs) | 同左 | 0 |
| adjust · PfAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdjust.domain.mrs) | 同左 | 0 |
| anaconda · PfAnaconda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAnaconda.domain.mrs) | 同左 | 0 |
| Android · PfAndroid | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAndroid.domain.mrs) | 同左 | 0 |
| apple-podcasts · PfApplePodcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfApplePodcasts.domain.mrs) | 同左 | 0 |
| archiveofourown · PfArchiveofourown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfArchiveofourown.domain.mrs) | 同左 | 0 |
| arphic · PfArphic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfArphic.domain.mrs) | 同左 | 0 |
| asus · PfAsus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAsus.domain.mrs) | 同左 | 0 |
| barrons · PfBarrons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBarrons.domain.mrs) | 同左 | 0 |
| bilibili2 · PfBilibili2 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBilibili2.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBilibili2.residual.list) | 同左 | 0 |
| boboporn · PfBoboporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBoboporn.domain.mrs) | 同左 | 0 |
| bttzyw · PfBttzyw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBttzyw.domain.mrs) | 同左 | 0 |
| cityu-hk · PfCityuHk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCityuHk.domain.mrs) | 同左 | 0 |
| cloudcone · PfCloudcone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCloudcone.domain.mrs) | 同左 | 0 |
| collabora · PfCollabora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCollabora.domain.mrs) | 同左 | 0 |
| comfy · PfComfy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfComfy.domain.mrs) | 同左 | 0 |
| coursera · PfCoursera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCoursera.domain.mrs) | 同左 | 0 |
| creativecommons · PfCreativecommons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCreativecommons.domain.mrs) | 同左 | 0 |
| dcard · PfDcard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDcard.domain.mrs) | 同左 | 0 |
| disqus · PfDisqus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDisqus.domain.mrs) | 同左 | 0 |
| dlercloud · PfDlercloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDlercloud.domain.mrs) | 同左 | 0 |
| dowjones · PfDowjones | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDowjones.domain.mrs) | 同左 | 0 |
| dzen · PfDzen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDzen.domain.mrs) | 同左 | 0 |
| economist · PfEconomist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEconomist.domain.mrs) | 同左 | 0 |
| embark · PfEmbark | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEmbark.domain.mrs) | 同左 | 0 |
| emojipedia · PfEmojipedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEmojipedia.domain.mrs) | 同左 | 0 |
| envato · PfEnvato | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEnvato.domain.mrs) | 同左 | 0 |
| ethereum · PfEthereum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEthereum.domain.mrs) | 同左 | 0 |
| f-droid · PfFDroid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFDroid.domain.mrs) | 同左 | 0 |
| fonbet · PfFonbet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFonbet.domain.mrs) | 同左 | 0 |
| fontshop · PfFontshop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFontshop.domain.mrs) | 同左 | 0 |
| gimy · PfGimy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGimy.domain.mrs) | 同左 | 0 |
| hentaivn · PfHentaivn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHentaivn.domain.mrs) | 同左 | 0 |
| hku · PfHku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHku.domain.mrs) | 同左 | 0 |
| hkust · PfHkust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkust.domain.mrs) | 同左 | 0 |
| imperialcollege · PfImperialcollege | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImperialcollege.domain.mrs) | 同左 | 0 |
| intercom · PfIntercom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIntercom.domain.mrs) | 同左 | 0 |
| japonx · PfJaponx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJaponx.domain.mrs) | 同左 | 0 |
| jfrog · PfJfrog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJfrog.domain.mrs) | 同左 | 0 |
| justmysocks · PfJustmysocks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJustmysocks.domain.mrs) | 同左 | 0 |
| kaggle · PfKaggle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKaggle.domain.mrs) | 同左 | 0 |
| lastfm · PfLastfm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLastfm.domain.mrs) | 同左 | 0 |
| ligastavok · PfLigastavok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLigastavok.domain.mrs) | 同左 | 0 |
| madshi · PfMadshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMadshi.domain.mrs) | 同左 | 0 |
| magnit · PfMagnit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMagnit.domain.mrs) | 同左 | 0 |
| mailcom · PfMailcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMailcom.domain.mrs) | 同左 | 0 |
| matters · PfMatters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMatters.domain.mrs) | 同左 | 0 |
| Messenger · PfMessenger | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMessenger.domain.mrs) | 同左 | 0 |
| mikrotik · PfMikrotik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMikrotik.domain.mrs) | 同左 | 0 |
| mit · PfMit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMit.domain.mrs) | 同左 | 0 |
| momo · PfMomo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMomo.domain.mrs) | 同左 | 0 |
| nationalgeographic · PfNationalgeographic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNationalgeographic.domain.mrs) | 同左 | 0 |
| newsmax · PfNewsmax | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNewsmax.domain.mrs) | 同左 | 0 |
| nhk · PfNhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNhk.domain.mrs) | 同左 | 0 |
| nic-ru · PfNicRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNicRu.domain.mrs) | 同左 | 0 |
| nudevista · PfNudevista | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNudevista.domain.mrs) | 同左 | 0 |
| okko · PfOkko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOkko.domain.mrs) | 同左 | 0 |
| onekey · PfOnekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOnekey.domain.mrs) | 同左 | 0 |
| opensourceinsights · PfOpensourceinsights | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpensourceinsights.domain.mrs) | 同左 | 0 |
| openspeedtest · PfOpenspeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenspeedtest.domain.mrs) | 同左 | 0 |
| patreon · PfPatreon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPatreon.domain.mrs) | 同左 | 0 |
| piratebay · PfPiratebay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPiratebay.domain.mrs) | 同左 | 0 |
| plex · PfPlex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPlex.domain.mrs) | 同左 | 0 |
| projectmoon · PfProjectmoon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfProjectmoon.domain.mrs) | 同左 | 0 |
| projectpoi · PfProjectpoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfProjectpoi.domain.mrs) | 同左 | 0 |
| pubg · PfPubg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPubg.domain.mrs) | 同左 | 0 |
| purikonejp · PfPurikonejp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPurikonejp.domain.mrs) | 同左 | 0 |
| qwant · PfQwant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQwant.domain.mrs) | 同左 | 0 |
| readthedocs · PfReadthedocs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfReadthedocs.domain.mrs) | 同左 | 0 |
| regru · PfRegru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRegru.domain.mrs) | 同左 | 0 |
| reuters · PfReuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfReuters.domain.mrs) | 同左 | 0 |
| rust · PfRust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRust.domain.mrs) | 同左 | 0 |
| rutube · PfRutube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRutube.domain.mrs) | 同左 | 0 |
| segment · PfSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSegment.domain.mrs) | 同左 | 0 |
| sentry · PfSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSentry.domain.mrs) | 同左 | 0 |
| snk · PfSnk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSnk.domain.mrs) | 同左 | 0 |
| sourceforge · PfSourceforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSourceforge.domain.mrs) | 同左 | 0 |
| standardchartered · PfStandardchartered | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStandardchartered.domain.mrs) | 同左 | 0 |
| supersonic · PfSupersonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSupersonic.domain.mrs) | 同左 | 0 |
| swift · PfSwift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSwift.domain.mrs) | 同左 | 0 |
| taylorfrancis · PfTaylorfrancis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTaylorfrancis.domain.mrs) | 同左 | 0 |
| tex · PfTex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTex.domain.mrs) | 同左 | 0 |
| tmdb · PfTmdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTmdb.domain.mrs) | 同左 | 0 |
| tubi · PfTubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTubi.domain.mrs) | 同左 | 0 |
| ubuntu · PfUbuntu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUbuntu.domain.mrs) | 同左 | 0 |
| udn · PfUdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUdn.domain.mrs) | 同左 | 0 |
| unext · PfUnext | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUnext.domain.mrs) | 同左 | 0 |
| uoliv · PfUoliv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUoliv.domain.mrs) | 同左 | 0 |
| webflow · PfWebflow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWebflow.domain.mrs) | 同左 | 0 |
| windsurf · PfWindsurf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWindsurf.domain.mrs) | 同左 | 0 |
| wisekey · PfWisekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWisekey.domain.mrs) | 同左 | 0 |
| xda · PfXda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXda.domain.mrs) | 同左 | 0 |
| zb · PfZb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZb.domain.mrs) | 同左 | 0 |
| amc · PfAmc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAmc.domain.mrs) | 同左 | 0 |
| apple-intelligence · PfAppleIntelligence | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAppleIntelligence.domain.mrs) | 同左 | 0 |
| attwatchtv · PfAttwatchtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAttwatchtv.domain.mrs) | 同左 | 0 |
| autoru · PfAutoru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAutoru.domain.mrs) | 同左 | 0 |
| avito · PfAvito | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAvito.domain.mrs) | 同左 | 0 |
| awempire · PfAwempire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAwempire.domain.mrs) | 同左 | 0 |
| bahamut · PfBahamut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBahamut.domain.mrs) | 同左 | 0 |
| bitwarden · PfBitwarden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBitwarden.domain.mrs) | 同左 | 0 |
| bongacams · PfBongacams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBongacams.domain.mrs) | 同左 | 0 |
| borneoschematics · PfBorneoschematics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBorneoschematics.domain.mrs) | 同左 | 0 |
| boylove · PfBoylove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBoylove.domain.mrs) | 同左 | 0 |
| brazzers · PfBrazzers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBrazzers.domain.mrs) | 同左 | 0 |
| buypass · PfBuypass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBuypass.domain.mrs) | 同左 | 0 |
| cabletv · PfCabletv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCabletv.domain.mrs) | 同左 | 0 |
| chatwhores · PfChatwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfChatwhores.domain.mrs) | 同左 | 0 |
| clarivate · PfClarivate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfClarivate.domain.mrs) | 同左 | 0 |
| cnet · PfCnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCnet.domain.mrs) | 同左 | 0 |
| corel · PfCorel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCorel.domain.mrs) | 同左 | 0 |
| Cursor · PfCursor | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCursor.domain.mrs) | 同左 | 0 |
| duolingo · PfDuolingo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDuolingo.domain.mrs) | 同左 | 0 |
| dyna · PfDyna | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDyna.domain.mrs) | 同左 | 0 |
| fansta · PfFansta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFansta.domain.mrs) | 同左 | 0 |
| flickr · PfFlickr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFlickr.domain.mrs) | 同左 | 0 |
| forza · PfForza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfForza.domain.mrs) | 同左 | 0 |
| framer · PfFramer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFramer.domain.mrs) | 同左 | 0 |
| gannett · PfGannett | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGannett.domain.mrs) | 同左 | 0 |
| GitLab · PfGitlab | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGitlab.domain.mrs) | 同左 | 0 |
| godaddy · PfGodaddy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGodaddy.domain.mrs) | 同左 | 0 |
| hinet-eca · PfHinetEca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHinetEca.domain.mrs) | 同左 | 0 |
| imdb · PfImdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfImdb.domain.mrs) | 同左 | 0 |
| javdb · PfJavdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJavdb.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJavdb.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfJavdb.domain.mrs) | 0 |
| jkf · PfJkf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJkf.domain.mrs) | 同左 | 0 |
| kinopoisk · PfKinopoisk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKinopoisk.domain.mrs) | 同左 | 0 |
| kkbox · PfKkbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKkbox.domain.mrs) | 同左 | 0 |
| kodik · PfKodik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKodik.domain.mrs) | 同左 | 0 |
| launchpad · PfLaunchpad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLaunchpad.domain.mrs) | 同左 | 0 |
| metart · PfMetart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMetart.domain.mrs) | 同左 | 0 |
| mxroute · PfMxroute | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMxroute.domain.mrs) | 同左 | 0 |
| netcraze · PfNetcraze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNetcraze.domain.mrs) | 同左 | 0 |
| oan · PfOan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOan.domain.mrs) | 同左 | 0 |
| openx · PfOpenx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenx.domain.mrs) | 同左 | 0 |
| panasonic · PfPanasonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPanasonic.domain.mrs) | 同左 | 0 |
| perl · PfPerl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPerl.domain.mrs) | 同左 | 0 |
| Perplexity · PfPerplexity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPerplexity.domain.mrs) | 同左 | 0 |
| PlayStation · PfPlaystation | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPlaystation.domain.mrs) | 同左 | 0 |
| polyu · PfPolyu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPolyu.domain.mrs) | 同左 | 0 |
| redotpay · PfRedotpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRedotpay.domain.mrs) | 同左 | 0 |
| redtube · PfRedtube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRedtube.domain.mrs) | 同左 | 0 |
| remnawave · PfRemnawave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRemnawave.domain.mrs) | 同左 | 0 |
| sling · PfSling | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSling.domain.mrs) | 同左 | 0 |
| springer · PfSpringer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpringer.domain.mrs) | 同左 | 0 |
| symantec-pki · PfSymantecPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSymantecPki.domain.mrs) | 同左 | 0 |
| teamviewer · PfTeamviewer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTeamviewer.domain.mrs) | 同左 | 0 |
| tver · PfTver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTver.domain.mrs) | 同左 | 0 |
| wink · PfWink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWink.domain.mrs) | 同左 | 0 |
| xAI · Grok · PfXai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXai.domain.mrs) | 同左 | 0 |
| xnxx · PfXnxx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXnxx.domain.mrs) | 同左 | 0 |
| xvideos · PfXvideos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXvideos.domain.mrs) | 同左 | 0 |
| zhimeishe · PfZhimeishe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZhimeishe.domain.mrs) | 同左 | 0 |
| 2kgames · Pf2kgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf2kgames.domain.mrs) | 同左 | 0 |
| amd · PfAmd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAmd.domain.mrs) | 同左 | 0 |
| amp · PfAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAmp.domain.mrs) | 同左 | 0 |
| apkpure · PfApkpure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfApkpure.domain.mrs) | 同左 | 0 |
| archlinux · PfArchlinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfArchlinux.domain.mrs) | 同左 | 0 |
| bethesda · PfBethesda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBethesda.domain.mrs) | 同左 | 0 |
| braveux · PfBraveux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBraveux.domain.mrs) | 同左 | 0 |
| cambridge · PfCambridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCambridge.domain.mrs) | 同左 | 0 |
| canva · PfCanva | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCanva.domain.mrs) | 同左 | 0 |
| cygames · PfCygames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCygames.domain.mrs) | 同左 | 0 |
| digitalocean · PfDigitalocean | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDigitalocean.domain.mrs) | 同左 | 0 |
| Docker · PfDocker | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDocker.domain.mrs) | 同左 | 0 |
| fedora · PfFedora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFedora.domain.mrs) | 同左 | 0 |
| ficbook · PfFicbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFicbook.domain.mrs) | 同左 | 0 |
| gemfury · PfGemfury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGemfury.domain.mrs) | 同左 | 0 |
| hentaichen · PfHentaichen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHentaichen.domain.mrs) | 同左 | 0 |
| hinet · PfHinet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHinet.domain.mrs) | 同左 | 0 |
| hkbn · PfHkbn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkbn.domain.mrs) | 同左 | 0 |
| hotstar · PfHotstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHotstar.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHotstar.residual.list) | 同左 | 0 |
| icable · PfIcable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIcable.domain.mrs) | 同左 | 0 |
| jwplayer · PfJwplayer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJwplayer.domain.mrs) | 同左 | 0 |
| lumion · PfLumion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLumion.domain.mrs) | 同左 | 0 |
| meadjohnson · PfMeadjohnson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMeadjohnson.domain.mrs) | 同左 | 0 |
| microsoft-pki · PfMicrosoftPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMicrosoftPki.domain.mrs) | 同左 | 0 |
| mojang · PfMojang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMojang.domain.mrs) | 同左 | 0 |
| nexon · PfNexon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNexon.domain.mrs) | 同左 | 0 |
| nikke · PfNikke | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNikke.domain.mrs) | 同左 | 0 |
| nikkei · PfNikkei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNikkei.domain.mrs) | 同左 | 0 |
| now · PfNow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNow.domain.mrs) | 同左 | 0 |
| oreilly · PfOreilly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOreilly.domain.mrs) | 同左 | 0 |
| picsee · PfPicsee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPicsee.domain.mrs) | 同左 | 0 |
| progress · PfProgress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfProgress.domain.mrs) | 同左 | 0 |
| python · PfPython | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPython.domain.mrs) | 同左 | 0 |
| quora · PfQuora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQuora.domain.mrs) | 同左 | 0 |
| roku · PfRoku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRoku.domain.mrs) | 同左 | 0 |
| sci-hub · PfSciHub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSciHub.domain.mrs) | 同左 | 0 |
| sonemic · PfSonemic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSonemic.domain.mrs) | 同左 | 0 |
| starplus · PfStarplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStarplus.domain.mrs) | 同左 | 0 |
| tilda · PfTilda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTilda.domain.mrs) | 同左 | 0 |
| tutanota · PfTutanota | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTutanota.domain.mrs) | 同左 | 0 |
| viber · PfViber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfViber.domain.mrs) | 同左 | 0 |
| wbgames · PfWbgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWbgames.domain.mrs) | 同左 | 0 |
| yunlaopo · PfYunlaopo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYunlaopo.domain.mrs) | 同左 | 0 |
| zendesk · PfZendesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZendesk.domain.mrs) | 同左 | 0 |
| 6park · Pf6park | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf6park.domain.mrs) | 同左 | 0 |
| 9to5 · Pf9to5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf9to5.domain.mrs) | 同左 | 0 |
| aljazeera · PfAljazeera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAljazeera.domain.mrs) | 同左 | 0 |
| archivetoday · PfArchivetoday | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfArchivetoday.domain.mrs) | 同左 | 0 |
| asahi · PfAsahi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAsahi.domain.mrs) | 同左 | 0 |
| avaxhome · PfAvaxhome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAvaxhome.domain.mrs) | 同左 | 0 |
| bandwagonhost · PfBandwagonhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBandwagonhost.domain.mrs) | 同左 | 0 |
| cdprojekt · PfCdprojekt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCdprojekt.domain.mrs) | 同左 | 0 |
| cern · PfCern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCern.domain.mrs) | 同左 | 0 |
| cian · PfCian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCian.domain.mrs) | 同左 | 0 |
| copymanga · PfCopymanga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCopymanga.domain.mrs) | 同左 | 0 |
| embl · PfEmbl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEmbl.domain.mrs) | 同左 | 0 |
| familymart · PfFamilymart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFamilymart.domain.mrs) | 同左 | 0 |
| gigabyte · PfGigabyte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGigabyte.domain.mrs) | 同左 | 0 |
| gismeteo · PfGismeteo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGismeteo.domain.mrs) | 同左 | 0 |
| GitHub Copilot · PfGithubCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGithubCopilot.domain.mrs) | 同左 | 0 |
| gucci · PfGucci | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGucci.domain.mrs) | 同左 | 0 |
| kontur · PfKontur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKontur.domain.mrs) | 同左 | 0 |
| mega · PfMega | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMega.domain.mrs) | 同左 | 0 |
| missav · PfMissav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMissav.domain.mrs) | 同左 | 0 |
| movefree · PfMovefree | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMovefree.domain.mrs) | 同左 | 0 |
| nodeseek · PfNodeseek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNodeseek.domain.mrs) | 同左 | 0 |
| Notion · PfNotion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNotion.domain.mrs) | 同左 | 0 |
| pikpak · PfPikpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPikpak.domain.mrs) | 同左 | 0 |
| rockstar · PfRockstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRockstar.domain.mrs) | 同左 | 0 |
| skyperfect · PfSkyperfect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSkyperfect.domain.mrs) | 同左 | 0 |
| terabox · PfTerabox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTerabox.domain.mrs) | 同左 | 0 |
| theporndude · PfTheporndude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTheporndude.domain.mrs) | 同左 | 0 |
| thesun · PfThesun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfThesun.domain.mrs) | 同左 | 0 |
| viu · PfViu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfViu.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfViu.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfViu.domain.mrs) | 0 |
| wholefoodsmarket · PfWholefoodsmarket | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWholefoodsmarket.domain.mrs) | 同左 | 0 |
| woolite · PfWoolite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWoolite.domain.mrs) | 同左 | 0 |
| annas-archive · PfAnnasArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAnnasArchive.domain.mrs) | 同左 | 0 |
| Apple TV+ · PfAppleTvplus | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAppleTvplus.domain.mrs) | 同左 | 0 |
| cuhk · PfCuhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCuhk.domain.mrs) | 同左 | 0 |
| dazn · PfDazn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDazn.domain.mrs) | 同左 | 0 |
| ehentai · PfEhentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEhentai.domain.mrs) | 同左 | 0 |
| farfetch · PfFarfetch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFarfetch.domain.mrs) | 同左 | 0 |
| firefox · PfFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFirefox.domain.mrs) | 同左 | 0 |
| gateio · PfGateio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGateio.domain.mrs) | 同左 | 0 |
| GOG · PfGog | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGog.domain.mrs) | 同左 | 0 |
| golang · PfGolang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGolang.domain.mrs) | 同左 | 0 |
| hashicorp · PfHashicorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHashicorp.domain.mrs) | 同左 | 0 |
| headhunter · PfHeadhunter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHeadhunter.domain.mrs) | 同左 | 0 |
| hooligapps · PfHooligapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHooligapps.domain.mrs) | 同左 | 0 |
| idg · PfIdg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIdg.domain.mrs) | 同左 | 0 |
| libgen · PfLibgen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLibgen.domain.mrs) | 同左 | 0 |
| limelight · PfLimelight | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLimelight.domain.mrs) | 同左 | 0 |
| meta-ai · PfMetaAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMetaAi.domain.mrs) | 同左 | 0 |
| metabrainz · PfMetabrainz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMetabrainz.domain.mrs) | 同左 | 0 |
| mrbeast · PfMrbeast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMrbeast.domain.mrs) | 同左 | 0 |
| mucinex · PfMucinex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMucinex.domain.mrs) | 同左 | 0 |
| muji · PfMuji | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMuji.domain.mrs) | 同左 | 0 |
| qnap · PfQnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQnap.domain.mrs) | 同左 | 0 |
| sb · PfSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSb.domain.mrs) | 同左 | 0 |
| shopify · PfShopify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfShopify.domain.mrs) | 同左 | 0 |
| signal · PfSignal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSignal.domain.mrs) | 同左 | 0 |
| soundofhope · PfSoundofhope | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSoundofhope.domain.mrs) | 同左 | 0 |
| stripe · PfStripe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStripe.domain.mrs) | 同左 | 0 |
| technogym · PfTechnogym | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTechnogym.domain.mrs) | 同左 | 0 |
| transtelecom · PfTranstelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTranstelecom.domain.mrs) | 同左 | 0 |
| youporn · PfYouporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYouporn.domain.mrs) | 同左 | 0 |
| bohemia · PfBohemia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBohemia.domain.mrs) | 同左 | 0 |
| cnn · PfCnn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCnn.domain.mrs) | 同左 | 0 |
| comssone · PfComssone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfComssone.domain.mrs) | 同左 | 0 |
| eset · PfEset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEset.domain.mrs) | 同左 | 0 |
| genotek-ru · PfGenotekRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGenotekRu.domain.mrs) | 同左 | 0 |
| itiger · PfItiger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfItiger.domain.mrs) | 同左 | 0 |
| ixbt · PfIxbt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIxbt.domain.mrs) | 同左 | 0 |
| kyodonews · PfKyodonews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKyodonews.domain.mrs) | 同左 | 0 |
| lysol · PfLysol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLysol.domain.mrs) | 同左 | 0 |
| matrix · PfMatrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMatrix.domain.mrs) | 同左 | 0 |
| mdn · PfMdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMdn.domain.mrs) | 同左 | 0 |
| nytimes · PfNytimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNytimes.domain.mrs) | 同左 | 0 |
| olevod · PfOlevod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOlevod.domain.mrs) | 同左 | 0 |
| openstreetmap · PfOpenstreetmap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenstreetmap.domain.mrs) | 同左 | 0 |
| origin · PfOrigin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOrigin.domain.mrs) | 同左 | 0 |
| pixnet · PfPixnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPixnet.domain.mrs) | 同左 | 0 |
| pornhub · PfPornhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPornhub.domain.mrs) | 同左 | 0 |
| protonmail · PfProtonmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfProtonmail.domain.mrs) | 同左 | 0 |
| razer · PfRazer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRazer.domain.mrs) | 同左 | 0 |
| rutracker · PfRutracker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRutracker.domain.mrs) | 同左 | 0 |
| schwab · PfSchwab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSchwab.domain.mrs) | 同左 | 0 |
| snap · PfSnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSnap.domain.mrs) | 同左 | 0 |
| talkatone · PfTalkatone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTalkatone.domain.mrs) | 同左 | 0 |
| theguardian · PfTheguardian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTheguardian.domain.mrs) | 同左 | 0 |
| thetimes · PfThetimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfThetimes.domain.mrs) | 同左 | 0 |
| vilavpn · PfVilavpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVilavpn.domain.mrs) | 同左 | 0 |
| vixengroup · PfVixengroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVixengroup.domain.mrs) | 同左 | 0 |
| wix · PfWix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWix.domain.mrs) | 同左 | 0 |
| yostar · PfYostar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYostar.domain.mrs) | 同左 | 0 |
| zeetv · PfZeetv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZeetv.domain.mrs) | 同左 | 0 |
| 1337x · Pf1337x | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf1337x.domain.mrs) | 同左 | 0 |
| dlsite · PfDlsite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDlsite.domain.mrs) | 同左 | 0 |
| entrust · PfEntrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEntrust.domain.mrs) | 同左 | 0 |
| Google Play · PfGooglePlay | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGooglePlay.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGooglePlay.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfGooglePlay.domain.mrs) | 0 |
| huobi · PfHuobi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHuobi.domain.mrs) | 同左 | 0 |
| lg · PfLg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLg.domain.mrs) | 同左 | 0 |
| mainichi · PfMainichi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMainichi.domain.mrs) | 同左 | 0 |
| marvel · PfMarvel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMarvel.domain.mrs) | 同左 | 0 |
| mudvod · PfMudvod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMudvod.domain.mrs) | 同左 | 0 |
| netlify · PfNetlify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNetlify.domain.mrs) | 同左 | 0 |
| niconico · PfNiconico | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNiconico.domain.mrs) | 同左 | 0 |
| okx · PfOkx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOkx.domain.mrs) | 同左 | 0 |
| timeweb · PfTimeweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTimeweb.domain.mrs) | 同左 | 0 |
| walmart · PfWalmart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWalmart.domain.mrs) | 同左 | 0 |
| Atlassian · PfAtlassian | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAtlassian.domain.mrs) | 同左 | 0 |
| bitrix · PfBitrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBitrix.domain.mrs) | 同左 | 0 |
| espn · PfEspn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEspn.domain.mrs) | 同左 | 0 |
| fluxer · PfFluxer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFluxer.domain.mrs) | 同左 | 0 |
| litv · PfLitv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLitv.domain.mrs) | 同左 | 0 |
| mortein · PfMortein | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMortein.domain.mrs) | 同左 | 0 |
| ngrok · PfNgrok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNgrok.domain.mrs) | 同左 | 0 |
| OneDrive · PfOnedrive | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOnedrive.domain.mrs) | 同左 | 0 |
| pixiv · PfPixiv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPixiv.domain.mrs) | 同左 | 0 |
| roborock · PfRoborock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRoborock.domain.mrs) | 同左 | 0 |
| Slack · PfSlack | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSlack.domain.mrs) | 同左 | 0 |
| tesla · PfTesla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTesla.domain.mrs) | 同左 | 0 |
| unity · PfUnity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUnity.domain.mrs) | 同左 | 0 |
| vodafone · PfVodafone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVodafone.domain.mrs) | 同左 | 0 |
| WhatsApp · PfWhatsapp | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWhatsapp.domain.mrs) | 同左 | 0 |
| canonical · PfCanonical | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCanonical.domain.mrs) | 同左 | 0 |
| drweb · PfDrweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDrweb.domain.mrs) | 同左 | 0 |
| fandom · PfFandom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFandom.domain.mrs) | 同左 | 0 |
| google-trust-services · PfGoogleTrustServices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleTrustServices.domain.mrs) | 同左 | 0 |
| Google FCM · PfGooglefcm | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGooglefcm.domain.mrs) | 同左 | 0 |
| greatfire · PfGreatfire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGreatfire.domain.mrs) | 同左 | 0 |
| heroku · PfHeroku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHeroku.domain.mrs) | 同左 | 0 |
| LinkedIn · PfLinkedin | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLinkedin.domain.mrs) | 同左 | 0 |
| longbridge · PfLongbridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLongbridge.domain.mrs) | 同左 | 0 |
| manorama · PfManorama | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfManorama.domain.mrs) | 同左 | 0 |
| otpbank · PfOtpbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOtpbank.domain.mrs) | 同左 | 0 |
| overclockers-ru · PfOverclockersRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOverclockersRu.domain.mrs) | 同左 | 0 |
| pchome · PfPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPchome.domain.mrs) | 同左 | 0 |
| squareup · PfSquareup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSquareup.domain.mrs) | 同左 | 0 |
| wargaming · PfWargaming | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWargaming.domain.mrs) | 同左 | 0 |
| wordpress · PfWordpress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWordpress.domain.mrs) | 同左 | 0 |
| xtom · PfXtom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXtom.domain.mrs) | 同左 | 0 |
| erolabs · PfErolabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfErolabs.domain.mrs) | 同左 | 0 |
| gaijin · PfGaijin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGaijin.domain.mrs) | 同左 | 0 |
| google-registry · PfGoogleRegistry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleRegistry.domain.mrs) | 同左 | 0 |
| hketgroup · PfHketgroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHketgroup.domain.mrs) | 同左 | 0 |
| hkt · PfHkt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHkt.domain.mrs) | 同左 | 0 |
| logitech · PfLogitech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLogitech.domain.mrs) | 同左 | 0 |
| nixos · PfNixos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNixos.domain.mrs) | 同左 | 0 |
| openjsfoundation · PfOpenjsfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenjsfoundation.domain.mrs) | 同左 | 0 |
| picacg · PfPicacg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPicacg.domain.mrs) | 同左 | 0 |
| Reddit · PfReddit | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfReddit.domain.mrs) | 同左 | 0 |
| rostelecom · PfRostelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRostelecom.domain.mrs) | 同左 | 0 |
| sky · PfSky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSky.domain.mrs) | 同左 | 0 |
| ubiquiti · PfUbiquiti | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUbiquiti.domain.mrs) | 同左 | 0 |
| wsj · PfWsj | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWsj.domain.mrs) | 同左 | 0 |
| yomiuri · PfYomiuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYomiuri.domain.mrs) | 同左 | 0 |
| zoho · PfZoho | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZoho.domain.mrs) | 同左 | 0 |
| 2gis · Pf2gis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf2gis.domain.mrs) | 同左 | 0 |
| 9news · Pf9news | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf9news.domain.mrs) | 同左 | 0 |
| beget · PfBeget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBeget.domain.mrs) | 同左 | 0 |
| brightcove · PfBrightcove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBrightcove.domain.mrs) | 同左 | 0 |
| elsevier · PfElsevier | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfElsevier.domain.mrs) | 同左 | 0 |
| ifast · PfIfast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIfast.domain.mrs) | 同左 | 0 |
| monotype · PfMonotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMonotype.domain.mrs) | 同左 | 0 |
| sonypictures · PfSonypictures | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSonypictures.domain.mrs) | 同左 | 0 |
| tvb · PfTvb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTvb.domain.mrs) | 同左 | 0 |
| visualarts · PfVisualarts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVisualarts.domain.mrs) | 同左 | 0 |
| wantmedia · PfWantmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWantmedia.domain.mrs) | 同左 | 0 |
| agilebits · PfAgilebits | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAgilebits.domain.mrs) | 同左 | 0 |
| hetzner · PfHetzner | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHetzner.domain.mrs) | 同左 | 0 |
| mts-ru · PfMtsRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMtsRu.domain.mrs) | 同左 | 0 |
| smartone · PfSmartone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSmartone.domain.mrs) | 同左 | 0 |
| verizon · PfVerizon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVerizon.domain.mrs) | 同左 | 0 |
| garena · PfGarena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGarena.domain.mrs) | 同左 | 0 |
| grapheneos · PfGrapheneos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGrapheneos.domain.mrs) | 同左 | 0 |
| hdrezka · PfHdrezka | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHdrezka.domain.mrs) | 同左 | 0 |
| hpe · PfHpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHpe.domain.mrs) | 同左 | 0 |
| insider · PfInsider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfInsider.domain.mrs) | 同左 | 0 |
| kanzhongguo · PfKanzhongguo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKanzhongguo.domain.mrs) | 同左 | 0 |
| raiffeisenbank · PfRaiffeisenbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRaiffeisenbank.domain.mrs) | 同左 | 0 |
| voxmedia · PfVoxmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVoxmedia.domain.mrs) | 同左 | 0 |
| webex · PfWebex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWebex.domain.mrs) | 同左 | 0 |
| dailymail · PfDailymail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDailymail.domain.mrs) | 同左 | 0 |
| haitang · PfHaitang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHaitang.domain.mrs) | 同左 | 0 |
| intel-dev · PfIntelDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIntelDev.domain.mrs) | 同左 | 0 |
| megafon · PfMegafon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMegafon.domain.mrs) | 同左 | 0 |
| oculus · PfOculus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOculus.domain.mrs) | 同左 | 0 |
| realclear · PfRealclear | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRealclear.domain.mrs) | 同左 | 0 |
| rossiyasegodnya · PfRossiyasegodnya | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRossiyasegodnya.domain.mrs) | 同左 | 0 |
| take-two · PfTakeTwo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTakeTwo.domain.mrs) | 同左 | 0 |
| thelinuxfoundation · PfThelinuxfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfThelinuxfoundation.domain.mrs) | 同左 | 0 |
| vimeo · PfVimeo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVimeo.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVimeo.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfVimeo.domain.mrs) | 0 |
| zscaler · PfZscaler | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZscaler.domain.mrs) | 同左 | 0 |
| archive · PfArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfArchive.domain.mrs) | 同左 | 0 |
| dmm · PfDmm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDmm.domain.mrs) | 同左 | 0 |
| faronics · PfFaronics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFaronics.domain.mrs) | 同左 | 0 |
| huffpost · PfHuffpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHuffpost.domain.mrs) | 同左 | 0 |
| rarbg · PfRarbg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRarbg.domain.mrs) | 同左 | 0 |
| sberbank · PfSberbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSberbank.domain.mrs) | 同左 | 0 |
| singtaonewscorp · PfSingtaonewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSingtaonewscorp.domain.mrs) | 同左 | 0 |
| snapp · PfSnapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSnapp.domain.mrs) | 同左 | 0 |
| Wikimedia · Wikipedia · PfWikimedia | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWikimedia.domain.mrs) | 同左 | 0 |
| adguard · PfAdguard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdguard.domain.mrs) | 同左 | 0 |
| Apple Music · PfAppleMusic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAppleMusic.domain.mrs) | 同左 | 0 |
| calgoncarbon · PfCalgoncarbon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCalgoncarbon.domain.mrs) | 同左 | 0 |
| hamivideo · PfHamivideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHamivideo.domain.mrs) | 同左 | 0 |
| kinopub · PfKinopub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKinopub.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKinopub.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfKinopub.domain.mrs) | 0 |
| konami · PfKonami | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKonami.domain.mrs) | 同左 | 0 |
| ok · PfOk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOk.domain.mrs) | 同左 | 0 |
| oracle · PfOracle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOracle.domain.mrs) | 同左 | 0 |
| xhamster · PfXhamster | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXhamster.domain.mrs) | 同左 | 0 |
| xingkongwuxianmedia · PfXingkongwuxianmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXingkongwuxianmedia.domain.mrs) | 同左 | 0 |
| harpercollins · PfHarpercollins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHarpercollins.domain.mrs) | 同左 | 0 |
| ibm · PfIbm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIbm.domain.mrs) | 同左 | 0 |
| kindle · PfKindle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKindle.domain.mrs) | 同左 | 0 |
| line · PfLine | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLine.domain.mrs) | 同左 | 0 |
| softbank · PfSoftbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSoftbank.domain.mrs) | 同左 | 0 |
| synology · PfSynology | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSynology.domain.mrs) | 同左 | 0 |
| abema · PfAbema | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAbema.domain.mrs) | 同左 | 0 |
| activision · PfActivision | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfActivision.domain.mrs) | 同左 | 0 |
| Anthropic · Claude · PfAnthropic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAnthropic.domain.mrs) | 同左 | 0 |
| apple-update · PfAppleUpdate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAppleUpdate.domain.mrs) | 同左 | 0 |
| dynu · PfDynu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDynu.domain.mrs) | 同左 | 0 |
| envybox · PfEnvybox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEnvybox.domain.mrs) | 同左 | 0 |
| futu · PfFutu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFutu.domain.mrs) | 同左 | 0 |
| globalsign · PfGlobalsign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGlobalsign.domain.mrs) | 同左 | 0 |
| guo · PfGuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGuo.domain.mrs) | 同左 | 0 |
| ibkr · PfIbkr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIbkr.domain.mrs) | 同左 | 0 |
| mediachinesegroup · PfMediachinesegroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMediachinesegroup.domain.mrs) | 同左 | 0 |
| msn · PfMsn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMsn.domain.mrs) | 同左 | 0 |
| sectigo · PfSectigo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSectigo.domain.mrs) | 同左 | 0 |
| shopee · PfShopee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfShopee.domain.mrs) | 同左 | 0 |
| speedtest · PfSpeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpeedtest.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpeedtest.residual.list) | 同左 | 0 |
| amplitude · PfAmplitude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAmplitude.domain.mrs) | 同左 | 0 |
| bybit · PfBybit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBybit.domain.mrs) | 同左 | 0 |
| ft · PfFt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFt.domain.mrs) | 同左 | 0 |
| mindbox · PfMindbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMindbox.domain.mrs) | 同左 | 0 |
| Telegram · PfTelegram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTelegram.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTelegram.ipcidr.mrs) | 同左 | 0 |
| uu-chat · PfUuChat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUuChat.domain.mrs) | 同左 | 0 |
| zee · PfZee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZee.domain.mrs) | 同左 | 0 |
| carrotquest · PfCarrotquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCarrotquest.domain.mrs) | 同左 | 0 |
| firebase · PfFirebase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFirebase.domain.mrs) | 同左 | 0 |
| supercell · PfSupercell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSupercell.domain.mrs) | 同左 | 0 |
| westerndigital · PfWesterndigital | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWesterndigital.domain.mrs) | 同左 | 0 |
| JetBrains · PfJetbrains | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfJetbrains.domain.mrs) | 同左 | 0 |
| netcup · PfNetcup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNetcup.domain.mrs) | 同左 | 0 |
| Amazon Prime Video · PfPrimevideo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPrimevideo.domain.mrs) | 同左 | 0 |
| selectel · PfSelectel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSelectel.domain.mrs) | 同左 | 0 |
| Dropbox · PfDropbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDropbox.domain.mrs) | 同左 | 0 |
| gettyimages · PfGettyimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGettyimages.domain.mrs) | 同左 | 0 |
| motorola · PfMotorola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMotorola.domain.mrs) | 同左 | 0 |
| stackexchange · PfStackexchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStackexchange.domain.mrs) | 同左 | 0 |
| vatsim · PfVatsim | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVatsim.domain.mrs) | 同左 | 0 |
| Blizzard · PfBlizzard | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBlizzard.domain.mrs) | 同左 | 0 |
| X · Twitter · PfTwitter | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTwitter.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTwitter.ipcidr.mrs) | 同左 | 0 |
| samsung · PfSamsung | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSamsung.domain.mrs) | 同左 | 0 |
| vokino · PfVokino | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVokino.domain.mrs) | 同左 | 0 |
| bbc · PfBbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBbc.domain.mrs) | 同左 | 0 |
| Discord · PfDiscord | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDiscord.domain.mrs) | 同左 | 0 |
| Netflix · PfNetflix | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNetflix.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNetflix.ipcidr.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNetflix.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfNetflix.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfNetflix.ipcidr.mrs) | 0 |
| nurofen · PfNurofen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNurofen.domain.mrs) | 同左 | 0 |
| Spotify · PfSpotify | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSpotify.domain.mrs) | 同左 | 0 |
| cbs · PfCbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCbs.domain.mrs) | 同左 | 0 |
| illusion-nonofficial · PfIllusionNonofficial | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIllusionNonofficial.domain.mrs) | 同左 | 0 |
| oup · PfOup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOup.domain.mrs) | 同左 | 0 |
| group-ib · PfGroupIb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGroupIb.domain.mrs) | 同左 | 0 |
| OpenAI · ChatGPT · PfOpenai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenai.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOpenai.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfOpenai.domain.mrs) | 0 |
| pccw · PfPccw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPccw.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPccw.residual.list) | 同左 | 0 |
| rakuten · PfRakuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRakuten.domain.mrs) | 同左 | 0 |
| rferl · PfRferl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRferl.domain.mrs) | 同左 | 0 |
| sankei · PfSankei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSankei.domain.mrs) | 同左 | 0 |
| enfa · PfEnfa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEnfa.domain.mrs) | 同左 | 0 |
| swisssign · PfSwisssign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSwisssign.domain.mrs) | 同左 | 0 |
| Ubisoft · PfUbisoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUbisoft.domain.mrs) | 同左 | 0 |
| appledaily · PfAppledaily | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAppledaily.domain.mrs) | 同左 | 0 |
| bushiroad · PfBushiroad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBushiroad.domain.mrs) | 同左 | 0 |
| misskey-universe · PfMisskeyUniverse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMisskeyUniverse.domain.mrs) | 同左 | 0 |
| reagroup · PfReagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfReagroup.domain.mrs) | 同左 | 0 |
| thomsonreuters · PfThomsonreuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfThomsonreuters.domain.mrs) | 同左 | 0 |
| anexia · PfAnexia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAnexia.domain.mrs) | 同左 | 0 |
| Epic Games · PfEpicgames | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEpicgames.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEpicgames.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfEpicgames.domain.mrs) | 0 |
| nbcuniversal · PfNbcuniversal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNbcuniversal.domain.mrs) | 同左 | 0 |
| strepsils · PfStrepsils | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStrepsils.domain.mrs) | 同左 | 0 |
| verisign · PfVerisign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVerisign.domain.mrs) | 同左 | 0 |
| misskey · PfMisskey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMisskey.domain.mrs) | 同左 | 0 |
| vercel · PfVercel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVercel.domain.mrs) | 同左 | 0 |
| dettol · PfDettol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDettol.domain.mrs) | 同左 | 0 |
| intuit · PfIntuit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIntuit.domain.mrs) | 同左 | 0 |
| likee · PfLikee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfLikee.domain.mrs) | 同左 | 0 |
| Twitch · PfTwitch | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTwitch.domain.mrs) | 同左 | 0 |
| x5 · PfX5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfX5.domain.mrs) | 同左 | 0 |
| miniso · PfMiniso | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMiniso.domain.mrs) | 同左 | 0 |
| test-ipv6 · PfTestIpv6 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTestIpv6.domain.mrs) | 同左 | 0 |
| ucoz · PfUcoz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfUcoz.domain.mrs) | 同左 | 0 |
| airwick · PfAirwick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAirwick.domain.mrs) | 同左 | 0 |
| globo · PfGlobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGlobo.domain.mrs) | 同左 | 0 |
| Bing · PfBing | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBing.domain.mrs) | 同左 | 0 |
| finish · PfFinish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFinish.domain.mrs) | 同左 | 0 |
| salesforce · PfSalesforce | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSalesforce.domain.mrs) | 同左 | 0 |
| Xbox · PfXbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfXbox.domain.mrs) | 同左 | 0 |
| mcdonalds · PfMcdonalds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMcdonalds.domain.mrs) | 同左 | 0 |
| duckduckgo · PfDuckduckgo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDuckduckgo.domain.mrs) | 同左 | 0 |
| facebook-dev · PfFacebookDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFacebookDev.domain.mrs) | 同左 | 0 |
| veet · PfVeet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVeet.domain.mrs) | 同左 | 0 |
| binance · PfBinance | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBinance.domain.mrs) | 同左 | 0 |
| mindgeek-porn · PfMindgeekPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMindgeekPorn.domain.mrs) | 同左 | 0 |
| Apple Developer · PfAppleDev | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAppleDev.domain.mrs) | 同左 | 0 |
| mindgeek · PfMindgeek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMindgeek.domain.mrs) | 同左 | 0 |
| vanish · PfVanish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVanish.domain.mrs) | 同左 | 0 |
| hsbc · PfHsbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHsbc.domain.mrs) | 同左 | 0 |
| hulu · PfHulu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHulu.domain.mrs) | 同左 | 0 |
| voanews · PfVoanews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVoanews.domain.mrs) | 同左 | 0 |
| z-library · PfZLibrary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfZLibrary.domain.mrs) | 同左 | 0 |
| naver · PfNaver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNaver.domain.mrs) | 同左 | 0 |
| qualcomm · PfQualcomm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfQualcomm.domain.mrs) | 同左 | 0 |
| verisign-pki · PfVerisignPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVerisignPki.domain.mrs) | 同左 | 0 |
| roblox · PfRoblox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRoblox.domain.mrs) | 同左 | 0 |
| 18comic · Pf18comic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/Pf18comic.domain.mrs) | 同左 | 0 |
| pinterest · PfPinterest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPinterest.domain.mrs) | 同左 | 0 |
| vk · PfVk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVk.domain.mrs) | 同左 | 0 |
| iCloud · PfIcloud | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIcloud.domain.mrs) | 同左 | 0 |
| ieee · PfIeee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIeee.domain.mrs) | 同左 | 0 |
| kakao · PfKakao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKakao.domain.mrs) | 同左 | 0 |
| bloomberg · PfBloomberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBloomberg.domain.mrs) | 同左 | 0 |
| Steam 全球 · PfSteam | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSteam.domain.mrs) | 同左 | 0 |
| durex · PfDurex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDurex.domain.mrs) | 同左 | 0 |
| ozon · PfOzon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfOzon.domain.mrs) | 同左 | 0 |
| Google Gemini · PfGoogleGemini | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleGemini.domain.mrs) | 同左 | 0 |
| GitHub · PfGithub | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGithub.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGithub.ipcidr.mrs) | 同左 | 0 |
| hbo · PfHbo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHbo.domain.mrs) | 同左 | 0 |
| starbucks · PfStarbucks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfStarbucks.domain.mrs) | 同左 | 0 |
| epochmediagroup · PfEpochmediagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEpochmediagroup.domain.mrs) | 同左 | 0 |
| canon · PfCanon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCanon.domain.mrs) | 同左 | 0 |
| mozilla · PfMozilla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMozilla.domain.mrs) | 同左 | 0 |
| digicert · PfDigicert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDigicert.domain.mrs) | 同左 | 0 |
| Instagram · PfInstagram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfInstagram.domain.mrs) | 同左 | 0 |
| blogspot · PfBlogspot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBlogspot.domain.mrs) | 同左 | 0 |
| Google Scholar · PfGoogleScholar | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleScholar.domain.mrs) | 同左 | 0 |
| Riot Games · PfRiot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRiot.domain.mrs) | 同左 | 0 |
| microsoft-dev · PfMicrosoftDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMicrosoftDev.domain.mrs) | 同左 | 0 |
| bestbuy · PfBestbuy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBestbuy.domain.mrs) | 同左 | 0 |
| airbnb · PfAirbnb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAirbnb.domain.mrs) | 同左 | 0 |
| noip · PfNoip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNoip.domain.mrs) | 同左 | 0 |
| adidas · PfAdidas | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdidas.domain.mrs) | 同左 | 0 |
| pearson · PfPearson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPearson.domain.mrs) | 同左 | 0 |
| ikea · PfIkea | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIkea.domain.mrs) | 同左 | 0 |
| bridgestone · PfBridgestone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBridgestone.domain.mrs) | 同左 | 0 |
| sber · PfSber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSber.domain.mrs) | 同左 | 0 |
| itunes · PfItunes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfItunes.domain.mrs) | 同左 | 0 |
| vmware · PfVmware | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVmware.domain.mrs) | 同左 | 0 |
| broadcom · PfBroadcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBroadcom.domain.mrs) | 同左 | 0 |
| thescoregroup · PfThescoregroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfThescoregroup.domain.mrs) | 同左 | 0 |
| rt · PfRt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRt.domain.mrs) | 同左 | 0 |
| tbank-ru · PfTbankRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfTbankRu.domain.mrs) | 同左 | 0 |
| wildberries · PfWildberries | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfWildberries.domain.mrs) | 同左 | 0 |
| cisco · PfCisco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCisco.domain.mrs) | 同左 | 0 |
| Nintendo · PfNintendo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNintendo.domain.mrs) | 同左 | 0 |
| adobe-activation · PfAdobeActivation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdobeActivation.domain.mrs) | 同左 | 0 |
| Adobe · PfAdobe | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAdobe.domain.mrs) | 同左 | 0 |
| falungong · PfFalungong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFalungong.domain.mrs) | 同左 | 0 |
| kaspersky · PfKaspersky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfKaspersky.domain.mrs) | 同左 | 0 |
| att · PfAtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAtt.domain.mrs) | 同左 | 0 |
| gmo-internet · PfGmoInternet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGmoInternet.domain.mrs) | 同左 | 0 |
| newscorp · PfNewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNewscorp.domain.mrs) | 同左 | 0 |
| yandex · PfYandex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYandex.domain.mrs) | 同左 | 0 |
| hp · PfHp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfHp.domain.mrs) | 同左 | 0 |
| visa · PfVisa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVisa.domain.mrs) | 同左 | 0 |
| Electronic Arts · PfEa | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEa.domain.mrs) | 同左 | 0 |
| yahoo · PfYahoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYahoo.domain.mrs) | 同左 | 0 |
| mastercard · PfMastercard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMastercard.domain.mrs) | 同左 | 0 |
| YouTube · PfYoutube | 大流量节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfYoutube.domain.mrs) | 同左 | 0 |
| nike · PfNike | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNike.domain.mrs) | 同左 | 0 |
| dell · PfDell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDell.domain.mrs) | 同左 | 0 |
| volvo · PfVolvo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfVolvo.domain.mrs) | 同左 | 0 |
| mini · PfMini | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMini.domain.mrs) | 同左 | 0 |
| Disney+ · PfDisney | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDisney.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDisney.residual.list) | 同左 | 0 |
| fox · PfFox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFox.domain.mrs) | 同左 | 0 |
| paypal · PfPaypal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfPaypal.domain.mrs) | 同左 | 0 |
| intel · PfIntel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfIntel.domain.mrs) | 同左 | 0 |
| mailru · PfMailru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMailru.domain.mrs) | 同左 | 0 |
| ebay · PfEbay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfEbay.domain.mrs) | 同左 | 0 |
| Facebook · PfFacebook | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFacebook.domain.mrs) | 同左 | 0 |
| rb · PfRb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfRb.domain.mrs) | 同左 | 0 |
| Meta · PfMeta | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMeta.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMeta.ipcidr.mrs) | 同左 | 0 |
| autodesk · PfAutodesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAutodesk.domain.mrs) | 同左 | 0 |
| beats · PfBeats | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBeats.domain.mrs) | 同左 | 0 |
| bmw · PfBmw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfBmw.domain.mrs) | 同左 | 0 |
| Google · PfGoogle | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogle.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogle.ipcidr.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogle.residual.list) | 同左 | 0 |
| Apple · PfApple | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfApple.domain.mrs) | 同左 | 0 |
| Cloudflare · PfCloudflare | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfCloudflare.domain.mrs) | 同左 | 0 |
| Amazon Web Services · PfAws | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAws.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAws.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfAws.domain.mrs) | 0 |
| Azure · PfAzure | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAzure.domain.mrs) | 同左 | 0 |
| Amazon · PfAmazon | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAmazon.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAmazon.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfAmazon.domain.mrs) | 0 |
| Microsoft · PfMicrosoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMicrosoft.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfMicrosoft.residual.list) | 同左 | 0 |
| activision-blizzard · PfActivisionBlizzard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfActivisionBlizzard.domain.mrs) | 同左 | 0 |
| nvidia · PfNvidia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfNvidia.domain.mrs) | 同左 | 0 |
| sony · PfSony | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfSony.domain.mrs) | 同左 | 0 |
| alphabet · PfAlphabet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAlphabet.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAlphabet.residual.list) | 同左 | 0 |
| fastly · PfFastly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfFastly.domain.mrs) | 同左 | 0 |
| akamai · PfAkamai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfAkamai.domain.mrs) | 同左 | 0 |
| google-registry-tld · PfGoogleRegistryTld | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfGoogleRegistryTld.domain.mrs) | 同左 | 0 |
| 国内域名兜底 · PfDomainsCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDomainsCn.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDomainsCn.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfDomainsCn.domain.mrs) | 0 |
| 海外域名兜底 · PfDomainsWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDomainsWorld.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/PfDomainsWorld.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/PfDomainsWorld.domain.mrs) | 0 |
| education-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/education-direct.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/education-direct.ipcidr.mrs) | 同左 | 0 |
| cn-supplement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/cn-supplement.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/cn-supplement.ipcidr.mrs) | 同左 | 0 |
| ads | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/ads.domain.mrs) | 同左 | 0 |
| cn-bgp-agreement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/cn-bgp-agreement.ipcidr.mrs) | 同左 | 0 |
| gov-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/gov-direct.domain.mrs) | 同左 | 0 |
| cn-ip | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/cn-ip.ipcidr.mrs) | 同左 | 0 |
| 终端联网检测 · net-check-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/net-check-cn.domain.mrs) | 同左 | 0 |
| 境内校时 · ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/ntp-cn.domain.mrs) | 同左 | 0 |
| Tailscale、ZeroTier 与 QuickConnect · mesh-vpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/mesh-vpn.domain.mrs) | 同左 | 0 |
| 动态域名及 DDNS · dynamic-dns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/dynamic-dns.domain.mrs) | 同左 | 0 |
| PT 站点 · pt-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/pt-trackers.domain.mrs) | 同左 | 0 |
| BT 公共 Tracker · public-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/public-trackers.domain.mrs) | 同左 | 0 |
| 国内 PCDN 服务域 · pcdn-cn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/pcdn-cn.domain.mrs) | 同左 | 0 |
| 大陆 App HTTPDNS · httpdns-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/httpdns-cn.domain.mrs) | 同左 | 0 |
| 省级政务窗口 · gov-provinces-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/gov-provinces-cn.domain.mrs) | 同左 | 0 |
| 市级办事与医疗交管 · gov-city-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/gov-city-cn.domain.mrs) | 同左 | 0 |
| 社保、医保与交通管理 · gov-social-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/gov-social-cn.domain.mrs) | 同左 | 0 |
| 公立医院与健康服务 · hospitals-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/hospitals-cn.domain.mrs) | 同左 | 0 |
| 银行与城商行 · bank-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/bank-cn.domain.mrs) | 同左 | 0 |
| 证券交易 · securities-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/securities-cn.domain.mrs) | 同左 | 0 |
| 高校与在线学习 · campus-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/campus-cn.domain.mrs) | 同左 | 0 |
| 大陆学术数据库及知网 · academic-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/academic-cn.domain.mrs) | 同左 | 0 |
| IEEE Xplore · academic-ieee | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/academic-ieee.domain.mrs) | 同左 | 0 |
| 国际学术数据库 · academic-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/academic-global.domain.mrs) | 同左 | 0 |
| 国际出版物校内授权 · academic-license | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/academic-license.domain.mrs) | 同左 | 0 |
| 铁路与出行 · rail-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/rail-cn.domain.mrs) | 同左 | 0 |
| 国内航司 · air-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/air-cn.domain.mrs) | 同左 | 0 |
| 快递与物流 · logistics-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/logistics-cn.domain.mrs) | 同左 | 0 |
| 阿里云国内 OSS · oss-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/oss-cn.domain.mrs) | 同左 | 0 |
| 腾讯云国内 COS · cos-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/cos-cn.domain.mrs) | 同左 | 0 |
| 七牛、网宿与大陆 CDN · cdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/cdn-cn.domain.mrs) | 同左 | 0 |
| 大陆云服务 · cloud-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/cloud-cn.domain.mrs) | 同左 | 0 |
| 国内个人云盘 · storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/storage-cn.domain.mrs) | 同左 | 0 |
| 高校镜像与软件源 · mirrors-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/mirrors-cn.domain.mrs) | 同左 | 0 |
| 国产 AI · ai-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/ai-cn.domain.mrs) | 同左 | 0 |
| 大陆音视频版权 · video-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/video-cn.domain.mrs) | 同左 | 0 |
| 体育版权与直播 · sport-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/sport-cn.domain.mrs) | 同左 | 0 |
| 国内电商 · shopping-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/shopping-cn.domain.mrs) | 同左 | 0 |
| 大陆支付 · payment-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/payment-cn.domain.mrs) | 同左 | 0 |
| 智能家居 · home-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/home-cn.domain.mrs) | 同左 | 0 |
| 车机与汽车服务 · auto-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/auto-cn.domain.mrs) | 同左 | 0 |
| Tesla 中国 · tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/tesla-cn.domain.mrs) | 同左 | 0 |
| 国服平台与主机下载 · game-launch-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/game-launch-cn.domain.mrs) | 同左 | 0 |
| 腾讯国服与下载 · game-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/game-tencent-cn.domain.mrs) | 同左 | 0 |
| 网易国服与下载 · game-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/game-netease-cn.domain.mrs) | 同左 | 0 |
| 米哈游国服 · game-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/game-mihoyo-cn.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/game-mihoyo-cn.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/game-mihoyo-cn.domain.mrs) | 0 |
| 游戏安全与反作弊 · anticheat-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/anticheat-cn.domain.mrs) | 同左 | 0 |
| 大陆游戏 · games-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/games-cn.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/games-cn.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/games-cn.domain.mrs) | 0 |
| Apple 中国 · apple-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/apple-cn.domain.mrs) | 同左 | 0 |
| 微软下载及更新 · microsoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/microsoft-download-cn.domain.mrs) | 同左 | 0 |
| 飞书国内版 · feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/feishu-cn.domain.mrs) | 同左 | 0 |
| 全球电商 · shopping-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/shopping-global.domain.mrs) | 同左 | 0 |
| 国际支付 · payments-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/payments-global.domain.mrs) | 同左 | 0 |
| 海外 AI 服务 · ai-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/ai-global.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/ai-global.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/ai-global.domain.mrs) | 0 |
| 中国香港 · hong-kong | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/hong-kong.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/hong-kong.ipcidr.mrs) | 同左 | 0 |
| 中国澳门 · macao | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/macao.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/macao.ipcidr.mrs) | 同左 | 0 |
| 中国台湾 · taiwan | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/taiwan.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/taiwan.ipcidr.mrs) | 同左 | 0 |
| 非大陆域名与归属地址 · non-mainland | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/non-mainland.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/non-mainland.ipcidr.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/non-mainland.residual.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/non-mainland.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/mrs/non-mainland.ipcidr.mrs) | 0 |
| 本地网络与组网 · local-net | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/local-net.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/local-net.ipcidr.mrs) | 同左 | 0 |
| rtc-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/rtc-cn.domain.mrs) | 同左 | 0 |
| rtc-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/rtc-world.domain.mrs) | 同左 | 0 |
| dns-public-cn | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/dns-public-cn.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/dns-public-cn.ipcidr.mrs) | 同左 | 0 |
| dns-public-world | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/dns-public-world.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/dns-public-world.ipcidr.mrs) | 同左 | 0 |
| firefox-canary | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/firefox-canary.domain.mrs) | 同左 | 0 |
| rtc-world-reject | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/rtc-world-reject.domain.mrs) | 同左 | 0 |
| ads-cn-extra | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/ads-cn-extra.domain.mrs) | 同左 | 0 |
| 大陆父域下的海外服务 · reviewed-world-specific | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/reviewed-world-specific.domain.mrs) | 同左 | 0 |
| 已核实的大陆服务 · reviewed-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/reviewed-cn.domain.mrs) | 同左 | 0 |
| 海外父域下的大陆服务 · reviewed-cn-specific | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/reviewed-cn-specific.domain.mrs) | 同左 | 0 |
| 大陆地区规则中的海外服务 · reviewed-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/reviewed-world.domain.mrs) | 同左 | 0 |
| 国内域名兜底中的海外服务 · reviewed-world-late | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mrs/reviewed-world-late.domain.mrs) | 同左 | 0 |
