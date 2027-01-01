# Stash

[订阅首页](../README.md) · [机器可读清单](stash.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

[精度差异](../parity.json) 逐项记录未表达的条件。原生列保留设备支持的附加匹配。
公共 DNS 建议沿用通用默认配置。开启公共加密 DNS 拦截时，国内与海外组均拒绝。关闭该选项时，国内组直连，海外组走默认代理。设备自选配置独立生效。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| 自定义直连 · PfLocalDirect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLocalDirect.list) | 同左 | 0 |
| 微信 · 消息、支付与通话 · PfWechat | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWechat.list) | 同左 | 0 |
| BISTU · PfEducationBistu | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEducationBistu.list) | 同左 | 0 |
| 超星学习通 · PfEducationChaoxing | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEducationChaoxing.list) | 同左 | 0 |
| 360 · 官网入口 · PfOptQihooHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooHome.list) | 同左 | 0 |
| 360 · 安全与极速浏览器 · PfOptQihooBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooBrowser.list) | 同左 | 0 |
| 360 · 软件管家与宝库 · PfOptQihooShop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooShop.list) | 同左 | 0 |
| 360 · 手机助手 · PfOptQihooMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooMobile.list) | 同左 | 0 |
| 360 · 360 压缩 · PfOptQihooZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooZip.list) | 同左 | 0 |
| 360 · 驱动大师 · PfOptQihooDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooDriver.list) | 同左 | 0 |
| 360 · 重装大师 · PfOptQihooRenew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooRenew.list) | 同左 | 0 |
| 360 · 随身及免费 WiFi · PfOptQihooWifi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooWifi.list) | 同左 | 0 |
| 360 · 游戏大厅 · PfOptQihooGames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooGames.list) | 同左 | 0 |
| 360 · 网址导航 · PfOptQihooHao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooHao.list) | 同左 | 0 |
| 360 · 搜索入口 · PfOptQihooSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooSearch.list) | 同左 | 0 |
| 360 · 推广联盟 · PfOptQihooUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooUnion.list) | 同左 | 0 |
| 360 · 营销平台 · PfOptQihooMarketing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooMarketing.list) | 同左 | 0 |
| 360 · 软件分发节点 · PfOptQihooFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooFiles.list) | 同左 | 0 |
| 360 · 统计与推广素材 · PfOptQihooStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooStat.list) | 同左 | 0 |
| 360 · 安全产品介绍页 · PfOptQihooFront | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptQihooFront.list) | 同左 | 0 |
| 2345 · 网址导航 · PfOptNavHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavHome.list) | 同左 | 0 |
| 2345 · 推广与积分 · PfOptNavUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavUnion.list) | 同左 | 0 |
| 2345 · 加速和手机浏览器 · PfOptNavBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavBrowser.list) | 同左 | 0 |
| 2345 · 青鸟浏览器 · PfOptNavBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavBird.list) | 同左 | 0 |
| 2345 · 好压 · PfOptNavZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavZip.list) | 同左 | 0 |
| 2345 · 看图王 · PfOptNavPic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavPic.list) | 同左 | 0 |
| 2345 · 王牌输入法 · PfOptNavInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavInput.list) | 同左 | 0 |
| 2345 · PDF 与 OCR 工具 · PfOptNavPdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavPdf.list) | 同左 | 0 |
| 2345 · 手机助手与清理 · PfOptNavMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavMobile.list) | 同左 | 0 |
| 2345 · 移动产品下载 · PfOptNavFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavFiles.list) | 同左 | 0 |
| 2345 · 天气王 · PfOptNavWeather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavWeather.list) | 同左 | 0 |
| 2345 · 安全卫士介绍页 · PfOptNavSafe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavSafe.list) | 同左 | 0 |
| 2345 · 产品共用 CDN · PfOptNavAsset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptNavAsset.list) | 同左 | 0 |
| 软件产品 · 金山毒霸产品页 · PfOptToolKing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolKing.list) | 同左 | 0 |
| 软件产品 · 金山 PDF 产品页 · PfOptToolKingpdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolKingpdf.list) | 同左 | 0 |
| 软件产品 · 鲁大师入口 · PfOptToolLds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolLds.list) | 同左 | 0 |
| 软件产品 · 驱动精灵 · PfOptToolDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolDriver.list) | 同左 | 0 |
| 软件产品 · 驱动人生 · PfOptToolDriverlife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolDriverlife.list) | 同左 | 0 |
| 软件产品 · 快压入口 · PfOptToolZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolZip.list) | 同左 | 0 |
| 软件产品 · 腾讯电脑管家与软件中心 · PfOptToolQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolQq.list) | 同左 | 0 |
| 软件产品 · QQ 浏览器 · PfOptToolQb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolQb.list) | 同左 | 0 |
| 软件产品 · 腾讯应用宝 · PfOptToolStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolStore.list) | 同左 | 0 |
| 软件产品 · 搜狗浏览器与下载入口 · PfOptToolSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolSogou.list) | 同左 | 0 |
| 软件产品 · 搜狗输入法产品页 · PfOptToolInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolInput.list) | 同左 | 0 |
| 软件产品 · 迅雷产品与分发 · PfOptToolThunder | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolThunder.list) | 同左 | 0 |
| 软件产品 · 豌豆荚 · PfOptToolWandou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolWandou.list) | 同左 | 0 |
| 软件产品 · PP 助手 · PfOptToolPp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolPp.list) | 同左 | 0 |
| 软件产品 · 小米应用商店网页 · PfOptToolMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolMi.list) | 同左 | 0 |
| 软件产品 · 常见网址导航 · PfOptToolGuide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptToolGuide.list) | 同左 | 0 |
| 下载链路 · 下载之家分发主机 · PfOptPuaDown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptPuaDown.list) | 同左 | 0 |
| 下载链路 · PC 下载网素材分发 · PfOptPuaPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptPuaPc.list) | 同左 | 0 |
| 下载链路 · 当下软件园资源 · PfOptPuaXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptPuaXia.list) | 同左 | 0 |
| 下载链路 · 下载站行为统计 · PfOptPuaStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptPuaStat.list) | 同左 | 0 |
| 下载链路 · ZOL 页面推广素材 · PfOptPuaMedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptPuaMedia.list) | 同左 | 0 |
| 下载站 · 华军软件园 · PfOptDepotHuajun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotHuajun.list) | 同左 | 0 |
| 下载站 · 下载之家 · PfOptDepotZhi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotZhi.list) | 同左 | 0 |
| 下载站 · PC 下载网 · PfOptDepotPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotPc.list) | 同左 | 0 |
| 下载站 · 188 软件园 · PfOptDepotSoft188 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotSoft188.list) | 同左 | 0 |
| 下载站 · 多特软件站 · PfOptDepotDuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotDuo.list) | 同左 | 0 |
| 下载站 · 中关村在线下载频道 · PfOptDepotZol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotZol.list) | 同左 | 0 |
| 下载站 · 太平洋下载频道 · PfOptDepotPconline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotPconline.list) | 同左 | 0 |
| 下载站 · 天极下载 · PfOptDepotYesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotYesky.list) | 同左 | 0 |
| 下载站 · 电脑之家下载频道 · PfOptDepotPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotPchome.list) | 同左 | 0 |
| 下载站 · 站长之家下载频道 · PfOptDepotChinaz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotChinaz.list) | 同左 | 0 |
| 下载站 · PC6 下载站 · PfOptDepotPcsix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotPcsix.list) | 同左 | 0 |
| 下载站 · 非凡软件站 · PfOptDepotCrsky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotCrsky.list) | 同左 | 0 |
| 下载站 · 绿色资源网 · PfOptDepotCc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotCc.list) | 同左 | 0 |
| 下载站 · 系统之家 · PfOptDepotXitong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotXitong.list) | 同左 | 0 |
| 下载站 · 当下软件园 · PfOptDepotXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotXia.list) | 同左 | 0 |
| 下载站 · 多多软件站 · PfOptDepotDd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotDd.list) | 同左 | 0 |
| 下载站 · 当快软件园 · PfOptDepotKuai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotKuai.list) | 同左 | 0 |
| 下载站 · 3322 软件站 · PfOptDepotSan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotSan.list) | 同左 | 0 |
| 下载站 · 河东下载站 · PfOptDepotHe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotHe.list) | 同左 | 0 |
| 下载站 · 下载吧 · PfOptDepotBa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotBa.list) | 同左 | 0 |
| 下载站 · 绿盟软件站 · PfOptDepotXd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotXd.list) | 同左 | 0 |
| 下载站 · 下载星与相关入口 · PfOptDepotXing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotXing.list) | 同左 | 0 |
| 下载站 · 其他下载入口 · PfOptDepotOther | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDepotOther.list) | 同左 | 0 |
| 网页跟踪 · 百度统计 · PfOptStatBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatBaidu.list) | 同左 | 0 |
| 网页跟踪 · CNZZ 统计 · PfOptStatCnzz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatCnzz.list) | 同左 | 0 |
| 网页跟踪 · 51LA 统计脚本 · PfOptStatLa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatLa.list) | 同左 | 0 |
| 网页跟踪 · 腾讯分析脚本 · PfOptStatQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatQq.list) | 同左 | 0 |
| 网页跟踪 · 页面访问统计 · PfOptStatTrs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatTrs.list) | 同左 | 0 |
| 网页跟踪 · Google Analytics · PfOptStatG | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatG.list) | 同左 | 0 |
| 网页跟踪 · Google Tag Manager · PfOptStatGtm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatGtm.list) | 同左 | 0 |
| 网页跟踪 · 微软 Clarity 录屏 · PfOptStatClarity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatClarity.list) | 同左 | 0 |
| 网页跟踪 · Hotjar 热图与回放 · PfOptStatHotjar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatHotjar.list) | 同左 | 0 |
| 网页跟踪 · FullStory 回放 · PfOptStatFullstory | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatFullstory.list) | 同左 | 0 |
| 网页跟踪 · Mixpanel 事件采集 · PfOptStatMix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatMix.list) | 同左 | 0 |
| 网页跟踪 · Segment 事件采集 · PfOptStatSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatSegment.list) | 同左 | 0 |
| 网页跟踪 · PostHog 云端采集 · PfOptStatPosthog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatPosthog.list) | 同左 | 0 |
| 网页跟踪 · Amplitude 统计 · PfOptStatAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatAmp.list) | 同左 | 0 |
| 网页跟踪 · Cloudflare 浏览洞察 · PfOptStatCf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatCf.list) | 同左 | 0 |
| 网页跟踪 · 社交广告像素 · PfOptStatFb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatFb.list) | 同左 | 0 |
| 网页跟踪 · 广告重定向与竞价 · PfOptStatAds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatAds.list) | 同左 | 0 |
| 网页跟踪 · 指纹识别 SDK · PfOptStatFingerprint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatFingerprint.list) | 同左 | 0 |
| 网页跟踪 · 链接 IP 记录服务 · PfOptStatLogger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStatLogger.list) | 同左 | 0 |
| 应用跟踪 · 友盟统计 · PfOptMobileUmeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileUmeng.list) | 同左 | 0 |
| 应用跟踪 · TalkingData 采集 · PfOptMobileTd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileTd.list) | 同左 | 0 |
| 应用跟踪 · GrowingIO 云采集 · PfOptMobileGrowing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileGrowing.list) | 同左 | 0 |
| 应用跟踪 · 诸葛统计采集 · PfOptMobileZhuge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileZhuge.list) | 同左 | 0 |
| 应用跟踪 · Adjust 安装归因 · PfOptMobileAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileAdjust.list) | 同左 | 0 |
| 应用跟踪 · AppsFlyer 归因 · PfOptMobileAppsflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileAppsflyer.list) | 同左 | 0 |
| 应用跟踪 · Branch 事件与深链 · PfOptMobileBranch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileBranch.list) | 同左 | 0 |
| 应用跟踪 · OpenInstall 安装归因 · PfOptMobileInstall | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileInstall.list) | 同左 | 0 |
| 应用跟踪 · Kochava 移动归因 · PfOptMobileKochava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileKochava.list) | 同左 | 0 |
| 应用跟踪 · 友盟以外的应用统计 · PfOptMobileLog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileLog.list) | 同左 | 0 |
| 应用跟踪 · 阿里应用统计 · PfOptMobileAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileAli.list) | 同左 | 0 |
| 应用跟踪 · 腾讯应用遥测 · PfOptMobileTencent | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileTencent.list) | 同左 | 0 |
| 应用跟踪 · 字节应用遥测 · PfOptMobileByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileByte.list) | 同左 | 0 |
| 应用跟踪 · 小米系统遥测 · PfOptMobileMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileMi.list) | 同左 | 0 |
| 应用跟踪 · 电视与大屏遥测 · PfOptMobileTv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileTv.list) | 同左 | 0 |
| 应用跟踪 · 音视频与社区遥测 · PfOptMobileStream | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptMobileStream.list) | 同左 | 0 |
| 诊断与遥测 · 腾讯 Bugly 上报 · PfOptDiagBugly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagBugly.list) | 同左 | 0 |
| 诊断与遥测 · 网易崩溃与统计 · PfOptDiagNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagNet.list) | 同左 | 0 |
| 诊断与遥测 · Firebase 崩溃与日志 · PfOptDiagCrash | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagCrash.list) | 同左 | 0 |
| 诊断与遥测 · Sentry 云端错误上报 · PfOptDiagSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagSentry.list) | 同左 | 0 |
| 诊断与遥测 · Windows 诊断上报 · PfOptDiagWin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagWin.list) | 同左 | 0 |
| 诊断与遥测 · Azure 应用洞察 · PfOptDiagAzure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagAzure.list) | 同左 | 0 |
| 诊断与遥测 · 开发工具遥测 · PfOptDiagDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagDev.list) | 同左 | 0 |
| 诊断与遥测 · Mozilla 及雷鸟遥测 · PfOptDiagFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagFirefox.list) | 同左 | 0 |
| 诊断与遥测 · AI 服务诊断 · PfOptDiagAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDiagAi.list) | 同左 | 0 |
| 平台广告 · 百度广告 · PfOptAdBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdBaidu.list) | 同左 | 0 |
| 平台广告 · 字节与穿山甲 · PfOptAdByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdByte.list) | 同左 | 0 |
| 平台广告 · 阿里营销 · PfOptAdAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdAli.list) | 同左 | 0 |
| 平台广告 · 搜狗广告 · PfOptAdSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdSogou.list) | 同左 | 0 |
| 平台广告 · 腾讯广告 · PfOptAdTx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdTx.list) | 同左 | 0 |
| 平台广告 · 京东广告 · PfOptAdJd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdJd.list) | 同左 | 0 |
| 平台广告 · 小米广告 · PfOptAdXiaomi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdXiaomi.list) | 同左 | 0 |
| 平台广告 · 华为广告 · PfOptAdHuawei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdHuawei.list) | 同左 | 0 |
| 平台广告 · 新浪广告 · PfOptAdSina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdSina.list) | 同左 | 0 |
| 平台广告 · 网易广告 · PfOptAdNetease | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdNetease.list) | 同左 | 0 |
| 平台广告 · 快手广告 · PfOptAdKuaishou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdKuaishou.list) | 同左 | 0 |
| 平台广告 · 爱奇艺与优酷广告 · PfOptAdVideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdVideo.list) | 同左 | 0 |
| 平台广告 · 谷歌广告 · PfOptAdGoogle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdGoogle.list) | 同左 | 0 |
| 平台广告 · 微软广告 · PfOptAdMs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdMs.list) | 同左 | 0 |
| 平台广告 · Meta 广告 · PfOptAdMeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdMeta.list) | 同左 | 0 |
| 平台广告 · Apple 广告 · PfOptAdApple | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAdApple.list) | 同左 | 0 |
| 桌面软件与分发 · 推广结算平台入口 · PfOptDeskBroker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskBroker.list) | 同左 | 0 |
| 桌面软件与分发 · 购物链接重定向 · PfOptDeskRedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskRedirect.list) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸电脑版入口 · PfOptDeskBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskBird.list) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸移动版入口 · PfOptDeskBirdapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskBirdapp.list) | 同左 | 0 |
| 桌面软件与分发 · 迅读 PDF 入口 · PfOptDeskReader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskReader.list) | 同左 | 0 |
| 桌面软件与分发 · GO 垃圾清理入口 · PfOptDeskJunk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskJunk.list) | 同左 | 0 |
| 桌面软件与分发 · 下载器推广配置主机 · PfOptDeskPackage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskPackage.list) | 同左 | 0 |
| 桌面软件与分发 · 重打包软件分发主机 · PfOptDeskLoader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskLoader.list) | 同左 | 0 |
| 桌面软件与分发 · 毒霸安装组件分发主机 · PfOptDeskInstaller | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskInstaller.list) | 同左 | 0 |
| 桌面软件与分发 · WPS 桌面组件下载主机 · PfOptDeskWpstool | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskWpstool.list) | 同左 | 0 |
| 桌面软件与分发 · 浩辰 CAD 看图王官网入口 · PfOptDeskCad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptDeskCad.list) | 同左 | 0 |
| 商店应用独立站 · Secure PasswordVault · PfOptStoreVault | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreVault.list) | 同左 | 0 |
| 商店应用独立站 · PrivacyKeeper · PfOptStoreKeeper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreKeeper.list) | 同左 | 0 |
| 商店应用独立站 · PrivacyBrowse · PfOptStorePrivacy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStorePrivacy.list) | 同左 | 0 |
| 商店应用独立站 · SafeBrowse · PfOptStoreBrowse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreBrowse.list) | 同左 | 0 |
| 商店应用独立站 · SafeGuard Browser · PfOptStoreGuard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreGuard.list) | 同左 | 0 |
| 商店应用独立站 · PrivacyShield Browser · PfOptStoreShield | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreShield.list) | 同左 | 0 |
| 商店应用独立站 · StealthGuard · PfOptStoreStealth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreStealth.list) | 同左 | 0 |
| 商店应用独立站 · SecuriGuard · PfOptStoreSecuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreSecuri.list) | 同左 | 0 |
| 商店应用独立站 · GuardGlider · PfOptStoreGlider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreGlider.list) | 同左 | 0 |
| 商店应用独立站 · GuardMate · PfOptStoreMate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreMate.list) | 同左 | 0 |
| 商店应用独立站 · NetGuard 同名商店应用站点 · PfOptStoreNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreNet.list) | 同左 | 0 |
| 商店应用独立站 · SafeMail · PfOptStoreMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreMail.list) | 同左 | 0 |
| 商店应用独立站 · SafeDomain Guardian · PfOptStoreDomain | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreDomain.list) | 同左 | 0 |
| 商店应用独立站 · StealthBrowse · PfOptStoreSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreSb.list) | 同左 | 0 |
| 商店应用独立站 · 安装登记接口 · PfOptStoreRegister | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreRegister.list) | 同左 | 0 |
| 商店应用独立站 · 安装落地页 · PfOptStoreLanding | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreLanding.list) | 同左 | 0 |
| 商店应用独立站 · 搜索跳转 · PfOptStoreSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptStoreSearch.list) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒 Perplexity 的搜索跳转 · PfOptAddonAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAddonAi.list) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒钱包扩展落地页 · PfOptAddonWallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAddonWallet.list) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 配置服务 · PfOptAddonCtrl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAddonCtrl.list) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 数据上传 · PfOptAddonReport | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAddonReport.list) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 新标签页 · PfOptAddonTab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAddonTab.list) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 仿冒接口 · PfOptAddonSpoof | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAddonSpoof.list) | 同左 | 0 |
| 安全通报 · 仿冒火绒下载页 · PfOptAlertClone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOptAlertClone.list) | 同左 | 0 |
| 广告与跟踪 · PfAdsSafe | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdsSafe.list) | 同左 | 0 |
| Google 联网检测 · PfGoogleConnectivity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleConnectivity.list) | 同左 | 0 |
| Microsoft Copilot · PfMicrosoftCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMicrosoftCopilot.list) | 同左 | 0 |
| 中信证券香港 · PfCiticsHk | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCiticsHk.list) | 同左 | 0 |
| 香港银行与券商官网 · PfHkFinanceWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkFinanceWeb.list) | 同左 | 0 |
| 香港公共服务官网 · PfHkPublicWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkPublicWeb.list) | 同左 | 0 |
| 移动国际与香港官网 · PfHkMobileWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkMobileWeb.list) | 同左 | 0 |
| 富途香港官网与静态资源 · PfFutuWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFutuWeb.list) | 同左 | 0 |
| 海外金融网站入口 · PfFinanceWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFinanceWeb.list) | 同左 | 0 |
| Steam 大陆下载 · PfSteamDownloadCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteamDownloadCn.list) | 同左 | 0 |
| Steam 全球下载 · PfSteamDownloadWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteamDownloadWorld.list) | 同左 | 0 |
| bilibili-cdn 国际业务 · PfBilibiliCdnIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBilibiliCdnIntl.list) | 同左 | 0 |
| Bilibili 国际版 · PfBilibiliIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBilibiliIntl.list) | 同左 | 0 |
| CapCut · PfCapcut | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCapcut.list) | 同左 | 0 |
| Google 静态资源 · PfGstatic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGstatic.list) | 同左 | 0 |
| HoYoverse · PfHoyoverse | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHoyoverse.list) | 同左 | 0 |
| iQIYI 国际版 · PfIqiyiIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIqiyiIntl.list) | 同左 | 0 |
| Lark 全球 · PfLarkGlobal | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLarkGlobal.list) | 同左 | 0 |
| 腾讯游戏国际 · PfTencentGamesIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTencentGamesIntl.list) | 同左 | 0 |
| TikTok · PfTiktok | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTiktok.list) | 同左 | 0 |
| Webnovel · PfWebnovel | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWebnovel.list) | 同左 | 0 |
| WeTV · PfWetv | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWetv.list) | 同左 | 0 |
| Youku 国际版 · PfYoukuIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYoukuIntl.list) | 同左 | 0 |
| boc 国际业务 · PfBocIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBocIntl.list) | 同左 | 0 |
| dewu 国际业务 · PfDewuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDewuIntl.list) | 同左 | 0 |
| eastmoney 国际业务 · PfEastmoneyIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEastmoneyIntl.list) | 同左 | 0 |
| ipip 国际业务 · PfIpipIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIpipIntl.list) | 同左 | 0 |
| netease 国际业务 · PfNeteaseIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNeteaseIntl.list) | 同左 | 0 |
| oppo 国际业务 · PfOppoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOppoIntl.list) | 同左 | 0 |
| pingan 国际业务 · PfPinganIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPinganIntl.list) | 同左 | 0 |
| vivo 国际业务 · PfVivoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVivoIntl.list) | 同左 | 0 |
| xd 国际业务 · PfXdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXdIntl.list) | 同左 | 0 |
| ccb 国际业务 · PfCcbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCcbIntl.list) | 同左 | 0 |
| chinamobile 国际业务 · PfChinamobileIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChinamobileIntl.list) | 同左 | 0 |
| cmb 国际业务 · PfCmbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCmbIntl.list) | 同左 | 0 |
| deepin 国际业务 · PfDeepinIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDeepinIntl.list) | 同左 | 0 |
| citic 国际业务 · PfCiticIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCiticIntl.list) | 同左 | 0 |
| espressif 国际业务 · PfEspressifIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEspressifIntl.list) | 同左 | 0 |
| xiaohongshu 国际业务 · PfXiaohongshuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXiaohongshuIntl.list) | 同左 | 0 |
| xiaomi 国际业务 · PfXiaomiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXiaomiIntl.list) | 同左 | 0 |
| didi 国际业务 · PfDidiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDidiIntl.list) | 同左 | 0 |
| dola 国际业务 · PfDola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDola.list) | 同左 | 0 |
| jd 国际业务 · PfJdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJdIntl.list) | 同左 | 0 |
| chinaunicom 国际业务 · PfChinaunicomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChinaunicomIntl.list) | 同左 | 0 |
| ctexcel 国际业务 · PfCtexcel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCtexcel.list) | 同左 | 0 |
| kurogames 国际业务 · PfKurogamesIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKurogamesIntl.list) | 同左 | 0 |
| hypergryph 国际业务 · PfHypergryphIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHypergryphIntl.list) | 同左 | 0 |
| anker 国际业务 · PfAnkerIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAnkerIntl.list) | 同左 | 0 |
| auxgroup 国际业务 · PfAuxgroupIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAuxgroupIntl.list) | 同左 | 0 |
| bytedance-ai-!cn 国际业务 · PfBytedanceAiCn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBytedanceAiCn.list) | 同左 | 0 |
| chinatelecom 国际业务 · PfChinatelecomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChinatelecomIntl.list) | 同左 | 0 |
| googlefcm 国际业务 · PfGooglefcmIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGooglefcmIntl.list) | 同左 | 0 |
| sina 国际业务 · PfSinaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSinaIntl.list) | 同左 | 0 |
| alibabacloud 国际业务 · PfAlibabacloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAlibabacloudIntl.list) | 同左 | 0 |
| ctrip 国际业务 · PfCtripIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCtripIntl.list) | 同左 | 0 |
| aliyun 国际业务 · PfAliyunIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAliyunIntl.list) | 同左 | 0 |
| airchina 国际业务 · PfAirchinaIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAirchinaIntl.list) | 同左 | 0 |
| alibaba 国际业务 · PfAlibabaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAlibabaIntl.list) | 同左 | 0 |
| huaweicloud 国际业务 · PfHuaweicloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHuaweicloudIntl.list) | 同左 | 0 |
| icbc 国际业务 · PfIcbcIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIcbcIntl.list) | 同左 | 0 |
| huawei 国际业务 · PfHuaweiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHuaweiIntl.list) | 同左 | 0 |
| bytedance 国际业务 · PfBytedanceIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBytedanceIntl.list) | 同左 | 0 |
| qcloud 国际业务 · PfQcloudIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQcloudIntl.list) | 同左 | 0 |
| tencent 国际业务 · PfTencentIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTencentIntl.list) | 同左 | 0 |
| 其他已标注海外业务 · PfOverseasRegion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOverseasRegion.list) | 同左 | 0 |
| 已标注中国服务 · PfDomesticRegion | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfDomesticRegion.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfDomesticRegion.list) | 0 |
| GitHub · 遥测 · PfGithubTelemetry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGithubTelemetry.list) | 同左 | 0 |
| Google Drive · 云端硬盘 · PfGoogleDrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleDrive.list) | 同左 | 0 |
| Gmail · 邮箱 · PfGoogleGmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleGmail.list) | 同左 | 0 |
| Google Maps · 地图 · PfGoogleMaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleMaps.list) | 同左 | 0 |
| Microsoft 365 · 门户与 Office 网页版 · PfMicrosoft365 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMicrosoft365.list) | 同左 | 0 |
| YouTube Music · 音乐入口 · PfYoutubeMusic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYoutubeMusic.list) | 同左 | 0 |
| Steam 社区 · PfSteamCommunity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteamCommunity.list) | 同左 | 0 |
| Steam 商店 · PfSteamStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteamStore.list) | 同左 | 0 |
| 0x0 · Pf0x0 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf0x0.list) | 同左 | 0 |
| 4pda · Pf4pda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf4pda.list) | 同左 | 0 |
| adblockplus · PfAdblockplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdblockplus.list) | 同左 | 0 |
| addtoany · PfAddtoany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAddtoany.list) | 同左 | 0 |
| anandtech · PfAnandtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAnandtech.list) | 同左 | 0 |
| apkcombo · PfApkcombo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfApkcombo.list) | 同左 | 0 |
| aptoide · PfAptoide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAptoide.list) | 同左 | 0 |
| betterexplained · PfBetterexplained | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBetterexplained.list) | 同左 | 0 |
| brilliant · PfBrilliant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBrilliant.list) | 同左 | 0 |
| btdig · PfBtdig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBtdig.list) | 同左 | 0 |
| casimages · PfCasimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCasimages.list) | 同左 | 0 |
| cerebras · PfCerebras | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCerebras.list) | 同左 | 0 |
| chatango · PfChatango | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChatango.list) | 同左 | 0 |
| chinapower · PfChinapower | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChinapower.list) | 同左 | 0 |
| cloudconvert · PfCloudconvert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCloudconvert.list) | 同左 | 0 |
| code · PfCode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCode.list) | 同左 | 0 |
| codecademy · PfCodecademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCodecademy.list) | 同左 | 0 |
| codeforces · PfCodeforces | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCodeforces.list) | 同左 | 0 |
| comfy-ui-launcher · PfComfyUiLauncher | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfComfyUiLauncher.list) | 同左 | 0 |
| craigslist · PfCraigslist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCraigslist.list) | 同左 | 0 |
| cuttly · PfCuttly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCuttly.list) | 同左 | 0 |
| decryptipastore · PfDecryptipastore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDecryptipastore.list) | 同左 | 0 |
| demonoid · PfDemonoid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDemonoid.list) | 同左 | 0 |
| ebuyer · PfEbuyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEbuyer.list) | 同左 | 0 |
| egghead · PfEgghead | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEgghead.list) | 同左 | 0 |
| electron · PfElectron | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfElectron.list) | 同左 | 0 |
| epicbrowser · PfEpicbrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEpicbrowser.list) | 同左 | 0 |
| evernote · PfEvernote | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEvernote.list) | 同左 | 0 |
| fanfiction · PfFanfiction | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFanfiction.list) | 同左 | 0 |
| faststone · PfFaststone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFaststone.list) | 同左 | 0 |
| feedly · PfFeedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFeedly.list) | 同左 | 0 |
| Figma · PfFigma | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFigma.list) | 同左 | 0 |
| fontexplorer · PfFontexplorer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFontexplorer.list) | 同左 | 0 |
| fontsinuse · PfFontsinuse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFontsinuse.list) | 同左 | 0 |
| freecodecamp · PfFreecodecamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFreecodecamp.list) | 同左 | 0 |
| freenode · PfFreenode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFreenode.list) | 同左 | 0 |
| gandi · PfGandi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGandi.list) | 同左 | 0 |
| gfycat · PfGfycat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGfycat.list) | 同左 | 0 |
| glyphs · PfGlyphs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGlyphs.list) | 同左 | 0 |
| gofundme · PfGofundme | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGofundme.list) | 同左 | 0 |
| gravatar · PfGravatar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGravatar.list) | 同左 | 0 |
| groq · PfGroq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGroq.list) | 同左 | 0 |
| huanghuagang · PfHuanghuagang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHuanghuagang.list) | 同左 | 0 |
| hurricaneelectric · PfHurricaneelectric | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHurricaneelectric.list) | 同左 | 0 |
| iina · PfIina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIina.list) | 同左 | 0 |
| imagebam · PfImagebam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImagebam.list) | 同左 | 0 |
| imagetwist · PfImagetwist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImagetwist.list) | 同左 | 0 |
| infrapedia · PfInfrapedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfInfrapedia.list) | 同左 | 0 |
| inoreader · PfInoreader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfInoreader.list) | 同左 | 0 |
| jiyukobo · PfJiyukobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJiyukobo.list) | 同左 | 0 |
| kernel · PfKernel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKernel.list) | 同左 | 0 |
| kick · PfKick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKick.list) | 同左 | 0 |
| kindle4rss · PfKindle4rss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKindle4rss.list) | 同左 | 0 |
| laracasts · PfLaracasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLaracasts.list) | 同左 | 0 |
| lavteam · PfLavteam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLavteam.list) | 同左 | 0 |
| lifewire · PfLifewire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLifewire.list) | 同左 | 0 |
| linotype · PfLinotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLinotype.list) | 同左 | 0 |
| linux · PfLinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLinux.list) | 同左 | 0 |
| lowiro · PfLowiro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLowiro.list) | 同左 | 0 |
| masterclass · PfMasterclass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMasterclass.list) | 同左 | 0 |
| metacritic · PfMetacritic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMetacritic.list) | 同左 | 0 |
| miraheze · PfMiraheze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMiraheze.list) | 同左 | 0 |
| mocha · PfMocha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMocha.list) | 同左 | 0 |
| modrinth · PfModrinth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfModrinth.list) | 同左 | 0 |
| mytvsuper · PfMytvsuper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMytvsuper.list) | 同左 | 0 |
| mzed · PfMzed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMzed.list) | 同左 | 0 |
| neuralink · PfNeuralink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNeuralink.list) | 同左 | 0 |
| nodejs · PfNodejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNodejs.list) | 同左 | 0 |
| opencollective · PfOpencollective | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpencollective.list) | 同左 | 0 |
| paskoocheh · PfPaskoocheh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPaskoocheh.list) | 同左 | 0 |
| pastebin · PfPastebin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPastebin.list) | 同左 | 0 |
| pbs · PfPbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPbs.list) | 同左 | 0 |
| pingpe · PfPingpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPingpe.list) | 同左 | 0 |
| pixhost · PfPixhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPixhost.list) | 同左 | 0 |
| pstorage · PfPstorage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPstorage.list) | 同左 | 0 |
| quantil · PfQuantil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQuantil.list) | 同左 | 0 |
| reurl · PfReurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfReurl.list) | 同左 | 0 |
| rsshub · PfRsshub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRsshub.list) | 同左 | 0 |
| setapp · PfSetapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSetapp.list) | 同左 | 0 |
| sharethis · PfSharethis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSharethis.list) | 同左 | 0 |
| shorturl · PfShorturl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfShorturl.list) | 同左 | 0 |
| sitepoint · PfSitepoint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSitepoint.list) | 同左 | 0 |
| skillshare · PfSkillshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSkillshare.list) | 同左 | 0 |
| smena · PfSmena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSmena.list) | 同左 | 0 |
| spacemail · PfSpacemail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSpacemail.list) | 同左 | 0 |
| starfieldtech · PfStarfieldtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStarfieldtech.list) | 同左 | 0 |
| steamunlocked · PfSteamunlocked | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteamunlocked.list) | 同左 | 0 |
| steemit · PfSteemit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteemit.list) | 同左 | 0 |
| svp · PfSvp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSvp.list) | 同左 | 0 |
| taboola · PfTaboola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTaboola.list) | 同左 | 0 |
| techtimes · PfTechtimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTechtimes.list) | 同左 | 0 |
| temp-mail · PfTempMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTempMail.list) | 同左 | 0 |
| theboringcompany · PfTheboringcompany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTheboringcompany.list) | 同左 | 0 |
| tidelift · PfTidelift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTidelift.list) | 同左 | 0 |
| tinyurl · PfTinyurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTinyurl.list) | 同左 | 0 |
| torproject · PfTorproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTorproject.list) | 同左 | 0 |
| trustwallet · PfTrustwallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTrustwallet.list) | 同左 | 0 |
| trustwave · PfTrustwave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTrustwave.list) | 同左 | 0 |
| tsquare · PfTsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTsquare.list) | 同左 | 0 |
| tumblr · PfTumblr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTumblr.list) | 同左 | 0 |
| tvdb · PfTvdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTvdb.list) | 同左 | 0 |
| twca · PfTwca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTwca.list) | 同左 | 0 |
| typenetwork · PfTypenetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTypenetwork.list) | 同左 | 0 |
| typography · PfTypography | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTypography.list) | 同左 | 0 |
| udacity · PfUdacity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUdacity.list) | 同左 | 0 |
| vultr · PfVultr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVultr.list) | 同左 | 0 |
| w3schools · PfW3schools | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfW3schools.list) | 同左 | 0 |
| webtype · PfWebtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWebtype.list) | 同左 | 0 |
| wikihow · PfWikihow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWikihow.list) | 同左 | 0 |
| windy · PfWindy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWindy.list) | 同左 | 0 |
| wish · PfWish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWish.list) | 同左 | 0 |
| xdty · PfXdty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXdty.list) | 同左 | 0 |
| xingrz · PfXingrz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXingrz.list) | 同左 | 0 |
| ynoproject · PfYnoproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYnoproject.list) | 同左 | 0 |
| zotero · PfZotero | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZotero.list) | 同左 | 0 |
| 4plebs · Pf4plebs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf4plebs.list) | 同左 | 0 |
| 7tv · Pf7tv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf7tv.list) | 同左 | 0 |
| 928plus · Pf928plus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf928plus.list) | 同左 | 0 |
| accuweather · PfAccuweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAccuweather.list) | 同左 | 0 |
| actalis · PfActalis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfActalis.list) | 同左 | 0 |
| adblock · PfAdblock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdblock.list) | 同左 | 0 |
| afp · PfAfp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAfp.list) | 同左 | 0 |
| anon-v · PfAnonV | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAnonV.list) | 同左 | 0 |
| ap · PfAp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAp.list) | 同左 | 0 |
| apa · PfApa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfApa.list) | 同左 | 0 |
| apkmirror · PfApkmirror | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfApkmirror.list) | 同左 | 0 |
| artstation · PfArtstation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfArtstation.list) | 同左 | 0 |
| asproex · PfAsproex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAsproex.list) | 同左 | 0 |
| bandcamp · PfBandcamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBandcamp.list) | 同左 | 0 |
| bdsmhub · PfBdsmhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBdsmhub.list) | 同左 | 0 |
| betboom · PfBetboom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBetboom.list) | 同左 | 0 |
| bitflyer · PfBitflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBitflyer.list) | 同左 | 0 |
| blurams · PfBlurams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBlurams.list) | 同左 | 0 |
| books · PfBooks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBooks.list) | 同左 | 0 |
| boomerang · PfBoomerang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBoomerang.list) | 同左 | 0 |
| bootstrap · PfBootstrap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBootstrap.list) | 同左 | 0 |
| boslife · PfBoslife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBoslife.list) | 同左 | 0 |
| boxun · PfBoxun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBoxun.list) | 同左 | 0 |
| buymeacoffee · PfBuymeacoffee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBuymeacoffee.list) | 同左 | 0 |
| c-span · PfCSpan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCSpan.list) | 同左 | 0 |
| camwhores · PfCamwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCamwhores.list) | 同左 | 0 |
| catchplay · PfCatchplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCatchplay.list) | 同左 | 0 |
| cdn77 · PfCdn77 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCdn77.list) | 同左 | 0 |
| ceno · PfCeno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCeno.list) | 同左 | 0 |
| certinomis · PfCertinomis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCertinomis.list) | 同左 | 0 |
| chegg · PfChegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChegg.list) | 同左 | 0 |
| chesscom · PfChesscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChesscom.list) | 同左 | 0 |
| citizenlab · PfCitizenlab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCitizenlab.list) | 同左 | 0 |
| cloudflare-ipfs · PfCloudflareIpfs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCloudflareIpfs.list) | 同左 | 0 |
| cloudinary · PfCloudinary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCloudinary.list) | 同左 | 0 |
| cloudns · PfCloudns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCloudns.list) | 同左 | 0 |
| codeberg · PfCodeberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCodeberg.list) | 同左 | 0 |
| comodo · PfComodo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfComodo.list) | 同左 | 0 |
| contentful · PfContentful | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfContentful.list) | 同左 | 0 |
| coupang · PfCoupang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCoupang.list) | 同左 | 0 |
| csis · PfCsis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCsis.list) | 同左 | 0 |
| cuinc · PfCuinc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCuinc.list) | 同左 | 0 |
| curseforge · PfCurseforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCurseforge.list) | 同左 | 0 |
| cybertrust · PfCybertrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCybertrust.list) | 同左 | 0 |
| cylink · PfCylink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCylink.list) | 同左 | 0 |
| dandanplay · PfDandanplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDandanplay.list) | 同左 | 0 |
| dandanzan · PfDandanzan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDandanzan.list) | 同左 | 0 |
| deezer · PfDeezer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDeezer.list) | 同左 | 0 |
| deribit · PfDeribit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDeribit.list) | 同左 | 0 |
| digitalplayground · PfDigitalplayground | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDigitalplayground.list) | 同左 | 0 |
| dmit · PfDmit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDmit.list) | 同左 | 0 |
| doi · PfDoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDoi.list) | 同左 | 0 |
| dribbble · PfDribbble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDribbble.list) | 同左 | 0 |
| duyaoss · PfDuyaoss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDuyaoss.list) | 同左 | 0 |
| dw · PfDw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDw.list) | 同左 | 0 |
| edx · PfEdx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEdx.list) | 同左 | 0 |
| eneba · PfEneba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEneba.list) | 同左 | 0 |
| entermediadb · PfEntermediadb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEntermediadb.list) | 同左 | 0 |
| fans66 · PfFans66 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFans66.list) | 同左 | 0 |
| fastlane · PfFastlane | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFastlane.list) | 同左 | 0 |
| filimo · PfFilimo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFilimo.list) | 同左 | 0 |
| flatpak · PfFlatpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFlatpak.list) | 同左 | 0 |
| flibusta · PfFlibusta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFlibusta.list) | 同左 | 0 |
| flowwow · PfFlowwow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFlowwow.list) | 同左 | 0 |
| fontawesome · PfFontawesome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFontawesome.list) | 同左 | 0 |
| fonts · PfFonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFonts.list) | 同左 | 0 |
| forbes · PfForbes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfForbes.list) | 同左 | 0 |
| freebuff · PfFreebuff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFreebuff.list) | 同左 | 0 |
| fzdm · PfFzdm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFzdm.list) | 同左 | 0 |
| ggsel · PfGgsel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGgsel.list) | 同左 | 0 |
| giffgaff · PfGiffgaff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGiffgaff.list) | 同左 | 0 |
| gitbook · PfGitbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGitbook.list) | 同左 | 0 |
| GitHub1s · PfGithub1s | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGithub1s.list) | 同左 | 0 |
| globalvoices · PfGlobalvoices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGlobalvoices.list) | 同左 | 0 |
| goodreads · PfGoodreads | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoodreads.list) | 同左 | 0 |
| goqsystem · PfGoqsystem | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoqsystem.list) | 同左 | 0 |
| grafanalabs · PfGrafanalabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGrafanalabs.list) | 同左 | 0 |
| habr · PfHabr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHabr.list) | 同左 | 0 |
| haveibeenpwned · PfHaveibeenpwned | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHaveibeenpwned.list) | 同左 | 0 |
| heyzo · PfHeyzo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHeyzo.list) | 同左 | 0 |
| hitun · PfHitun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHitun.list) | 同左 | 0 |
| hkgolden · PfHkgolden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkgolden.list) | 同左 | 0 |
| hm · PfHm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHm.list) | 同左 | 0 |
| homebrew · PfHomebrew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHomebrew.list) | 同左 | 0 |
| homedepot · PfHomedepot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHomedepot.list) | 同左 | 0 |
| hongkongpost · PfHongkongpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHongkongpost.list) | 同左 | 0 |
| hubblephone · PfHubblephone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHubblephone.list) | 同左 | 0 |
| humblebundle · PfHumblebundle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHumblebundle.list) | 同左 | 0 |
| illgames · PfIllgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIllgames.list) | 同左 | 0 |
| illusion · PfIllusion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIllusion.list) | 同左 | 0 |
| imageshack · PfImageshack | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImageshack.list) | 同左 | 0 |
| imgix · PfImgix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImgix.list) | 同左 | 0 |
| isgd · PfIsgd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIsgd.list) | 同左 | 0 |
| itchio · PfItchio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfItchio.list) | 同左 | 0 |
| ixsystems · PfIxsystems | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIxsystems.list) | 同左 | 0 |
| iyf · PfIyf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIyf.list) | 同左 | 0 |
| javcc · PfJavcc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJavcc.list) | 同左 | 0 |
| javwide · PfJavwide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJavwide.list) | 同左 | 0 |
| johren · PfJohren | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJohren.list) | 同左 | 0 |
| keybase · PfKeybase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKeybase.list) | 同左 | 0 |
| khanacademy · PfKhanacademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKhanacademy.list) | 同左 | 0 |
| kingkonglive · PfKingkonglive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKingkonglive.list) | 同左 | 0 |
| kodi · PfKodi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKodi.list) | 同左 | 0 |
| konachan · PfKonachan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKonachan.list) | 同左 | 0 |
| kraken · PfKraken | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKraken.list) | 同左 | 0 |
| kubakuba · PfKubakuba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKubakuba.list) | 同左 | 0 |
| kubernetes · PfKubernetes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKubernetes.list) | 同左 | 0 |
| kucoin · PfKucoin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKucoin.list) | 同左 | 0 |
| lantern · PfLantern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLantern.list) | 同左 | 0 |
| lethalhardcore · PfLethalhardcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLethalhardcore.list) | 同左 | 0 |
| liberapay · PfLiberapay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLiberapay.list) | 同左 | 0 |
| librewolf · PfLibrewolf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLibrewolf.list) | 同左 | 0 |
| lihkg · PfLihkg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLihkg.list) | 同左 | 0 |
| linguee · PfLinguee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLinguee.list) | 同左 | 0 |
| linuxdo · PfLinuxdo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLinuxdo.list) | 同左 | 0 |
| lisiku · PfLisiku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLisiku.list) | 同左 | 0 |
| livejournal · PfLivejournal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLivejournal.list) | 同左 | 0 |
| liveperson · PfLiveperson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLiveperson.list) | 同左 | 0 |
| localbitcoins · PfLocalbitcoins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLocalbitcoins.list) | 同左 | 0 |
| londonreal · PfLondonreal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLondonreal.list) | 同左 | 0 |
| ltn · PfLtn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLtn.list) | 同左 | 0 |
| manhuagui · PfManhuagui | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfManhuagui.list) | 同左 | 0 |
| manoto · PfManoto | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfManoto.list) | 同左 | 0 |
| manus · PfManus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfManus.list) | 同左 | 0 |
| mapbox · PfMapbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMapbox.list) | 同左 | 0 |
| mediascope-ru · PfMediascopeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMediascopeRu.list) | 同左 | 0 |
| medium · PfMedium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMedium.list) | 同左 | 0 |
| meduza · PfMeduza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMeduza.list) | 同左 | 0 |
| mobile01 · PfMobile01 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMobile01.list) | 同左 | 0 |
| mongodb · PfMongodb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMongodb.list) | 同左 | 0 |
| morisawa · PfMorisawa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMorisawa.list) | 同左 | 0 |
| mosmetro · PfMosmetro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMosmetro.list) | 同左 | 0 |
| moxing · PfMoxing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMoxing.list) | 同左 | 0 |
| msi · PfMsi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMsi.list) | 同左 | 0 |
| mubi · PfMubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMubi.list) | 同左 | 0 |
| musixmatch · PfMusixmatch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMusixmatch.list) | 同左 | 0 |
| mydirtyhobby · PfMydirtyhobby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMydirtyhobby.list) | 同左 | 0 |
| myfonts · PfMyfonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMyfonts.list) | 同左 | 0 |
| myoffice-ru · PfMyofficeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMyofficeRu.list) | 同左 | 0 |
| myradio · PfMyradio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMyradio.list) | 同左 | 0 |
| neowin · PfNeowin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNeowin.list) | 同左 | 0 |
| newegg · PfNewegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNewegg.list) | 同左 | 0 |
| newgrounds · PfNewgrounds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNewgrounds.list) | 同左 | 0 |
| nexo · PfNexo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNexo.list) | 同左 | 0 |
| nexusmods · PfNexusmods | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNexusmods.list) | 同左 | 0 |
| nginx · PfNginx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNginx.list) | 同左 | 0 |
| nikkan-gendai · PfNikkanGendai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNikkanGendai.list) | 同左 | 0 |
| nist · PfNist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNist.list) | 同左 | 0 |
| nordstrom · PfNordstrom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNordstrom.list) | 同左 | 0 |
| nordvpn · PfNordvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNordvpn.list) | 同左 | 0 |
| nutaku · PfNutaku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNutaku.list) | 同左 | 0 |
| nyaa · PfNyaa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNyaa.list) | 同左 | 0 |
| okaapps · PfOkaapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOkaapps.list) | 同左 | 0 |
| op · PfOp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOp.list) | 同左 | 0 |
| openrec · PfOpenrec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpenrec.list) | 同左 | 0 |
| openweather · PfOpenweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpenweather.list) | 同左 | 0 |
| openwrt · PfOpenwrt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpenwrt.list) | 同左 | 0 |
| organicmaps · PfOrganicmaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOrganicmaps.list) | 同左 | 0 |
| oskelly · PfOskelly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOskelly.list) | 同左 | 0 |
| pagecdn · PfPagecdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPagecdn.list) | 同左 | 0 |
| pandanet · PfPandanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPandanet.list) | 同左 | 0 |
| paofuyun · PfPaofuyun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPaofuyun.list) | 同左 | 0 |
| pawchive · PfPawchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPawchive.list) | 同左 | 0 |
| osu · PfOsu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOsu.list) | 同左 | 0 |
| peppy · PfPeppy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPeppy.list) | 同左 | 0 |
| pinggy · PfPinggy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPinggy.list) | 同左 | 0 |
| pingsx · PfPingsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPingsx.list) | 同左 | 0 |
| pinkcore · PfPinkcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPinkcore.list) | 同左 | 0 |
| playcover · PfPlaycover | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPlaycover.list) | 同左 | 0 |
| plutotv · PfPlutotv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPlutotv.list) | 同左 | 0 |
| pocketcasts · PfPocketcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPocketcasts.list) | 同左 | 0 |
| poe · PfPoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPoe.list) | 同左 | 0 |
| polocloud · PfPolocloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPolocloud.list) | 同左 | 0 |
| polymer · PfPolymer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPolymer.list) | 同左 | 0 |
| pornpros · PfPornpros | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPornpros.list) | 同左 | 0 |
| postimages · PfPostimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPostimages.list) | 同左 | 0 |
| projectsekai · PfProjectsekai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfProjectsekai.list) | 同左 | 0 |
| proquest · PfProquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfProquest.list) | 同左 | 0 |
| pubmatic · PfPubmatic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPubmatic.list) | 同左 | 0 |
| qt · PfQt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQt.list) | 同左 | 0 |
| reabble · PfReabble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfReabble.list) | 同左 | 0 |
| realitykings · PfRealitykings | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRealitykings.list) | 同左 | 0 |
| realtype · PfRealtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRealtype.list) | 同左 | 0 |
| rebrandly · PfRebrandly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRebrandly.list) | 同左 | 0 |
| redhat · PfRedhat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRedhat.list) | 同左 | 0 |
| redis · PfRedis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRedis.list) | 同左 | 0 |
| rthk · PfRthk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRthk.list) | 同左 | 0 |
| ruby · PfRuby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRuby.list) | 同左 | 0 |
| ruleoflaw · PfRuleoflaw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRuleoflaw.list) | 同左 | 0 |
| rumble · PfRumble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRumble.list) | 同左 | 0 |
| ruten · PfRuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRuten.list) | 同左 | 0 |
| safepal · PfSafepal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSafepal.list) | 同左 | 0 |
| scala · PfScala | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfScala.list) | 同左 | 0 |
| sciencedirect · PfSciencedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSciencedirect.list) | 同左 | 0 |
| scmp · PfScmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfScmp.list) | 同左 | 0 |
| sehuatang · PfSehuatang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSehuatang.list) | 同左 | 0 |
| servicepipe · PfServicepipe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfServicepipe.list) | 同左 | 0 |
| setn · PfSetn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSetn.list) | 同左 | 0 |
| shadowsockscom · PfShadowsockscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfShadowsockscom.list) | 同左 | 0 |
| shireyishunjian · PfShireyishunjian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfShireyishunjian.list) | 同左 | 0 |
| showtimeanytime · PfShowtimeanytime | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfShowtimeanytime.list) | 同左 | 0 |
| skyeng · PfSkyeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSkyeng.list) | 同左 | 0 |
| smtiaojiaoshi · PfSmtiaojiaoshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSmtiaojiaoshi.list) | 同左 | 0 |
| snapcraft · PfSnapcraft | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSnapcraft.list) | 同左 | 0 |
| softether · PfSoftether | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSoftether.list) | 同左 | 0 |
| sokolov · PfSokolov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSokolov.list) | 同左 | 0 |
| sourcehut · PfSourcehut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSourcehut.list) | 同左 | 0 |
| soyjakparty · PfSoyjakparty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSoyjakparty.list) | 同左 | 0 |
| spaceship · PfSpaceship | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSpaceship.list) | 同左 | 0 |
| spacex · PfSpacex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSpacex.list) | 同左 | 0 |
| spiceworks · PfSpiceworks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSpiceworks.list) | 同左 | 0 |
| squirrelvpn · PfSquirrelvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSquirrelvpn.list) | 同左 | 0 |
| sslcom · PfSslcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSslcom.list) | 同左 | 0 |
| st · PfSt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSt.list) | 同左 | 0 |
| stackpath · PfStackpath | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStackpath.list) | 同左 | 0 |
| startpage · PfStartpage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStartpage.list) | 同左 | 0 |
| streamable · PfStreamable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStreamable.list) | 同左 | 0 |
| subscene · PfSubscene | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSubscene.list) | 同左 | 0 |
| suno · PfSuno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSuno.list) | 同左 | 0 |
| surflite · PfSurflite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSurflite.list) | 同左 | 0 |
| suruga-ya · PfSurugaYa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSurugaYa.list) | 同左 | 0 |
| symantec · PfSymantec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSymantec.list) | 同左 | 0 |
| techpowerup · PfTechpowerup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTechpowerup.list) | 同左 | 0 |
| ted · PfTed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTed.list) | 同左 | 0 |
| theinitium · PfTheinitium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTheinitium.list) | 同左 | 0 |
| Threads · PfThreads | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfThreads.list) | 同左 | 0 |
| tokyo-sports · PfTokyoSports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTokyoSports.list) | 同左 | 0 |
| translatewiki · PfTranslatewiki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTranslatewiki.list) | 同左 | 0 |
| trello · PfTrello | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTrello.list) | 同左 | 0 |
| tube8 · PfTube8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTube8.list) | 同左 | 0 |
| typekit · PfTypekit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTypekit.list) | 同左 | 0 |
| udemy · PfUdemy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUdemy.list) | 同左 | 0 |
| usersdrive · PfUsersdrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUsersdrive.list) | 同左 | 0 |
| v8 · PfV8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfV8.list) | 同左 | 0 |
| volmoe · PfVolmoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVolmoe.list) | 同左 | 0 |
| wallhaven · PfWallhaven | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWallhaven.list) | 同左 | 0 |
| watchout · PfWatchout | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWatchout.list) | 同左 | 0 |
| whoosh · PfWhoosh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWhoosh.list) | 同左 | 0 |
| wikidot · PfWikidot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWikidot.list) | 同左 | 0 |
| wise · PfWise | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWise.list) | 同左 | 0 |
| wwe · PfWwe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWwe.list) | 同左 | 0 |
| wynd · PfWynd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWynd.list) | 同左 | 0 |
| yadro · PfYadro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYadro.list) | 同左 | 0 |
| ycombinator · PfYcombinator | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYcombinator.list) | 同左 | 0 |
| youjizz · PfYoujizz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYoujizz.list) | 同左 | 0 |
| z3x-team · PfZ3xTeam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZ3xTeam.list) | 同左 | 0 |
| zeplin · PfZeplin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZeplin.list) | 同左 | 0 |
| 4chan · Pf4chan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf4chan.list) | 同左 | 0 |
| 5ch · Pf5ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf5ch.list) | 同左 | 0 |
| acer · PfAcer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAcer.list) | 同左 | 0 |
| addthis · PfAddthis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAddthis.list) | 同左 | 0 |
| aerogard · PfAerogard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAerogard.list) | 同左 | 0 |
| amazontrust · PfAmazontrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAmazontrust.list) | 同左 | 0 |
| aparat · PfAparat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAparat.list) | 同左 | 0 |
| asobo · PfAsobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAsobo.list) | 同左 | 0 |
| aviasales · PfAviasales | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAviasales.list) | 同左 | 0 |
| avmoo · PfAvmoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAvmoo.list) | 同左 | 0 |
| bamtech · PfBamtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBamtech.list) | 同左 | 0 |
| bangumi · PfBangumi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBangumi.list) | 同左 | 0 |
| bestchange · PfBestchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBestchange.list) | 同左 | 0 |
| bitly · PfBitly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBitly.list) | 同左 | 0 |
| bitsquare · PfBitsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBitsquare.list) | 同左 | 0 |
| blender · PfBlender | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBlender.list) | 同左 | 0 |
| bluearchive · PfBluearchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBluearchive.list) | 同左 | 0 |
| bluesky · PfBluesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBluesky.list) | 同左 | 0 |
| booking · PfBooking | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBooking.list) | 同左 | 0 |
| cavporn · PfCavporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfCavporn.list) | 同左 | 0 |
| cdek · PfCdek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCdek.list) | 同左 | 0 |
| certum · PfCertum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCertum.list) | 同左 | 0 |
| ck101 · PfCk101 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCk101.list) | 同左 | 0 |
| clearasil · PfClearasil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfClearasil.list) | 同左 | 0 |
| clearbit · PfClearbit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfClearbit.list) | 同左 | 0 |
| clips4sale · PfClips4sale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfClips4sale.list) | 同左 | 0 |
| clubhouse · PfClubhouse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfClubhouse.list) | 同左 | 0 |
| cnbc · PfCnbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCnbc.list) | 同左 | 0 |
| cnbeta · PfCnbeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCnbeta.list) | 同左 | 0 |
| coinone · PfCoinone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCoinone.list) | 同左 | 0 |
| coomer · PfCoomer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCoomer.list) | 同左 | 0 |
| costco · PfCostco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCostco.list) | 同左 | 0 |
| dailymotion · PfDailymotion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDailymotion.list) | 同左 | 0 |
| dart · PfDart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDart.list) | 同左 | 0 |
| debian · PfDebian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDebian.list) | 同左 | 0 |
| deviantart · PfDeviantart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDeviantart.list) | 同左 | 0 |
| discourse · PfDiscourse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDiscourse.list) | 同左 | 0 |
| discoveryplus · PfDiscoveryplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDiscoveryplus.list) | 同左 | 0 |
| divar · PfDivar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDivar.list) | 同左 | 0 |
| dmm-porn · PfDmmPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDmmPorn.list) | 同左 | 0 |
| dslreports · PfDslreports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDslreports.list) | 同左 | 0 |
| dsn-host · PfDsnHost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDsnHost.list) | 同左 | 0 |
| eduhk · PfEduhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEduhk.list) | 同左 | 0 |
| elevenlabs · PfElevenlabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfElevenlabs.list) | 同左 | 0 |
| embedly · PfEmbedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEmbedly.list) | 同左 | 0 |
| escapefromtarkov · PfEscapefromtarkov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEscapefromtarkov.list) | 同左 | 0 |
| esri · PfEsri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEsri.list) | 同左 | 0 |
| faceit · PfFaceit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFaceit.list) | 同左 | 0 |
| fflogs · PfFflogs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFflogs.list) | 同左 | 0 |
| fibank · PfFibank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFibank.list) | 同左 | 0 |
| flutter · PfFlutter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFlutter.list) | 同左 | 0 |
| flyio · PfFlyio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFlyio.list) | 同左 | 0 |
| formula1 · PfFormula1 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFormula1.list) | 同左 | 0 |
| ftv · PfFtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFtv.list) | 同左 | 0 |
| funpay · PfFunpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFunpay.list) | 同左 | 0 |
| gamesplanet · PfGamesplanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGamesplanet.list) | 同左 | 0 |
| haskell · PfHaskell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHaskell.list) | 同左 | 0 |
| hcaptcha · PfHcaptcha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHcaptcha.list) | 同左 | 0 |
| hkbu · PfHkbu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkbu.list) | 同左 | 0 |
| hkedcity · PfHkedcity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkedcity.list) | 同左 | 0 |
| Hugging Face · PfHuggingface | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHuggingface.list) | 同左 | 0 |
| icloudprivaterelay · PfIcloudprivaterelay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIcloudprivaterelay.list) | 同左 | 0 |
| ideco-ru · PfIdecoRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIdecoRu.list) | 同左 | 0 |
| identrust · PfIdentrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIdentrust.list) | 同左 | 0 |
| imagecurl · PfImagecurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImagecurl.list) | 同左 | 0 |
| imgbb · PfImgbb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImgbb.list) | 同左 | 0 |
| imgur · PfImgur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImgur.list) | 同左 | 0 |
| infowars · PfInfowars | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfInfowars.list) | 同左 | 0 |
| inshot · PfInshot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfInshot.list) | 同左 | 0 |
| internet-archive · PfInternetArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfInternetArchive.list) | 同左 | 0 |
| jable · PfJable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJable.list) | 同左 | 0 |
| java · PfJava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJava.list) | 同左 | 0 |
| javbus · PfJavbus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJavbus.list) | 同左 | 0 |
| jetbrains-ai · PfJetbrainsAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJetbrainsAi.list) | 同左 | 0 |
| jquery · PfJquery | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJquery.list) | 同左 | 0 |
| jsdelivr · PfJsdelivr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJsdelivr.list) | 同左 | 0 |
| justav · PfJustav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJustav.list) | 同左 | 0 |
| kemono · PfKemono | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKemono.list) | 同左 | 0 |
| kktv · PfKktv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKktv.list) | 同左 | 0 |
| lastpass · PfLastpass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLastpass.list) | 同左 | 0 |
| letsencrypt · PfLetsencrypt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLetsencrypt.list) | 同左 | 0 |
| lighter · PfLighter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLighter.list) | 同左 | 0 |
| localizejs · PfLocalizejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLocalizejs.list) | 同左 | 0 |
| louisvuitton · PfLouisvuitton | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLouisvuitton.list) | 同左 | 0 |
| mixi · PfMixi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMixi.list) | 同左 | 0 |
| mvideo · PfMvideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMvideo.list) | 同左 | 0 |
| n26 · PfN26 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfN26.list) | 同左 | 0 |
| n3ro · PfN3ro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfN3ro.list) | 同左 | 0 |
| netflav · PfNetflav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNetflav.list) | 同左 | 0 |
| nexitally · PfNexitally | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNexitally.list) | 同左 | 0 |
| nicegram · PfNicegram | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNicegram.list) | 同左 | 0 |
| npmjs · PfNpmjs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNpmjs.list) | 同左 | 0 |
| nypost · PfNypost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNypost.list) | 同左 | 0 |
| ogury · PfOgury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOgury.list) | 同左 | 0 |
| playboy · PfPlayboy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPlayboy.list) | 同左 | 0 |
| positive-technologies · PfPositiveTechnologies | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPositiveTechnologies.list) | 同左 | 0 |
| ptt · PfPtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPtt.list) | 同左 | 0 |
| pugpig · PfPugpig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPugpig.list) | 同左 | 0 |
| quip · PfQuip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQuip.list) | 同左 | 0 |
| radiko · PfRadiko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRadiko.list) | 同左 | 0 |
| scaleflex · PfScaleflex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfScaleflex.list) | 同左 | 0 |
| scenesource · PfScenesource | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfScenesource.list) | 同左 | 0 |
| scp · PfScp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfScp.list) | 同左 | 0 |
| secom · PfSecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSecom.list) | 同左 | 0 |
| slideshare · PfSlideshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSlideshare.list) | 同左 | 0 |
| soundcloud · PfSoundcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSoundcloud.list) | 同左 | 0 |
| spankbang · PfSpankbang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSpankbang.list) | 同左 | 0 |
| ssrcloud · PfSsrcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSsrcloud.list) | 同左 | 0 |
| steaminventoryhelper · PfSteaminventoryhelper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteaminventoryhelper.list) | 同左 | 0 |
| straitsx · PfStraitsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStraitsx.list) | 同左 | 0 |
| strikingly · PfStrikingly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStrikingly.list) | 同左 | 0 |
| swag · PfSwag | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSwag.list) | 同左 | 0 |
| t2-ru · PfT2Ru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfT2Ru.list) | 同左 | 0 |
| tailscale · PfTailscale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTailscale.list) | 同左 | 0 |
| target · PfTarget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTarget.list) | 同左 | 0 |
| teamspeak · PfTeamspeak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTeamspeak.list) | 同左 | 0 |
| telekom · PfTelekom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTelekom.list) | 同左 | 0 |
| termux · PfTermux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTermux.list) | 同左 | 0 |
| thetype · PfThetype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfThetype.list) | 同左 | 0 |
| tidal · PfTidal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTidal.list) | 同左 | 0 |
| tokyo-toshokan · PfTokyoToshokan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTokyoToshokan.list) | 同左 | 0 |
| tonec · PfTonec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTonec.list) | 同左 | 0 |
| tor · PfTor | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTor.list) | 同左 | 0 |
| trackernetwork · PfTrackernetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTrackernetwork.list) | 同左 | 0 |
| truyen-hentai · PfTruyenHentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTruyenHentai.list) | 同左 | 0 |
| twilio · PfTwilio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTwilio.list) | 同左 | 0 |
| uber · PfUber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUber.list) | 同左 | 0 |
| v2ex · PfV2ex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfV2ex.list) | 同左 | 0 |
| v2ray · PfV2ray | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfV2ray.list) | 同左 | 0 |
| vpngate · PfVpngate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVpngate.list) | 同左 | 0 |
| vrcdn · PfVrcdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVrcdn.list) | 同左 | 0 |
| vrchat · PfVrchat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVrchat.list) | 同左 | 0 |
| winline · PfWinline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWinline.list) | 同左 | 0 |
| wistia · PfWistia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWistia.list) | 同左 | 0 |
| youmind · PfYoumind | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYoumind.list) | 同左 | 0 |
| zaobao · PfZaobao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZaobao.list) | 同左 | 0 |
| Zoom · PfZoom | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZoom.list) | 同左 | 0 |
| zynga · PfZynga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZynga.list) | 同左 | 0 |
| 2ch · Pf2ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf2ch.list) | 同左 | 0 |
| 54647 · Pf54647 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf54647.list) | 同左 | 0 |
| abc · PfAbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAbc.list) | 同左 | 0 |
| adjust · PfAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdjust.list) | 同左 | 0 |
| anaconda · PfAnaconda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAnaconda.list) | 同左 | 0 |
| Android · PfAndroid | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAndroid.list) | 同左 | 0 |
| apple-podcasts · PfApplePodcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfApplePodcasts.list) | 同左 | 0 |
| archiveofourown · PfArchiveofourown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfArchiveofourown.list) | 同左 | 0 |
| arphic · PfArphic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfArphic.list) | 同左 | 0 |
| asus · PfAsus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAsus.list) | 同左 | 0 |
| barrons · PfBarrons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBarrons.list) | 同左 | 0 |
| bilibili2 · PfBilibili2 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfBilibili2.list) | 同左 | 0 |
| boboporn · PfBoboporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBoboporn.list) | 同左 | 0 |
| bttzyw · PfBttzyw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBttzyw.list) | 同左 | 0 |
| cityu-hk · PfCityuHk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCityuHk.list) | 同左 | 0 |
| cloudcone · PfCloudcone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCloudcone.list) | 同左 | 0 |
| collabora · PfCollabora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCollabora.list) | 同左 | 0 |
| comfy · PfComfy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfComfy.list) | 同左 | 0 |
| coursera · PfCoursera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCoursera.list) | 同左 | 0 |
| creativecommons · PfCreativecommons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCreativecommons.list) | 同左 | 0 |
| dcard · PfDcard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDcard.list) | 同左 | 0 |
| disqus · PfDisqus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDisqus.list) | 同左 | 0 |
| dlercloud · PfDlercloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDlercloud.list) | 同左 | 0 |
| dowjones · PfDowjones | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDowjones.list) | 同左 | 0 |
| dzen · PfDzen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDzen.list) | 同左 | 0 |
| economist · PfEconomist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEconomist.list) | 同左 | 0 |
| embark · PfEmbark | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEmbark.list) | 同左 | 0 |
| emojipedia · PfEmojipedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEmojipedia.list) | 同左 | 0 |
| envato · PfEnvato | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEnvato.list) | 同左 | 0 |
| ethereum · PfEthereum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEthereum.list) | 同左 | 0 |
| f-droid · PfFDroid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFDroid.list) | 同左 | 0 |
| fonbet · PfFonbet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFonbet.list) | 同左 | 0 |
| fontshop · PfFontshop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFontshop.list) | 同左 | 0 |
| gimy · PfGimy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGimy.list) | 同左 | 0 |
| hentaivn · PfHentaivn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHentaivn.list) | 同左 | 0 |
| hku · PfHku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHku.list) | 同左 | 0 |
| hkust · PfHkust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkust.list) | 同左 | 0 |
| imperialcollege · PfImperialcollege | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImperialcollege.list) | 同左 | 0 |
| intercom · PfIntercom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIntercom.list) | 同左 | 0 |
| japonx · PfJaponx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJaponx.list) | 同左 | 0 |
| jfrog · PfJfrog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJfrog.list) | 同左 | 0 |
| justmysocks · PfJustmysocks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJustmysocks.list) | 同左 | 0 |
| kaggle · PfKaggle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKaggle.list) | 同左 | 0 |
| lastfm · PfLastfm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLastfm.list) | 同左 | 0 |
| ligastavok · PfLigastavok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLigastavok.list) | 同左 | 0 |
| madshi · PfMadshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMadshi.list) | 同左 | 0 |
| magnit · PfMagnit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMagnit.list) | 同左 | 0 |
| mailcom · PfMailcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMailcom.list) | 同左 | 0 |
| matters · PfMatters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMatters.list) | 同左 | 0 |
| Messenger · PfMessenger | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMessenger.list) | 同左 | 0 |
| mikrotik · PfMikrotik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMikrotik.list) | 同左 | 0 |
| mit · PfMit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMit.list) | 同左 | 0 |
| momo · PfMomo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMomo.list) | 同左 | 0 |
| nationalgeographic · PfNationalgeographic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNationalgeographic.list) | 同左 | 0 |
| newsmax · PfNewsmax | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNewsmax.list) | 同左 | 0 |
| nhk · PfNhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNhk.list) | 同左 | 0 |
| nic-ru · PfNicRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNicRu.list) | 同左 | 0 |
| nudevista · PfNudevista | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNudevista.list) | 同左 | 0 |
| okko · PfOkko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOkko.list) | 同左 | 0 |
| onekey · PfOnekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOnekey.list) | 同左 | 0 |
| opensourceinsights · PfOpensourceinsights | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpensourceinsights.list) | 同左 | 0 |
| openspeedtest · PfOpenspeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpenspeedtest.list) | 同左 | 0 |
| patreon · PfPatreon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPatreon.list) | 同左 | 0 |
| piratebay · PfPiratebay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPiratebay.list) | 同左 | 0 |
| plex · PfPlex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPlex.list) | 同左 | 0 |
| projectmoon · PfProjectmoon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfProjectmoon.list) | 同左 | 0 |
| projectpoi · PfProjectpoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfProjectpoi.list) | 同左 | 0 |
| pubg · PfPubg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPubg.list) | 同左 | 0 |
| purikonejp · PfPurikonejp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPurikonejp.list) | 同左 | 0 |
| qwant · PfQwant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQwant.list) | 同左 | 0 |
| readthedocs · PfReadthedocs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfReadthedocs.list) | 同左 | 0 |
| regru · PfRegru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRegru.list) | 同左 | 0 |
| reuters · PfReuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfReuters.list) | 同左 | 0 |
| rust · PfRust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRust.list) | 同左 | 0 |
| rutube · PfRutube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRutube.list) | 同左 | 0 |
| segment · PfSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSegment.list) | 同左 | 0 |
| sentry · PfSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSentry.list) | 同左 | 0 |
| snk · PfSnk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSnk.list) | 同左 | 0 |
| sourceforge · PfSourceforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSourceforge.list) | 同左 | 0 |
| standardchartered · PfStandardchartered | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStandardchartered.list) | 同左 | 0 |
| supersonic · PfSupersonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSupersonic.list) | 同左 | 0 |
| swift · PfSwift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSwift.list) | 同左 | 0 |
| taylorfrancis · PfTaylorfrancis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTaylorfrancis.list) | 同左 | 0 |
| tex · PfTex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTex.list) | 同左 | 0 |
| tmdb · PfTmdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTmdb.list) | 同左 | 0 |
| tubi · PfTubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTubi.list) | 同左 | 0 |
| ubuntu · PfUbuntu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUbuntu.list) | 同左 | 0 |
| udn · PfUdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUdn.list) | 同左 | 0 |
| unext · PfUnext | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUnext.list) | 同左 | 0 |
| uoliv · PfUoliv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUoliv.list) | 同左 | 0 |
| webflow · PfWebflow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWebflow.list) | 同左 | 0 |
| windsurf · PfWindsurf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWindsurf.list) | 同左 | 0 |
| wisekey · PfWisekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWisekey.list) | 同左 | 0 |
| xda · PfXda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXda.list) | 同左 | 0 |
| zb · PfZb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZb.list) | 同左 | 0 |
| amc · PfAmc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAmc.list) | 同左 | 0 |
| apple-intelligence · PfAppleIntelligence | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAppleIntelligence.list) | 同左 | 0 |
| attwatchtv · PfAttwatchtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAttwatchtv.list) | 同左 | 0 |
| autoru · PfAutoru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAutoru.list) | 同左 | 0 |
| avito · PfAvito | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAvito.list) | 同左 | 0 |
| awempire · PfAwempire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAwempire.list) | 同左 | 0 |
| bahamut · PfBahamut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBahamut.list) | 同左 | 0 |
| bitwarden · PfBitwarden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBitwarden.list) | 同左 | 0 |
| bongacams · PfBongacams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBongacams.list) | 同左 | 0 |
| borneoschematics · PfBorneoschematics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBorneoschematics.list) | 同左 | 0 |
| boylove · PfBoylove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBoylove.list) | 同左 | 0 |
| brazzers · PfBrazzers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBrazzers.list) | 同左 | 0 |
| buypass · PfBuypass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBuypass.list) | 同左 | 0 |
| cabletv · PfCabletv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCabletv.list) | 同左 | 0 |
| chatwhores · PfChatwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfChatwhores.list) | 同左 | 0 |
| clarivate · PfClarivate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfClarivate.list) | 同左 | 0 |
| cnet · PfCnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCnet.list) | 同左 | 0 |
| corel · PfCorel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCorel.list) | 同左 | 0 |
| Cursor · PfCursor | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCursor.list) | 同左 | 0 |
| duolingo · PfDuolingo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDuolingo.list) | 同左 | 0 |
| dyna · PfDyna | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDyna.list) | 同左 | 0 |
| fansta · PfFansta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFansta.list) | 同左 | 0 |
| flickr · PfFlickr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFlickr.list) | 同左 | 0 |
| forza · PfForza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfForza.list) | 同左 | 0 |
| framer · PfFramer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFramer.list) | 同左 | 0 |
| gannett · PfGannett | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGannett.list) | 同左 | 0 |
| GitLab · PfGitlab | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGitlab.list) | 同左 | 0 |
| godaddy · PfGodaddy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGodaddy.list) | 同左 | 0 |
| hinet-eca · PfHinetEca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHinetEca.list) | 同左 | 0 |
| imdb · PfImdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfImdb.list) | 同左 | 0 |
| javdb · PfJavdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfJavdb.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfJavdb.list) | 0 |
| jkf · PfJkf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJkf.list) | 同左 | 0 |
| kinopoisk · PfKinopoisk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKinopoisk.list) | 同左 | 0 |
| kkbox · PfKkbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKkbox.list) | 同左 | 0 |
| kodik · PfKodik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKodik.list) | 同左 | 0 |
| launchpad · PfLaunchpad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLaunchpad.list) | 同左 | 0 |
| metart · PfMetart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMetart.list) | 同左 | 0 |
| mxroute · PfMxroute | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMxroute.list) | 同左 | 0 |
| netcraze · PfNetcraze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNetcraze.list) | 同左 | 0 |
| oan · PfOan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOan.list) | 同左 | 0 |
| openx · PfOpenx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpenx.list) | 同左 | 0 |
| panasonic · PfPanasonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPanasonic.list) | 同左 | 0 |
| perl · PfPerl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPerl.list) | 同左 | 0 |
| Perplexity · PfPerplexity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPerplexity.list) | 同左 | 0 |
| PlayStation · PfPlaystation | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPlaystation.list) | 同左 | 0 |
| polyu · PfPolyu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPolyu.list) | 同左 | 0 |
| redotpay · PfRedotpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRedotpay.list) | 同左 | 0 |
| redtube · PfRedtube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRedtube.list) | 同左 | 0 |
| remnawave · PfRemnawave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRemnawave.list) | 同左 | 0 |
| sling · PfSling | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSling.list) | 同左 | 0 |
| springer · PfSpringer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSpringer.list) | 同左 | 0 |
| symantec-pki · PfSymantecPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSymantecPki.list) | 同左 | 0 |
| teamviewer · PfTeamviewer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTeamviewer.list) | 同左 | 0 |
| tver · PfTver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTver.list) | 同左 | 0 |
| wink · PfWink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWink.list) | 同左 | 0 |
| xAI · Grok · PfXai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXai.list) | 同左 | 0 |
| xnxx · PfXnxx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXnxx.list) | 同左 | 0 |
| xvideos · PfXvideos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXvideos.list) | 同左 | 0 |
| zhimeishe · PfZhimeishe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZhimeishe.list) | 同左 | 0 |
| 2kgames · Pf2kgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf2kgames.list) | 同左 | 0 |
| amd · PfAmd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAmd.list) | 同左 | 0 |
| amp · PfAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAmp.list) | 同左 | 0 |
| apkpure · PfApkpure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfApkpure.list) | 同左 | 0 |
| archlinux · PfArchlinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfArchlinux.list) | 同左 | 0 |
| bethesda · PfBethesda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBethesda.list) | 同左 | 0 |
| braveux · PfBraveux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBraveux.list) | 同左 | 0 |
| cambridge · PfCambridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCambridge.list) | 同左 | 0 |
| canva · PfCanva | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCanva.list) | 同左 | 0 |
| cygames · PfCygames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCygames.list) | 同左 | 0 |
| digitalocean · PfDigitalocean | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDigitalocean.list) | 同左 | 0 |
| Docker · PfDocker | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDocker.list) | 同左 | 0 |
| fedora · PfFedora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFedora.list) | 同左 | 0 |
| ficbook · PfFicbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFicbook.list) | 同左 | 0 |
| gemfury · PfGemfury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGemfury.list) | 同左 | 0 |
| hentaichen · PfHentaichen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHentaichen.list) | 同左 | 0 |
| hinet · PfHinet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHinet.list) | 同左 | 0 |
| hkbn · PfHkbn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkbn.list) | 同左 | 0 |
| hotstar · PfHotstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfHotstar.list) | 同左 | 0 |
| icable · PfIcable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIcable.list) | 同左 | 0 |
| jwplayer · PfJwplayer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJwplayer.list) | 同左 | 0 |
| lumion · PfLumion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLumion.list) | 同左 | 0 |
| meadjohnson · PfMeadjohnson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMeadjohnson.list) | 同左 | 0 |
| microsoft-pki · PfMicrosoftPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMicrosoftPki.list) | 同左 | 0 |
| mojang · PfMojang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMojang.list) | 同左 | 0 |
| nexon · PfNexon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNexon.list) | 同左 | 0 |
| nikke · PfNikke | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNikke.list) | 同左 | 0 |
| nikkei · PfNikkei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNikkei.list) | 同左 | 0 |
| now · PfNow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNow.list) | 同左 | 0 |
| oreilly · PfOreilly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOreilly.list) | 同左 | 0 |
| picsee · PfPicsee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPicsee.list) | 同左 | 0 |
| progress · PfProgress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfProgress.list) | 同左 | 0 |
| python · PfPython | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPython.list) | 同左 | 0 |
| quora · PfQuora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQuora.list) | 同左 | 0 |
| roku · PfRoku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRoku.list) | 同左 | 0 |
| sci-hub · PfSciHub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSciHub.list) | 同左 | 0 |
| sonemic · PfSonemic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSonemic.list) | 同左 | 0 |
| starplus · PfStarplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStarplus.list) | 同左 | 0 |
| tilda · PfTilda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTilda.list) | 同左 | 0 |
| tutanota · PfTutanota | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTutanota.list) | 同左 | 0 |
| viber · PfViber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfViber.list) | 同左 | 0 |
| wbgames · PfWbgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWbgames.list) | 同左 | 0 |
| yunlaopo · PfYunlaopo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYunlaopo.list) | 同左 | 0 |
| zendesk · PfZendesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZendesk.list) | 同左 | 0 |
| 6park · Pf6park | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf6park.list) | 同左 | 0 |
| 9to5 · Pf9to5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf9to5.list) | 同左 | 0 |
| aljazeera · PfAljazeera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAljazeera.list) | 同左 | 0 |
| archivetoday · PfArchivetoday | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfArchivetoday.list) | 同左 | 0 |
| asahi · PfAsahi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAsahi.list) | 同左 | 0 |
| avaxhome · PfAvaxhome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAvaxhome.list) | 同左 | 0 |
| bandwagonhost · PfBandwagonhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBandwagonhost.list) | 同左 | 0 |
| cdprojekt · PfCdprojekt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCdprojekt.list) | 同左 | 0 |
| cern · PfCern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCern.list) | 同左 | 0 |
| cian · PfCian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCian.list) | 同左 | 0 |
| copymanga · PfCopymanga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCopymanga.list) | 同左 | 0 |
| embl · PfEmbl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEmbl.list) | 同左 | 0 |
| familymart · PfFamilymart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFamilymart.list) | 同左 | 0 |
| gigabyte · PfGigabyte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGigabyte.list) | 同左 | 0 |
| gismeteo · PfGismeteo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGismeteo.list) | 同左 | 0 |
| GitHub Copilot · PfGithubCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGithubCopilot.list) | 同左 | 0 |
| gucci · PfGucci | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGucci.list) | 同左 | 0 |
| kontur · PfKontur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKontur.list) | 同左 | 0 |
| mega · PfMega | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMega.list) | 同左 | 0 |
| missav · PfMissav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMissav.list) | 同左 | 0 |
| movefree · PfMovefree | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMovefree.list) | 同左 | 0 |
| nodeseek · PfNodeseek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNodeseek.list) | 同左 | 0 |
| Notion · PfNotion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNotion.list) | 同左 | 0 |
| pikpak · PfPikpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPikpak.list) | 同左 | 0 |
| rockstar · PfRockstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRockstar.list) | 同左 | 0 |
| skyperfect · PfSkyperfect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSkyperfect.list) | 同左 | 0 |
| terabox · PfTerabox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTerabox.list) | 同左 | 0 |
| theporndude · PfTheporndude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTheporndude.list) | 同左 | 0 |
| thesun · PfThesun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfThesun.list) | 同左 | 0 |
| viu · PfViu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfViu.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfViu.list) | 0 |
| wholefoodsmarket · PfWholefoodsmarket | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWholefoodsmarket.list) | 同左 | 0 |
| woolite · PfWoolite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWoolite.list) | 同左 | 0 |
| annas-archive · PfAnnasArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAnnasArchive.list) | 同左 | 0 |
| Apple TV+ · PfAppleTvplus | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAppleTvplus.list) | 同左 | 0 |
| cuhk · PfCuhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCuhk.list) | 同左 | 0 |
| dazn · PfDazn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDazn.list) | 同左 | 0 |
| ehentai · PfEhentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEhentai.list) | 同左 | 0 |
| farfetch · PfFarfetch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFarfetch.list) | 同左 | 0 |
| firefox · PfFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFirefox.list) | 同左 | 0 |
| gateio · PfGateio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGateio.list) | 同左 | 0 |
| GOG · PfGog | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGog.list) | 同左 | 0 |
| golang · PfGolang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGolang.list) | 同左 | 0 |
| hashicorp · PfHashicorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHashicorp.list) | 同左 | 0 |
| headhunter · PfHeadhunter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHeadhunter.list) | 同左 | 0 |
| hooligapps · PfHooligapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHooligapps.list) | 同左 | 0 |
| idg · PfIdg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIdg.list) | 同左 | 0 |
| libgen · PfLibgen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLibgen.list) | 同左 | 0 |
| limelight · PfLimelight | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLimelight.list) | 同左 | 0 |
| meta-ai · PfMetaAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMetaAi.list) | 同左 | 0 |
| metabrainz · PfMetabrainz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMetabrainz.list) | 同左 | 0 |
| mrbeast · PfMrbeast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMrbeast.list) | 同左 | 0 |
| mucinex · PfMucinex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMucinex.list) | 同左 | 0 |
| muji · PfMuji | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMuji.list) | 同左 | 0 |
| qnap · PfQnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQnap.list) | 同左 | 0 |
| sb · PfSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSb.list) | 同左 | 0 |
| shopify · PfShopify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfShopify.list) | 同左 | 0 |
| signal · PfSignal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSignal.list) | 同左 | 0 |
| soundofhope · PfSoundofhope | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSoundofhope.list) | 同左 | 0 |
| stripe · PfStripe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStripe.list) | 同左 | 0 |
| technogym · PfTechnogym | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTechnogym.list) | 同左 | 0 |
| transtelecom · PfTranstelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTranstelecom.list) | 同左 | 0 |
| youporn · PfYouporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYouporn.list) | 同左 | 0 |
| bohemia · PfBohemia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBohemia.list) | 同左 | 0 |
| cnn · PfCnn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCnn.list) | 同左 | 0 |
| comssone · PfComssone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfComssone.list) | 同左 | 0 |
| eset · PfEset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEset.list) | 同左 | 0 |
| genotek-ru · PfGenotekRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGenotekRu.list) | 同左 | 0 |
| itiger · PfItiger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfItiger.list) | 同左 | 0 |
| ixbt · PfIxbt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIxbt.list) | 同左 | 0 |
| kyodonews · PfKyodonews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKyodonews.list) | 同左 | 0 |
| lysol · PfLysol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLysol.list) | 同左 | 0 |
| matrix · PfMatrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMatrix.list) | 同左 | 0 |
| mdn · PfMdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMdn.list) | 同左 | 0 |
| nytimes · PfNytimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNytimes.list) | 同左 | 0 |
| olevod · PfOlevod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOlevod.list) | 同左 | 0 |
| openstreetmap · PfOpenstreetmap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpenstreetmap.list) | 同左 | 0 |
| origin · PfOrigin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOrigin.list) | 同左 | 0 |
| pixnet · PfPixnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPixnet.list) | 同左 | 0 |
| pornhub · PfPornhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPornhub.list) | 同左 | 0 |
| protonmail · PfProtonmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfProtonmail.list) | 同左 | 0 |
| razer · PfRazer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRazer.list) | 同左 | 0 |
| rutracker · PfRutracker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRutracker.list) | 同左 | 0 |
| schwab · PfSchwab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSchwab.list) | 同左 | 0 |
| snap · PfSnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSnap.list) | 同左 | 0 |
| talkatone · PfTalkatone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTalkatone.list) | 同左 | 0 |
| theguardian · PfTheguardian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTheguardian.list) | 同左 | 0 |
| thetimes · PfThetimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfThetimes.list) | 同左 | 0 |
| vilavpn · PfVilavpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVilavpn.list) | 同左 | 0 |
| vixengroup · PfVixengroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVixengroup.list) | 同左 | 0 |
| wix · PfWix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWix.list) | 同左 | 0 |
| yostar · PfYostar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYostar.list) | 同左 | 0 |
| zeetv · PfZeetv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZeetv.list) | 同左 | 0 |
| 1337x · Pf1337x | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf1337x.list) | 同左 | 0 |
| dlsite · PfDlsite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDlsite.list) | 同左 | 0 |
| entrust · PfEntrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEntrust.list) | 同左 | 0 |
| Google Play · PfGooglePlay | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfGooglePlay.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfGooglePlay.list) | 0 |
| huobi · PfHuobi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHuobi.list) | 同左 | 0 |
| lg · PfLg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLg.list) | 同左 | 0 |
| mainichi · PfMainichi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMainichi.list) | 同左 | 0 |
| marvel · PfMarvel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMarvel.list) | 同左 | 0 |
| mudvod · PfMudvod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMudvod.list) | 同左 | 0 |
| netlify · PfNetlify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNetlify.list) | 同左 | 0 |
| niconico · PfNiconico | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNiconico.list) | 同左 | 0 |
| okx · PfOkx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOkx.list) | 同左 | 0 |
| timeweb · PfTimeweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTimeweb.list) | 同左 | 0 |
| walmart · PfWalmart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWalmart.list) | 同左 | 0 |
| Atlassian · PfAtlassian | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAtlassian.list) | 同左 | 0 |
| bitrix · PfBitrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBitrix.list) | 同左 | 0 |
| espn · PfEspn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEspn.list) | 同左 | 0 |
| fluxer · PfFluxer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFluxer.list) | 同左 | 0 |
| litv · PfLitv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLitv.list) | 同左 | 0 |
| mortein · PfMortein | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMortein.list) | 同左 | 0 |
| ngrok · PfNgrok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNgrok.list) | 同左 | 0 |
| OneDrive · PfOnedrive | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOnedrive.list) | 同左 | 0 |
| pixiv · PfPixiv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPixiv.list) | 同左 | 0 |
| roborock · PfRoborock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRoborock.list) | 同左 | 0 |
| Slack · PfSlack | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSlack.list) | 同左 | 0 |
| tesla · PfTesla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTesla.list) | 同左 | 0 |
| unity · PfUnity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUnity.list) | 同左 | 0 |
| vodafone · PfVodafone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVodafone.list) | 同左 | 0 |
| WhatsApp · PfWhatsapp | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWhatsapp.list) | 同左 | 0 |
| canonical · PfCanonical | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCanonical.list) | 同左 | 0 |
| drweb · PfDrweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDrweb.list) | 同左 | 0 |
| fandom · PfFandom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFandom.list) | 同左 | 0 |
| google-trust-services · PfGoogleTrustServices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleTrustServices.list) | 同左 | 0 |
| Google FCM · PfGooglefcm | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGooglefcm.list) | 同左 | 0 |
| greatfire · PfGreatfire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGreatfire.list) | 同左 | 0 |
| heroku · PfHeroku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHeroku.list) | 同左 | 0 |
| LinkedIn · PfLinkedin | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLinkedin.list) | 同左 | 0 |
| longbridge · PfLongbridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLongbridge.list) | 同左 | 0 |
| manorama · PfManorama | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfManorama.list) | 同左 | 0 |
| otpbank · PfOtpbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOtpbank.list) | 同左 | 0 |
| overclockers-ru · PfOverclockersRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOverclockersRu.list) | 同左 | 0 |
| pchome · PfPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPchome.list) | 同左 | 0 |
| squareup · PfSquareup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSquareup.list) | 同左 | 0 |
| wargaming · PfWargaming | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWargaming.list) | 同左 | 0 |
| wordpress · PfWordpress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWordpress.list) | 同左 | 0 |
| xtom · PfXtom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXtom.list) | 同左 | 0 |
| erolabs · PfErolabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfErolabs.list) | 同左 | 0 |
| gaijin · PfGaijin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGaijin.list) | 同左 | 0 |
| google-registry · PfGoogleRegistry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleRegistry.list) | 同左 | 0 |
| hketgroup · PfHketgroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHketgroup.list) | 同左 | 0 |
| hkt · PfHkt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHkt.list) | 同左 | 0 |
| logitech · PfLogitech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLogitech.list) | 同左 | 0 |
| nixos · PfNixos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNixos.list) | 同左 | 0 |
| openjsfoundation · PfOpenjsfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOpenjsfoundation.list) | 同左 | 0 |
| picacg · PfPicacg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPicacg.list) | 同左 | 0 |
| Reddit · PfReddit | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfReddit.list) | 同左 | 0 |
| rostelecom · PfRostelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRostelecom.list) | 同左 | 0 |
| sky · PfSky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSky.list) | 同左 | 0 |
| ubiquiti · PfUbiquiti | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUbiquiti.list) | 同左 | 0 |
| wsj · PfWsj | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWsj.list) | 同左 | 0 |
| yomiuri · PfYomiuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYomiuri.list) | 同左 | 0 |
| zoho · PfZoho | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZoho.list) | 同左 | 0 |
| 2gis · Pf2gis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf2gis.list) | 同左 | 0 |
| 9news · Pf9news | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf9news.list) | 同左 | 0 |
| beget · PfBeget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBeget.list) | 同左 | 0 |
| brightcove · PfBrightcove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBrightcove.list) | 同左 | 0 |
| elsevier · PfElsevier | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfElsevier.list) | 同左 | 0 |
| ifast · PfIfast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIfast.list) | 同左 | 0 |
| monotype · PfMonotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMonotype.list) | 同左 | 0 |
| sonypictures · PfSonypictures | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSonypictures.list) | 同左 | 0 |
| tvb · PfTvb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTvb.list) | 同左 | 0 |
| visualarts · PfVisualarts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVisualarts.list) | 同左 | 0 |
| wantmedia · PfWantmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWantmedia.list) | 同左 | 0 |
| agilebits · PfAgilebits | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAgilebits.list) | 同左 | 0 |
| hetzner · PfHetzner | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHetzner.list) | 同左 | 0 |
| mts-ru · PfMtsRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMtsRu.list) | 同左 | 0 |
| smartone · PfSmartone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSmartone.list) | 同左 | 0 |
| verizon · PfVerizon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVerizon.list) | 同左 | 0 |
| garena · PfGarena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGarena.list) | 同左 | 0 |
| grapheneos · PfGrapheneos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGrapheneos.list) | 同左 | 0 |
| hdrezka · PfHdrezka | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHdrezka.list) | 同左 | 0 |
| hpe · PfHpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHpe.list) | 同左 | 0 |
| insider · PfInsider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfInsider.list) | 同左 | 0 |
| kanzhongguo · PfKanzhongguo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKanzhongguo.list) | 同左 | 0 |
| raiffeisenbank · PfRaiffeisenbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRaiffeisenbank.list) | 同左 | 0 |
| voxmedia · PfVoxmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVoxmedia.list) | 同左 | 0 |
| webex · PfWebex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWebex.list) | 同左 | 0 |
| dailymail · PfDailymail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDailymail.list) | 同左 | 0 |
| haitang · PfHaitang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHaitang.list) | 同左 | 0 |
| intel-dev · PfIntelDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIntelDev.list) | 同左 | 0 |
| megafon · PfMegafon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMegafon.list) | 同左 | 0 |
| oculus · PfOculus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOculus.list) | 同左 | 0 |
| realclear · PfRealclear | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRealclear.list) | 同左 | 0 |
| rossiyasegodnya · PfRossiyasegodnya | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRossiyasegodnya.list) | 同左 | 0 |
| take-two · PfTakeTwo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTakeTwo.list) | 同左 | 0 |
| thelinuxfoundation · PfThelinuxfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfThelinuxfoundation.list) | 同左 | 0 |
| vimeo · PfVimeo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfVimeo.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfVimeo.list) | 0 |
| zscaler · PfZscaler | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZscaler.list) | 同左 | 0 |
| archive · PfArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfArchive.list) | 同左 | 0 |
| dmm · PfDmm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDmm.list) | 同左 | 0 |
| faronics · PfFaronics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFaronics.list) | 同左 | 0 |
| huffpost · PfHuffpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHuffpost.list) | 同左 | 0 |
| rarbg · PfRarbg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRarbg.list) | 同左 | 0 |
| sberbank · PfSberbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSberbank.list) | 同左 | 0 |
| singtaonewscorp · PfSingtaonewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSingtaonewscorp.list) | 同左 | 0 |
| snapp · PfSnapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSnapp.list) | 同左 | 0 |
| Wikimedia · Wikipedia · PfWikimedia | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWikimedia.list) | 同左 | 0 |
| adguard · PfAdguard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdguard.list) | 同左 | 0 |
| Apple Music · PfAppleMusic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAppleMusic.list) | 同左 | 0 |
| calgoncarbon · PfCalgoncarbon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCalgoncarbon.list) | 同左 | 0 |
| hamivideo · PfHamivideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHamivideo.list) | 同左 | 0 |
| kinopub · PfKinopub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfKinopub.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfKinopub.list) | 0 |
| konami · PfKonami | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKonami.list) | 同左 | 0 |
| ok · PfOk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOk.list) | 同左 | 0 |
| oracle · PfOracle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOracle.list) | 同左 | 0 |
| xhamster · PfXhamster | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXhamster.list) | 同左 | 0 |
| xingkongwuxianmedia · PfXingkongwuxianmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXingkongwuxianmedia.list) | 同左 | 0 |
| harpercollins · PfHarpercollins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHarpercollins.list) | 同左 | 0 |
| ibm · PfIbm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIbm.list) | 同左 | 0 |
| kindle · PfKindle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKindle.list) | 同左 | 0 |
| line · PfLine | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLine.list) | 同左 | 0 |
| softbank · PfSoftbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSoftbank.list) | 同左 | 0 |
| synology · PfSynology | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSynology.list) | 同左 | 0 |
| abema · PfAbema | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAbema.list) | 同左 | 0 |
| activision · PfActivision | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfActivision.list) | 同左 | 0 |
| Anthropic · Claude · PfAnthropic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAnthropic.list) | 同左 | 0 |
| apple-update · PfAppleUpdate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAppleUpdate.list) | 同左 | 0 |
| dynu · PfDynu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDynu.list) | 同左 | 0 |
| envybox · PfEnvybox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEnvybox.list) | 同左 | 0 |
| futu · PfFutu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFutu.list) | 同左 | 0 |
| globalsign · PfGlobalsign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGlobalsign.list) | 同左 | 0 |
| guo · PfGuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGuo.list) | 同左 | 0 |
| ibkr · PfIbkr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIbkr.list) | 同左 | 0 |
| mediachinesegroup · PfMediachinesegroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMediachinesegroup.list) | 同左 | 0 |
| msn · PfMsn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMsn.list) | 同左 | 0 |
| sectigo · PfSectigo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSectigo.list) | 同左 | 0 |
| shopee · PfShopee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfShopee.list) | 同左 | 0 |
| speedtest · PfSpeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfSpeedtest.list) | 同左 | 0 |
| amplitude · PfAmplitude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAmplitude.list) | 同左 | 0 |
| bybit · PfBybit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBybit.list) | 同左 | 0 |
| ft · PfFt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFt.list) | 同左 | 0 |
| mindbox · PfMindbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMindbox.list) | 同左 | 0 |
| Telegram · PfTelegram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTelegram.list) | 同左 | 0 |
| uu-chat · PfUuChat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUuChat.list) | 同左 | 0 |
| zee · PfZee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZee.list) | 同左 | 0 |
| carrotquest · PfCarrotquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCarrotquest.list) | 同左 | 0 |
| firebase · PfFirebase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFirebase.list) | 同左 | 0 |
| supercell · PfSupercell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSupercell.list) | 同左 | 0 |
| westerndigital · PfWesterndigital | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWesterndigital.list) | 同左 | 0 |
| JetBrains · PfJetbrains | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfJetbrains.list) | 同左 | 0 |
| netcup · PfNetcup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNetcup.list) | 同左 | 0 |
| Amazon Prime Video · PfPrimevideo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPrimevideo.list) | 同左 | 0 |
| selectel · PfSelectel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSelectel.list) | 同左 | 0 |
| Dropbox · PfDropbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDropbox.list) | 同左 | 0 |
| gettyimages · PfGettyimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGettyimages.list) | 同左 | 0 |
| motorola · PfMotorola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMotorola.list) | 同左 | 0 |
| stackexchange · PfStackexchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStackexchange.list) | 同左 | 0 |
| vatsim · PfVatsim | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVatsim.list) | 同左 | 0 |
| Blizzard · PfBlizzard | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBlizzard.list) | 同左 | 0 |
| X · Twitter · PfTwitter | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTwitter.list) | 同左 | 0 |
| samsung · PfSamsung | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSamsung.list) | 同左 | 0 |
| vokino · PfVokino | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVokino.list) | 同左 | 0 |
| bbc · PfBbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBbc.list) | 同左 | 0 |
| Discord · PfDiscord | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDiscord.list) | 同左 | 0 |
| Netflix · PfNetflix | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfNetflix.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfNetflix.list) | 0 |
| nurofen · PfNurofen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNurofen.list) | 同左 | 0 |
| Spotify · PfSpotify | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSpotify.list) | 同左 | 0 |
| cbs · PfCbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCbs.list) | 同左 | 0 |
| illusion-nonofficial · PfIllusionNonofficial | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIllusionNonofficial.list) | 同左 | 0 |
| oup · PfOup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOup.list) | 同左 | 0 |
| group-ib · PfGroupIb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGroupIb.list) | 同左 | 0 |
| OpenAI · ChatGPT · PfOpenai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfOpenai.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfOpenai.list) | 0 |
| pccw · PfPccw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfPccw.list) | 同左 | 0 |
| rakuten · PfRakuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRakuten.list) | 同左 | 0 |
| rferl · PfRferl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRferl.list) | 同左 | 0 |
| sankei · PfSankei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSankei.list) | 同左 | 0 |
| enfa · PfEnfa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEnfa.list) | 同左 | 0 |
| swisssign · PfSwisssign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSwisssign.list) | 同左 | 0 |
| Ubisoft · PfUbisoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUbisoft.list) | 同左 | 0 |
| appledaily · PfAppledaily | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAppledaily.list) | 同左 | 0 |
| bushiroad · PfBushiroad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBushiroad.list) | 同左 | 0 |
| misskey-universe · PfMisskeyUniverse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMisskeyUniverse.list) | 同左 | 0 |
| reagroup · PfReagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfReagroup.list) | 同左 | 0 |
| thomsonreuters · PfThomsonreuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfThomsonreuters.list) | 同左 | 0 |
| anexia · PfAnexia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAnexia.list) | 同左 | 0 |
| Epic Games · PfEpicgames | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfEpicgames.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfEpicgames.list) | 0 |
| nbcuniversal · PfNbcuniversal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNbcuniversal.list) | 同左 | 0 |
| strepsils · PfStrepsils | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStrepsils.list) | 同左 | 0 |
| verisign · PfVerisign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVerisign.list) | 同左 | 0 |
| misskey · PfMisskey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMisskey.list) | 同左 | 0 |
| vercel · PfVercel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVercel.list) | 同左 | 0 |
| dettol · PfDettol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDettol.list) | 同左 | 0 |
| intuit · PfIntuit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIntuit.list) | 同左 | 0 |
| likee · PfLikee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfLikee.list) | 同左 | 0 |
| Twitch · PfTwitch | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTwitch.list) | 同左 | 0 |
| x5 · PfX5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfX5.list) | 同左 | 0 |
| miniso · PfMiniso | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMiniso.list) | 同左 | 0 |
| test-ipv6 · PfTestIpv6 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTestIpv6.list) | 同左 | 0 |
| ucoz · PfUcoz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfUcoz.list) | 同左 | 0 |
| airwick · PfAirwick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAirwick.list) | 同左 | 0 |
| globo · PfGlobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGlobo.list) | 同左 | 0 |
| Bing · PfBing | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBing.list) | 同左 | 0 |
| finish · PfFinish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFinish.list) | 同左 | 0 |
| salesforce · PfSalesforce | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSalesforce.list) | 同左 | 0 |
| Xbox · PfXbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfXbox.list) | 同左 | 0 |
| mcdonalds · PfMcdonalds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMcdonalds.list) | 同左 | 0 |
| duckduckgo · PfDuckduckgo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDuckduckgo.list) | 同左 | 0 |
| facebook-dev · PfFacebookDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFacebookDev.list) | 同左 | 0 |
| veet · PfVeet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVeet.list) | 同左 | 0 |
| binance · PfBinance | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBinance.list) | 同左 | 0 |
| mindgeek-porn · PfMindgeekPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMindgeekPorn.list) | 同左 | 0 |
| Apple Developer · PfAppleDev | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAppleDev.list) | 同左 | 0 |
| mindgeek · PfMindgeek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMindgeek.list) | 同左 | 0 |
| vanish · PfVanish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVanish.list) | 同左 | 0 |
| hsbc · PfHsbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHsbc.list) | 同左 | 0 |
| hulu · PfHulu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHulu.list) | 同左 | 0 |
| voanews · PfVoanews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVoanews.list) | 同左 | 0 |
| z-library · PfZLibrary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfZLibrary.list) | 同左 | 0 |
| naver · PfNaver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNaver.list) | 同左 | 0 |
| qualcomm · PfQualcomm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfQualcomm.list) | 同左 | 0 |
| verisign-pki · PfVerisignPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVerisignPki.list) | 同左 | 0 |
| roblox · PfRoblox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRoblox.list) | 同左 | 0 |
| 18comic · Pf18comic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/Pf18comic.list) | 同左 | 0 |
| pinterest · PfPinterest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPinterest.list) | 同左 | 0 |
| vk · PfVk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVk.list) | 同左 | 0 |
| iCloud · PfIcloud | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIcloud.list) | 同左 | 0 |
| ieee · PfIeee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIeee.list) | 同左 | 0 |
| kakao · PfKakao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKakao.list) | 同左 | 0 |
| bloomberg · PfBloomberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBloomberg.list) | 同左 | 0 |
| Steam 全球 · PfSteam | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSteam.list) | 同左 | 0 |
| durex · PfDurex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDurex.list) | 同左 | 0 |
| ozon · PfOzon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfOzon.list) | 同左 | 0 |
| Google Gemini · PfGoogleGemini | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleGemini.list) | 同左 | 0 |
| GitHub · PfGithub | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGithub.list) | 同左 | 0 |
| hbo · PfHbo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHbo.list) | 同左 | 0 |
| starbucks · PfStarbucks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfStarbucks.list) | 同左 | 0 |
| epochmediagroup · PfEpochmediagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEpochmediagroup.list) | 同左 | 0 |
| canon · PfCanon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCanon.list) | 同左 | 0 |
| mozilla · PfMozilla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMozilla.list) | 同左 | 0 |
| digicert · PfDigicert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDigicert.list) | 同左 | 0 |
| Instagram · PfInstagram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfInstagram.list) | 同左 | 0 |
| blogspot · PfBlogspot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBlogspot.list) | 同左 | 0 |
| Google Scholar · PfGoogleScholar | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleScholar.list) | 同左 | 0 |
| Riot Games · PfRiot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRiot.list) | 同左 | 0 |
| microsoft-dev · PfMicrosoftDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMicrosoftDev.list) | 同左 | 0 |
| bestbuy · PfBestbuy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBestbuy.list) | 同左 | 0 |
| airbnb · PfAirbnb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAirbnb.list) | 同左 | 0 |
| noip · PfNoip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNoip.list) | 同左 | 0 |
| adidas · PfAdidas | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdidas.list) | 同左 | 0 |
| pearson · PfPearson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPearson.list) | 同左 | 0 |
| ikea · PfIkea | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIkea.list) | 同左 | 0 |
| bridgestone · PfBridgestone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBridgestone.list) | 同左 | 0 |
| sber · PfSber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSber.list) | 同左 | 0 |
| itunes · PfItunes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfItunes.list) | 同左 | 0 |
| vmware · PfVmware | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVmware.list) | 同左 | 0 |
| broadcom · PfBroadcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBroadcom.list) | 同左 | 0 |
| thescoregroup · PfThescoregroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfThescoregroup.list) | 同左 | 0 |
| rt · PfRt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRt.list) | 同左 | 0 |
| tbank-ru · PfTbankRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfTbankRu.list) | 同左 | 0 |
| wildberries · PfWildberries | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfWildberries.list) | 同左 | 0 |
| cisco · PfCisco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCisco.list) | 同左 | 0 |
| Nintendo · PfNintendo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNintendo.list) | 同左 | 0 |
| adobe-activation · PfAdobeActivation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdobeActivation.list) | 同左 | 0 |
| Adobe · PfAdobe | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAdobe.list) | 同左 | 0 |
| falungong · PfFalungong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFalungong.list) | 同左 | 0 |
| kaspersky · PfKaspersky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfKaspersky.list) | 同左 | 0 |
| att · PfAtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAtt.list) | 同左 | 0 |
| gmo-internet · PfGmoInternet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGmoInternet.list) | 同左 | 0 |
| newscorp · PfNewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNewscorp.list) | 同左 | 0 |
| yandex · PfYandex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYandex.list) | 同左 | 0 |
| hp · PfHp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfHp.list) | 同左 | 0 |
| visa · PfVisa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVisa.list) | 同左 | 0 |
| Electronic Arts · PfEa | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEa.list) | 同左 | 0 |
| yahoo · PfYahoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYahoo.list) | 同左 | 0 |
| mastercard · PfMastercard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMastercard.list) | 同左 | 0 |
| YouTube · PfYoutube | 大流量节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfYoutube.list) | 同左 | 0 |
| nike · PfNike | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNike.list) | 同左 | 0 |
| dell · PfDell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfDell.list) | 同左 | 0 |
| volvo · PfVolvo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfVolvo.list) | 同左 | 0 |
| mini · PfMini | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMini.list) | 同左 | 0 |
| Disney+ · PfDisney | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfDisney.list) | 同左 | 0 |
| fox · PfFox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFox.list) | 同左 | 0 |
| paypal · PfPaypal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfPaypal.list) | 同左 | 0 |
| intel · PfIntel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfIntel.list) | 同左 | 0 |
| mailru · PfMailru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMailru.list) | 同左 | 0 |
| ebay · PfEbay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfEbay.list) | 同左 | 0 |
| Facebook · PfFacebook | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFacebook.list) | 同左 | 0 |
| rb · PfRb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfRb.list) | 同左 | 0 |
| Meta · PfMeta | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfMeta.list) | 同左 | 0 |
| autodesk · PfAutodesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAutodesk.list) | 同左 | 0 |
| beats · PfBeats | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBeats.list) | 同左 | 0 |
| bmw · PfBmw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfBmw.list) | 同左 | 0 |
| Google · PfGoogle | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfGoogle.list) | 同左 | 0 |
| Apple · PfApple | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfApple.list) | 同左 | 0 |
| Cloudflare · PfCloudflare | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfCloudflare.list) | 同左 | 0 |
| Amazon Web Services · PfAws | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfAws.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfAws.list) | 0 |
| Azure · PfAzure | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAzure.list) | 同左 | 0 |
| Amazon · PfAmazon | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfAmazon.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfAmazon.list) | 0 |
| Microsoft · PfMicrosoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfMicrosoft.list) | 同左 | 0 |
| activision-blizzard · PfActivisionBlizzard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfActivisionBlizzard.list) | 同左 | 0 |
| nvidia · PfNvidia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfNvidia.list) | 同左 | 0 |
| sony · PfSony | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfSony.list) | 同左 | 0 |
| alphabet · PfAlphabet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfAlphabet.list) | 同左 | 0 |
| fastly · PfFastly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfFastly.list) | 同左 | 0 |
| akamai · PfAkamai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfAkamai.list) | 同左 | 0 |
| google-registry-tld · PfGoogleRegistryTld | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/PfGoogleRegistryTld.list) | 同左 | 0 |
| 国内域名兜底 · PfDomainsCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfDomainsCn.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfDomainsCn.list) | 0 |
| 海外域名兜底 · PfDomainsWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/PfDomainsWorld.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/PfDomainsWorld.list) | 0 |
| education-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/education-direct.list) | 同左 | 0 |
| cn-supplement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/cn-supplement.list) | 同左 | 0 |
| ads | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/ads.list) | 同左 | 0 |
| cn-bgp-agreement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/cn-bgp-agreement.list) | 同左 | 0 |
| gov-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/gov-direct.list) | 同左 | 0 |
| cn-ip | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/cn-ip.list) | 同左 | 0 |
| 终端联网检测 · net-check-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/net-check-cn.list) | 同左 | 0 |
| 境内校时 · ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/ntp-cn.list) | 同左 | 0 |
| Tailscale、ZeroTier 与 QuickConnect · mesh-vpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/mesh-vpn.list) | 同左 | 0 |
| 动态域名及 DDNS · dynamic-dns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/dynamic-dns.list) | 同左 | 0 |
| PT 站点 · pt-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/pt-trackers.list) | 同左 | 0 |
| BT 公共 Tracker · public-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/public-trackers.list) | 同左 | 0 |
| 国内 PCDN 服务域 · pcdn-cn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/pcdn-cn.list) | 同左 | 0 |
| 大陆 App HTTPDNS · httpdns-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/httpdns-cn.list) | 同左 | 0 |
| 省级政务窗口 · gov-provinces-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/gov-provinces-cn.list) | 同左 | 0 |
| 市级办事与医疗交管 · gov-city-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/gov-city-cn.list) | 同左 | 0 |
| 社保、医保与交通管理 · gov-social-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/gov-social-cn.list) | 同左 | 0 |
| 公立医院与健康服务 · hospitals-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/hospitals-cn.list) | 同左 | 0 |
| 银行与城商行 · bank-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/bank-cn.list) | 同左 | 0 |
| 证券交易 · securities-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/securities-cn.list) | 同左 | 0 |
| 高校与在线学习 · campus-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/campus-cn.list) | 同左 | 0 |
| 大陆学术数据库及知网 · academic-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/academic-cn.list) | 同左 | 0 |
| IEEE Xplore · academic-ieee | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/academic-ieee.list) | 同左 | 0 |
| 国际学术数据库 · academic-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/academic-global.list) | 同左 | 0 |
| 国际出版物校内授权 · academic-license | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/academic-license.list) | 同左 | 0 |
| 铁路与出行 · rail-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/rail-cn.list) | 同左 | 0 |
| 国内航司 · air-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/air-cn.list) | 同左 | 0 |
| 快递与物流 · logistics-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/logistics-cn.list) | 同左 | 0 |
| 阿里云国内 OSS · oss-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/oss-cn.list) | 同左 | 0 |
| 腾讯云国内 COS · cos-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/cos-cn.list) | 同左 | 0 |
| 七牛、网宿与大陆 CDN · cdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/cdn-cn.list) | 同左 | 0 |
| 大陆云服务 · cloud-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/cloud-cn.list) | 同左 | 0 |
| 国内个人云盘 · storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/storage-cn.list) | 同左 | 0 |
| 高校镜像与软件源 · mirrors-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/mirrors-cn.list) | 同左 | 0 |
| 国产 AI · ai-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/ai-cn.list) | 同左 | 0 |
| 大陆音视频版权 · video-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/video-cn.list) | 同左 | 0 |
| 体育版权与直播 · sport-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/sport-cn.list) | 同左 | 0 |
| 国内电商 · shopping-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/shopping-cn.list) | 同左 | 0 |
| 大陆支付 · payment-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/payment-cn.list) | 同左 | 0 |
| 智能家居 · home-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/home-cn.list) | 同左 | 0 |
| 车机与汽车服务 · auto-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/auto-cn.list) | 同左 | 0 |
| Tesla 中国 · tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/tesla-cn.list) | 同左 | 0 |
| 国服平台与主机下载 · game-launch-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/game-launch-cn.list) | 同左 | 0 |
| 腾讯国服与下载 · game-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/game-tencent-cn.list) | 同左 | 0 |
| 网易国服与下载 · game-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/game-netease-cn.list) | 同左 | 0 |
| 米哈游国服 · game-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/game-mihoyo-cn.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/game-mihoyo-cn.list) | 0 |
| 游戏安全与反作弊 · anticheat-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/anticheat-cn.list) | 同左 | 0 |
| 大陆游戏 · games-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/games-cn.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/games-cn.list) | 0 |
| Apple 中国 · apple-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/apple-cn.list) | 同左 | 0 |
| 微软下载及更新 · microsoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/microsoft-download-cn.list) | 同左 | 0 |
| 飞书国内版 · feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/feishu-cn.list) | 同左 | 0 |
| 全球电商 · shopping-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/shopping-global.list) | 同左 | 0 |
| 国际支付 · payments-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/payments-global.list) | 同左 | 0 |
| 海外 AI 服务 · ai-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/ai-global.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/ai-global.list) | 0 |
| 中国香港 · hong-kong | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/hong-kong.list) | 同左 | 0 |
| 中国澳门 · macao | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/macao.list) | 同左 | 0 |
| 中国台湾 · taiwan | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/taiwan.list) | 同左 | 0 |
| 非大陆域名与归属地址 · non-mainland | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/mihomo/non-mainland.list) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/classical/non-mainland.list) | 0 |
| 本地网络与组网 · local-net | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/local-net.list) | 同左 | 0 |
| rtc-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/rtc-cn.list) | 同左 | 0 |
| rtc-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/rtc-world.list) | 同左 | 0 |
| dns-public-cn | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/dns-public-cn.list) | 同左 | 0 |
| dns-public-world | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/dns-public-world.list) | 同左 | 0 |
| firefox-canary | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/firefox-canary.list) | 同左 | 0 |
| rtc-world-reject | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/rtc-world-reject.list) | 同左 | 0 |
| ads-cn-extra | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/ads-cn-extra.list) | 同左 | 0 |
| 大陆父域下的海外服务 · reviewed-world-specific | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/reviewed-world-specific.list) | 同左 | 0 |
| 已核实的大陆服务 · reviewed-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/reviewed-cn.list) | 同左 | 0 |
| 海外父域下的大陆服务 · reviewed-cn-specific | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/reviewed-cn-specific.list) | 同左 | 0 |
| 大陆地区规则中的海外服务 · reviewed-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/reviewed-world.list) | 同左 | 0 |
| 国内域名兜底中的海外服务 · reviewed-world-late | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/classical/reviewed-world-late.list) | 同左 | 0 |
