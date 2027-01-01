# Egern

[订阅首页](../README.md) · [机器可读清单](egern.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

[精度差异](../parity.json) 逐项记录未表达的条件。原生列保留设备支持的附加匹配。
公共 DNS 建议沿用通用默认配置。开启公共加密 DNS 拦截时，国内与海外组均拒绝。关闭该选项时，国内组直连，海外组走默认代理。设备自选配置独立生效。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| 自定义直连 · PfLocalDirect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLocalDirect.yaml) | 同左 | 0 |
| 微信 · 消息、支付与通话 · PfWechat | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWechat.yaml) | 同左 | 0 |
| BISTU · PfEducationBistu | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEducationBistu.yaml) | 同左 | 0 |
| 超星学习通 · PfEducationChaoxing | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEducationChaoxing.yaml) | 同左 | 0 |
| 360 · 官网入口 · PfOptQihooHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooHome.yaml) | 同左 | 0 |
| 360 · 安全与极速浏览器 · PfOptQihooBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooBrowser.yaml) | 同左 | 0 |
| 360 · 软件管家与宝库 · PfOptQihooShop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooShop.yaml) | 同左 | 0 |
| 360 · 手机助手 · PfOptQihooMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooMobile.yaml) | 同左 | 0 |
| 360 · 360 压缩 · PfOptQihooZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooZip.yaml) | 同左 | 0 |
| 360 · 驱动大师 · PfOptQihooDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooDriver.yaml) | 同左 | 0 |
| 360 · 重装大师 · PfOptQihooRenew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooRenew.yaml) | 同左 | 0 |
| 360 · 随身及免费 WiFi · PfOptQihooWifi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooWifi.yaml) | 同左 | 0 |
| 360 · 游戏大厅 · PfOptQihooGames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooGames.yaml) | 同左 | 0 |
| 360 · 网址导航 · PfOptQihooHao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooHao.yaml) | 同左 | 0 |
| 360 · 搜索入口 · PfOptQihooSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooSearch.yaml) | 同左 | 0 |
| 360 · 推广联盟 · PfOptQihooUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooUnion.yaml) | 同左 | 0 |
| 360 · 营销平台 · PfOptQihooMarketing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooMarketing.yaml) | 同左 | 0 |
| 360 · 软件分发节点 · PfOptQihooFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooFiles.yaml) | 同左 | 0 |
| 360 · 统计与推广素材 · PfOptQihooStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooStat.yaml) | 同左 | 0 |
| 360 · 安全产品介绍页 · PfOptQihooFront | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptQihooFront.yaml) | 同左 | 0 |
| 2345 · 网址导航 · PfOptNavHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavHome.yaml) | 同左 | 0 |
| 2345 · 推广与积分 · PfOptNavUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavUnion.yaml) | 同左 | 0 |
| 2345 · 加速和手机浏览器 · PfOptNavBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavBrowser.yaml) | 同左 | 0 |
| 2345 · 青鸟浏览器 · PfOptNavBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavBird.yaml) | 同左 | 0 |
| 2345 · 好压 · PfOptNavZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavZip.yaml) | 同左 | 0 |
| 2345 · 看图王 · PfOptNavPic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavPic.yaml) | 同左 | 0 |
| 2345 · 王牌输入法 · PfOptNavInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavInput.yaml) | 同左 | 0 |
| 2345 · PDF 与 OCR 工具 · PfOptNavPdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavPdf.yaml) | 同左 | 0 |
| 2345 · 手机助手与清理 · PfOptNavMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavMobile.yaml) | 同左 | 0 |
| 2345 · 移动产品下载 · PfOptNavFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavFiles.yaml) | 同左 | 0 |
| 2345 · 天气王 · PfOptNavWeather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavWeather.yaml) | 同左 | 0 |
| 2345 · 安全卫士介绍页 · PfOptNavSafe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavSafe.yaml) | 同左 | 0 |
| 2345 · 产品共用 CDN · PfOptNavAsset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptNavAsset.yaml) | 同左 | 0 |
| 软件产品 · 金山毒霸产品页 · PfOptToolKing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolKing.yaml) | 同左 | 0 |
| 软件产品 · 金山 PDF 产品页 · PfOptToolKingpdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolKingpdf.yaml) | 同左 | 0 |
| 软件产品 · 鲁大师入口 · PfOptToolLds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolLds.yaml) | 同左 | 0 |
| 软件产品 · 驱动精灵 · PfOptToolDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolDriver.yaml) | 同左 | 0 |
| 软件产品 · 驱动人生 · PfOptToolDriverlife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolDriverlife.yaml) | 同左 | 0 |
| 软件产品 · 快压入口 · PfOptToolZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolZip.yaml) | 同左 | 0 |
| 软件产品 · 腾讯电脑管家与软件中心 · PfOptToolQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolQq.yaml) | 同左 | 0 |
| 软件产品 · QQ 浏览器 · PfOptToolQb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolQb.yaml) | 同左 | 0 |
| 软件产品 · 腾讯应用宝 · PfOptToolStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolStore.yaml) | 同左 | 0 |
| 软件产品 · 搜狗浏览器与下载入口 · PfOptToolSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolSogou.yaml) | 同左 | 0 |
| 软件产品 · 搜狗输入法产品页 · PfOptToolInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolInput.yaml) | 同左 | 0 |
| 软件产品 · 迅雷产品与分发 · PfOptToolThunder | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolThunder.yaml) | 同左 | 0 |
| 软件产品 · 豌豆荚 · PfOptToolWandou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolWandou.yaml) | 同左 | 0 |
| 软件产品 · PP 助手 · PfOptToolPp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolPp.yaml) | 同左 | 0 |
| 软件产品 · 小米应用商店网页 · PfOptToolMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolMi.yaml) | 同左 | 0 |
| 软件产品 · 常见网址导航 · PfOptToolGuide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptToolGuide.yaml) | 同左 | 0 |
| 下载链路 · 下载之家分发主机 · PfOptPuaDown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptPuaDown.yaml) | 同左 | 0 |
| 下载链路 · PC 下载网素材分发 · PfOptPuaPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptPuaPc.yaml) | 同左 | 0 |
| 下载链路 · 当下软件园资源 · PfOptPuaXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptPuaXia.yaml) | 同左 | 0 |
| 下载链路 · 下载站行为统计 · PfOptPuaStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptPuaStat.yaml) | 同左 | 0 |
| 下载链路 · ZOL 页面推广素材 · PfOptPuaMedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptPuaMedia.yaml) | 同左 | 0 |
| 下载站 · 华军软件园 · PfOptDepotHuajun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotHuajun.yaml) | 同左 | 0 |
| 下载站 · 下载之家 · PfOptDepotZhi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotZhi.yaml) | 同左 | 0 |
| 下载站 · PC 下载网 · PfOptDepotPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotPc.yaml) | 同左 | 0 |
| 下载站 · 188 软件园 · PfOptDepotSoft188 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotSoft188.yaml) | 同左 | 0 |
| 下载站 · 多特软件站 · PfOptDepotDuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotDuo.yaml) | 同左 | 0 |
| 下载站 · 中关村在线下载频道 · PfOptDepotZol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotZol.yaml) | 同左 | 0 |
| 下载站 · 太平洋下载频道 · PfOptDepotPconline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotPconline.yaml) | 同左 | 0 |
| 下载站 · 天极下载 · PfOptDepotYesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotYesky.yaml) | 同左 | 0 |
| 下载站 · 电脑之家下载频道 · PfOptDepotPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotPchome.yaml) | 同左 | 0 |
| 下载站 · 站长之家下载频道 · PfOptDepotChinaz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotChinaz.yaml) | 同左 | 0 |
| 下载站 · PC6 下载站 · PfOptDepotPcsix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotPcsix.yaml) | 同左 | 0 |
| 下载站 · 非凡软件站 · PfOptDepotCrsky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotCrsky.yaml) | 同左 | 0 |
| 下载站 · 绿色资源网 · PfOptDepotCc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotCc.yaml) | 同左 | 0 |
| 下载站 · 系统之家 · PfOptDepotXitong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotXitong.yaml) | 同左 | 0 |
| 下载站 · 当下软件园 · PfOptDepotXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotXia.yaml) | 同左 | 0 |
| 下载站 · 多多软件站 · PfOptDepotDd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotDd.yaml) | 同左 | 0 |
| 下载站 · 当快软件园 · PfOptDepotKuai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotKuai.yaml) | 同左 | 0 |
| 下载站 · 3322 软件站 · PfOptDepotSan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotSan.yaml) | 同左 | 0 |
| 下载站 · 河东下载站 · PfOptDepotHe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotHe.yaml) | 同左 | 0 |
| 下载站 · 下载吧 · PfOptDepotBa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotBa.yaml) | 同左 | 0 |
| 下载站 · 绿盟软件站 · PfOptDepotXd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotXd.yaml) | 同左 | 0 |
| 下载站 · 下载星与相关入口 · PfOptDepotXing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotXing.yaml) | 同左 | 0 |
| 下载站 · 其他下载入口 · PfOptDepotOther | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDepotOther.yaml) | 同左 | 0 |
| 网页跟踪 · 百度统计 · PfOptStatBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatBaidu.yaml) | 同左 | 0 |
| 网页跟踪 · CNZZ 统计 · PfOptStatCnzz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatCnzz.yaml) | 同左 | 0 |
| 网页跟踪 · 51LA 统计脚本 · PfOptStatLa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatLa.yaml) | 同左 | 0 |
| 网页跟踪 · 腾讯分析脚本 · PfOptStatQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatQq.yaml) | 同左 | 0 |
| 网页跟踪 · 页面访问统计 · PfOptStatTrs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatTrs.yaml) | 同左 | 0 |
| 网页跟踪 · Google Analytics · PfOptStatG | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatG.yaml) | 同左 | 0 |
| 网页跟踪 · Google Tag Manager · PfOptStatGtm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatGtm.yaml) | 同左 | 0 |
| 网页跟踪 · 微软 Clarity 录屏 · PfOptStatClarity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatClarity.yaml) | 同左 | 0 |
| 网页跟踪 · Hotjar 热图与回放 · PfOptStatHotjar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatHotjar.yaml) | 同左 | 0 |
| 网页跟踪 · FullStory 回放 · PfOptStatFullstory | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatFullstory.yaml) | 同左 | 0 |
| 网页跟踪 · Mixpanel 事件采集 · PfOptStatMix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatMix.yaml) | 同左 | 0 |
| 网页跟踪 · Segment 事件采集 · PfOptStatSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatSegment.yaml) | 同左 | 0 |
| 网页跟踪 · PostHog 云端采集 · PfOptStatPosthog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatPosthog.yaml) | 同左 | 0 |
| 网页跟踪 · Amplitude 统计 · PfOptStatAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatAmp.yaml) | 同左 | 0 |
| 网页跟踪 · Cloudflare 浏览洞察 · PfOptStatCf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatCf.yaml) | 同左 | 0 |
| 网页跟踪 · 社交广告像素 · PfOptStatFb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatFb.yaml) | 同左 | 0 |
| 网页跟踪 · 广告重定向与竞价 · PfOptStatAds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatAds.yaml) | 同左 | 0 |
| 网页跟踪 · 指纹识别 SDK · PfOptStatFingerprint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatFingerprint.yaml) | 同左 | 0 |
| 网页跟踪 · 链接 IP 记录服务 · PfOptStatLogger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStatLogger.yaml) | 同左 | 0 |
| 应用跟踪 · 友盟统计 · PfOptMobileUmeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileUmeng.yaml) | 同左 | 0 |
| 应用跟踪 · TalkingData 采集 · PfOptMobileTd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileTd.yaml) | 同左 | 0 |
| 应用跟踪 · GrowingIO 云采集 · PfOptMobileGrowing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileGrowing.yaml) | 同左 | 0 |
| 应用跟踪 · 诸葛统计采集 · PfOptMobileZhuge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileZhuge.yaml) | 同左 | 0 |
| 应用跟踪 · Adjust 安装归因 · PfOptMobileAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileAdjust.yaml) | 同左 | 0 |
| 应用跟踪 · AppsFlyer 归因 · PfOptMobileAppsflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileAppsflyer.yaml) | 同左 | 0 |
| 应用跟踪 · Branch 事件与深链 · PfOptMobileBranch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileBranch.yaml) | 同左 | 0 |
| 应用跟踪 · OpenInstall 安装归因 · PfOptMobileInstall | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileInstall.yaml) | 同左 | 0 |
| 应用跟踪 · Kochava 移动归因 · PfOptMobileKochava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileKochava.yaml) | 同左 | 0 |
| 应用跟踪 · 友盟以外的应用统计 · PfOptMobileLog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileLog.yaml) | 同左 | 0 |
| 应用跟踪 · 阿里应用统计 · PfOptMobileAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileAli.yaml) | 同左 | 0 |
| 应用跟踪 · 腾讯应用遥测 · PfOptMobileTencent | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileTencent.yaml) | 同左 | 0 |
| 应用跟踪 · 字节应用遥测 · PfOptMobileByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileByte.yaml) | 同左 | 0 |
| 应用跟踪 · 小米系统遥测 · PfOptMobileMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileMi.yaml) | 同左 | 0 |
| 应用跟踪 · 电视与大屏遥测 · PfOptMobileTv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileTv.yaml) | 同左 | 0 |
| 应用跟踪 · 音视频与社区遥测 · PfOptMobileStream | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptMobileStream.yaml) | 同左 | 0 |
| 诊断与遥测 · 腾讯 Bugly 上报 · PfOptDiagBugly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagBugly.yaml) | 同左 | 0 |
| 诊断与遥测 · 网易崩溃与统计 · PfOptDiagNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagNet.yaml) | 同左 | 0 |
| 诊断与遥测 · Firebase 崩溃与日志 · PfOptDiagCrash | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagCrash.yaml) | 同左 | 0 |
| 诊断与遥测 · Sentry 云端错误上报 · PfOptDiagSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagSentry.yaml) | 同左 | 0 |
| 诊断与遥测 · Windows 诊断上报 · PfOptDiagWin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagWin.yaml) | 同左 | 0 |
| 诊断与遥测 · Azure 应用洞察 · PfOptDiagAzure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagAzure.yaml) | 同左 | 0 |
| 诊断与遥测 · 开发工具遥测 · PfOptDiagDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagDev.yaml) | 同左 | 0 |
| 诊断与遥测 · Mozilla 及雷鸟遥测 · PfOptDiagFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagFirefox.yaml) | 同左 | 0 |
| 诊断与遥测 · AI 服务诊断 · PfOptDiagAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDiagAi.yaml) | 同左 | 0 |
| 平台广告 · 百度广告 · PfOptAdBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdBaidu.yaml) | 同左 | 0 |
| 平台广告 · 字节与穿山甲 · PfOptAdByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdByte.yaml) | 同左 | 0 |
| 平台广告 · 阿里营销 · PfOptAdAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdAli.yaml) | 同左 | 0 |
| 平台广告 · 搜狗广告 · PfOptAdSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdSogou.yaml) | 同左 | 0 |
| 平台广告 · 腾讯广告 · PfOptAdTx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdTx.yaml) | 同左 | 0 |
| 平台广告 · 京东广告 · PfOptAdJd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdJd.yaml) | 同左 | 0 |
| 平台广告 · 小米广告 · PfOptAdXiaomi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdXiaomi.yaml) | 同左 | 0 |
| 平台广告 · 华为广告 · PfOptAdHuawei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdHuawei.yaml) | 同左 | 0 |
| 平台广告 · 新浪广告 · PfOptAdSina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdSina.yaml) | 同左 | 0 |
| 平台广告 · 网易广告 · PfOptAdNetease | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdNetease.yaml) | 同左 | 0 |
| 平台广告 · 快手广告 · PfOptAdKuaishou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdKuaishou.yaml) | 同左 | 0 |
| 平台广告 · 爱奇艺与优酷广告 · PfOptAdVideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdVideo.yaml) | 同左 | 0 |
| 平台广告 · 谷歌广告 · PfOptAdGoogle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdGoogle.yaml) | 同左 | 0 |
| 平台广告 · 微软广告 · PfOptAdMs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdMs.yaml) | 同左 | 0 |
| 平台广告 · Meta 广告 · PfOptAdMeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdMeta.yaml) | 同左 | 0 |
| 平台广告 · Apple 广告 · PfOptAdApple | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAdApple.yaml) | 同左 | 0 |
| 桌面软件与分发 · 推广结算平台入口 · PfOptDeskBroker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskBroker.yaml) | 同左 | 0 |
| 桌面软件与分发 · 购物链接重定向 · PfOptDeskRedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskRedirect.yaml) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸电脑版入口 · PfOptDeskBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskBird.yaml) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸移动版入口 · PfOptDeskBirdapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskBirdapp.yaml) | 同左 | 0 |
| 桌面软件与分发 · 迅读 PDF 入口 · PfOptDeskReader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskReader.yaml) | 同左 | 0 |
| 桌面软件与分发 · GO 垃圾清理入口 · PfOptDeskJunk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskJunk.yaml) | 同左 | 0 |
| 桌面软件与分发 · 下载器推广配置主机 · PfOptDeskPackage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskPackage.yaml) | 同左 | 0 |
| 桌面软件与分发 · 重打包软件分发主机 · PfOptDeskLoader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskLoader.yaml) | 同左 | 0 |
| 桌面软件与分发 · 毒霸安装组件分发主机 · PfOptDeskInstaller | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskInstaller.yaml) | 同左 | 0 |
| 桌面软件与分发 · WPS 桌面组件下载主机 · PfOptDeskWpstool | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskWpstool.yaml) | 同左 | 0 |
| 桌面软件与分发 · 浩辰 CAD 看图王官网入口 · PfOptDeskCad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptDeskCad.yaml) | 同左 | 0 |
| 商店应用独立站 · Secure PasswordVault · PfOptStoreVault | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreVault.yaml) | 同左 | 0 |
| 商店应用独立站 · PrivacyKeeper · PfOptStoreKeeper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreKeeper.yaml) | 同左 | 0 |
| 商店应用独立站 · PrivacyBrowse · PfOptStorePrivacy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStorePrivacy.yaml) | 同左 | 0 |
| 商店应用独立站 · SafeBrowse · PfOptStoreBrowse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreBrowse.yaml) | 同左 | 0 |
| 商店应用独立站 · SafeGuard Browser · PfOptStoreGuard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreGuard.yaml) | 同左 | 0 |
| 商店应用独立站 · PrivacyShield Browser · PfOptStoreShield | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreShield.yaml) | 同左 | 0 |
| 商店应用独立站 · StealthGuard · PfOptStoreStealth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreStealth.yaml) | 同左 | 0 |
| 商店应用独立站 · SecuriGuard · PfOptStoreSecuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreSecuri.yaml) | 同左 | 0 |
| 商店应用独立站 · GuardGlider · PfOptStoreGlider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreGlider.yaml) | 同左 | 0 |
| 商店应用独立站 · GuardMate · PfOptStoreMate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreMate.yaml) | 同左 | 0 |
| 商店应用独立站 · NetGuard 同名商店应用站点 · PfOptStoreNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreNet.yaml) | 同左 | 0 |
| 商店应用独立站 · SafeMail · PfOptStoreMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreMail.yaml) | 同左 | 0 |
| 商店应用独立站 · SafeDomain Guardian · PfOptStoreDomain | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreDomain.yaml) | 同左 | 0 |
| 商店应用独立站 · StealthBrowse · PfOptStoreSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreSb.yaml) | 同左 | 0 |
| 商店应用独立站 · 安装登记接口 · PfOptStoreRegister | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreRegister.yaml) | 同左 | 0 |
| 商店应用独立站 · 安装落地页 · PfOptStoreLanding | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreLanding.yaml) | 同左 | 0 |
| 商店应用独立站 · 搜索跳转 · PfOptStoreSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptStoreSearch.yaml) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒 Perplexity 的搜索跳转 · PfOptAddonAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAddonAi.yaml) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒钱包扩展落地页 · PfOptAddonWallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAddonWallet.yaml) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 配置服务 · PfOptAddonCtrl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAddonCtrl.yaml) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 数据上传 · PfOptAddonReport | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAddonReport.yaml) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 新标签页 · PfOptAddonTab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAddonTab.yaml) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 仿冒接口 · PfOptAddonSpoof | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAddonSpoof.yaml) | 同左 | 0 |
| 安全通报 · 仿冒火绒下载页 · PfOptAlertClone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOptAlertClone.yaml) | 同左 | 0 |
| 广告与跟踪 · PfAdsSafe | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdsSafe.yaml) | 同左 | 0 |
| Google 联网检测 · PfGoogleConnectivity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleConnectivity.yaml) | 同左 | 0 |
| Microsoft Copilot · PfMicrosoftCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMicrosoftCopilot.yaml) | 同左 | 0 |
| 中信证券香港 · PfCiticsHk | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCiticsHk.yaml) | 同左 | 0 |
| 香港银行与券商官网 · PfHkFinanceWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkFinanceWeb.yaml) | 同左 | 0 |
| 香港公共服务官网 · PfHkPublicWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkPublicWeb.yaml) | 同左 | 0 |
| 移动国际与香港官网 · PfHkMobileWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkMobileWeb.yaml) | 同左 | 0 |
| 富途香港官网与静态资源 · PfFutuWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFutuWeb.yaml) | 同左 | 0 |
| 海外金融网站入口 · PfFinanceWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFinanceWeb.yaml) | 同左 | 0 |
| Steam 大陆下载 · PfSteamDownloadCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteamDownloadCn.yaml) | 同左 | 0 |
| Steam 全球下载 · PfSteamDownloadWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteamDownloadWorld.yaml) | 同左 | 0 |
| bilibili-cdn 国际业务 · PfBilibiliCdnIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBilibiliCdnIntl.yaml) | 同左 | 0 |
| Bilibili 国际版 · PfBilibiliIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBilibiliIntl.yaml) | 同左 | 0 |
| CapCut · PfCapcut | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCapcut.yaml) | 同左 | 0 |
| Google 静态资源 · PfGstatic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGstatic.yaml) | 同左 | 0 |
| HoYoverse · PfHoyoverse | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHoyoverse.yaml) | 同左 | 0 |
| iQIYI 国际版 · PfIqiyiIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIqiyiIntl.yaml) | 同左 | 0 |
| Lark 全球 · PfLarkGlobal | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLarkGlobal.yaml) | 同左 | 0 |
| 腾讯游戏国际 · PfTencentGamesIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTencentGamesIntl.yaml) | 同左 | 0 |
| TikTok · PfTiktok | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTiktok.yaml) | 同左 | 0 |
| Webnovel · PfWebnovel | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWebnovel.yaml) | 同左 | 0 |
| WeTV · PfWetv | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWetv.yaml) | 同左 | 0 |
| Youku 国际版 · PfYoukuIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYoukuIntl.yaml) | 同左 | 0 |
| boc 国际业务 · PfBocIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBocIntl.yaml) | 同左 | 0 |
| dewu 国际业务 · PfDewuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDewuIntl.yaml) | 同左 | 0 |
| eastmoney 国际业务 · PfEastmoneyIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEastmoneyIntl.yaml) | 同左 | 0 |
| ipip 国际业务 · PfIpipIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIpipIntl.yaml) | 同左 | 0 |
| netease 国际业务 · PfNeteaseIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNeteaseIntl.yaml) | 同左 | 0 |
| oppo 国际业务 · PfOppoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOppoIntl.yaml) | 同左 | 0 |
| pingan 国际业务 · PfPinganIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPinganIntl.yaml) | 同左 | 0 |
| vivo 国际业务 · PfVivoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVivoIntl.yaml) | 同左 | 0 |
| xd 国际业务 · PfXdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXdIntl.yaml) | 同左 | 0 |
| ccb 国际业务 · PfCcbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCcbIntl.yaml) | 同左 | 0 |
| chinamobile 国际业务 · PfChinamobileIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChinamobileIntl.yaml) | 同左 | 0 |
| cmb 国际业务 · PfCmbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCmbIntl.yaml) | 同左 | 0 |
| deepin 国际业务 · PfDeepinIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDeepinIntl.yaml) | 同左 | 0 |
| citic 国际业务 · PfCiticIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCiticIntl.yaml) | 同左 | 0 |
| espressif 国际业务 · PfEspressifIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEspressifIntl.yaml) | 同左 | 0 |
| xiaohongshu 国际业务 · PfXiaohongshuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXiaohongshuIntl.yaml) | 同左 | 0 |
| xiaomi 国际业务 · PfXiaomiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXiaomiIntl.yaml) | 同左 | 0 |
| didi 国际业务 · PfDidiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDidiIntl.yaml) | 同左 | 0 |
| dola 国际业务 · PfDola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDola.yaml) | 同左 | 0 |
| jd 国际业务 · PfJdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJdIntl.yaml) | 同左 | 0 |
| chinaunicom 国际业务 · PfChinaunicomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChinaunicomIntl.yaml) | 同左 | 0 |
| ctexcel 国际业务 · PfCtexcel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCtexcel.yaml) | 同左 | 0 |
| kurogames 国际业务 · PfKurogamesIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKurogamesIntl.yaml) | 同左 | 0 |
| hypergryph 国际业务 · PfHypergryphIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHypergryphIntl.yaml) | 同左 | 0 |
| anker 国际业务 · PfAnkerIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAnkerIntl.yaml) | 同左 | 0 |
| auxgroup 国际业务 · PfAuxgroupIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAuxgroupIntl.yaml) | 同左 | 0 |
| bytedance-ai-!cn 国际业务 · PfBytedanceAiCn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBytedanceAiCn.yaml) | 同左 | 0 |
| chinatelecom 国际业务 · PfChinatelecomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChinatelecomIntl.yaml) | 同左 | 0 |
| googlefcm 国际业务 · PfGooglefcmIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGooglefcmIntl.yaml) | 同左 | 0 |
| sina 国际业务 · PfSinaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSinaIntl.yaml) | 同左 | 0 |
| alibabacloud 国际业务 · PfAlibabacloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAlibabacloudIntl.yaml) | 同左 | 0 |
| ctrip 国际业务 · PfCtripIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCtripIntl.yaml) | 同左 | 0 |
| aliyun 国际业务 · PfAliyunIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAliyunIntl.yaml) | 同左 | 0 |
| airchina 国际业务 · PfAirchinaIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAirchinaIntl.yaml) | 同左 | 0 |
| alibaba 国际业务 · PfAlibabaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAlibabaIntl.yaml) | 同左 | 0 |
| huaweicloud 国际业务 · PfHuaweicloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHuaweicloudIntl.yaml) | 同左 | 0 |
| icbc 国际业务 · PfIcbcIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIcbcIntl.yaml) | 同左 | 0 |
| huawei 国际业务 · PfHuaweiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHuaweiIntl.yaml) | 同左 | 0 |
| bytedance 国际业务 · PfBytedanceIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBytedanceIntl.yaml) | 同左 | 0 |
| qcloud 国际业务 · PfQcloudIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQcloudIntl.yaml) | 同左 | 0 |
| tencent 国际业务 · PfTencentIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTencentIntl.yaml) | 同左 | 0 |
| 其他已标注海外业务 · PfOverseasRegion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOverseasRegion.yaml) | 同左 | 0 |
| 已标注中国服务 · PfDomesticRegion | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDomesticRegion.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfDomesticRegion.yaml) | 0 |
| GitHub · 遥测 · PfGithubTelemetry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGithubTelemetry.yaml) | 同左 | 0 |
| Google Drive · 云端硬盘 · PfGoogleDrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleDrive.yaml) | 同左 | 0 |
| Gmail · 邮箱 · PfGoogleGmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleGmail.yaml) | 同左 | 0 |
| Google Maps · 地图 · PfGoogleMaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleMaps.yaml) | 同左 | 0 |
| Microsoft 365 · 门户与 Office 网页版 · PfMicrosoft365 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMicrosoft365.yaml) | 同左 | 0 |
| YouTube Music · 音乐入口 · PfYoutubeMusic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYoutubeMusic.yaml) | 同左 | 0 |
| Steam 社区 · PfSteamCommunity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteamCommunity.yaml) | 同左 | 0 |
| Steam 商店 · PfSteamStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteamStore.yaml) | 同左 | 0 |
| 0x0 · Pf0x0 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf0x0.yaml) | 同左 | 0 |
| 4pda · Pf4pda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf4pda.yaml) | 同左 | 0 |
| adblockplus · PfAdblockplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdblockplus.yaml) | 同左 | 0 |
| addtoany · PfAddtoany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAddtoany.yaml) | 同左 | 0 |
| anandtech · PfAnandtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAnandtech.yaml) | 同左 | 0 |
| apkcombo · PfApkcombo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfApkcombo.yaml) | 同左 | 0 |
| aptoide · PfAptoide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAptoide.yaml) | 同左 | 0 |
| betterexplained · PfBetterexplained | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBetterexplained.yaml) | 同左 | 0 |
| brilliant · PfBrilliant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBrilliant.yaml) | 同左 | 0 |
| btdig · PfBtdig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBtdig.yaml) | 同左 | 0 |
| casimages · PfCasimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCasimages.yaml) | 同左 | 0 |
| cerebras · PfCerebras | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCerebras.yaml) | 同左 | 0 |
| chatango · PfChatango | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChatango.yaml) | 同左 | 0 |
| chinapower · PfChinapower | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChinapower.yaml) | 同左 | 0 |
| cloudconvert · PfCloudconvert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCloudconvert.yaml) | 同左 | 0 |
| code · PfCode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCode.yaml) | 同左 | 0 |
| codecademy · PfCodecademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCodecademy.yaml) | 同左 | 0 |
| codeforces · PfCodeforces | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCodeforces.yaml) | 同左 | 0 |
| comfy-ui-launcher · PfComfyUiLauncher | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfComfyUiLauncher.yaml) | 同左 | 0 |
| craigslist · PfCraigslist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCraigslist.yaml) | 同左 | 0 |
| cuttly · PfCuttly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCuttly.yaml) | 同左 | 0 |
| decryptipastore · PfDecryptipastore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDecryptipastore.yaml) | 同左 | 0 |
| demonoid · PfDemonoid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDemonoid.yaml) | 同左 | 0 |
| ebuyer · PfEbuyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEbuyer.yaml) | 同左 | 0 |
| egghead · PfEgghead | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEgghead.yaml) | 同左 | 0 |
| electron · PfElectron | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfElectron.yaml) | 同左 | 0 |
| epicbrowser · PfEpicbrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEpicbrowser.yaml) | 同左 | 0 |
| evernote · PfEvernote | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEvernote.yaml) | 同左 | 0 |
| fanfiction · PfFanfiction | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFanfiction.yaml) | 同左 | 0 |
| faststone · PfFaststone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFaststone.yaml) | 同左 | 0 |
| feedly · PfFeedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFeedly.yaml) | 同左 | 0 |
| Figma · PfFigma | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFigma.yaml) | 同左 | 0 |
| fontexplorer · PfFontexplorer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFontexplorer.yaml) | 同左 | 0 |
| fontsinuse · PfFontsinuse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFontsinuse.yaml) | 同左 | 0 |
| freecodecamp · PfFreecodecamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFreecodecamp.yaml) | 同左 | 0 |
| freenode · PfFreenode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFreenode.yaml) | 同左 | 0 |
| gandi · PfGandi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGandi.yaml) | 同左 | 0 |
| gfycat · PfGfycat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGfycat.yaml) | 同左 | 0 |
| glyphs · PfGlyphs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGlyphs.yaml) | 同左 | 0 |
| gofundme · PfGofundme | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGofundme.yaml) | 同左 | 0 |
| gravatar · PfGravatar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGravatar.yaml) | 同左 | 0 |
| groq · PfGroq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGroq.yaml) | 同左 | 0 |
| huanghuagang · PfHuanghuagang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHuanghuagang.yaml) | 同左 | 0 |
| hurricaneelectric · PfHurricaneelectric | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHurricaneelectric.yaml) | 同左 | 0 |
| iina · PfIina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIina.yaml) | 同左 | 0 |
| imagebam · PfImagebam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImagebam.yaml) | 同左 | 0 |
| imagetwist · PfImagetwist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImagetwist.yaml) | 同左 | 0 |
| infrapedia · PfInfrapedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfInfrapedia.yaml) | 同左 | 0 |
| inoreader · PfInoreader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfInoreader.yaml) | 同左 | 0 |
| jiyukobo · PfJiyukobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJiyukobo.yaml) | 同左 | 0 |
| kernel · PfKernel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKernel.yaml) | 同左 | 0 |
| kick · PfKick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKick.yaml) | 同左 | 0 |
| kindle4rss · PfKindle4rss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKindle4rss.yaml) | 同左 | 0 |
| laracasts · PfLaracasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLaracasts.yaml) | 同左 | 0 |
| lavteam · PfLavteam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLavteam.yaml) | 同左 | 0 |
| lifewire · PfLifewire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLifewire.yaml) | 同左 | 0 |
| linotype · PfLinotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLinotype.yaml) | 同左 | 0 |
| linux · PfLinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLinux.yaml) | 同左 | 0 |
| lowiro · PfLowiro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLowiro.yaml) | 同左 | 0 |
| masterclass · PfMasterclass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMasterclass.yaml) | 同左 | 0 |
| metacritic · PfMetacritic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMetacritic.yaml) | 同左 | 0 |
| miraheze · PfMiraheze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMiraheze.yaml) | 同左 | 0 |
| mocha · PfMocha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMocha.yaml) | 同左 | 0 |
| modrinth · PfModrinth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfModrinth.yaml) | 同左 | 0 |
| mytvsuper · PfMytvsuper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMytvsuper.yaml) | 同左 | 0 |
| mzed · PfMzed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMzed.yaml) | 同左 | 0 |
| neuralink · PfNeuralink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNeuralink.yaml) | 同左 | 0 |
| nodejs · PfNodejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNodejs.yaml) | 同左 | 0 |
| opencollective · PfOpencollective | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpencollective.yaml) | 同左 | 0 |
| paskoocheh · PfPaskoocheh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPaskoocheh.yaml) | 同左 | 0 |
| pastebin · PfPastebin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPastebin.yaml) | 同左 | 0 |
| pbs · PfPbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPbs.yaml) | 同左 | 0 |
| pingpe · PfPingpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPingpe.yaml) | 同左 | 0 |
| pixhost · PfPixhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPixhost.yaml) | 同左 | 0 |
| pstorage · PfPstorage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPstorage.yaml) | 同左 | 0 |
| quantil · PfQuantil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQuantil.yaml) | 同左 | 0 |
| reurl · PfReurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfReurl.yaml) | 同左 | 0 |
| rsshub · PfRsshub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRsshub.yaml) | 同左 | 0 |
| setapp · PfSetapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSetapp.yaml) | 同左 | 0 |
| sharethis · PfSharethis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSharethis.yaml) | 同左 | 0 |
| shorturl · PfShorturl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfShorturl.yaml) | 同左 | 0 |
| sitepoint · PfSitepoint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSitepoint.yaml) | 同左 | 0 |
| skillshare · PfSkillshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSkillshare.yaml) | 同左 | 0 |
| smena · PfSmena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSmena.yaml) | 同左 | 0 |
| spacemail · PfSpacemail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpacemail.yaml) | 同左 | 0 |
| starfieldtech · PfStarfieldtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStarfieldtech.yaml) | 同左 | 0 |
| steamunlocked · PfSteamunlocked | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteamunlocked.yaml) | 同左 | 0 |
| steemit · PfSteemit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteemit.yaml) | 同左 | 0 |
| svp · PfSvp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSvp.yaml) | 同左 | 0 |
| taboola · PfTaboola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTaboola.yaml) | 同左 | 0 |
| techtimes · PfTechtimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTechtimes.yaml) | 同左 | 0 |
| temp-mail · PfTempMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTempMail.yaml) | 同左 | 0 |
| theboringcompany · PfTheboringcompany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTheboringcompany.yaml) | 同左 | 0 |
| tidelift · PfTidelift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTidelift.yaml) | 同左 | 0 |
| tinyurl · PfTinyurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTinyurl.yaml) | 同左 | 0 |
| torproject · PfTorproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTorproject.yaml) | 同左 | 0 |
| trustwallet · PfTrustwallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTrustwallet.yaml) | 同左 | 0 |
| trustwave · PfTrustwave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTrustwave.yaml) | 同左 | 0 |
| tsquare · PfTsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTsquare.yaml) | 同左 | 0 |
| tumblr · PfTumblr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTumblr.yaml) | 同左 | 0 |
| tvdb · PfTvdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTvdb.yaml) | 同左 | 0 |
| twca · PfTwca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTwca.yaml) | 同左 | 0 |
| typenetwork · PfTypenetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTypenetwork.yaml) | 同左 | 0 |
| typography · PfTypography | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTypography.yaml) | 同左 | 0 |
| udacity · PfUdacity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUdacity.yaml) | 同左 | 0 |
| vultr · PfVultr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVultr.yaml) | 同左 | 0 |
| w3schools · PfW3schools | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfW3schools.yaml) | 同左 | 0 |
| webtype · PfWebtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWebtype.yaml) | 同左 | 0 |
| wikihow · PfWikihow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWikihow.yaml) | 同左 | 0 |
| windy · PfWindy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWindy.yaml) | 同左 | 0 |
| wish · PfWish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWish.yaml) | 同左 | 0 |
| xdty · PfXdty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXdty.yaml) | 同左 | 0 |
| xingrz · PfXingrz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXingrz.yaml) | 同左 | 0 |
| ynoproject · PfYnoproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYnoproject.yaml) | 同左 | 0 |
| zotero · PfZotero | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZotero.yaml) | 同左 | 0 |
| 4plebs · Pf4plebs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf4plebs.yaml) | 同左 | 0 |
| 7tv · Pf7tv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf7tv.yaml) | 同左 | 0 |
| 928plus · Pf928plus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf928plus.yaml) | 同左 | 0 |
| accuweather · PfAccuweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAccuweather.yaml) | 同左 | 0 |
| actalis · PfActalis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfActalis.yaml) | 同左 | 0 |
| adblock · PfAdblock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdblock.yaml) | 同左 | 0 |
| afp · PfAfp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAfp.yaml) | 同左 | 0 |
| anon-v · PfAnonV | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAnonV.yaml) | 同左 | 0 |
| ap · PfAp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAp.yaml) | 同左 | 0 |
| apa · PfApa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfApa.yaml) | 同左 | 0 |
| apkmirror · PfApkmirror | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfApkmirror.yaml) | 同左 | 0 |
| artstation · PfArtstation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfArtstation.yaml) | 同左 | 0 |
| asproex · PfAsproex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAsproex.yaml) | 同左 | 0 |
| bandcamp · PfBandcamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBandcamp.yaml) | 同左 | 0 |
| bdsmhub · PfBdsmhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBdsmhub.yaml) | 同左 | 0 |
| betboom · PfBetboom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBetboom.yaml) | 同左 | 0 |
| bitflyer · PfBitflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBitflyer.yaml) | 同左 | 0 |
| blurams · PfBlurams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBlurams.yaml) | 同左 | 0 |
| books · PfBooks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBooks.yaml) | 同左 | 0 |
| boomerang · PfBoomerang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBoomerang.yaml) | 同左 | 0 |
| bootstrap · PfBootstrap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBootstrap.yaml) | 同左 | 0 |
| boslife · PfBoslife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBoslife.yaml) | 同左 | 0 |
| boxun · PfBoxun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBoxun.yaml) | 同左 | 0 |
| buymeacoffee · PfBuymeacoffee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBuymeacoffee.yaml) | 同左 | 0 |
| c-span · PfCSpan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCSpan.yaml) | 同左 | 0 |
| camwhores · PfCamwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCamwhores.yaml) | 同左 | 0 |
| catchplay · PfCatchplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCatchplay.yaml) | 同左 | 0 |
| cdn77 · PfCdn77 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCdn77.yaml) | 同左 | 0 |
| ceno · PfCeno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCeno.yaml) | 同左 | 0 |
| certinomis · PfCertinomis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCertinomis.yaml) | 同左 | 0 |
| chegg · PfChegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChegg.yaml) | 同左 | 0 |
| chesscom · PfChesscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChesscom.yaml) | 同左 | 0 |
| citizenlab · PfCitizenlab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCitizenlab.yaml) | 同左 | 0 |
| cloudflare-ipfs · PfCloudflareIpfs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCloudflareIpfs.yaml) | 同左 | 0 |
| cloudinary · PfCloudinary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCloudinary.yaml) | 同左 | 0 |
| cloudns · PfCloudns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCloudns.yaml) | 同左 | 0 |
| codeberg · PfCodeberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCodeberg.yaml) | 同左 | 0 |
| comodo · PfComodo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfComodo.yaml) | 同左 | 0 |
| contentful · PfContentful | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfContentful.yaml) | 同左 | 0 |
| coupang · PfCoupang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCoupang.yaml) | 同左 | 0 |
| csis · PfCsis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCsis.yaml) | 同左 | 0 |
| cuinc · PfCuinc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCuinc.yaml) | 同左 | 0 |
| curseforge · PfCurseforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCurseforge.yaml) | 同左 | 0 |
| cybertrust · PfCybertrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCybertrust.yaml) | 同左 | 0 |
| cylink · PfCylink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCylink.yaml) | 同左 | 0 |
| dandanplay · PfDandanplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDandanplay.yaml) | 同左 | 0 |
| dandanzan · PfDandanzan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDandanzan.yaml) | 同左 | 0 |
| deezer · PfDeezer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDeezer.yaml) | 同左 | 0 |
| deribit · PfDeribit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDeribit.yaml) | 同左 | 0 |
| digitalplayground · PfDigitalplayground | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDigitalplayground.yaml) | 同左 | 0 |
| dmit · PfDmit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDmit.yaml) | 同左 | 0 |
| doi · PfDoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDoi.yaml) | 同左 | 0 |
| dribbble · PfDribbble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDribbble.yaml) | 同左 | 0 |
| duyaoss · PfDuyaoss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDuyaoss.yaml) | 同左 | 0 |
| dw · PfDw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDw.yaml) | 同左 | 0 |
| edx · PfEdx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEdx.yaml) | 同左 | 0 |
| eneba · PfEneba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEneba.yaml) | 同左 | 0 |
| entermediadb · PfEntermediadb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEntermediadb.yaml) | 同左 | 0 |
| fans66 · PfFans66 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFans66.yaml) | 同左 | 0 |
| fastlane · PfFastlane | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFastlane.yaml) | 同左 | 0 |
| filimo · PfFilimo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFilimo.yaml) | 同左 | 0 |
| flatpak · PfFlatpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFlatpak.yaml) | 同左 | 0 |
| flibusta · PfFlibusta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFlibusta.yaml) | 同左 | 0 |
| flowwow · PfFlowwow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFlowwow.yaml) | 同左 | 0 |
| fontawesome · PfFontawesome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFontawesome.yaml) | 同左 | 0 |
| fonts · PfFonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFonts.yaml) | 同左 | 0 |
| forbes · PfForbes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfForbes.yaml) | 同左 | 0 |
| freebuff · PfFreebuff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFreebuff.yaml) | 同左 | 0 |
| fzdm · PfFzdm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFzdm.yaml) | 同左 | 0 |
| ggsel · PfGgsel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGgsel.yaml) | 同左 | 0 |
| giffgaff · PfGiffgaff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGiffgaff.yaml) | 同左 | 0 |
| gitbook · PfGitbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGitbook.yaml) | 同左 | 0 |
| GitHub1s · PfGithub1s | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGithub1s.yaml) | 同左 | 0 |
| globalvoices · PfGlobalvoices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGlobalvoices.yaml) | 同左 | 0 |
| goodreads · PfGoodreads | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoodreads.yaml) | 同左 | 0 |
| goqsystem · PfGoqsystem | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoqsystem.yaml) | 同左 | 0 |
| grafanalabs · PfGrafanalabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGrafanalabs.yaml) | 同左 | 0 |
| habr · PfHabr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHabr.yaml) | 同左 | 0 |
| haveibeenpwned · PfHaveibeenpwned | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHaveibeenpwned.yaml) | 同左 | 0 |
| heyzo · PfHeyzo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHeyzo.yaml) | 同左 | 0 |
| hitun · PfHitun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHitun.yaml) | 同左 | 0 |
| hkgolden · PfHkgolden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkgolden.yaml) | 同左 | 0 |
| hm · PfHm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHm.yaml) | 同左 | 0 |
| homebrew · PfHomebrew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHomebrew.yaml) | 同左 | 0 |
| homedepot · PfHomedepot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHomedepot.yaml) | 同左 | 0 |
| hongkongpost · PfHongkongpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHongkongpost.yaml) | 同左 | 0 |
| hubblephone · PfHubblephone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHubblephone.yaml) | 同左 | 0 |
| humblebundle · PfHumblebundle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHumblebundle.yaml) | 同左 | 0 |
| illgames · PfIllgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIllgames.yaml) | 同左 | 0 |
| illusion · PfIllusion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIllusion.yaml) | 同左 | 0 |
| imageshack · PfImageshack | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImageshack.yaml) | 同左 | 0 |
| imgix · PfImgix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImgix.yaml) | 同左 | 0 |
| isgd · PfIsgd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIsgd.yaml) | 同左 | 0 |
| itchio · PfItchio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfItchio.yaml) | 同左 | 0 |
| ixsystems · PfIxsystems | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIxsystems.yaml) | 同左 | 0 |
| iyf · PfIyf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIyf.yaml) | 同左 | 0 |
| javcc · PfJavcc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJavcc.yaml) | 同左 | 0 |
| javwide · PfJavwide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJavwide.yaml) | 同左 | 0 |
| johren · PfJohren | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJohren.yaml) | 同左 | 0 |
| keybase · PfKeybase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKeybase.yaml) | 同左 | 0 |
| khanacademy · PfKhanacademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKhanacademy.yaml) | 同左 | 0 |
| kingkonglive · PfKingkonglive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKingkonglive.yaml) | 同左 | 0 |
| kodi · PfKodi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKodi.yaml) | 同左 | 0 |
| konachan · PfKonachan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKonachan.yaml) | 同左 | 0 |
| kraken · PfKraken | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKraken.yaml) | 同左 | 0 |
| kubakuba · PfKubakuba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKubakuba.yaml) | 同左 | 0 |
| kubernetes · PfKubernetes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKubernetes.yaml) | 同左 | 0 |
| kucoin · PfKucoin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKucoin.yaml) | 同左 | 0 |
| lantern · PfLantern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLantern.yaml) | 同左 | 0 |
| lethalhardcore · PfLethalhardcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLethalhardcore.yaml) | 同左 | 0 |
| liberapay · PfLiberapay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLiberapay.yaml) | 同左 | 0 |
| librewolf · PfLibrewolf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLibrewolf.yaml) | 同左 | 0 |
| lihkg · PfLihkg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLihkg.yaml) | 同左 | 0 |
| linguee · PfLinguee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLinguee.yaml) | 同左 | 0 |
| linuxdo · PfLinuxdo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLinuxdo.yaml) | 同左 | 0 |
| lisiku · PfLisiku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLisiku.yaml) | 同左 | 0 |
| livejournal · PfLivejournal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLivejournal.yaml) | 同左 | 0 |
| liveperson · PfLiveperson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLiveperson.yaml) | 同左 | 0 |
| localbitcoins · PfLocalbitcoins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLocalbitcoins.yaml) | 同左 | 0 |
| londonreal · PfLondonreal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLondonreal.yaml) | 同左 | 0 |
| ltn · PfLtn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLtn.yaml) | 同左 | 0 |
| manhuagui · PfManhuagui | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfManhuagui.yaml) | 同左 | 0 |
| manoto · PfManoto | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfManoto.yaml) | 同左 | 0 |
| manus · PfManus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfManus.yaml) | 同左 | 0 |
| mapbox · PfMapbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMapbox.yaml) | 同左 | 0 |
| mediascope-ru · PfMediascopeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMediascopeRu.yaml) | 同左 | 0 |
| medium · PfMedium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMedium.yaml) | 同左 | 0 |
| meduza · PfMeduza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMeduza.yaml) | 同左 | 0 |
| mobile01 · PfMobile01 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMobile01.yaml) | 同左 | 0 |
| mongodb · PfMongodb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMongodb.yaml) | 同左 | 0 |
| morisawa · PfMorisawa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMorisawa.yaml) | 同左 | 0 |
| mosmetro · PfMosmetro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMosmetro.yaml) | 同左 | 0 |
| moxing · PfMoxing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMoxing.yaml) | 同左 | 0 |
| msi · PfMsi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMsi.yaml) | 同左 | 0 |
| mubi · PfMubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMubi.yaml) | 同左 | 0 |
| musixmatch · PfMusixmatch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMusixmatch.yaml) | 同左 | 0 |
| mydirtyhobby · PfMydirtyhobby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMydirtyhobby.yaml) | 同左 | 0 |
| myfonts · PfMyfonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMyfonts.yaml) | 同左 | 0 |
| myoffice-ru · PfMyofficeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMyofficeRu.yaml) | 同左 | 0 |
| myradio · PfMyradio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMyradio.yaml) | 同左 | 0 |
| neowin · PfNeowin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNeowin.yaml) | 同左 | 0 |
| newegg · PfNewegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNewegg.yaml) | 同左 | 0 |
| newgrounds · PfNewgrounds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNewgrounds.yaml) | 同左 | 0 |
| nexo · PfNexo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNexo.yaml) | 同左 | 0 |
| nexusmods · PfNexusmods | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNexusmods.yaml) | 同左 | 0 |
| nginx · PfNginx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNginx.yaml) | 同左 | 0 |
| nikkan-gendai · PfNikkanGendai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNikkanGendai.yaml) | 同左 | 0 |
| nist · PfNist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNist.yaml) | 同左 | 0 |
| nordstrom · PfNordstrom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNordstrom.yaml) | 同左 | 0 |
| nordvpn · PfNordvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNordvpn.yaml) | 同左 | 0 |
| nutaku · PfNutaku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNutaku.yaml) | 同左 | 0 |
| nyaa · PfNyaa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNyaa.yaml) | 同左 | 0 |
| okaapps · PfOkaapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOkaapps.yaml) | 同左 | 0 |
| op · PfOp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOp.yaml) | 同左 | 0 |
| openrec · PfOpenrec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenrec.yaml) | 同左 | 0 |
| openweather · PfOpenweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenweather.yaml) | 同左 | 0 |
| openwrt · PfOpenwrt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenwrt.yaml) | 同左 | 0 |
| organicmaps · PfOrganicmaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOrganicmaps.yaml) | 同左 | 0 |
| oskelly · PfOskelly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOskelly.yaml) | 同左 | 0 |
| pagecdn · PfPagecdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPagecdn.yaml) | 同左 | 0 |
| pandanet · PfPandanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPandanet.yaml) | 同左 | 0 |
| paofuyun · PfPaofuyun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPaofuyun.yaml) | 同左 | 0 |
| pawchive · PfPawchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPawchive.yaml) | 同左 | 0 |
| osu · PfOsu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOsu.yaml) | 同左 | 0 |
| peppy · PfPeppy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPeppy.yaml) | 同左 | 0 |
| pinggy · PfPinggy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPinggy.yaml) | 同左 | 0 |
| pingsx · PfPingsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPingsx.yaml) | 同左 | 0 |
| pinkcore · PfPinkcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPinkcore.yaml) | 同左 | 0 |
| playcover · PfPlaycover | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPlaycover.yaml) | 同左 | 0 |
| plutotv · PfPlutotv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPlutotv.yaml) | 同左 | 0 |
| pocketcasts · PfPocketcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPocketcasts.yaml) | 同左 | 0 |
| poe · PfPoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPoe.yaml) | 同左 | 0 |
| polocloud · PfPolocloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPolocloud.yaml) | 同左 | 0 |
| polymer · PfPolymer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPolymer.yaml) | 同左 | 0 |
| pornpros · PfPornpros | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPornpros.yaml) | 同左 | 0 |
| postimages · PfPostimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPostimages.yaml) | 同左 | 0 |
| projectsekai · PfProjectsekai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfProjectsekai.yaml) | 同左 | 0 |
| proquest · PfProquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfProquest.yaml) | 同左 | 0 |
| pubmatic · PfPubmatic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPubmatic.yaml) | 同左 | 0 |
| qt · PfQt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQt.yaml) | 同左 | 0 |
| reabble · PfReabble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfReabble.yaml) | 同左 | 0 |
| realitykings · PfRealitykings | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRealitykings.yaml) | 同左 | 0 |
| realtype · PfRealtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRealtype.yaml) | 同左 | 0 |
| rebrandly · PfRebrandly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRebrandly.yaml) | 同左 | 0 |
| redhat · PfRedhat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRedhat.yaml) | 同左 | 0 |
| redis · PfRedis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRedis.yaml) | 同左 | 0 |
| rthk · PfRthk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRthk.yaml) | 同左 | 0 |
| ruby · PfRuby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRuby.yaml) | 同左 | 0 |
| ruleoflaw · PfRuleoflaw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRuleoflaw.yaml) | 同左 | 0 |
| rumble · PfRumble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRumble.yaml) | 同左 | 0 |
| ruten · PfRuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRuten.yaml) | 同左 | 0 |
| safepal · PfSafepal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSafepal.yaml) | 同左 | 0 |
| scala · PfScala | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfScala.yaml) | 同左 | 0 |
| sciencedirect · PfSciencedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSciencedirect.yaml) | 同左 | 0 |
| scmp · PfScmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfScmp.yaml) | 同左 | 0 |
| sehuatang · PfSehuatang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSehuatang.yaml) | 同左 | 0 |
| servicepipe · PfServicepipe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfServicepipe.yaml) | 同左 | 0 |
| setn · PfSetn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSetn.yaml) | 同左 | 0 |
| shadowsockscom · PfShadowsockscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfShadowsockscom.yaml) | 同左 | 0 |
| shireyishunjian · PfShireyishunjian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfShireyishunjian.yaml) | 同左 | 0 |
| showtimeanytime · PfShowtimeanytime | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfShowtimeanytime.yaml) | 同左 | 0 |
| skyeng · PfSkyeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSkyeng.yaml) | 同左 | 0 |
| smtiaojiaoshi · PfSmtiaojiaoshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSmtiaojiaoshi.yaml) | 同左 | 0 |
| snapcraft · PfSnapcraft | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSnapcraft.yaml) | 同左 | 0 |
| softether · PfSoftether | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSoftether.yaml) | 同左 | 0 |
| sokolov · PfSokolov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSokolov.yaml) | 同左 | 0 |
| sourcehut · PfSourcehut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSourcehut.yaml) | 同左 | 0 |
| soyjakparty · PfSoyjakparty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSoyjakparty.yaml) | 同左 | 0 |
| spaceship · PfSpaceship | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpaceship.yaml) | 同左 | 0 |
| spacex · PfSpacex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpacex.yaml) | 同左 | 0 |
| spiceworks · PfSpiceworks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpiceworks.yaml) | 同左 | 0 |
| squirrelvpn · PfSquirrelvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSquirrelvpn.yaml) | 同左 | 0 |
| sslcom · PfSslcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSslcom.yaml) | 同左 | 0 |
| st · PfSt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSt.yaml) | 同左 | 0 |
| stackpath · PfStackpath | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStackpath.yaml) | 同左 | 0 |
| startpage · PfStartpage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStartpage.yaml) | 同左 | 0 |
| streamable · PfStreamable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStreamable.yaml) | 同左 | 0 |
| subscene · PfSubscene | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSubscene.yaml) | 同左 | 0 |
| suno · PfSuno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSuno.yaml) | 同左 | 0 |
| surflite · PfSurflite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSurflite.yaml) | 同左 | 0 |
| suruga-ya · PfSurugaYa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSurugaYa.yaml) | 同左 | 0 |
| symantec · PfSymantec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSymantec.yaml) | 同左 | 0 |
| techpowerup · PfTechpowerup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTechpowerup.yaml) | 同左 | 0 |
| ted · PfTed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTed.yaml) | 同左 | 0 |
| theinitium · PfTheinitium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTheinitium.yaml) | 同左 | 0 |
| Threads · PfThreads | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfThreads.yaml) | 同左 | 0 |
| tokyo-sports · PfTokyoSports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTokyoSports.yaml) | 同左 | 0 |
| translatewiki · PfTranslatewiki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTranslatewiki.yaml) | 同左 | 0 |
| trello · PfTrello | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTrello.yaml) | 同左 | 0 |
| tube8 · PfTube8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTube8.yaml) | 同左 | 0 |
| typekit · PfTypekit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTypekit.yaml) | 同左 | 0 |
| udemy · PfUdemy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUdemy.yaml) | 同左 | 0 |
| usersdrive · PfUsersdrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUsersdrive.yaml) | 同左 | 0 |
| v8 · PfV8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfV8.yaml) | 同左 | 0 |
| volmoe · PfVolmoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVolmoe.yaml) | 同左 | 0 |
| wallhaven · PfWallhaven | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWallhaven.yaml) | 同左 | 0 |
| watchout · PfWatchout | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWatchout.yaml) | 同左 | 0 |
| whoosh · PfWhoosh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWhoosh.yaml) | 同左 | 0 |
| wikidot · PfWikidot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWikidot.yaml) | 同左 | 0 |
| wise · PfWise | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWise.yaml) | 同左 | 0 |
| wwe · PfWwe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWwe.yaml) | 同左 | 0 |
| wynd · PfWynd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWynd.yaml) | 同左 | 0 |
| yadro · PfYadro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYadro.yaml) | 同左 | 0 |
| ycombinator · PfYcombinator | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYcombinator.yaml) | 同左 | 0 |
| youjizz · PfYoujizz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYoujizz.yaml) | 同左 | 0 |
| z3x-team · PfZ3xTeam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZ3xTeam.yaml) | 同左 | 0 |
| zeplin · PfZeplin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZeplin.yaml) | 同左 | 0 |
| 4chan · Pf4chan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf4chan.yaml) | 同左 | 0 |
| 5ch · Pf5ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf5ch.yaml) | 同左 | 0 |
| acer · PfAcer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAcer.yaml) | 同左 | 0 |
| addthis · PfAddthis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAddthis.yaml) | 同左 | 0 |
| aerogard · PfAerogard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAerogard.yaml) | 同左 | 0 |
| amazontrust · PfAmazontrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAmazontrust.yaml) | 同左 | 0 |
| aparat · PfAparat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAparat.yaml) | 同左 | 0 |
| asobo · PfAsobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAsobo.yaml) | 同左 | 0 |
| aviasales · PfAviasales | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAviasales.yaml) | 同左 | 0 |
| avmoo · PfAvmoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAvmoo.yaml) | 同左 | 0 |
| bamtech · PfBamtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBamtech.yaml) | 同左 | 0 |
| bangumi · PfBangumi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBangumi.yaml) | 同左 | 0 |
| bestchange · PfBestchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBestchange.yaml) | 同左 | 0 |
| bitly · PfBitly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBitly.yaml) | 同左 | 0 |
| bitsquare · PfBitsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBitsquare.yaml) | 同左 | 0 |
| blender · PfBlender | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBlender.yaml) | 同左 | 0 |
| bluearchive · PfBluearchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBluearchive.yaml) | 同左 | 0 |
| bluesky · PfBluesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBluesky.yaml) | 同左 | 0 |
| booking · PfBooking | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBooking.yaml) | 同左 | 0 |
| cavporn · PfCavporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCavporn.yaml) | 同左 | 0 |
| cdek · PfCdek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCdek.yaml) | 同左 | 0 |
| certum · PfCertum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCertum.yaml) | 同左 | 0 |
| ck101 · PfCk101 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCk101.yaml) | 同左 | 0 |
| clearasil · PfClearasil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfClearasil.yaml) | 同左 | 0 |
| clearbit · PfClearbit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfClearbit.yaml) | 同左 | 0 |
| clips4sale · PfClips4sale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfClips4sale.yaml) | 同左 | 0 |
| clubhouse · PfClubhouse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfClubhouse.yaml) | 同左 | 0 |
| cnbc · PfCnbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCnbc.yaml) | 同左 | 0 |
| cnbeta · PfCnbeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCnbeta.yaml) | 同左 | 0 |
| coinone · PfCoinone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCoinone.yaml) | 同左 | 0 |
| coomer · PfCoomer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCoomer.yaml) | 同左 | 0 |
| costco · PfCostco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCostco.yaml) | 同左 | 0 |
| dailymotion · PfDailymotion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDailymotion.yaml) | 同左 | 0 |
| dart · PfDart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDart.yaml) | 同左 | 0 |
| debian · PfDebian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDebian.yaml) | 同左 | 0 |
| deviantart · PfDeviantart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDeviantart.yaml) | 同左 | 0 |
| discourse · PfDiscourse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDiscourse.yaml) | 同左 | 0 |
| discoveryplus · PfDiscoveryplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDiscoveryplus.yaml) | 同左 | 0 |
| divar · PfDivar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDivar.yaml) | 同左 | 0 |
| dmm-porn · PfDmmPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDmmPorn.yaml) | 同左 | 0 |
| dslreports · PfDslreports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDslreports.yaml) | 同左 | 0 |
| dsn-host · PfDsnHost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDsnHost.yaml) | 同左 | 0 |
| eduhk · PfEduhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEduhk.yaml) | 同左 | 0 |
| elevenlabs · PfElevenlabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfElevenlabs.yaml) | 同左 | 0 |
| embedly · PfEmbedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEmbedly.yaml) | 同左 | 0 |
| escapefromtarkov · PfEscapefromtarkov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEscapefromtarkov.yaml) | 同左 | 0 |
| esri · PfEsri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEsri.yaml) | 同左 | 0 |
| faceit · PfFaceit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFaceit.yaml) | 同左 | 0 |
| fflogs · PfFflogs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFflogs.yaml) | 同左 | 0 |
| fibank · PfFibank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFibank.yaml) | 同左 | 0 |
| flutter · PfFlutter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFlutter.yaml) | 同左 | 0 |
| flyio · PfFlyio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFlyio.yaml) | 同左 | 0 |
| formula1 · PfFormula1 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFormula1.yaml) | 同左 | 0 |
| ftv · PfFtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFtv.yaml) | 同左 | 0 |
| funpay · PfFunpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFunpay.yaml) | 同左 | 0 |
| gamesplanet · PfGamesplanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGamesplanet.yaml) | 同左 | 0 |
| haskell · PfHaskell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHaskell.yaml) | 同左 | 0 |
| hcaptcha · PfHcaptcha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHcaptcha.yaml) | 同左 | 0 |
| hkbu · PfHkbu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkbu.yaml) | 同左 | 0 |
| hkedcity · PfHkedcity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkedcity.yaml) | 同左 | 0 |
| Hugging Face · PfHuggingface | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHuggingface.yaml) | 同左 | 0 |
| icloudprivaterelay · PfIcloudprivaterelay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIcloudprivaterelay.yaml) | 同左 | 0 |
| ideco-ru · PfIdecoRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIdecoRu.yaml) | 同左 | 0 |
| identrust · PfIdentrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIdentrust.yaml) | 同左 | 0 |
| imagecurl · PfImagecurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImagecurl.yaml) | 同左 | 0 |
| imgbb · PfImgbb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImgbb.yaml) | 同左 | 0 |
| imgur · PfImgur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImgur.yaml) | 同左 | 0 |
| infowars · PfInfowars | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfInfowars.yaml) | 同左 | 0 |
| inshot · PfInshot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfInshot.yaml) | 同左 | 0 |
| internet-archive · PfInternetArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfInternetArchive.yaml) | 同左 | 0 |
| jable · PfJable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJable.yaml) | 同左 | 0 |
| java · PfJava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJava.yaml) | 同左 | 0 |
| javbus · PfJavbus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJavbus.yaml) | 同左 | 0 |
| jetbrains-ai · PfJetbrainsAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJetbrainsAi.yaml) | 同左 | 0 |
| jquery · PfJquery | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJquery.yaml) | 同左 | 0 |
| jsdelivr · PfJsdelivr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJsdelivr.yaml) | 同左 | 0 |
| justav · PfJustav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJustav.yaml) | 同左 | 0 |
| kemono · PfKemono | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKemono.yaml) | 同左 | 0 |
| kktv · PfKktv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKktv.yaml) | 同左 | 0 |
| lastpass · PfLastpass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLastpass.yaml) | 同左 | 0 |
| letsencrypt · PfLetsencrypt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLetsencrypt.yaml) | 同左 | 0 |
| lighter · PfLighter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLighter.yaml) | 同左 | 0 |
| localizejs · PfLocalizejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLocalizejs.yaml) | 同左 | 0 |
| louisvuitton · PfLouisvuitton | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLouisvuitton.yaml) | 同左 | 0 |
| mixi · PfMixi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMixi.yaml) | 同左 | 0 |
| mvideo · PfMvideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMvideo.yaml) | 同左 | 0 |
| n26 · PfN26 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfN26.yaml) | 同左 | 0 |
| n3ro · PfN3ro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfN3ro.yaml) | 同左 | 0 |
| netflav · PfNetflav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNetflav.yaml) | 同左 | 0 |
| nexitally · PfNexitally | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNexitally.yaml) | 同左 | 0 |
| nicegram · PfNicegram | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNicegram.yaml) | 同左 | 0 |
| npmjs · PfNpmjs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNpmjs.yaml) | 同左 | 0 |
| nypost · PfNypost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNypost.yaml) | 同左 | 0 |
| ogury · PfOgury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOgury.yaml) | 同左 | 0 |
| playboy · PfPlayboy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPlayboy.yaml) | 同左 | 0 |
| positive-technologies · PfPositiveTechnologies | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPositiveTechnologies.yaml) | 同左 | 0 |
| ptt · PfPtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPtt.yaml) | 同左 | 0 |
| pugpig · PfPugpig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPugpig.yaml) | 同左 | 0 |
| quip · PfQuip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQuip.yaml) | 同左 | 0 |
| radiko · PfRadiko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRadiko.yaml) | 同左 | 0 |
| scaleflex · PfScaleflex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfScaleflex.yaml) | 同左 | 0 |
| scenesource · PfScenesource | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfScenesource.yaml) | 同左 | 0 |
| scp · PfScp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfScp.yaml) | 同左 | 0 |
| secom · PfSecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSecom.yaml) | 同左 | 0 |
| slideshare · PfSlideshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSlideshare.yaml) | 同左 | 0 |
| soundcloud · PfSoundcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSoundcloud.yaml) | 同左 | 0 |
| spankbang · PfSpankbang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpankbang.yaml) | 同左 | 0 |
| ssrcloud · PfSsrcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSsrcloud.yaml) | 同左 | 0 |
| steaminventoryhelper · PfSteaminventoryhelper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteaminventoryhelper.yaml) | 同左 | 0 |
| straitsx · PfStraitsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStraitsx.yaml) | 同左 | 0 |
| strikingly · PfStrikingly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStrikingly.yaml) | 同左 | 0 |
| swag · PfSwag | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSwag.yaml) | 同左 | 0 |
| t2-ru · PfT2Ru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfT2Ru.yaml) | 同左 | 0 |
| tailscale · PfTailscale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTailscale.yaml) | 同左 | 0 |
| target · PfTarget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTarget.yaml) | 同左 | 0 |
| teamspeak · PfTeamspeak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTeamspeak.yaml) | 同左 | 0 |
| telekom · PfTelekom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTelekom.yaml) | 同左 | 0 |
| termux · PfTermux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTermux.yaml) | 同左 | 0 |
| thetype · PfThetype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfThetype.yaml) | 同左 | 0 |
| tidal · PfTidal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTidal.yaml) | 同左 | 0 |
| tokyo-toshokan · PfTokyoToshokan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTokyoToshokan.yaml) | 同左 | 0 |
| tonec · PfTonec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTonec.yaml) | 同左 | 0 |
| tor · PfTor | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTor.yaml) | 同左 | 0 |
| trackernetwork · PfTrackernetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTrackernetwork.yaml) | 同左 | 0 |
| truyen-hentai · PfTruyenHentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTruyenHentai.yaml) | 同左 | 0 |
| twilio · PfTwilio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTwilio.yaml) | 同左 | 0 |
| uber · PfUber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUber.yaml) | 同左 | 0 |
| v2ex · PfV2ex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfV2ex.yaml) | 同左 | 0 |
| v2ray · PfV2ray | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfV2ray.yaml) | 同左 | 0 |
| vpngate · PfVpngate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVpngate.yaml) | 同左 | 0 |
| vrcdn · PfVrcdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVrcdn.yaml) | 同左 | 0 |
| vrchat · PfVrchat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVrchat.yaml) | 同左 | 0 |
| winline · PfWinline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWinline.yaml) | 同左 | 0 |
| wistia · PfWistia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWistia.yaml) | 同左 | 0 |
| youmind · PfYoumind | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYoumind.yaml) | 同左 | 0 |
| zaobao · PfZaobao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZaobao.yaml) | 同左 | 0 |
| Zoom · PfZoom | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZoom.yaml) | 同左 | 0 |
| zynga · PfZynga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZynga.yaml) | 同左 | 0 |
| 2ch · Pf2ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf2ch.yaml) | 同左 | 0 |
| 54647 · Pf54647 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf54647.yaml) | 同左 | 0 |
| abc · PfAbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAbc.yaml) | 同左 | 0 |
| adjust · PfAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdjust.yaml) | 同左 | 0 |
| anaconda · PfAnaconda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAnaconda.yaml) | 同左 | 0 |
| Android · PfAndroid | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAndroid.yaml) | 同左 | 0 |
| apple-podcasts · PfApplePodcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfApplePodcasts.yaml) | 同左 | 0 |
| archiveofourown · PfArchiveofourown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfArchiveofourown.yaml) | 同左 | 0 |
| arphic · PfArphic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfArphic.yaml) | 同左 | 0 |
| asus · PfAsus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAsus.yaml) | 同左 | 0 |
| barrons · PfBarrons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBarrons.yaml) | 同左 | 0 |
| bilibili2 · PfBilibili2 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBilibili2.yaml) | 同左 | 0 |
| boboporn · PfBoboporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBoboporn.yaml) | 同左 | 0 |
| bttzyw · PfBttzyw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBttzyw.yaml) | 同左 | 0 |
| cityu-hk · PfCityuHk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCityuHk.yaml) | 同左 | 0 |
| cloudcone · PfCloudcone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCloudcone.yaml) | 同左 | 0 |
| collabora · PfCollabora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCollabora.yaml) | 同左 | 0 |
| comfy · PfComfy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfComfy.yaml) | 同左 | 0 |
| coursera · PfCoursera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCoursera.yaml) | 同左 | 0 |
| creativecommons · PfCreativecommons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCreativecommons.yaml) | 同左 | 0 |
| dcard · PfDcard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDcard.yaml) | 同左 | 0 |
| disqus · PfDisqus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDisqus.yaml) | 同左 | 0 |
| dlercloud · PfDlercloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDlercloud.yaml) | 同左 | 0 |
| dowjones · PfDowjones | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDowjones.yaml) | 同左 | 0 |
| dzen · PfDzen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDzen.yaml) | 同左 | 0 |
| economist · PfEconomist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEconomist.yaml) | 同左 | 0 |
| embark · PfEmbark | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEmbark.yaml) | 同左 | 0 |
| emojipedia · PfEmojipedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEmojipedia.yaml) | 同左 | 0 |
| envato · PfEnvato | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEnvato.yaml) | 同左 | 0 |
| ethereum · PfEthereum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEthereum.yaml) | 同左 | 0 |
| f-droid · PfFDroid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFDroid.yaml) | 同左 | 0 |
| fonbet · PfFonbet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFonbet.yaml) | 同左 | 0 |
| fontshop · PfFontshop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFontshop.yaml) | 同左 | 0 |
| gimy · PfGimy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGimy.yaml) | 同左 | 0 |
| hentaivn · PfHentaivn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHentaivn.yaml) | 同左 | 0 |
| hku · PfHku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHku.yaml) | 同左 | 0 |
| hkust · PfHkust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkust.yaml) | 同左 | 0 |
| imperialcollege · PfImperialcollege | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImperialcollege.yaml) | 同左 | 0 |
| intercom · PfIntercom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIntercom.yaml) | 同左 | 0 |
| japonx · PfJaponx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJaponx.yaml) | 同左 | 0 |
| jfrog · PfJfrog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJfrog.yaml) | 同左 | 0 |
| justmysocks · PfJustmysocks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJustmysocks.yaml) | 同左 | 0 |
| kaggle · PfKaggle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKaggle.yaml) | 同左 | 0 |
| lastfm · PfLastfm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLastfm.yaml) | 同左 | 0 |
| ligastavok · PfLigastavok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLigastavok.yaml) | 同左 | 0 |
| madshi · PfMadshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMadshi.yaml) | 同左 | 0 |
| magnit · PfMagnit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMagnit.yaml) | 同左 | 0 |
| mailcom · PfMailcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMailcom.yaml) | 同左 | 0 |
| matters · PfMatters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMatters.yaml) | 同左 | 0 |
| Messenger · PfMessenger | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMessenger.yaml) | 同左 | 0 |
| mikrotik · PfMikrotik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMikrotik.yaml) | 同左 | 0 |
| mit · PfMit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMit.yaml) | 同左 | 0 |
| momo · PfMomo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMomo.yaml) | 同左 | 0 |
| nationalgeographic · PfNationalgeographic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNationalgeographic.yaml) | 同左 | 0 |
| newsmax · PfNewsmax | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNewsmax.yaml) | 同左 | 0 |
| nhk · PfNhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNhk.yaml) | 同左 | 0 |
| nic-ru · PfNicRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNicRu.yaml) | 同左 | 0 |
| nudevista · PfNudevista | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNudevista.yaml) | 同左 | 0 |
| okko · PfOkko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOkko.yaml) | 同左 | 0 |
| onekey · PfOnekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOnekey.yaml) | 同左 | 0 |
| opensourceinsights · PfOpensourceinsights | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpensourceinsights.yaml) | 同左 | 0 |
| openspeedtest · PfOpenspeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenspeedtest.yaml) | 同左 | 0 |
| patreon · PfPatreon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPatreon.yaml) | 同左 | 0 |
| piratebay · PfPiratebay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPiratebay.yaml) | 同左 | 0 |
| plex · PfPlex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPlex.yaml) | 同左 | 0 |
| projectmoon · PfProjectmoon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfProjectmoon.yaml) | 同左 | 0 |
| projectpoi · PfProjectpoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfProjectpoi.yaml) | 同左 | 0 |
| pubg · PfPubg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPubg.yaml) | 同左 | 0 |
| purikonejp · PfPurikonejp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPurikonejp.yaml) | 同左 | 0 |
| qwant · PfQwant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQwant.yaml) | 同左 | 0 |
| readthedocs · PfReadthedocs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfReadthedocs.yaml) | 同左 | 0 |
| regru · PfRegru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRegru.yaml) | 同左 | 0 |
| reuters · PfReuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfReuters.yaml) | 同左 | 0 |
| rust · PfRust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRust.yaml) | 同左 | 0 |
| rutube · PfRutube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRutube.yaml) | 同左 | 0 |
| segment · PfSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSegment.yaml) | 同左 | 0 |
| sentry · PfSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSentry.yaml) | 同左 | 0 |
| snk · PfSnk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSnk.yaml) | 同左 | 0 |
| sourceforge · PfSourceforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSourceforge.yaml) | 同左 | 0 |
| standardchartered · PfStandardchartered | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStandardchartered.yaml) | 同左 | 0 |
| supersonic · PfSupersonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSupersonic.yaml) | 同左 | 0 |
| swift · PfSwift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSwift.yaml) | 同左 | 0 |
| taylorfrancis · PfTaylorfrancis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTaylorfrancis.yaml) | 同左 | 0 |
| tex · PfTex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTex.yaml) | 同左 | 0 |
| tmdb · PfTmdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTmdb.yaml) | 同左 | 0 |
| tubi · PfTubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTubi.yaml) | 同左 | 0 |
| ubuntu · PfUbuntu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUbuntu.yaml) | 同左 | 0 |
| udn · PfUdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUdn.yaml) | 同左 | 0 |
| unext · PfUnext | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUnext.yaml) | 同左 | 0 |
| uoliv · PfUoliv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUoliv.yaml) | 同左 | 0 |
| webflow · PfWebflow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWebflow.yaml) | 同左 | 0 |
| windsurf · PfWindsurf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWindsurf.yaml) | 同左 | 0 |
| wisekey · PfWisekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWisekey.yaml) | 同左 | 0 |
| xda · PfXda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXda.yaml) | 同左 | 0 |
| zb · PfZb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZb.yaml) | 同左 | 0 |
| amc · PfAmc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAmc.yaml) | 同左 | 0 |
| apple-intelligence · PfAppleIntelligence | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAppleIntelligence.yaml) | 同左 | 0 |
| attwatchtv · PfAttwatchtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAttwatchtv.yaml) | 同左 | 0 |
| autoru · PfAutoru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAutoru.yaml) | 同左 | 0 |
| avito · PfAvito | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAvito.yaml) | 同左 | 0 |
| awempire · PfAwempire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAwempire.yaml) | 同左 | 0 |
| bahamut · PfBahamut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBahamut.yaml) | 同左 | 0 |
| bitwarden · PfBitwarden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBitwarden.yaml) | 同左 | 0 |
| bongacams · PfBongacams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBongacams.yaml) | 同左 | 0 |
| borneoschematics · PfBorneoschematics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBorneoschematics.yaml) | 同左 | 0 |
| boylove · PfBoylove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBoylove.yaml) | 同左 | 0 |
| brazzers · PfBrazzers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBrazzers.yaml) | 同左 | 0 |
| buypass · PfBuypass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBuypass.yaml) | 同左 | 0 |
| cabletv · PfCabletv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCabletv.yaml) | 同左 | 0 |
| chatwhores · PfChatwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfChatwhores.yaml) | 同左 | 0 |
| clarivate · PfClarivate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfClarivate.yaml) | 同左 | 0 |
| cnet · PfCnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCnet.yaml) | 同左 | 0 |
| corel · PfCorel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCorel.yaml) | 同左 | 0 |
| Cursor · PfCursor | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCursor.yaml) | 同左 | 0 |
| duolingo · PfDuolingo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDuolingo.yaml) | 同左 | 0 |
| dyna · PfDyna | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDyna.yaml) | 同左 | 0 |
| fansta · PfFansta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFansta.yaml) | 同左 | 0 |
| flickr · PfFlickr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFlickr.yaml) | 同左 | 0 |
| forza · PfForza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfForza.yaml) | 同左 | 0 |
| framer · PfFramer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFramer.yaml) | 同左 | 0 |
| gannett · PfGannett | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGannett.yaml) | 同左 | 0 |
| GitLab · PfGitlab | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGitlab.yaml) | 同左 | 0 |
| godaddy · PfGodaddy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGodaddy.yaml) | 同左 | 0 |
| hinet-eca · PfHinetEca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHinetEca.yaml) | 同左 | 0 |
| imdb · PfImdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfImdb.yaml) | 同左 | 0 |
| javdb · PfJavdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJavdb.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfJavdb.yaml) | 0 |
| jkf · PfJkf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJkf.yaml) | 同左 | 0 |
| kinopoisk · PfKinopoisk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKinopoisk.yaml) | 同左 | 0 |
| kkbox · PfKkbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKkbox.yaml) | 同左 | 0 |
| kodik · PfKodik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKodik.yaml) | 同左 | 0 |
| launchpad · PfLaunchpad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLaunchpad.yaml) | 同左 | 0 |
| metart · PfMetart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMetart.yaml) | 同左 | 0 |
| mxroute · PfMxroute | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMxroute.yaml) | 同左 | 0 |
| netcraze · PfNetcraze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNetcraze.yaml) | 同左 | 0 |
| oan · PfOan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOan.yaml) | 同左 | 0 |
| openx · PfOpenx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenx.yaml) | 同左 | 0 |
| panasonic · PfPanasonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPanasonic.yaml) | 同左 | 0 |
| perl · PfPerl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPerl.yaml) | 同左 | 0 |
| Perplexity · PfPerplexity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPerplexity.yaml) | 同左 | 0 |
| PlayStation · PfPlaystation | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPlaystation.yaml) | 同左 | 0 |
| polyu · PfPolyu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPolyu.yaml) | 同左 | 0 |
| redotpay · PfRedotpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRedotpay.yaml) | 同左 | 0 |
| redtube · PfRedtube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRedtube.yaml) | 同左 | 0 |
| remnawave · PfRemnawave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRemnawave.yaml) | 同左 | 0 |
| sling · PfSling | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSling.yaml) | 同左 | 0 |
| springer · PfSpringer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpringer.yaml) | 同左 | 0 |
| symantec-pki · PfSymantecPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSymantecPki.yaml) | 同左 | 0 |
| teamviewer · PfTeamviewer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTeamviewer.yaml) | 同左 | 0 |
| tver · PfTver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTver.yaml) | 同左 | 0 |
| wink · PfWink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWink.yaml) | 同左 | 0 |
| xAI · Grok · PfXai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXai.yaml) | 同左 | 0 |
| xnxx · PfXnxx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXnxx.yaml) | 同左 | 0 |
| xvideos · PfXvideos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXvideos.yaml) | 同左 | 0 |
| zhimeishe · PfZhimeishe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZhimeishe.yaml) | 同左 | 0 |
| 2kgames · Pf2kgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf2kgames.yaml) | 同左 | 0 |
| amd · PfAmd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAmd.yaml) | 同左 | 0 |
| amp · PfAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAmp.yaml) | 同左 | 0 |
| apkpure · PfApkpure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfApkpure.yaml) | 同左 | 0 |
| archlinux · PfArchlinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfArchlinux.yaml) | 同左 | 0 |
| bethesda · PfBethesda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBethesda.yaml) | 同左 | 0 |
| braveux · PfBraveux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBraveux.yaml) | 同左 | 0 |
| cambridge · PfCambridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCambridge.yaml) | 同左 | 0 |
| canva · PfCanva | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCanva.yaml) | 同左 | 0 |
| cygames · PfCygames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCygames.yaml) | 同左 | 0 |
| digitalocean · PfDigitalocean | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDigitalocean.yaml) | 同左 | 0 |
| Docker · PfDocker | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDocker.yaml) | 同左 | 0 |
| fedora · PfFedora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFedora.yaml) | 同左 | 0 |
| ficbook · PfFicbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFicbook.yaml) | 同左 | 0 |
| gemfury · PfGemfury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGemfury.yaml) | 同左 | 0 |
| hentaichen · PfHentaichen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHentaichen.yaml) | 同左 | 0 |
| hinet · PfHinet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHinet.yaml) | 同左 | 0 |
| hkbn · PfHkbn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkbn.yaml) | 同左 | 0 |
| hotstar · PfHotstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHotstar.yaml) | 同左 | 0 |
| icable · PfIcable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIcable.yaml) | 同左 | 0 |
| jwplayer · PfJwplayer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJwplayer.yaml) | 同左 | 0 |
| lumion · PfLumion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLumion.yaml) | 同左 | 0 |
| meadjohnson · PfMeadjohnson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMeadjohnson.yaml) | 同左 | 0 |
| microsoft-pki · PfMicrosoftPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMicrosoftPki.yaml) | 同左 | 0 |
| mojang · PfMojang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMojang.yaml) | 同左 | 0 |
| nexon · PfNexon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNexon.yaml) | 同左 | 0 |
| nikke · PfNikke | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNikke.yaml) | 同左 | 0 |
| nikkei · PfNikkei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNikkei.yaml) | 同左 | 0 |
| now · PfNow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNow.yaml) | 同左 | 0 |
| oreilly · PfOreilly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOreilly.yaml) | 同左 | 0 |
| picsee · PfPicsee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPicsee.yaml) | 同左 | 0 |
| progress · PfProgress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfProgress.yaml) | 同左 | 0 |
| python · PfPython | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPython.yaml) | 同左 | 0 |
| quora · PfQuora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQuora.yaml) | 同左 | 0 |
| roku · PfRoku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRoku.yaml) | 同左 | 0 |
| sci-hub · PfSciHub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSciHub.yaml) | 同左 | 0 |
| sonemic · PfSonemic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSonemic.yaml) | 同左 | 0 |
| starplus · PfStarplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStarplus.yaml) | 同左 | 0 |
| tilda · PfTilda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTilda.yaml) | 同左 | 0 |
| tutanota · PfTutanota | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTutanota.yaml) | 同左 | 0 |
| viber · PfViber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfViber.yaml) | 同左 | 0 |
| wbgames · PfWbgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWbgames.yaml) | 同左 | 0 |
| yunlaopo · PfYunlaopo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYunlaopo.yaml) | 同左 | 0 |
| zendesk · PfZendesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZendesk.yaml) | 同左 | 0 |
| 6park · Pf6park | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf6park.yaml) | 同左 | 0 |
| 9to5 · Pf9to5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf9to5.yaml) | 同左 | 0 |
| aljazeera · PfAljazeera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAljazeera.yaml) | 同左 | 0 |
| archivetoday · PfArchivetoday | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfArchivetoday.yaml) | 同左 | 0 |
| asahi · PfAsahi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAsahi.yaml) | 同左 | 0 |
| avaxhome · PfAvaxhome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAvaxhome.yaml) | 同左 | 0 |
| bandwagonhost · PfBandwagonhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBandwagonhost.yaml) | 同左 | 0 |
| cdprojekt · PfCdprojekt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCdprojekt.yaml) | 同左 | 0 |
| cern · PfCern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCern.yaml) | 同左 | 0 |
| cian · PfCian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCian.yaml) | 同左 | 0 |
| copymanga · PfCopymanga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCopymanga.yaml) | 同左 | 0 |
| embl · PfEmbl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEmbl.yaml) | 同左 | 0 |
| familymart · PfFamilymart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFamilymart.yaml) | 同左 | 0 |
| gigabyte · PfGigabyte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGigabyte.yaml) | 同左 | 0 |
| gismeteo · PfGismeteo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGismeteo.yaml) | 同左 | 0 |
| GitHub Copilot · PfGithubCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGithubCopilot.yaml) | 同左 | 0 |
| gucci · PfGucci | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGucci.yaml) | 同左 | 0 |
| kontur · PfKontur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKontur.yaml) | 同左 | 0 |
| mega · PfMega | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMega.yaml) | 同左 | 0 |
| missav · PfMissav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMissav.yaml) | 同左 | 0 |
| movefree · PfMovefree | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMovefree.yaml) | 同左 | 0 |
| nodeseek · PfNodeseek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNodeseek.yaml) | 同左 | 0 |
| Notion · PfNotion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNotion.yaml) | 同左 | 0 |
| pikpak · PfPikpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPikpak.yaml) | 同左 | 0 |
| rockstar · PfRockstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRockstar.yaml) | 同左 | 0 |
| skyperfect · PfSkyperfect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSkyperfect.yaml) | 同左 | 0 |
| terabox · PfTerabox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTerabox.yaml) | 同左 | 0 |
| theporndude · PfTheporndude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTheporndude.yaml) | 同左 | 0 |
| thesun · PfThesun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfThesun.yaml) | 同左 | 0 |
| viu · PfViu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfViu.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfViu.yaml) | 0 |
| wholefoodsmarket · PfWholefoodsmarket | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWholefoodsmarket.yaml) | 同左 | 0 |
| woolite · PfWoolite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWoolite.yaml) | 同左 | 0 |
| annas-archive · PfAnnasArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAnnasArchive.yaml) | 同左 | 0 |
| Apple TV+ · PfAppleTvplus | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAppleTvplus.yaml) | 同左 | 0 |
| cuhk · PfCuhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCuhk.yaml) | 同左 | 0 |
| dazn · PfDazn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDazn.yaml) | 同左 | 0 |
| ehentai · PfEhentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEhentai.yaml) | 同左 | 0 |
| farfetch · PfFarfetch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFarfetch.yaml) | 同左 | 0 |
| firefox · PfFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFirefox.yaml) | 同左 | 0 |
| gateio · PfGateio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGateio.yaml) | 同左 | 0 |
| GOG · PfGog | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGog.yaml) | 同左 | 0 |
| golang · PfGolang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGolang.yaml) | 同左 | 0 |
| hashicorp · PfHashicorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHashicorp.yaml) | 同左 | 0 |
| headhunter · PfHeadhunter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHeadhunter.yaml) | 同左 | 0 |
| hooligapps · PfHooligapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHooligapps.yaml) | 同左 | 0 |
| idg · PfIdg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIdg.yaml) | 同左 | 0 |
| libgen · PfLibgen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLibgen.yaml) | 同左 | 0 |
| limelight · PfLimelight | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLimelight.yaml) | 同左 | 0 |
| meta-ai · PfMetaAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMetaAi.yaml) | 同左 | 0 |
| metabrainz · PfMetabrainz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMetabrainz.yaml) | 同左 | 0 |
| mrbeast · PfMrbeast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMrbeast.yaml) | 同左 | 0 |
| mucinex · PfMucinex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMucinex.yaml) | 同左 | 0 |
| muji · PfMuji | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMuji.yaml) | 同左 | 0 |
| qnap · PfQnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQnap.yaml) | 同左 | 0 |
| sb · PfSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSb.yaml) | 同左 | 0 |
| shopify · PfShopify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfShopify.yaml) | 同左 | 0 |
| signal · PfSignal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSignal.yaml) | 同左 | 0 |
| soundofhope · PfSoundofhope | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSoundofhope.yaml) | 同左 | 0 |
| stripe · PfStripe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStripe.yaml) | 同左 | 0 |
| technogym · PfTechnogym | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTechnogym.yaml) | 同左 | 0 |
| transtelecom · PfTranstelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTranstelecom.yaml) | 同左 | 0 |
| youporn · PfYouporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYouporn.yaml) | 同左 | 0 |
| bohemia · PfBohemia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBohemia.yaml) | 同左 | 0 |
| cnn · PfCnn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCnn.yaml) | 同左 | 0 |
| comssone · PfComssone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfComssone.yaml) | 同左 | 0 |
| eset · PfEset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEset.yaml) | 同左 | 0 |
| genotek-ru · PfGenotekRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGenotekRu.yaml) | 同左 | 0 |
| itiger · PfItiger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfItiger.yaml) | 同左 | 0 |
| ixbt · PfIxbt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIxbt.yaml) | 同左 | 0 |
| kyodonews · PfKyodonews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKyodonews.yaml) | 同左 | 0 |
| lysol · PfLysol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLysol.yaml) | 同左 | 0 |
| matrix · PfMatrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMatrix.yaml) | 同左 | 0 |
| mdn · PfMdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMdn.yaml) | 同左 | 0 |
| nytimes · PfNytimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNytimes.yaml) | 同左 | 0 |
| olevod · PfOlevod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOlevod.yaml) | 同左 | 0 |
| openstreetmap · PfOpenstreetmap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenstreetmap.yaml) | 同左 | 0 |
| origin · PfOrigin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOrigin.yaml) | 同左 | 0 |
| pixnet · PfPixnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPixnet.yaml) | 同左 | 0 |
| pornhub · PfPornhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPornhub.yaml) | 同左 | 0 |
| protonmail · PfProtonmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfProtonmail.yaml) | 同左 | 0 |
| razer · PfRazer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRazer.yaml) | 同左 | 0 |
| rutracker · PfRutracker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRutracker.yaml) | 同左 | 0 |
| schwab · PfSchwab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSchwab.yaml) | 同左 | 0 |
| snap · PfSnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSnap.yaml) | 同左 | 0 |
| talkatone · PfTalkatone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTalkatone.yaml) | 同左 | 0 |
| theguardian · PfTheguardian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTheguardian.yaml) | 同左 | 0 |
| thetimes · PfThetimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfThetimes.yaml) | 同左 | 0 |
| vilavpn · PfVilavpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVilavpn.yaml) | 同左 | 0 |
| vixengroup · PfVixengroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVixengroup.yaml) | 同左 | 0 |
| wix · PfWix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWix.yaml) | 同左 | 0 |
| yostar · PfYostar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYostar.yaml) | 同左 | 0 |
| zeetv · PfZeetv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZeetv.yaml) | 同左 | 0 |
| 1337x · Pf1337x | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf1337x.yaml) | 同左 | 0 |
| dlsite · PfDlsite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDlsite.yaml) | 同左 | 0 |
| entrust · PfEntrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEntrust.yaml) | 同左 | 0 |
| Google Play · PfGooglePlay | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGooglePlay.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfGooglePlay.yaml) | 0 |
| huobi · PfHuobi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHuobi.yaml) | 同左 | 0 |
| lg · PfLg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLg.yaml) | 同左 | 0 |
| mainichi · PfMainichi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMainichi.yaml) | 同左 | 0 |
| marvel · PfMarvel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMarvel.yaml) | 同左 | 0 |
| mudvod · PfMudvod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMudvod.yaml) | 同左 | 0 |
| netlify · PfNetlify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNetlify.yaml) | 同左 | 0 |
| niconico · PfNiconico | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNiconico.yaml) | 同左 | 0 |
| okx · PfOkx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOkx.yaml) | 同左 | 0 |
| timeweb · PfTimeweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTimeweb.yaml) | 同左 | 0 |
| walmart · PfWalmart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWalmart.yaml) | 同左 | 0 |
| Atlassian · PfAtlassian | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAtlassian.yaml) | 同左 | 0 |
| bitrix · PfBitrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBitrix.yaml) | 同左 | 0 |
| espn · PfEspn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEspn.yaml) | 同左 | 0 |
| fluxer · PfFluxer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFluxer.yaml) | 同左 | 0 |
| litv · PfLitv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLitv.yaml) | 同左 | 0 |
| mortein · PfMortein | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMortein.yaml) | 同左 | 0 |
| ngrok · PfNgrok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNgrok.yaml) | 同左 | 0 |
| OneDrive · PfOnedrive | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOnedrive.yaml) | 同左 | 0 |
| pixiv · PfPixiv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPixiv.yaml) | 同左 | 0 |
| roborock · PfRoborock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRoborock.yaml) | 同左 | 0 |
| Slack · PfSlack | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSlack.yaml) | 同左 | 0 |
| tesla · PfTesla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTesla.yaml) | 同左 | 0 |
| unity · PfUnity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUnity.yaml) | 同左 | 0 |
| vodafone · PfVodafone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVodafone.yaml) | 同左 | 0 |
| WhatsApp · PfWhatsapp | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWhatsapp.yaml) | 同左 | 0 |
| canonical · PfCanonical | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCanonical.yaml) | 同左 | 0 |
| drweb · PfDrweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDrweb.yaml) | 同左 | 0 |
| fandom · PfFandom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFandom.yaml) | 同左 | 0 |
| google-trust-services · PfGoogleTrustServices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleTrustServices.yaml) | 同左 | 0 |
| Google FCM · PfGooglefcm | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGooglefcm.yaml) | 同左 | 0 |
| greatfire · PfGreatfire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGreatfire.yaml) | 同左 | 0 |
| heroku · PfHeroku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHeroku.yaml) | 同左 | 0 |
| LinkedIn · PfLinkedin | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLinkedin.yaml) | 同左 | 0 |
| longbridge · PfLongbridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLongbridge.yaml) | 同左 | 0 |
| manorama · PfManorama | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfManorama.yaml) | 同左 | 0 |
| otpbank · PfOtpbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOtpbank.yaml) | 同左 | 0 |
| overclockers-ru · PfOverclockersRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOverclockersRu.yaml) | 同左 | 0 |
| pchome · PfPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPchome.yaml) | 同左 | 0 |
| squareup · PfSquareup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSquareup.yaml) | 同左 | 0 |
| wargaming · PfWargaming | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWargaming.yaml) | 同左 | 0 |
| wordpress · PfWordpress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWordpress.yaml) | 同左 | 0 |
| xtom · PfXtom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXtom.yaml) | 同左 | 0 |
| erolabs · PfErolabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfErolabs.yaml) | 同左 | 0 |
| gaijin · PfGaijin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGaijin.yaml) | 同左 | 0 |
| google-registry · PfGoogleRegistry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleRegistry.yaml) | 同左 | 0 |
| hketgroup · PfHketgroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHketgroup.yaml) | 同左 | 0 |
| hkt · PfHkt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHkt.yaml) | 同左 | 0 |
| logitech · PfLogitech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLogitech.yaml) | 同左 | 0 |
| nixos · PfNixos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNixos.yaml) | 同左 | 0 |
| openjsfoundation · PfOpenjsfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenjsfoundation.yaml) | 同左 | 0 |
| picacg · PfPicacg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPicacg.yaml) | 同左 | 0 |
| Reddit · PfReddit | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfReddit.yaml) | 同左 | 0 |
| rostelecom · PfRostelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRostelecom.yaml) | 同左 | 0 |
| sky · PfSky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSky.yaml) | 同左 | 0 |
| ubiquiti · PfUbiquiti | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUbiquiti.yaml) | 同左 | 0 |
| wsj · PfWsj | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWsj.yaml) | 同左 | 0 |
| yomiuri · PfYomiuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYomiuri.yaml) | 同左 | 0 |
| zoho · PfZoho | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZoho.yaml) | 同左 | 0 |
| 2gis · Pf2gis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf2gis.yaml) | 同左 | 0 |
| 9news · Pf9news | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf9news.yaml) | 同左 | 0 |
| beget · PfBeget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBeget.yaml) | 同左 | 0 |
| brightcove · PfBrightcove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBrightcove.yaml) | 同左 | 0 |
| elsevier · PfElsevier | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfElsevier.yaml) | 同左 | 0 |
| ifast · PfIfast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIfast.yaml) | 同左 | 0 |
| monotype · PfMonotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMonotype.yaml) | 同左 | 0 |
| sonypictures · PfSonypictures | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSonypictures.yaml) | 同左 | 0 |
| tvb · PfTvb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTvb.yaml) | 同左 | 0 |
| visualarts · PfVisualarts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVisualarts.yaml) | 同左 | 0 |
| wantmedia · PfWantmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWantmedia.yaml) | 同左 | 0 |
| agilebits · PfAgilebits | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAgilebits.yaml) | 同左 | 0 |
| hetzner · PfHetzner | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHetzner.yaml) | 同左 | 0 |
| mts-ru · PfMtsRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMtsRu.yaml) | 同左 | 0 |
| smartone · PfSmartone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSmartone.yaml) | 同左 | 0 |
| verizon · PfVerizon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVerizon.yaml) | 同左 | 0 |
| garena · PfGarena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGarena.yaml) | 同左 | 0 |
| grapheneos · PfGrapheneos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGrapheneos.yaml) | 同左 | 0 |
| hdrezka · PfHdrezka | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHdrezka.yaml) | 同左 | 0 |
| hpe · PfHpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHpe.yaml) | 同左 | 0 |
| insider · PfInsider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfInsider.yaml) | 同左 | 0 |
| kanzhongguo · PfKanzhongguo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKanzhongguo.yaml) | 同左 | 0 |
| raiffeisenbank · PfRaiffeisenbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRaiffeisenbank.yaml) | 同左 | 0 |
| voxmedia · PfVoxmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVoxmedia.yaml) | 同左 | 0 |
| webex · PfWebex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWebex.yaml) | 同左 | 0 |
| dailymail · PfDailymail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDailymail.yaml) | 同左 | 0 |
| haitang · PfHaitang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHaitang.yaml) | 同左 | 0 |
| intel-dev · PfIntelDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIntelDev.yaml) | 同左 | 0 |
| megafon · PfMegafon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMegafon.yaml) | 同左 | 0 |
| oculus · PfOculus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOculus.yaml) | 同左 | 0 |
| realclear · PfRealclear | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRealclear.yaml) | 同左 | 0 |
| rossiyasegodnya · PfRossiyasegodnya | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRossiyasegodnya.yaml) | 同左 | 0 |
| take-two · PfTakeTwo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTakeTwo.yaml) | 同左 | 0 |
| thelinuxfoundation · PfThelinuxfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfThelinuxfoundation.yaml) | 同左 | 0 |
| vimeo · PfVimeo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVimeo.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfVimeo.yaml) | 0 |
| zscaler · PfZscaler | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZscaler.yaml) | 同左 | 0 |
| archive · PfArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfArchive.yaml) | 同左 | 0 |
| dmm · PfDmm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDmm.yaml) | 同左 | 0 |
| faronics · PfFaronics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFaronics.yaml) | 同左 | 0 |
| huffpost · PfHuffpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHuffpost.yaml) | 同左 | 0 |
| rarbg · PfRarbg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRarbg.yaml) | 同左 | 0 |
| sberbank · PfSberbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSberbank.yaml) | 同左 | 0 |
| singtaonewscorp · PfSingtaonewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSingtaonewscorp.yaml) | 同左 | 0 |
| snapp · PfSnapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSnapp.yaml) | 同左 | 0 |
| Wikimedia · Wikipedia · PfWikimedia | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWikimedia.yaml) | 同左 | 0 |
| adguard · PfAdguard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdguard.yaml) | 同左 | 0 |
| Apple Music · PfAppleMusic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAppleMusic.yaml) | 同左 | 0 |
| calgoncarbon · PfCalgoncarbon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCalgoncarbon.yaml) | 同左 | 0 |
| hamivideo · PfHamivideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHamivideo.yaml) | 同左 | 0 |
| kinopub · PfKinopub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKinopub.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfKinopub.yaml) | 0 |
| konami · PfKonami | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKonami.yaml) | 同左 | 0 |
| ok · PfOk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOk.yaml) | 同左 | 0 |
| oracle · PfOracle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOracle.yaml) | 同左 | 0 |
| xhamster · PfXhamster | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXhamster.yaml) | 同左 | 0 |
| xingkongwuxianmedia · PfXingkongwuxianmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXingkongwuxianmedia.yaml) | 同左 | 0 |
| harpercollins · PfHarpercollins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHarpercollins.yaml) | 同左 | 0 |
| ibm · PfIbm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIbm.yaml) | 同左 | 0 |
| kindle · PfKindle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKindle.yaml) | 同左 | 0 |
| line · PfLine | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLine.yaml) | 同左 | 0 |
| softbank · PfSoftbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSoftbank.yaml) | 同左 | 0 |
| synology · PfSynology | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSynology.yaml) | 同左 | 0 |
| abema · PfAbema | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAbema.yaml) | 同左 | 0 |
| activision · PfActivision | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfActivision.yaml) | 同左 | 0 |
| Anthropic · Claude · PfAnthropic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAnthropic.yaml) | 同左 | 0 |
| apple-update · PfAppleUpdate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAppleUpdate.yaml) | 同左 | 0 |
| dynu · PfDynu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDynu.yaml) | 同左 | 0 |
| envybox · PfEnvybox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEnvybox.yaml) | 同左 | 0 |
| futu · PfFutu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFutu.yaml) | 同左 | 0 |
| globalsign · PfGlobalsign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGlobalsign.yaml) | 同左 | 0 |
| guo · PfGuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGuo.yaml) | 同左 | 0 |
| ibkr · PfIbkr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIbkr.yaml) | 同左 | 0 |
| mediachinesegroup · PfMediachinesegroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMediachinesegroup.yaml) | 同左 | 0 |
| msn · PfMsn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMsn.yaml) | 同左 | 0 |
| sectigo · PfSectigo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSectigo.yaml) | 同左 | 0 |
| shopee · PfShopee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfShopee.yaml) | 同左 | 0 |
| speedtest · PfSpeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpeedtest.yaml) | 同左 | 0 |
| amplitude · PfAmplitude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAmplitude.yaml) | 同左 | 0 |
| bybit · PfBybit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBybit.yaml) | 同左 | 0 |
| ft · PfFt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFt.yaml) | 同左 | 0 |
| mindbox · PfMindbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMindbox.yaml) | 同左 | 0 |
| Telegram · PfTelegram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTelegram.yaml) | 同左 | 0 |
| uu-chat · PfUuChat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUuChat.yaml) | 同左 | 0 |
| zee · PfZee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZee.yaml) | 同左 | 0 |
| carrotquest · PfCarrotquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCarrotquest.yaml) | 同左 | 0 |
| firebase · PfFirebase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFirebase.yaml) | 同左 | 0 |
| supercell · PfSupercell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSupercell.yaml) | 同左 | 0 |
| westerndigital · PfWesterndigital | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWesterndigital.yaml) | 同左 | 0 |
| JetBrains · PfJetbrains | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfJetbrains.yaml) | 同左 | 0 |
| netcup · PfNetcup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNetcup.yaml) | 同左 | 0 |
| Amazon Prime Video · PfPrimevideo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPrimevideo.yaml) | 同左 | 0 |
| selectel · PfSelectel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSelectel.yaml) | 同左 | 0 |
| Dropbox · PfDropbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDropbox.yaml) | 同左 | 0 |
| gettyimages · PfGettyimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGettyimages.yaml) | 同左 | 0 |
| motorola · PfMotorola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMotorola.yaml) | 同左 | 0 |
| stackexchange · PfStackexchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStackexchange.yaml) | 同左 | 0 |
| vatsim · PfVatsim | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVatsim.yaml) | 同左 | 0 |
| Blizzard · PfBlizzard | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBlizzard.yaml) | 同左 | 0 |
| X · Twitter · PfTwitter | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTwitter.yaml) | 同左 | 0 |
| samsung · PfSamsung | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSamsung.yaml) | 同左 | 0 |
| vokino · PfVokino | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVokino.yaml) | 同左 | 0 |
| bbc · PfBbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBbc.yaml) | 同左 | 0 |
| Discord · PfDiscord | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDiscord.yaml) | 同左 | 0 |
| Netflix · PfNetflix | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNetflix.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfNetflix.yaml) | 0 |
| nurofen · PfNurofen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNurofen.yaml) | 同左 | 0 |
| Spotify · PfSpotify | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSpotify.yaml) | 同左 | 0 |
| cbs · PfCbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCbs.yaml) | 同左 | 0 |
| illusion-nonofficial · PfIllusionNonofficial | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIllusionNonofficial.yaml) | 同左 | 0 |
| oup · PfOup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOup.yaml) | 同左 | 0 |
| group-ib · PfGroupIb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGroupIb.yaml) | 同左 | 0 |
| OpenAI · ChatGPT · PfOpenai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOpenai.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfOpenai.yaml) | 0 |
| pccw · PfPccw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPccw.yaml) | 同左 | 0 |
| rakuten · PfRakuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRakuten.yaml) | 同左 | 0 |
| rferl · PfRferl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRferl.yaml) | 同左 | 0 |
| sankei · PfSankei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSankei.yaml) | 同左 | 0 |
| enfa · PfEnfa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEnfa.yaml) | 同左 | 0 |
| swisssign · PfSwisssign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSwisssign.yaml) | 同左 | 0 |
| Ubisoft · PfUbisoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUbisoft.yaml) | 同左 | 0 |
| appledaily · PfAppledaily | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAppledaily.yaml) | 同左 | 0 |
| bushiroad · PfBushiroad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBushiroad.yaml) | 同左 | 0 |
| misskey-universe · PfMisskeyUniverse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMisskeyUniverse.yaml) | 同左 | 0 |
| reagroup · PfReagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfReagroup.yaml) | 同左 | 0 |
| thomsonreuters · PfThomsonreuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfThomsonreuters.yaml) | 同左 | 0 |
| anexia · PfAnexia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAnexia.yaml) | 同左 | 0 |
| Epic Games · PfEpicgames | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEpicgames.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfEpicgames.yaml) | 0 |
| nbcuniversal · PfNbcuniversal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNbcuniversal.yaml) | 同左 | 0 |
| strepsils · PfStrepsils | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStrepsils.yaml) | 同左 | 0 |
| verisign · PfVerisign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVerisign.yaml) | 同左 | 0 |
| misskey · PfMisskey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMisskey.yaml) | 同左 | 0 |
| vercel · PfVercel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVercel.yaml) | 同左 | 0 |
| dettol · PfDettol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDettol.yaml) | 同左 | 0 |
| intuit · PfIntuit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIntuit.yaml) | 同左 | 0 |
| likee · PfLikee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfLikee.yaml) | 同左 | 0 |
| Twitch · PfTwitch | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTwitch.yaml) | 同左 | 0 |
| x5 · PfX5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfX5.yaml) | 同左 | 0 |
| miniso · PfMiniso | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMiniso.yaml) | 同左 | 0 |
| test-ipv6 · PfTestIpv6 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTestIpv6.yaml) | 同左 | 0 |
| ucoz · PfUcoz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfUcoz.yaml) | 同左 | 0 |
| airwick · PfAirwick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAirwick.yaml) | 同左 | 0 |
| globo · PfGlobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGlobo.yaml) | 同左 | 0 |
| Bing · PfBing | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBing.yaml) | 同左 | 0 |
| finish · PfFinish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFinish.yaml) | 同左 | 0 |
| salesforce · PfSalesforce | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSalesforce.yaml) | 同左 | 0 |
| Xbox · PfXbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfXbox.yaml) | 同左 | 0 |
| mcdonalds · PfMcdonalds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMcdonalds.yaml) | 同左 | 0 |
| duckduckgo · PfDuckduckgo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDuckduckgo.yaml) | 同左 | 0 |
| facebook-dev · PfFacebookDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFacebookDev.yaml) | 同左 | 0 |
| veet · PfVeet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVeet.yaml) | 同左 | 0 |
| binance · PfBinance | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBinance.yaml) | 同左 | 0 |
| mindgeek-porn · PfMindgeekPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMindgeekPorn.yaml) | 同左 | 0 |
| Apple Developer · PfAppleDev | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAppleDev.yaml) | 同左 | 0 |
| mindgeek · PfMindgeek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMindgeek.yaml) | 同左 | 0 |
| vanish · PfVanish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVanish.yaml) | 同左 | 0 |
| hsbc · PfHsbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHsbc.yaml) | 同左 | 0 |
| hulu · PfHulu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHulu.yaml) | 同左 | 0 |
| voanews · PfVoanews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVoanews.yaml) | 同左 | 0 |
| z-library · PfZLibrary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfZLibrary.yaml) | 同左 | 0 |
| naver · PfNaver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNaver.yaml) | 同左 | 0 |
| qualcomm · PfQualcomm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfQualcomm.yaml) | 同左 | 0 |
| verisign-pki · PfVerisignPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVerisignPki.yaml) | 同左 | 0 |
| roblox · PfRoblox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRoblox.yaml) | 同左 | 0 |
| 18comic · Pf18comic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/Pf18comic.yaml) | 同左 | 0 |
| pinterest · PfPinterest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPinterest.yaml) | 同左 | 0 |
| vk · PfVk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVk.yaml) | 同左 | 0 |
| iCloud · PfIcloud | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIcloud.yaml) | 同左 | 0 |
| ieee · PfIeee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIeee.yaml) | 同左 | 0 |
| kakao · PfKakao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKakao.yaml) | 同左 | 0 |
| bloomberg · PfBloomberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBloomberg.yaml) | 同左 | 0 |
| Steam 全球 · PfSteam | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSteam.yaml) | 同左 | 0 |
| durex · PfDurex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDurex.yaml) | 同左 | 0 |
| ozon · PfOzon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfOzon.yaml) | 同左 | 0 |
| Google Gemini · PfGoogleGemini | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleGemini.yaml) | 同左 | 0 |
| GitHub · PfGithub | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGithub.yaml) | 同左 | 0 |
| hbo · PfHbo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHbo.yaml) | 同左 | 0 |
| starbucks · PfStarbucks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfStarbucks.yaml) | 同左 | 0 |
| epochmediagroup · PfEpochmediagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEpochmediagroup.yaml) | 同左 | 0 |
| canon · PfCanon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCanon.yaml) | 同左 | 0 |
| mozilla · PfMozilla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMozilla.yaml) | 同左 | 0 |
| digicert · PfDigicert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDigicert.yaml) | 同左 | 0 |
| Instagram · PfInstagram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfInstagram.yaml) | 同左 | 0 |
| blogspot · PfBlogspot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBlogspot.yaml) | 同左 | 0 |
| Google Scholar · PfGoogleScholar | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleScholar.yaml) | 同左 | 0 |
| Riot Games · PfRiot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRiot.yaml) | 同左 | 0 |
| microsoft-dev · PfMicrosoftDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMicrosoftDev.yaml) | 同左 | 0 |
| bestbuy · PfBestbuy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBestbuy.yaml) | 同左 | 0 |
| airbnb · PfAirbnb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAirbnb.yaml) | 同左 | 0 |
| noip · PfNoip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNoip.yaml) | 同左 | 0 |
| adidas · PfAdidas | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdidas.yaml) | 同左 | 0 |
| pearson · PfPearson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPearson.yaml) | 同左 | 0 |
| ikea · PfIkea | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIkea.yaml) | 同左 | 0 |
| bridgestone · PfBridgestone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBridgestone.yaml) | 同左 | 0 |
| sber · PfSber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSber.yaml) | 同左 | 0 |
| itunes · PfItunes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfItunes.yaml) | 同左 | 0 |
| vmware · PfVmware | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVmware.yaml) | 同左 | 0 |
| broadcom · PfBroadcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBroadcom.yaml) | 同左 | 0 |
| thescoregroup · PfThescoregroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfThescoregroup.yaml) | 同左 | 0 |
| rt · PfRt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRt.yaml) | 同左 | 0 |
| tbank-ru · PfTbankRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfTbankRu.yaml) | 同左 | 0 |
| wildberries · PfWildberries | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfWildberries.yaml) | 同左 | 0 |
| cisco · PfCisco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCisco.yaml) | 同左 | 0 |
| Nintendo · PfNintendo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNintendo.yaml) | 同左 | 0 |
| adobe-activation · PfAdobeActivation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdobeActivation.yaml) | 同左 | 0 |
| Adobe · PfAdobe | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAdobe.yaml) | 同左 | 0 |
| falungong · PfFalungong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFalungong.yaml) | 同左 | 0 |
| kaspersky · PfKaspersky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfKaspersky.yaml) | 同左 | 0 |
| att · PfAtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAtt.yaml) | 同左 | 0 |
| gmo-internet · PfGmoInternet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGmoInternet.yaml) | 同左 | 0 |
| newscorp · PfNewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNewscorp.yaml) | 同左 | 0 |
| yandex · PfYandex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYandex.yaml) | 同左 | 0 |
| hp · PfHp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfHp.yaml) | 同左 | 0 |
| visa · PfVisa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVisa.yaml) | 同左 | 0 |
| Electronic Arts · PfEa | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEa.yaml) | 同左 | 0 |
| yahoo · PfYahoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYahoo.yaml) | 同左 | 0 |
| mastercard · PfMastercard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMastercard.yaml) | 同左 | 0 |
| YouTube · PfYoutube | 大流量节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfYoutube.yaml) | 同左 | 0 |
| nike · PfNike | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNike.yaml) | 同左 | 0 |
| dell · PfDell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDell.yaml) | 同左 | 0 |
| volvo · PfVolvo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfVolvo.yaml) | 同左 | 0 |
| mini · PfMini | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMini.yaml) | 同左 | 0 |
| Disney+ · PfDisney | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDisney.yaml) | 同左 | 0 |
| fox · PfFox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFox.yaml) | 同左 | 0 |
| paypal · PfPaypal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfPaypal.yaml) | 同左 | 0 |
| intel · PfIntel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfIntel.yaml) | 同左 | 0 |
| mailru · PfMailru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMailru.yaml) | 同左 | 0 |
| ebay · PfEbay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfEbay.yaml) | 同左 | 0 |
| Facebook · PfFacebook | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFacebook.yaml) | 同左 | 0 |
| rb · PfRb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfRb.yaml) | 同左 | 0 |
| Meta · PfMeta | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMeta.yaml) | 同左 | 0 |
| autodesk · PfAutodesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAutodesk.yaml) | 同左 | 0 |
| beats · PfBeats | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBeats.yaml) | 同左 | 0 |
| bmw · PfBmw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfBmw.yaml) | 同左 | 0 |
| Google · PfGoogle | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogle.yaml) | 同左 | 0 |
| Apple · PfApple | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfApple.yaml) | 同左 | 0 |
| Cloudflare · PfCloudflare | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfCloudflare.yaml) | 同左 | 0 |
| Amazon Web Services · PfAws | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAws.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfAws.yaml) | 0 |
| Azure · PfAzure | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAzure.yaml) | 同左 | 0 |
| Amazon · PfAmazon | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAmazon.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfAmazon.yaml) | 0 |
| Microsoft · PfMicrosoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfMicrosoft.yaml) | 同左 | 0 |
| activision-blizzard · PfActivisionBlizzard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfActivisionBlizzard.yaml) | 同左 | 0 |
| nvidia · PfNvidia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfNvidia.yaml) | 同左 | 0 |
| sony · PfSony | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfSony.yaml) | 同左 | 0 |
| alphabet · PfAlphabet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAlphabet.yaml) | 同左 | 0 |
| fastly · PfFastly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfFastly.yaml) | 同左 | 0 |
| akamai · PfAkamai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfAkamai.yaml) | 同左 | 0 |
| google-registry-tld · PfGoogleRegistryTld | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfGoogleRegistryTld.yaml) | 同左 | 0 |
| 国内域名兜底 · PfDomainsCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDomainsCn.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfDomainsCn.yaml) | 0 |
| 海外域名兜底 · PfDomainsWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/PfDomainsWorld.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/PfDomainsWorld.yaml) | 0 |
| education-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/education-direct.yaml) | 同左 | 0 |
| cn-supplement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/cn-supplement.yaml) | 同左 | 0 |
| ads | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/ads.yaml) | 同左 | 0 |
| cn-bgp-agreement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/cn-bgp-agreement.yaml) | 同左 | 0 |
| gov-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/gov-direct.yaml) | 同左 | 0 |
| cn-ip | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/cn-ip.yaml) | 同左 | 0 |
| 终端联网检测 · net-check-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/net-check-cn.yaml) | 同左 | 0 |
| 境内校时 · ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/ntp-cn.yaml) | 同左 | 0 |
| Tailscale、ZeroTier 与 QuickConnect · mesh-vpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/mesh-vpn.yaml) | 同左 | 0 |
| 动态域名及 DDNS · dynamic-dns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/dynamic-dns.yaml) | 同左 | 0 |
| PT 站点 · pt-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/pt-trackers.yaml) | 同左 | 0 |
| BT 公共 Tracker · public-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/public-trackers.yaml) | 同左 | 0 |
| 国内 PCDN 服务域 · pcdn-cn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/pcdn-cn.yaml) | 同左 | 0 |
| 大陆 App HTTPDNS · httpdns-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/httpdns-cn.yaml) | 同左 | 0 |
| 省级政务窗口 · gov-provinces-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/gov-provinces-cn.yaml) | 同左 | 0 |
| 市级办事与医疗交管 · gov-city-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/gov-city-cn.yaml) | 同左 | 0 |
| 社保、医保与交通管理 · gov-social-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/gov-social-cn.yaml) | 同左 | 0 |
| 公立医院与健康服务 · hospitals-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/hospitals-cn.yaml) | 同左 | 0 |
| 银行与城商行 · bank-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/bank-cn.yaml) | 同左 | 0 |
| 证券交易 · securities-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/securities-cn.yaml) | 同左 | 0 |
| 高校与在线学习 · campus-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/campus-cn.yaml) | 同左 | 0 |
| 大陆学术数据库及知网 · academic-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/academic-cn.yaml) | 同左 | 0 |
| IEEE Xplore · academic-ieee | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/academic-ieee.yaml) | 同左 | 0 |
| 国际学术数据库 · academic-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/academic-global.yaml) | 同左 | 0 |
| 国际出版物校内授权 · academic-license | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/academic-license.yaml) | 同左 | 0 |
| 铁路与出行 · rail-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/rail-cn.yaml) | 同左 | 0 |
| 国内航司 · air-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/air-cn.yaml) | 同左 | 0 |
| 快递与物流 · logistics-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/logistics-cn.yaml) | 同左 | 0 |
| 阿里云国内 OSS · oss-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/oss-cn.yaml) | 同左 | 0 |
| 腾讯云国内 COS · cos-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/cos-cn.yaml) | 同左 | 0 |
| 七牛、网宿与大陆 CDN · cdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/cdn-cn.yaml) | 同左 | 0 |
| 大陆云服务 · cloud-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/cloud-cn.yaml) | 同左 | 0 |
| 国内个人云盘 · storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/storage-cn.yaml) | 同左 | 0 |
| 高校镜像与软件源 · mirrors-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/mirrors-cn.yaml) | 同左 | 0 |
| 国产 AI · ai-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/ai-cn.yaml) | 同左 | 0 |
| 大陆音视频版权 · video-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/video-cn.yaml) | 同左 | 0 |
| 体育版权与直播 · sport-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/sport-cn.yaml) | 同左 | 0 |
| 国内电商 · shopping-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/shopping-cn.yaml) | 同左 | 0 |
| 大陆支付 · payment-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/payment-cn.yaml) | 同左 | 0 |
| 智能家居 · home-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/home-cn.yaml) | 同左 | 0 |
| 车机与汽车服务 · auto-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/auto-cn.yaml) | 同左 | 0 |
| Tesla 中国 · tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/tesla-cn.yaml) | 同左 | 0 |
| 国服平台与主机下载 · game-launch-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/game-launch-cn.yaml) | 同左 | 0 |
| 腾讯国服与下载 · game-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/game-tencent-cn.yaml) | 同左 | 0 |
| 网易国服与下载 · game-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/game-netease-cn.yaml) | 同左 | 0 |
| 米哈游国服 · game-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/game-mihoyo-cn.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/game-mihoyo-cn.yaml) | 0 |
| 游戏安全与反作弊 · anticheat-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/anticheat-cn.yaml) | 同左 | 0 |
| 大陆游戏 · games-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/games-cn.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/games-cn.yaml) | 0 |
| Apple 中国 · apple-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/apple-cn.yaml) | 同左 | 0 |
| 微软下载及更新 · microsoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/microsoft-download-cn.yaml) | 同左 | 0 |
| 飞书国内版 · feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/feishu-cn.yaml) | 同左 | 0 |
| 全球电商 · shopping-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/shopping-global.yaml) | 同左 | 0 |
| 国际支付 · payments-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/payments-global.yaml) | 同左 | 0 |
| 海外 AI 服务 · ai-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/ai-global.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/ai-global.yaml) | 0 |
| 中国香港 · hong-kong | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/hong-kong.yaml) | 同左 | 0 |
| 中国澳门 · macao | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/macao.yaml) | 同左 | 0 |
| 中国台湾 · taiwan | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/taiwan.yaml) | 同左 | 0 |
| 非大陆域名与归属地址 · non-mainland | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/non-mainland.yaml) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/egern/non-mainland.yaml) | 0 |
| 本地网络与组网 · local-net | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/local-net.yaml) | 同左 | 0 |
| rtc-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/rtc-cn.yaml) | 同左 | 0 |
| rtc-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/rtc-world.yaml) | 同左 | 0 |
| dns-public-cn | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/dns-public-cn.yaml) | 同左 | 0 |
| dns-public-world | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/dns-public-world.yaml) | 同左 | 0 |
| firefox-canary | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/firefox-canary.yaml) | 同左 | 0 |
| rtc-world-reject | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/rtc-world-reject.yaml) | 同左 | 0 |
| ads-cn-extra | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/ads-cn-extra.yaml) | 同左 | 0 |
| 大陆父域下的海外服务 · reviewed-world-specific | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/reviewed-world-specific.yaml) | 同左 | 0 |
| 已核实的大陆服务 · reviewed-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/reviewed-cn.yaml) | 同左 | 0 |
| 海外父域下的大陆服务 · reviewed-cn-specific | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/reviewed-cn-specific.yaml) | 同左 | 0 |
| 大陆地区规则中的海外服务 · reviewed-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/reviewed-world.yaml) | 同左 | 0 |
| 国内域名兜底中的海外服务 · reviewed-world-late | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/egern/reviewed-world-late.yaml) | 同左 | 0 |
