# sing-box / PassWall2 / GUI.for.SingBox

[订阅首页](../README.md) · [机器可读清单](sing-box.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

[精度差异](../parity.json) 逐项记录未表达的条件。原生列保留设备支持的附加匹配。
公共 DNS 建议沿用通用默认配置。开启公共加密 DNS 拦截时，国内与海外组均拒绝。关闭该选项时，国内组直连，海外组走默认代理。设备自选配置独立生效。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| 自定义直连 · PfLocalDirect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLocalDirect.srs) | 同左 | 0 |
| 微信 · 消息、支付与通话 · PfWechat | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWechat.srs) | 同左 | 0 |
| BISTU · PfEducationBistu | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEducationBistu.srs) | 同左 | 0 |
| 超星学习通 · PfEducationChaoxing | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEducationChaoxing.srs) | 同左 | 0 |
| 360 · 官网入口 · PfOptQihooHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooHome.srs) | 同左 | 0 |
| 360 · 安全与极速浏览器 · PfOptQihooBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooBrowser.srs) | 同左 | 0 |
| 360 · 软件管家与宝库 · PfOptQihooShop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooShop.srs) | 同左 | 0 |
| 360 · 手机助手 · PfOptQihooMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooMobile.srs) | 同左 | 0 |
| 360 · 360 压缩 · PfOptQihooZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooZip.srs) | 同左 | 0 |
| 360 · 驱动大师 · PfOptQihooDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooDriver.srs) | 同左 | 0 |
| 360 · 重装大师 · PfOptQihooRenew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooRenew.srs) | 同左 | 0 |
| 360 · 随身及免费 WiFi · PfOptQihooWifi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooWifi.srs) | 同左 | 0 |
| 360 · 游戏大厅 · PfOptQihooGames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooGames.srs) | 同左 | 0 |
| 360 · 网址导航 · PfOptQihooHao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooHao.srs) | 同左 | 0 |
| 360 · 搜索入口 · PfOptQihooSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooSearch.srs) | 同左 | 0 |
| 360 · 推广联盟 · PfOptQihooUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooUnion.srs) | 同左 | 0 |
| 360 · 营销平台 · PfOptQihooMarketing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooMarketing.srs) | 同左 | 0 |
| 360 · 软件分发节点 · PfOptQihooFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooFiles.srs) | 同左 | 0 |
| 360 · 统计与推广素材 · PfOptQihooStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooStat.srs) | 同左 | 0 |
| 360 · 安全产品介绍页 · PfOptQihooFront | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptQihooFront.srs) | 同左 | 0 |
| 2345 · 网址导航 · PfOptNavHome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavHome.srs) | 同左 | 0 |
| 2345 · 推广与积分 · PfOptNavUnion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavUnion.srs) | 同左 | 0 |
| 2345 · 加速和手机浏览器 · PfOptNavBrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavBrowser.srs) | 同左 | 0 |
| 2345 · 青鸟浏览器 · PfOptNavBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavBird.srs) | 同左 | 0 |
| 2345 · 好压 · PfOptNavZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavZip.srs) | 同左 | 0 |
| 2345 · 看图王 · PfOptNavPic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavPic.srs) | 同左 | 0 |
| 2345 · 王牌输入法 · PfOptNavInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavInput.srs) | 同左 | 0 |
| 2345 · PDF 与 OCR 工具 · PfOptNavPdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavPdf.srs) | 同左 | 0 |
| 2345 · 手机助手与清理 · PfOptNavMobile | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavMobile.srs) | 同左 | 0 |
| 2345 · 移动产品下载 · PfOptNavFiles | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavFiles.srs) | 同左 | 0 |
| 2345 · 天气王 · PfOptNavWeather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavWeather.srs) | 同左 | 0 |
| 2345 · 安全卫士介绍页 · PfOptNavSafe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavSafe.srs) | 同左 | 0 |
| 2345 · 产品共用 CDN · PfOptNavAsset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptNavAsset.srs) | 同左 | 0 |
| 软件产品 · 金山毒霸产品页 · PfOptToolKing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolKing.srs) | 同左 | 0 |
| 软件产品 · 金山 PDF 产品页 · PfOptToolKingpdf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolKingpdf.srs) | 同左 | 0 |
| 软件产品 · 鲁大师入口 · PfOptToolLds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolLds.srs) | 同左 | 0 |
| 软件产品 · 驱动精灵 · PfOptToolDriver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolDriver.srs) | 同左 | 0 |
| 软件产品 · 驱动人生 · PfOptToolDriverlife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolDriverlife.srs) | 同左 | 0 |
| 软件产品 · 快压入口 · PfOptToolZip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolZip.srs) | 同左 | 0 |
| 软件产品 · 腾讯电脑管家与软件中心 · PfOptToolQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolQq.srs) | 同左 | 0 |
| 软件产品 · QQ 浏览器 · PfOptToolQb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolQb.srs) | 同左 | 0 |
| 软件产品 · 腾讯应用宝 · PfOptToolStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolStore.srs) | 同左 | 0 |
| 软件产品 · 搜狗浏览器与下载入口 · PfOptToolSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolSogou.srs) | 同左 | 0 |
| 软件产品 · 搜狗输入法产品页 · PfOptToolInput | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolInput.srs) | 同左 | 0 |
| 软件产品 · 迅雷产品与分发 · PfOptToolThunder | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolThunder.srs) | 同左 | 0 |
| 软件产品 · 豌豆荚 · PfOptToolWandou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolWandou.srs) | 同左 | 0 |
| 软件产品 · PP 助手 · PfOptToolPp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolPp.srs) | 同左 | 0 |
| 软件产品 · 小米应用商店网页 · PfOptToolMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolMi.srs) | 同左 | 0 |
| 软件产品 · 常见网址导航 · PfOptToolGuide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptToolGuide.srs) | 同左 | 0 |
| 下载链路 · 下载之家分发主机 · PfOptPuaDown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptPuaDown.srs) | 同左 | 0 |
| 下载链路 · PC 下载网素材分发 · PfOptPuaPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptPuaPc.srs) | 同左 | 0 |
| 下载链路 · 当下软件园资源 · PfOptPuaXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptPuaXia.srs) | 同左 | 0 |
| 下载链路 · 下载站行为统计 · PfOptPuaStat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptPuaStat.srs) | 同左 | 0 |
| 下载链路 · ZOL 页面推广素材 · PfOptPuaMedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptPuaMedia.srs) | 同左 | 0 |
| 下载站 · 华军软件园 · PfOptDepotHuajun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotHuajun.srs) | 同左 | 0 |
| 下载站 · 下载之家 · PfOptDepotZhi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotZhi.srs) | 同左 | 0 |
| 下载站 · PC 下载网 · PfOptDepotPc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotPc.srs) | 同左 | 0 |
| 下载站 · 188 软件园 · PfOptDepotSoft188 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotSoft188.srs) | 同左 | 0 |
| 下载站 · 多特软件站 · PfOptDepotDuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotDuo.srs) | 同左 | 0 |
| 下载站 · 中关村在线下载频道 · PfOptDepotZol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotZol.srs) | 同左 | 0 |
| 下载站 · 太平洋下载频道 · PfOptDepotPconline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotPconline.srs) | 同左 | 0 |
| 下载站 · 天极下载 · PfOptDepotYesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotYesky.srs) | 同左 | 0 |
| 下载站 · 电脑之家下载频道 · PfOptDepotPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotPchome.srs) | 同左 | 0 |
| 下载站 · 站长之家下载频道 · PfOptDepotChinaz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotChinaz.srs) | 同左 | 0 |
| 下载站 · PC6 下载站 · PfOptDepotPcsix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotPcsix.srs) | 同左 | 0 |
| 下载站 · 非凡软件站 · PfOptDepotCrsky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotCrsky.srs) | 同左 | 0 |
| 下载站 · 绿色资源网 · PfOptDepotCc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotCc.srs) | 同左 | 0 |
| 下载站 · 系统之家 · PfOptDepotXitong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotXitong.srs) | 同左 | 0 |
| 下载站 · 当下软件园 · PfOptDepotXia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotXia.srs) | 同左 | 0 |
| 下载站 · 多多软件站 · PfOptDepotDd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotDd.srs) | 同左 | 0 |
| 下载站 · 当快软件园 · PfOptDepotKuai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotKuai.srs) | 同左 | 0 |
| 下载站 · 3322 软件站 · PfOptDepotSan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotSan.srs) | 同左 | 0 |
| 下载站 · 河东下载站 · PfOptDepotHe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotHe.srs) | 同左 | 0 |
| 下载站 · 下载吧 · PfOptDepotBa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotBa.srs) | 同左 | 0 |
| 下载站 · 绿盟软件站 · PfOptDepotXd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotXd.srs) | 同左 | 0 |
| 下载站 · 下载星与相关入口 · PfOptDepotXing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotXing.srs) | 同左 | 0 |
| 下载站 · 其他下载入口 · PfOptDepotOther | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDepotOther.srs) | 同左 | 0 |
| 网页跟踪 · 百度统计 · PfOptStatBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatBaidu.srs) | 同左 | 0 |
| 网页跟踪 · CNZZ 统计 · PfOptStatCnzz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatCnzz.srs) | 同左 | 0 |
| 网页跟踪 · 51LA 统计脚本 · PfOptStatLa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatLa.srs) | 同左 | 0 |
| 网页跟踪 · 腾讯分析脚本 · PfOptStatQq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatQq.srs) | 同左 | 0 |
| 网页跟踪 · 页面访问统计 · PfOptStatTrs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatTrs.srs) | 同左 | 0 |
| 网页跟踪 · Google Analytics · PfOptStatG | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatG.srs) | 同左 | 0 |
| 网页跟踪 · Google Tag Manager · PfOptStatGtm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatGtm.srs) | 同左 | 0 |
| 网页跟踪 · 微软 Clarity 录屏 · PfOptStatClarity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatClarity.srs) | 同左 | 0 |
| 网页跟踪 · Hotjar 热图与回放 · PfOptStatHotjar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatHotjar.srs) | 同左 | 0 |
| 网页跟踪 · FullStory 回放 · PfOptStatFullstory | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatFullstory.srs) | 同左 | 0 |
| 网页跟踪 · Mixpanel 事件采集 · PfOptStatMix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatMix.srs) | 同左 | 0 |
| 网页跟踪 · Segment 事件采集 · PfOptStatSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatSegment.srs) | 同左 | 0 |
| 网页跟踪 · PostHog 云端采集 · PfOptStatPosthog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatPosthog.srs) | 同左 | 0 |
| 网页跟踪 · Amplitude 统计 · PfOptStatAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatAmp.srs) | 同左 | 0 |
| 网页跟踪 · Cloudflare 浏览洞察 · PfOptStatCf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatCf.srs) | 同左 | 0 |
| 网页跟踪 · 社交广告像素 · PfOptStatFb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatFb.srs) | 同左 | 0 |
| 网页跟踪 · 广告重定向与竞价 · PfOptStatAds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatAds.srs) | 同左 | 0 |
| 网页跟踪 · 指纹识别 SDK · PfOptStatFingerprint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatFingerprint.srs) | 同左 | 0 |
| 网页跟踪 · 链接 IP 记录服务 · PfOptStatLogger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStatLogger.srs) | 同左 | 0 |
| 应用跟踪 · 友盟统计 · PfOptMobileUmeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileUmeng.srs) | 同左 | 0 |
| 应用跟踪 · TalkingData 采集 · PfOptMobileTd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileTd.srs) | 同左 | 0 |
| 应用跟踪 · GrowingIO 云采集 · PfOptMobileGrowing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileGrowing.srs) | 同左 | 0 |
| 应用跟踪 · 诸葛统计采集 · PfOptMobileZhuge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileZhuge.srs) | 同左 | 0 |
| 应用跟踪 · Adjust 安装归因 · PfOptMobileAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileAdjust.srs) | 同左 | 0 |
| 应用跟踪 · AppsFlyer 归因 · PfOptMobileAppsflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileAppsflyer.srs) | 同左 | 0 |
| 应用跟踪 · Branch 事件与深链 · PfOptMobileBranch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileBranch.srs) | 同左 | 0 |
| 应用跟踪 · OpenInstall 安装归因 · PfOptMobileInstall | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileInstall.srs) | 同左 | 0 |
| 应用跟踪 · Kochava 移动归因 · PfOptMobileKochava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileKochava.srs) | 同左 | 0 |
| 应用跟踪 · 友盟以外的应用统计 · PfOptMobileLog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileLog.srs) | 同左 | 0 |
| 应用跟踪 · 阿里应用统计 · PfOptMobileAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileAli.srs) | 同左 | 0 |
| 应用跟踪 · 腾讯应用遥测 · PfOptMobileTencent | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileTencent.srs) | 同左 | 0 |
| 应用跟踪 · 字节应用遥测 · PfOptMobileByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileByte.srs) | 同左 | 0 |
| 应用跟踪 · 小米系统遥测 · PfOptMobileMi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileMi.srs) | 同左 | 0 |
| 应用跟踪 · 电视与大屏遥测 · PfOptMobileTv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileTv.srs) | 同左 | 0 |
| 应用跟踪 · 音视频与社区遥测 · PfOptMobileStream | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptMobileStream.srs) | 同左 | 0 |
| 诊断与遥测 · 腾讯 Bugly 上报 · PfOptDiagBugly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagBugly.srs) | 同左 | 0 |
| 诊断与遥测 · 网易崩溃与统计 · PfOptDiagNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagNet.srs) | 同左 | 0 |
| 诊断与遥测 · Firebase 崩溃与日志 · PfOptDiagCrash | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagCrash.srs) | 同左 | 0 |
| 诊断与遥测 · Sentry 云端错误上报 · PfOptDiagSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagSentry.srs) | 同左 | 0 |
| 诊断与遥测 · Windows 诊断上报 · PfOptDiagWin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagWin.srs) | 同左 | 0 |
| 诊断与遥测 · Azure 应用洞察 · PfOptDiagAzure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagAzure.srs) | 同左 | 0 |
| 诊断与遥测 · 开发工具遥测 · PfOptDiagDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagDev.srs) | 同左 | 0 |
| 诊断与遥测 · Mozilla 及雷鸟遥测 · PfOptDiagFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagFirefox.srs) | 同左 | 0 |
| 诊断与遥测 · AI 服务诊断 · PfOptDiagAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDiagAi.srs) | 同左 | 0 |
| 平台广告 · 百度广告 · PfOptAdBaidu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdBaidu.srs) | 同左 | 0 |
| 平台广告 · 字节与穿山甲 · PfOptAdByte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdByte.srs) | 同左 | 0 |
| 平台广告 · 阿里营销 · PfOptAdAli | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdAli.srs) | 同左 | 0 |
| 平台广告 · 搜狗广告 · PfOptAdSogou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdSogou.srs) | 同左 | 0 |
| 平台广告 · 腾讯广告 · PfOptAdTx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdTx.srs) | 同左 | 0 |
| 平台广告 · 京东广告 · PfOptAdJd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdJd.srs) | 同左 | 0 |
| 平台广告 · 小米广告 · PfOptAdXiaomi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdXiaomi.srs) | 同左 | 0 |
| 平台广告 · 华为广告 · PfOptAdHuawei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdHuawei.srs) | 同左 | 0 |
| 平台广告 · 新浪广告 · PfOptAdSina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdSina.srs) | 同左 | 0 |
| 平台广告 · 网易广告 · PfOptAdNetease | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdNetease.srs) | 同左 | 0 |
| 平台广告 · 快手广告 · PfOptAdKuaishou | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdKuaishou.srs) | 同左 | 0 |
| 平台广告 · 爱奇艺与优酷广告 · PfOptAdVideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdVideo.srs) | 同左 | 0 |
| 平台广告 · 谷歌广告 · PfOptAdGoogle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdGoogle.srs) | 同左 | 0 |
| 平台广告 · 微软广告 · PfOptAdMs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdMs.srs) | 同左 | 0 |
| 平台广告 · Meta 广告 · PfOptAdMeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdMeta.srs) | 同左 | 0 |
| 平台广告 · Apple 广告 · PfOptAdApple | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAdApple.srs) | 同左 | 0 |
| 桌面软件与分发 · 推广结算平台入口 · PfOptDeskBroker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskBroker.srs) | 同左 | 0 |
| 桌面软件与分发 · 购物链接重定向 · PfOptDeskRedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskRedirect.srs) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸电脑版入口 · PfOptDeskBird | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskBird.srs) | 同左 | 0 |
| 桌面软件与分发 · 小鸟壁纸移动版入口 · PfOptDeskBirdapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskBirdapp.srs) | 同左 | 0 |
| 桌面软件与分发 · 迅读 PDF 入口 · PfOptDeskReader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskReader.srs) | 同左 | 0 |
| 桌面软件与分发 · GO 垃圾清理入口 · PfOptDeskJunk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskJunk.srs) | 同左 | 0 |
| 桌面软件与分发 · 下载器推广配置主机 · PfOptDeskPackage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskPackage.srs) | 同左 | 0 |
| 桌面软件与分发 · 重打包软件分发主机 · PfOptDeskLoader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskLoader.srs) | 同左 | 0 |
| 桌面软件与分发 · 毒霸安装组件分发主机 · PfOptDeskInstaller | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskInstaller.srs) | 同左 | 0 |
| 桌面软件与分发 · WPS 桌面组件下载主机 · PfOptDeskWpstool | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskWpstool.srs) | 同左 | 0 |
| 桌面软件与分发 · 浩辰 CAD 看图王官网入口 · PfOptDeskCad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptDeskCad.srs) | 同左 | 0 |
| 商店应用独立站 · Secure PasswordVault · PfOptStoreVault | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreVault.srs) | 同左 | 0 |
| 商店应用独立站 · PrivacyKeeper · PfOptStoreKeeper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreKeeper.srs) | 同左 | 0 |
| 商店应用独立站 · PrivacyBrowse · PfOptStorePrivacy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStorePrivacy.srs) | 同左 | 0 |
| 商店应用独立站 · SafeBrowse · PfOptStoreBrowse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreBrowse.srs) | 同左 | 0 |
| 商店应用独立站 · SafeGuard Browser · PfOptStoreGuard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreGuard.srs) | 同左 | 0 |
| 商店应用独立站 · PrivacyShield Browser · PfOptStoreShield | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreShield.srs) | 同左 | 0 |
| 商店应用独立站 · StealthGuard · PfOptStoreStealth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreStealth.srs) | 同左 | 0 |
| 商店应用独立站 · SecuriGuard · PfOptStoreSecuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreSecuri.srs) | 同左 | 0 |
| 商店应用独立站 · GuardGlider · PfOptStoreGlider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreGlider.srs) | 同左 | 0 |
| 商店应用独立站 · GuardMate · PfOptStoreMate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreMate.srs) | 同左 | 0 |
| 商店应用独立站 · NetGuard 同名商店应用站点 · PfOptStoreNet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreNet.srs) | 同左 | 0 |
| 商店应用独立站 · SafeMail · PfOptStoreMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreMail.srs) | 同左 | 0 |
| 商店应用独立站 · SafeDomain Guardian · PfOptStoreDomain | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreDomain.srs) | 同左 | 0 |
| 商店应用独立站 · StealthBrowse · PfOptStoreSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreSb.srs) | 同左 | 0 |
| 商店应用独立站 · 安装登记接口 · PfOptStoreRegister | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreRegister.srs) | 同左 | 0 |
| 商店应用独立站 · 安装落地页 · PfOptStoreLanding | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreLanding.srs) | 同左 | 0 |
| 商店应用独立站 · 搜索跳转 · PfOptStoreSearch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptStoreSearch.srs) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒 Perplexity 的搜索跳转 · PfOptAddonAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAddonAi.srs) | 同左 | 0 |
| 浏览器扩展风险 · 仿冒钱包扩展落地页 · PfOptAddonWallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAddonWallet.srs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 配置服务 · PfOptAddonCtrl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAddonCtrl.srs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 数据上传 · PfOptAddonReport | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAddonReport.srs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 新标签页 · PfOptAddonTab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAddonTab.srs) | 同左 | 0 |
| 浏览器扩展风险 · ShadyPanda 仿冒接口 · PfOptAddonSpoof | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAddonSpoof.srs) | 同左 | 0 |
| 安全通报 · 仿冒火绒下载页 · PfOptAlertClone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOptAlertClone.srs) | 同左 | 0 |
| 广告与跟踪 · PfAdsSafe | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdsSafe.srs) | 同左 | 0 |
| Google 联网检测 · PfGoogleConnectivity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleConnectivity.srs) | 同左 | 0 |
| Microsoft Copilot · PfMicrosoftCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMicrosoftCopilot.srs) | 同左 | 0 |
| 中信证券香港 · PfCiticsHk | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCiticsHk.srs) | 同左 | 0 |
| 香港银行与券商官网 · PfHkFinanceWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkFinanceWeb.srs) | 同左 | 0 |
| 香港公共服务官网 · PfHkPublicWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkPublicWeb.srs) | 同左 | 0 |
| 移动国际与香港官网 · PfHkMobileWeb | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkMobileWeb.srs) | 同左 | 0 |
| 富途香港官网与静态资源 · PfFutuWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFutuWeb.srs) | 同左 | 0 |
| 海外金融网站入口 · PfFinanceWeb | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFinanceWeb.srs) | 同左 | 0 |
| Steam 大陆下载 · PfSteamDownloadCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamDownloadCn.srs) | 同左 | 0 |
| Steam 全球下载 · PfSteamDownloadWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamDownloadWorld.srs) | 同左 | 0 |
| bilibili-cdn 国际业务 · PfBilibiliCdnIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBilibiliCdnIntl.srs) | 同左 | 0 |
| Bilibili 国际版 · PfBilibiliIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBilibiliIntl.srs) | 同左 | 0 |
| CapCut · PfCapcut | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCapcut.srs) | 同左 | 0 |
| Google 静态资源 · PfGstatic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGstatic.srs) | 同左 | 0 |
| HoYoverse · PfHoyoverse | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHoyoverse.srs) | 同左 | 0 |
| iQIYI 国际版 · PfIqiyiIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIqiyiIntl.srs) | 同左 | 0 |
| Lark 全球 · PfLarkGlobal | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLarkGlobal.srs) | 同左 | 0 |
| 腾讯游戏国际 · PfTencentGamesIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTencentGamesIntl.srs) | 同左 | 0 |
| TikTok · PfTiktok | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTiktok.srs) | 同左 | 0 |
| Webnovel · PfWebnovel | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWebnovel.srs) | 同左 | 0 |
| WeTV · PfWetv | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWetv.srs) | 同左 | 0 |
| Youku 国际版 · PfYoukuIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYoukuIntl.srs) | 同左 | 0 |
| boc 国际业务 · PfBocIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBocIntl.srs) | 同左 | 0 |
| dewu 国际业务 · PfDewuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDewuIntl.srs) | 同左 | 0 |
| eastmoney 国际业务 · PfEastmoneyIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEastmoneyIntl.srs) | 同左 | 0 |
| ipip 国际业务 · PfIpipIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIpipIntl.srs) | 同左 | 0 |
| netease 国际业务 · PfNeteaseIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNeteaseIntl.srs) | 同左 | 0 |
| oppo 国际业务 · PfOppoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOppoIntl.srs) | 同左 | 0 |
| pingan 国际业务 · PfPinganIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPinganIntl.srs) | 同左 | 0 |
| vivo 国际业务 · PfVivoIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVivoIntl.srs) | 同左 | 0 |
| xd 国际业务 · PfXdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXdIntl.srs) | 同左 | 0 |
| ccb 国际业务 · PfCcbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCcbIntl.srs) | 同左 | 0 |
| chinamobile 国际业务 · PfChinamobileIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChinamobileIntl.srs) | 同左 | 0 |
| cmb 国际业务 · PfCmbIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCmbIntl.srs) | 同左 | 0 |
| deepin 国际业务 · PfDeepinIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDeepinIntl.srs) | 同左 | 0 |
| citic 国际业务 · PfCiticIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCiticIntl.srs) | 同左 | 0 |
| espressif 国际业务 · PfEspressifIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEspressifIntl.srs) | 同左 | 0 |
| xiaohongshu 国际业务 · PfXiaohongshuIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXiaohongshuIntl.srs) | 同左 | 0 |
| xiaomi 国际业务 · PfXiaomiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXiaomiIntl.srs) | 同左 | 0 |
| didi 国际业务 · PfDidiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDidiIntl.srs) | 同左 | 0 |
| dola 国际业务 · PfDola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDola.srs) | 同左 | 0 |
| jd 国际业务 · PfJdIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJdIntl.srs) | 同左 | 0 |
| chinaunicom 国际业务 · PfChinaunicomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChinaunicomIntl.srs) | 同左 | 0 |
| ctexcel 国际业务 · PfCtexcel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCtexcel.srs) | 同左 | 0 |
| kurogames 国际业务 · PfKurogamesIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKurogamesIntl.srs) | 同左 | 0 |
| hypergryph 国际业务 · PfHypergryphIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHypergryphIntl.srs) | 同左 | 0 |
| anker 国际业务 · PfAnkerIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAnkerIntl.srs) | 同左 | 0 |
| auxgroup 国际业务 · PfAuxgroupIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAuxgroupIntl.srs) | 同左 | 0 |
| bytedance-ai-!cn 国际业务 · PfBytedanceAiCn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBytedanceAiCn.srs) | 同左 | 0 |
| chinatelecom 国际业务 · PfChinatelecomIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChinatelecomIntl.srs) | 同左 | 0 |
| googlefcm 国际业务 · PfGooglefcmIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGooglefcmIntl.srs) | 同左 | 0 |
| sina 国际业务 · PfSinaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSinaIntl.srs) | 同左 | 0 |
| alibabacloud 国际业务 · PfAlibabacloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAlibabacloudIntl.srs) | 同左 | 0 |
| ctrip 国际业务 · PfCtripIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCtripIntl.srs) | 同左 | 0 |
| aliyun 国际业务 · PfAliyunIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAliyunIntl.srs) | 同左 | 0 |
| airchina 国际业务 · PfAirchinaIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAirchinaIntl.srs) | 同左 | 0 |
| alibaba 国际业务 · PfAlibabaIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAlibabaIntl.srs) | 同左 | 0 |
| huaweicloud 国际业务 · PfHuaweicloudIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHuaweicloudIntl.srs) | 同左 | 0 |
| icbc 国际业务 · PfIcbcIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIcbcIntl.srs) | 同左 | 0 |
| huawei 国际业务 · PfHuaweiIntl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHuaweiIntl.srs) | 同左 | 0 |
| bytedance 国际业务 · PfBytedanceIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBytedanceIntl.srs) | 同左 | 0 |
| qcloud 国际业务 · PfQcloudIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQcloudIntl.srs) | 同左 | 0 |
| tencent 国际业务 · PfTencentIntl | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTencentIntl.srs) | 同左 | 0 |
| 其他已标注海外业务 · PfOverseasRegion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOverseasRegion.srs) | 同左 | 0 |
| 已标注中国服务 · PfDomesticRegion | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDomesticRegion.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfDomesticRegion.srs) | 0 |
| GitHub · 遥测 · PfGithubTelemetry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGithubTelemetry.srs) | 同左 | 0 |
| Google Drive · 云端硬盘 · PfGoogleDrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleDrive.srs) | 同左 | 0 |
| Gmail · 邮箱 · PfGoogleGmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleGmail.srs) | 同左 | 0 |
| Google Maps · 地图 · PfGoogleMaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleMaps.srs) | 同左 | 0 |
| Microsoft 365 · 门户与 Office 网页版 · PfMicrosoft365 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMicrosoft365.srs) | 同左 | 0 |
| YouTube Music · 音乐入口 · PfYoutubeMusic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYoutubeMusic.srs) | 同左 | 0 |
| Steam 社区 · PfSteamCommunity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamCommunity.srs) | 同左 | 0 |
| Steam 商店 · PfSteamStore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamStore.srs) | 同左 | 0 |
| 0x0 · Pf0x0 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf0x0.srs) | 同左 | 0 |
| 4pda · Pf4pda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf4pda.srs) | 同左 | 0 |
| adblockplus · PfAdblockplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdblockplus.srs) | 同左 | 0 |
| addtoany · PfAddtoany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAddtoany.srs) | 同左 | 0 |
| anandtech · PfAnandtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAnandtech.srs) | 同左 | 0 |
| apkcombo · PfApkcombo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfApkcombo.srs) | 同左 | 0 |
| aptoide · PfAptoide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAptoide.srs) | 同左 | 0 |
| betterexplained · PfBetterexplained | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBetterexplained.srs) | 同左 | 0 |
| brilliant · PfBrilliant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBrilliant.srs) | 同左 | 0 |
| btdig · PfBtdig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBtdig.srs) | 同左 | 0 |
| casimages · PfCasimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCasimages.srs) | 同左 | 0 |
| cerebras · PfCerebras | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCerebras.srs) | 同左 | 0 |
| chatango · PfChatango | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChatango.srs) | 同左 | 0 |
| chinapower · PfChinapower | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChinapower.srs) | 同左 | 0 |
| cloudconvert · PfCloudconvert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCloudconvert.srs) | 同左 | 0 |
| code · PfCode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCode.srs) | 同左 | 0 |
| codecademy · PfCodecademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCodecademy.srs) | 同左 | 0 |
| codeforces · PfCodeforces | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCodeforces.srs) | 同左 | 0 |
| comfy-ui-launcher · PfComfyUiLauncher | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfComfyUiLauncher.srs) | 同左 | 0 |
| craigslist · PfCraigslist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCraigslist.srs) | 同左 | 0 |
| cuttly · PfCuttly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCuttly.srs) | 同左 | 0 |
| decryptipastore · PfDecryptipastore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDecryptipastore.srs) | 同左 | 0 |
| demonoid · PfDemonoid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDemonoid.srs) | 同左 | 0 |
| ebuyer · PfEbuyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEbuyer.srs) | 同左 | 0 |
| egghead · PfEgghead | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEgghead.srs) | 同左 | 0 |
| electron · PfElectron | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfElectron.srs) | 同左 | 0 |
| epicbrowser · PfEpicbrowser | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEpicbrowser.srs) | 同左 | 0 |
| evernote · PfEvernote | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEvernote.srs) | 同左 | 0 |
| fanfiction · PfFanfiction | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFanfiction.srs) | 同左 | 0 |
| faststone · PfFaststone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFaststone.srs) | 同左 | 0 |
| feedly · PfFeedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFeedly.srs) | 同左 | 0 |
| Figma · PfFigma | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFigma.srs) | 同左 | 0 |
| fontexplorer · PfFontexplorer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFontexplorer.srs) | 同左 | 0 |
| fontsinuse · PfFontsinuse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFontsinuse.srs) | 同左 | 0 |
| freecodecamp · PfFreecodecamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFreecodecamp.srs) | 同左 | 0 |
| freenode · PfFreenode | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFreenode.srs) | 同左 | 0 |
| gandi · PfGandi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGandi.srs) | 同左 | 0 |
| gfycat · PfGfycat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGfycat.srs) | 同左 | 0 |
| glyphs · PfGlyphs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGlyphs.srs) | 同左 | 0 |
| gofundme · PfGofundme | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGofundme.srs) | 同左 | 0 |
| gravatar · PfGravatar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGravatar.srs) | 同左 | 0 |
| groq · PfGroq | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGroq.srs) | 同左 | 0 |
| huanghuagang · PfHuanghuagang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHuanghuagang.srs) | 同左 | 0 |
| hurricaneelectric · PfHurricaneelectric | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHurricaneelectric.srs) | 同左 | 0 |
| iina · PfIina | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIina.srs) | 同左 | 0 |
| imagebam · PfImagebam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImagebam.srs) | 同左 | 0 |
| imagetwist · PfImagetwist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImagetwist.srs) | 同左 | 0 |
| infrapedia · PfInfrapedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfInfrapedia.srs) | 同左 | 0 |
| inoreader · PfInoreader | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfInoreader.srs) | 同左 | 0 |
| jiyukobo · PfJiyukobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJiyukobo.srs) | 同左 | 0 |
| kernel · PfKernel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKernel.srs) | 同左 | 0 |
| kick · PfKick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKick.srs) | 同左 | 0 |
| kindle4rss · PfKindle4rss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKindle4rss.srs) | 同左 | 0 |
| laracasts · PfLaracasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLaracasts.srs) | 同左 | 0 |
| lavteam · PfLavteam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLavteam.srs) | 同左 | 0 |
| lifewire · PfLifewire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLifewire.srs) | 同左 | 0 |
| linotype · PfLinotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLinotype.srs) | 同左 | 0 |
| linux · PfLinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLinux.srs) | 同左 | 0 |
| lowiro · PfLowiro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLowiro.srs) | 同左 | 0 |
| masterclass · PfMasterclass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMasterclass.srs) | 同左 | 0 |
| metacritic · PfMetacritic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMetacritic.srs) | 同左 | 0 |
| miraheze · PfMiraheze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMiraheze.srs) | 同左 | 0 |
| mocha · PfMocha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMocha.srs) | 同左 | 0 |
| modrinth · PfModrinth | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfModrinth.srs) | 同左 | 0 |
| mytvsuper · PfMytvsuper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMytvsuper.srs) | 同左 | 0 |
| mzed · PfMzed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMzed.srs) | 同左 | 0 |
| neuralink · PfNeuralink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNeuralink.srs) | 同左 | 0 |
| nodejs · PfNodejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNodejs.srs) | 同左 | 0 |
| opencollective · PfOpencollective | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpencollective.srs) | 同左 | 0 |
| paskoocheh · PfPaskoocheh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPaskoocheh.srs) | 同左 | 0 |
| pastebin · PfPastebin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPastebin.srs) | 同左 | 0 |
| pbs · PfPbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPbs.srs) | 同左 | 0 |
| pingpe · PfPingpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPingpe.srs) | 同左 | 0 |
| pixhost · PfPixhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPixhost.srs) | 同左 | 0 |
| pstorage · PfPstorage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPstorage.srs) | 同左 | 0 |
| quantil · PfQuantil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQuantil.srs) | 同左 | 0 |
| reurl · PfReurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfReurl.srs) | 同左 | 0 |
| rsshub · PfRsshub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRsshub.srs) | 同左 | 0 |
| setapp · PfSetapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSetapp.srs) | 同左 | 0 |
| sharethis · PfSharethis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSharethis.srs) | 同左 | 0 |
| shorturl · PfShorturl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfShorturl.srs) | 同左 | 0 |
| sitepoint · PfSitepoint | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSitepoint.srs) | 同左 | 0 |
| skillshare · PfSkillshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSkillshare.srs) | 同左 | 0 |
| smena · PfSmena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSmena.srs) | 同左 | 0 |
| spacemail · PfSpacemail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpacemail.srs) | 同左 | 0 |
| starfieldtech · PfStarfieldtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStarfieldtech.srs) | 同左 | 0 |
| steamunlocked · PfSteamunlocked | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteamunlocked.srs) | 同左 | 0 |
| steemit · PfSteemit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteemit.srs) | 同左 | 0 |
| svp · PfSvp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSvp.srs) | 同左 | 0 |
| taboola · PfTaboola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTaboola.srs) | 同左 | 0 |
| techtimes · PfTechtimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTechtimes.srs) | 同左 | 0 |
| temp-mail · PfTempMail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTempMail.srs) | 同左 | 0 |
| theboringcompany · PfTheboringcompany | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTheboringcompany.srs) | 同左 | 0 |
| tidelift · PfTidelift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTidelift.srs) | 同左 | 0 |
| tinyurl · PfTinyurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTinyurl.srs) | 同左 | 0 |
| torproject · PfTorproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTorproject.srs) | 同左 | 0 |
| trustwallet · PfTrustwallet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTrustwallet.srs) | 同左 | 0 |
| trustwave · PfTrustwave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTrustwave.srs) | 同左 | 0 |
| tsquare · PfTsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTsquare.srs) | 同左 | 0 |
| tumblr · PfTumblr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTumblr.srs) | 同左 | 0 |
| tvdb · PfTvdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTvdb.srs) | 同左 | 0 |
| twca · PfTwca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTwca.srs) | 同左 | 0 |
| typenetwork · PfTypenetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTypenetwork.srs) | 同左 | 0 |
| typography · PfTypography | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTypography.srs) | 同左 | 0 |
| udacity · PfUdacity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUdacity.srs) | 同左 | 0 |
| vultr · PfVultr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVultr.srs) | 同左 | 0 |
| w3schools · PfW3schools | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfW3schools.srs) | 同左 | 0 |
| webtype · PfWebtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWebtype.srs) | 同左 | 0 |
| wikihow · PfWikihow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWikihow.srs) | 同左 | 0 |
| windy · PfWindy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWindy.srs) | 同左 | 0 |
| wish · PfWish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWish.srs) | 同左 | 0 |
| xdty · PfXdty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXdty.srs) | 同左 | 0 |
| xingrz · PfXingrz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXingrz.srs) | 同左 | 0 |
| ynoproject · PfYnoproject | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYnoproject.srs) | 同左 | 0 |
| zotero · PfZotero | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZotero.srs) | 同左 | 0 |
| 4plebs · Pf4plebs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf4plebs.srs) | 同左 | 0 |
| 7tv · Pf7tv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf7tv.srs) | 同左 | 0 |
| 928plus · Pf928plus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf928plus.srs) | 同左 | 0 |
| accuweather · PfAccuweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAccuweather.srs) | 同左 | 0 |
| actalis · PfActalis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfActalis.srs) | 同左 | 0 |
| adblock · PfAdblock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdblock.srs) | 同左 | 0 |
| afp · PfAfp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAfp.srs) | 同左 | 0 |
| anon-v · PfAnonV | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAnonV.srs) | 同左 | 0 |
| ap · PfAp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAp.srs) | 同左 | 0 |
| apa · PfApa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfApa.srs) | 同左 | 0 |
| apkmirror · PfApkmirror | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfApkmirror.srs) | 同左 | 0 |
| artstation · PfArtstation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfArtstation.srs) | 同左 | 0 |
| asproex · PfAsproex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAsproex.srs) | 同左 | 0 |
| bandcamp · PfBandcamp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBandcamp.srs) | 同左 | 0 |
| bdsmhub · PfBdsmhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBdsmhub.srs) | 同左 | 0 |
| betboom · PfBetboom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBetboom.srs) | 同左 | 0 |
| bitflyer · PfBitflyer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBitflyer.srs) | 同左 | 0 |
| blurams · PfBlurams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBlurams.srs) | 同左 | 0 |
| books · PfBooks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBooks.srs) | 同左 | 0 |
| boomerang · PfBoomerang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBoomerang.srs) | 同左 | 0 |
| bootstrap · PfBootstrap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBootstrap.srs) | 同左 | 0 |
| boslife · PfBoslife | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBoslife.srs) | 同左 | 0 |
| boxun · PfBoxun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBoxun.srs) | 同左 | 0 |
| buymeacoffee · PfBuymeacoffee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBuymeacoffee.srs) | 同左 | 0 |
| c-span · PfCSpan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCSpan.srs) | 同左 | 0 |
| camwhores · PfCamwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCamwhores.srs) | 同左 | 0 |
| catchplay · PfCatchplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCatchplay.srs) | 同左 | 0 |
| cdn77 · PfCdn77 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCdn77.srs) | 同左 | 0 |
| ceno · PfCeno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCeno.srs) | 同左 | 0 |
| certinomis · PfCertinomis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCertinomis.srs) | 同左 | 0 |
| chegg · PfChegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChegg.srs) | 同左 | 0 |
| chesscom · PfChesscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChesscom.srs) | 同左 | 0 |
| citizenlab · PfCitizenlab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCitizenlab.srs) | 同左 | 0 |
| cloudflare-ipfs · PfCloudflareIpfs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCloudflareIpfs.srs) | 同左 | 0 |
| cloudinary · PfCloudinary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCloudinary.srs) | 同左 | 0 |
| cloudns · PfCloudns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCloudns.srs) | 同左 | 0 |
| codeberg · PfCodeberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCodeberg.srs) | 同左 | 0 |
| comodo · PfComodo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfComodo.srs) | 同左 | 0 |
| contentful · PfContentful | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfContentful.srs) | 同左 | 0 |
| coupang · PfCoupang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCoupang.srs) | 同左 | 0 |
| csis · PfCsis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCsis.srs) | 同左 | 0 |
| cuinc · PfCuinc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCuinc.srs) | 同左 | 0 |
| curseforge · PfCurseforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCurseforge.srs) | 同左 | 0 |
| cybertrust · PfCybertrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCybertrust.srs) | 同左 | 0 |
| cylink · PfCylink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCylink.srs) | 同左 | 0 |
| dandanplay · PfDandanplay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDandanplay.srs) | 同左 | 0 |
| dandanzan · PfDandanzan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDandanzan.srs) | 同左 | 0 |
| deezer · PfDeezer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDeezer.srs) | 同左 | 0 |
| deribit · PfDeribit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDeribit.srs) | 同左 | 0 |
| digitalplayground · PfDigitalplayground | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDigitalplayground.srs) | 同左 | 0 |
| dmit · PfDmit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDmit.srs) | 同左 | 0 |
| doi · PfDoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDoi.srs) | 同左 | 0 |
| dribbble · PfDribbble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDribbble.srs) | 同左 | 0 |
| duyaoss · PfDuyaoss | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDuyaoss.srs) | 同左 | 0 |
| dw · PfDw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDw.srs) | 同左 | 0 |
| edx · PfEdx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEdx.srs) | 同左 | 0 |
| eneba · PfEneba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEneba.srs) | 同左 | 0 |
| entermediadb · PfEntermediadb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEntermediadb.srs) | 同左 | 0 |
| fans66 · PfFans66 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFans66.srs) | 同左 | 0 |
| fastlane · PfFastlane | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFastlane.srs) | 同左 | 0 |
| filimo · PfFilimo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFilimo.srs) | 同左 | 0 |
| flatpak · PfFlatpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFlatpak.srs) | 同左 | 0 |
| flibusta · PfFlibusta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFlibusta.srs) | 同左 | 0 |
| flowwow · PfFlowwow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFlowwow.srs) | 同左 | 0 |
| fontawesome · PfFontawesome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFontawesome.srs) | 同左 | 0 |
| fonts · PfFonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFonts.srs) | 同左 | 0 |
| forbes · PfForbes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfForbes.srs) | 同左 | 0 |
| freebuff · PfFreebuff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFreebuff.srs) | 同左 | 0 |
| fzdm · PfFzdm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFzdm.srs) | 同左 | 0 |
| ggsel · PfGgsel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGgsel.srs) | 同左 | 0 |
| giffgaff · PfGiffgaff | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGiffgaff.srs) | 同左 | 0 |
| gitbook · PfGitbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGitbook.srs) | 同左 | 0 |
| GitHub1s · PfGithub1s | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGithub1s.srs) | 同左 | 0 |
| globalvoices · PfGlobalvoices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGlobalvoices.srs) | 同左 | 0 |
| goodreads · PfGoodreads | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoodreads.srs) | 同左 | 0 |
| goqsystem · PfGoqsystem | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoqsystem.srs) | 同左 | 0 |
| grafanalabs · PfGrafanalabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGrafanalabs.srs) | 同左 | 0 |
| habr · PfHabr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHabr.srs) | 同左 | 0 |
| haveibeenpwned · PfHaveibeenpwned | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHaveibeenpwned.srs) | 同左 | 0 |
| heyzo · PfHeyzo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHeyzo.srs) | 同左 | 0 |
| hitun · PfHitun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHitun.srs) | 同左 | 0 |
| hkgolden · PfHkgolden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkgolden.srs) | 同左 | 0 |
| hm · PfHm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHm.srs) | 同左 | 0 |
| homebrew · PfHomebrew | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHomebrew.srs) | 同左 | 0 |
| homedepot · PfHomedepot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHomedepot.srs) | 同左 | 0 |
| hongkongpost · PfHongkongpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHongkongpost.srs) | 同左 | 0 |
| hubblephone · PfHubblephone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHubblephone.srs) | 同左 | 0 |
| humblebundle · PfHumblebundle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHumblebundle.srs) | 同左 | 0 |
| illgames · PfIllgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIllgames.srs) | 同左 | 0 |
| illusion · PfIllusion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIllusion.srs) | 同左 | 0 |
| imageshack · PfImageshack | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImageshack.srs) | 同左 | 0 |
| imgix · PfImgix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImgix.srs) | 同左 | 0 |
| isgd · PfIsgd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIsgd.srs) | 同左 | 0 |
| itchio · PfItchio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfItchio.srs) | 同左 | 0 |
| ixsystems · PfIxsystems | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIxsystems.srs) | 同左 | 0 |
| iyf · PfIyf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIyf.srs) | 同左 | 0 |
| javcc · PfJavcc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJavcc.srs) | 同左 | 0 |
| javwide · PfJavwide | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJavwide.srs) | 同左 | 0 |
| johren · PfJohren | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJohren.srs) | 同左 | 0 |
| keybase · PfKeybase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKeybase.srs) | 同左 | 0 |
| khanacademy · PfKhanacademy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKhanacademy.srs) | 同左 | 0 |
| kingkonglive · PfKingkonglive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKingkonglive.srs) | 同左 | 0 |
| kodi · PfKodi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKodi.srs) | 同左 | 0 |
| konachan · PfKonachan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKonachan.srs) | 同左 | 0 |
| kraken · PfKraken | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKraken.srs) | 同左 | 0 |
| kubakuba · PfKubakuba | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKubakuba.srs) | 同左 | 0 |
| kubernetes · PfKubernetes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKubernetes.srs) | 同左 | 0 |
| kucoin · PfKucoin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKucoin.srs) | 同左 | 0 |
| lantern · PfLantern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLantern.srs) | 同左 | 0 |
| lethalhardcore · PfLethalhardcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLethalhardcore.srs) | 同左 | 0 |
| liberapay · PfLiberapay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLiberapay.srs) | 同左 | 0 |
| librewolf · PfLibrewolf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLibrewolf.srs) | 同左 | 0 |
| lihkg · PfLihkg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLihkg.srs) | 同左 | 0 |
| linguee · PfLinguee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLinguee.srs) | 同左 | 0 |
| linuxdo · PfLinuxdo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLinuxdo.srs) | 同左 | 0 |
| lisiku · PfLisiku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLisiku.srs) | 同左 | 0 |
| livejournal · PfLivejournal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLivejournal.srs) | 同左 | 0 |
| liveperson · PfLiveperson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLiveperson.srs) | 同左 | 0 |
| localbitcoins · PfLocalbitcoins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLocalbitcoins.srs) | 同左 | 0 |
| londonreal · PfLondonreal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLondonreal.srs) | 同左 | 0 |
| ltn · PfLtn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLtn.srs) | 同左 | 0 |
| manhuagui · PfManhuagui | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfManhuagui.srs) | 同左 | 0 |
| manoto · PfManoto | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfManoto.srs) | 同左 | 0 |
| manus · PfManus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfManus.srs) | 同左 | 0 |
| mapbox · PfMapbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMapbox.srs) | 同左 | 0 |
| mediascope-ru · PfMediascopeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMediascopeRu.srs) | 同左 | 0 |
| medium · PfMedium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMedium.srs) | 同左 | 0 |
| meduza · PfMeduza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMeduza.srs) | 同左 | 0 |
| mobile01 · PfMobile01 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMobile01.srs) | 同左 | 0 |
| mongodb · PfMongodb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMongodb.srs) | 同左 | 0 |
| morisawa · PfMorisawa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMorisawa.srs) | 同左 | 0 |
| mosmetro · PfMosmetro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMosmetro.srs) | 同左 | 0 |
| moxing · PfMoxing | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMoxing.srs) | 同左 | 0 |
| msi · PfMsi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMsi.srs) | 同左 | 0 |
| mubi · PfMubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMubi.srs) | 同左 | 0 |
| musixmatch · PfMusixmatch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMusixmatch.srs) | 同左 | 0 |
| mydirtyhobby · PfMydirtyhobby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMydirtyhobby.srs) | 同左 | 0 |
| myfonts · PfMyfonts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMyfonts.srs) | 同左 | 0 |
| myoffice-ru · PfMyofficeRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMyofficeRu.srs) | 同左 | 0 |
| myradio · PfMyradio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMyradio.srs) | 同左 | 0 |
| neowin · PfNeowin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNeowin.srs) | 同左 | 0 |
| newegg · PfNewegg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNewegg.srs) | 同左 | 0 |
| newgrounds · PfNewgrounds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNewgrounds.srs) | 同左 | 0 |
| nexo · PfNexo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNexo.srs) | 同左 | 0 |
| nexusmods · PfNexusmods | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNexusmods.srs) | 同左 | 0 |
| nginx · PfNginx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNginx.srs) | 同左 | 0 |
| nikkan-gendai · PfNikkanGendai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNikkanGendai.srs) | 同左 | 0 |
| nist · PfNist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNist.srs) | 同左 | 0 |
| nordstrom · PfNordstrom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNordstrom.srs) | 同左 | 0 |
| nordvpn · PfNordvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNordvpn.srs) | 同左 | 0 |
| nutaku · PfNutaku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNutaku.srs) | 同左 | 0 |
| nyaa · PfNyaa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNyaa.srs) | 同左 | 0 |
| okaapps · PfOkaapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOkaapps.srs) | 同左 | 0 |
| op · PfOp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOp.srs) | 同左 | 0 |
| openrec · PfOpenrec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenrec.srs) | 同左 | 0 |
| openweather · PfOpenweather | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenweather.srs) | 同左 | 0 |
| openwrt · PfOpenwrt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenwrt.srs) | 同左 | 0 |
| organicmaps · PfOrganicmaps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOrganicmaps.srs) | 同左 | 0 |
| oskelly · PfOskelly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOskelly.srs) | 同左 | 0 |
| pagecdn · PfPagecdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPagecdn.srs) | 同左 | 0 |
| pandanet · PfPandanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPandanet.srs) | 同左 | 0 |
| paofuyun · PfPaofuyun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPaofuyun.srs) | 同左 | 0 |
| pawchive · PfPawchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPawchive.srs) | 同左 | 0 |
| osu · PfOsu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOsu.srs) | 同左 | 0 |
| peppy · PfPeppy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPeppy.srs) | 同左 | 0 |
| pinggy · PfPinggy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPinggy.srs) | 同左 | 0 |
| pingsx · PfPingsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPingsx.srs) | 同左 | 0 |
| pinkcore · PfPinkcore | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPinkcore.srs) | 同左 | 0 |
| playcover · PfPlaycover | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPlaycover.srs) | 同左 | 0 |
| plutotv · PfPlutotv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPlutotv.srs) | 同左 | 0 |
| pocketcasts · PfPocketcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPocketcasts.srs) | 同左 | 0 |
| poe · PfPoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPoe.srs) | 同左 | 0 |
| polocloud · PfPolocloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPolocloud.srs) | 同左 | 0 |
| polymer · PfPolymer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPolymer.srs) | 同左 | 0 |
| pornpros · PfPornpros | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPornpros.srs) | 同左 | 0 |
| postimages · PfPostimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPostimages.srs) | 同左 | 0 |
| projectsekai · PfProjectsekai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfProjectsekai.srs) | 同左 | 0 |
| proquest · PfProquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfProquest.srs) | 同左 | 0 |
| pubmatic · PfPubmatic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPubmatic.srs) | 同左 | 0 |
| qt · PfQt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQt.srs) | 同左 | 0 |
| reabble · PfReabble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfReabble.srs) | 同左 | 0 |
| realitykings · PfRealitykings | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRealitykings.srs) | 同左 | 0 |
| realtype · PfRealtype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRealtype.srs) | 同左 | 0 |
| rebrandly · PfRebrandly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRebrandly.srs) | 同左 | 0 |
| redhat · PfRedhat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRedhat.srs) | 同左 | 0 |
| redis · PfRedis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRedis.srs) | 同左 | 0 |
| rthk · PfRthk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRthk.srs) | 同左 | 0 |
| ruby · PfRuby | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRuby.srs) | 同左 | 0 |
| ruleoflaw · PfRuleoflaw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRuleoflaw.srs) | 同左 | 0 |
| rumble · PfRumble | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRumble.srs) | 同左 | 0 |
| ruten · PfRuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRuten.srs) | 同左 | 0 |
| safepal · PfSafepal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSafepal.srs) | 同左 | 0 |
| scala · PfScala | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfScala.srs) | 同左 | 0 |
| sciencedirect · PfSciencedirect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSciencedirect.srs) | 同左 | 0 |
| scmp · PfScmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfScmp.srs) | 同左 | 0 |
| sehuatang · PfSehuatang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSehuatang.srs) | 同左 | 0 |
| servicepipe · PfServicepipe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfServicepipe.srs) | 同左 | 0 |
| setn · PfSetn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSetn.srs) | 同左 | 0 |
| shadowsockscom · PfShadowsockscom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfShadowsockscom.srs) | 同左 | 0 |
| shireyishunjian · PfShireyishunjian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfShireyishunjian.srs) | 同左 | 0 |
| showtimeanytime · PfShowtimeanytime | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfShowtimeanytime.srs) | 同左 | 0 |
| skyeng · PfSkyeng | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSkyeng.srs) | 同左 | 0 |
| smtiaojiaoshi · PfSmtiaojiaoshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSmtiaojiaoshi.srs) | 同左 | 0 |
| snapcraft · PfSnapcraft | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSnapcraft.srs) | 同左 | 0 |
| softether · PfSoftether | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSoftether.srs) | 同左 | 0 |
| sokolov · PfSokolov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSokolov.srs) | 同左 | 0 |
| sourcehut · PfSourcehut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSourcehut.srs) | 同左 | 0 |
| soyjakparty · PfSoyjakparty | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSoyjakparty.srs) | 同左 | 0 |
| spaceship · PfSpaceship | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpaceship.srs) | 同左 | 0 |
| spacex · PfSpacex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpacex.srs) | 同左 | 0 |
| spiceworks · PfSpiceworks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpiceworks.srs) | 同左 | 0 |
| squirrelvpn · PfSquirrelvpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSquirrelvpn.srs) | 同左 | 0 |
| sslcom · PfSslcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSslcom.srs) | 同左 | 0 |
| st · PfSt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSt.srs) | 同左 | 0 |
| stackpath · PfStackpath | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStackpath.srs) | 同左 | 0 |
| startpage · PfStartpage | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStartpage.srs) | 同左 | 0 |
| streamable · PfStreamable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStreamable.srs) | 同左 | 0 |
| subscene · PfSubscene | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSubscene.srs) | 同左 | 0 |
| suno · PfSuno | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSuno.srs) | 同左 | 0 |
| surflite · PfSurflite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSurflite.srs) | 同左 | 0 |
| suruga-ya · PfSurugaYa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSurugaYa.srs) | 同左 | 0 |
| symantec · PfSymantec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSymantec.srs) | 同左 | 0 |
| techpowerup · PfTechpowerup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTechpowerup.srs) | 同左 | 0 |
| ted · PfTed | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTed.srs) | 同左 | 0 |
| theinitium · PfTheinitium | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTheinitium.srs) | 同左 | 0 |
| Threads · PfThreads | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfThreads.srs) | 同左 | 0 |
| tokyo-sports · PfTokyoSports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTokyoSports.srs) | 同左 | 0 |
| translatewiki · PfTranslatewiki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTranslatewiki.srs) | 同左 | 0 |
| trello · PfTrello | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTrello.srs) | 同左 | 0 |
| tube8 · PfTube8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTube8.srs) | 同左 | 0 |
| typekit · PfTypekit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTypekit.srs) | 同左 | 0 |
| udemy · PfUdemy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUdemy.srs) | 同左 | 0 |
| usersdrive · PfUsersdrive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUsersdrive.srs) | 同左 | 0 |
| v8 · PfV8 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfV8.srs) | 同左 | 0 |
| volmoe · PfVolmoe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVolmoe.srs) | 同左 | 0 |
| wallhaven · PfWallhaven | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWallhaven.srs) | 同左 | 0 |
| watchout · PfWatchout | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWatchout.srs) | 同左 | 0 |
| whoosh · PfWhoosh | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWhoosh.srs) | 同左 | 0 |
| wikidot · PfWikidot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWikidot.srs) | 同左 | 0 |
| wise · PfWise | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWise.srs) | 同左 | 0 |
| wwe · PfWwe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWwe.srs) | 同左 | 0 |
| wynd · PfWynd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWynd.srs) | 同左 | 0 |
| yadro · PfYadro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYadro.srs) | 同左 | 0 |
| ycombinator · PfYcombinator | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYcombinator.srs) | 同左 | 0 |
| youjizz · PfYoujizz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYoujizz.srs) | 同左 | 0 |
| z3x-team · PfZ3xTeam | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZ3xTeam.srs) | 同左 | 0 |
| zeplin · PfZeplin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZeplin.srs) | 同左 | 0 |
| 4chan · Pf4chan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf4chan.srs) | 同左 | 0 |
| 5ch · Pf5ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf5ch.srs) | 同左 | 0 |
| acer · PfAcer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAcer.srs) | 同左 | 0 |
| addthis · PfAddthis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAddthis.srs) | 同左 | 0 |
| aerogard · PfAerogard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAerogard.srs) | 同左 | 0 |
| amazontrust · PfAmazontrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAmazontrust.srs) | 同左 | 0 |
| aparat · PfAparat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAparat.srs) | 同左 | 0 |
| asobo · PfAsobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAsobo.srs) | 同左 | 0 |
| aviasales · PfAviasales | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAviasales.srs) | 同左 | 0 |
| avmoo · PfAvmoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAvmoo.srs) | 同左 | 0 |
| bamtech · PfBamtech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBamtech.srs) | 同左 | 0 |
| bangumi · PfBangumi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBangumi.srs) | 同左 | 0 |
| bestchange · PfBestchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBestchange.srs) | 同左 | 0 |
| bitly · PfBitly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBitly.srs) | 同左 | 0 |
| bitsquare · PfBitsquare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBitsquare.srs) | 同左 | 0 |
| blender · PfBlender | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBlender.srs) | 同左 | 0 |
| bluearchive · PfBluearchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBluearchive.srs) | 同左 | 0 |
| bluesky · PfBluesky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBluesky.srs) | 同左 | 0 |
| booking · PfBooking | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBooking.srs) | 同左 | 0 |
| cavporn · PfCavporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCavporn.srs) | 同左 | 0 |
| cdek · PfCdek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCdek.srs) | 同左 | 0 |
| certum · PfCertum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCertum.srs) | 同左 | 0 |
| ck101 · PfCk101 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCk101.srs) | 同左 | 0 |
| clearasil · PfClearasil | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfClearasil.srs) | 同左 | 0 |
| clearbit · PfClearbit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfClearbit.srs) | 同左 | 0 |
| clips4sale · PfClips4sale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfClips4sale.srs) | 同左 | 0 |
| clubhouse · PfClubhouse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfClubhouse.srs) | 同左 | 0 |
| cnbc · PfCnbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCnbc.srs) | 同左 | 0 |
| cnbeta · PfCnbeta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCnbeta.srs) | 同左 | 0 |
| coinone · PfCoinone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCoinone.srs) | 同左 | 0 |
| coomer · PfCoomer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCoomer.srs) | 同左 | 0 |
| costco · PfCostco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCostco.srs) | 同左 | 0 |
| dailymotion · PfDailymotion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDailymotion.srs) | 同左 | 0 |
| dart · PfDart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDart.srs) | 同左 | 0 |
| debian · PfDebian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDebian.srs) | 同左 | 0 |
| deviantart · PfDeviantart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDeviantart.srs) | 同左 | 0 |
| discourse · PfDiscourse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDiscourse.srs) | 同左 | 0 |
| discoveryplus · PfDiscoveryplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDiscoveryplus.srs) | 同左 | 0 |
| divar · PfDivar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDivar.srs) | 同左 | 0 |
| dmm-porn · PfDmmPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDmmPorn.srs) | 同左 | 0 |
| dslreports · PfDslreports | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDslreports.srs) | 同左 | 0 |
| dsn-host · PfDsnHost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDsnHost.srs) | 同左 | 0 |
| eduhk · PfEduhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEduhk.srs) | 同左 | 0 |
| elevenlabs · PfElevenlabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfElevenlabs.srs) | 同左 | 0 |
| embedly · PfEmbedly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEmbedly.srs) | 同左 | 0 |
| escapefromtarkov · PfEscapefromtarkov | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEscapefromtarkov.srs) | 同左 | 0 |
| esri · PfEsri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEsri.srs) | 同左 | 0 |
| faceit · PfFaceit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFaceit.srs) | 同左 | 0 |
| fflogs · PfFflogs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFflogs.srs) | 同左 | 0 |
| fibank · PfFibank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFibank.srs) | 同左 | 0 |
| flutter · PfFlutter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFlutter.srs) | 同左 | 0 |
| flyio · PfFlyio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFlyio.srs) | 同左 | 0 |
| formula1 · PfFormula1 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFormula1.srs) | 同左 | 0 |
| ftv · PfFtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFtv.srs) | 同左 | 0 |
| funpay · PfFunpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFunpay.srs) | 同左 | 0 |
| gamesplanet · PfGamesplanet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGamesplanet.srs) | 同左 | 0 |
| haskell · PfHaskell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHaskell.srs) | 同左 | 0 |
| hcaptcha · PfHcaptcha | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHcaptcha.srs) | 同左 | 0 |
| hkbu · PfHkbu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkbu.srs) | 同左 | 0 |
| hkedcity · PfHkedcity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkedcity.srs) | 同左 | 0 |
| Hugging Face · PfHuggingface | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHuggingface.srs) | 同左 | 0 |
| icloudprivaterelay · PfIcloudprivaterelay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIcloudprivaterelay.srs) | 同左 | 0 |
| ideco-ru · PfIdecoRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIdecoRu.srs) | 同左 | 0 |
| identrust · PfIdentrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIdentrust.srs) | 同左 | 0 |
| imagecurl · PfImagecurl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImagecurl.srs) | 同左 | 0 |
| imgbb · PfImgbb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImgbb.srs) | 同左 | 0 |
| imgur · PfImgur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImgur.srs) | 同左 | 0 |
| infowars · PfInfowars | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfInfowars.srs) | 同左 | 0 |
| inshot · PfInshot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfInshot.srs) | 同左 | 0 |
| internet-archive · PfInternetArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfInternetArchive.srs) | 同左 | 0 |
| jable · PfJable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJable.srs) | 同左 | 0 |
| java · PfJava | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJava.srs) | 同左 | 0 |
| javbus · PfJavbus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJavbus.srs) | 同左 | 0 |
| jetbrains-ai · PfJetbrainsAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJetbrainsAi.srs) | 同左 | 0 |
| jquery · PfJquery | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJquery.srs) | 同左 | 0 |
| jsdelivr · PfJsdelivr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJsdelivr.srs) | 同左 | 0 |
| justav · PfJustav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJustav.srs) | 同左 | 0 |
| kemono · PfKemono | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKemono.srs) | 同左 | 0 |
| kktv · PfKktv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKktv.srs) | 同左 | 0 |
| lastpass · PfLastpass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLastpass.srs) | 同左 | 0 |
| letsencrypt · PfLetsencrypt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLetsencrypt.srs) | 同左 | 0 |
| lighter · PfLighter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLighter.srs) | 同左 | 0 |
| localizejs · PfLocalizejs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLocalizejs.srs) | 同左 | 0 |
| louisvuitton · PfLouisvuitton | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLouisvuitton.srs) | 同左 | 0 |
| mixi · PfMixi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMixi.srs) | 同左 | 0 |
| mvideo · PfMvideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMvideo.srs) | 同左 | 0 |
| n26 · PfN26 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfN26.srs) | 同左 | 0 |
| n3ro · PfN3ro | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfN3ro.srs) | 同左 | 0 |
| netflav · PfNetflav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNetflav.srs) | 同左 | 0 |
| nexitally · PfNexitally | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNexitally.srs) | 同左 | 0 |
| nicegram · PfNicegram | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNicegram.srs) | 同左 | 0 |
| npmjs · PfNpmjs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNpmjs.srs) | 同左 | 0 |
| nypost · PfNypost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNypost.srs) | 同左 | 0 |
| ogury · PfOgury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOgury.srs) | 同左 | 0 |
| playboy · PfPlayboy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPlayboy.srs) | 同左 | 0 |
| positive-technologies · PfPositiveTechnologies | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPositiveTechnologies.srs) | 同左 | 0 |
| ptt · PfPtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPtt.srs) | 同左 | 0 |
| pugpig · PfPugpig | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPugpig.srs) | 同左 | 0 |
| quip · PfQuip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQuip.srs) | 同左 | 0 |
| radiko · PfRadiko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRadiko.srs) | 同左 | 0 |
| scaleflex · PfScaleflex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfScaleflex.srs) | 同左 | 0 |
| scenesource · PfScenesource | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfScenesource.srs) | 同左 | 0 |
| scp · PfScp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfScp.srs) | 同左 | 0 |
| secom · PfSecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSecom.srs) | 同左 | 0 |
| slideshare · PfSlideshare | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSlideshare.srs) | 同左 | 0 |
| soundcloud · PfSoundcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSoundcloud.srs) | 同左 | 0 |
| spankbang · PfSpankbang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpankbang.srs) | 同左 | 0 |
| ssrcloud · PfSsrcloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSsrcloud.srs) | 同左 | 0 |
| steaminventoryhelper · PfSteaminventoryhelper | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteaminventoryhelper.srs) | 同左 | 0 |
| straitsx · PfStraitsx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStraitsx.srs) | 同左 | 0 |
| strikingly · PfStrikingly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStrikingly.srs) | 同左 | 0 |
| swag · PfSwag | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSwag.srs) | 同左 | 0 |
| t2-ru · PfT2Ru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfT2Ru.srs) | 同左 | 0 |
| tailscale · PfTailscale | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTailscale.srs) | 同左 | 0 |
| target · PfTarget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTarget.srs) | 同左 | 0 |
| teamspeak · PfTeamspeak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTeamspeak.srs) | 同左 | 0 |
| telekom · PfTelekom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTelekom.srs) | 同左 | 0 |
| termux · PfTermux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTermux.srs) | 同左 | 0 |
| thetype · PfThetype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfThetype.srs) | 同左 | 0 |
| tidal · PfTidal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTidal.srs) | 同左 | 0 |
| tokyo-toshokan · PfTokyoToshokan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTokyoToshokan.srs) | 同左 | 0 |
| tonec · PfTonec | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTonec.srs) | 同左 | 0 |
| tor · PfTor | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTor.srs) | 同左 | 0 |
| trackernetwork · PfTrackernetwork | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTrackernetwork.srs) | 同左 | 0 |
| truyen-hentai · PfTruyenHentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTruyenHentai.srs) | 同左 | 0 |
| twilio · PfTwilio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTwilio.srs) | 同左 | 0 |
| uber · PfUber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUber.srs) | 同左 | 0 |
| v2ex · PfV2ex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfV2ex.srs) | 同左 | 0 |
| v2ray · PfV2ray | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfV2ray.srs) | 同左 | 0 |
| vpngate · PfVpngate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVpngate.srs) | 同左 | 0 |
| vrcdn · PfVrcdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVrcdn.srs) | 同左 | 0 |
| vrchat · PfVrchat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVrchat.srs) | 同左 | 0 |
| winline · PfWinline | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWinline.srs) | 同左 | 0 |
| wistia · PfWistia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWistia.srs) | 同左 | 0 |
| youmind · PfYoumind | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYoumind.srs) | 同左 | 0 |
| zaobao · PfZaobao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZaobao.srs) | 同左 | 0 |
| Zoom · PfZoom | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZoom.srs) | 同左 | 0 |
| zynga · PfZynga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZynga.srs) | 同左 | 0 |
| 2ch · Pf2ch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf2ch.srs) | 同左 | 0 |
| 54647 · Pf54647 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf54647.srs) | 同左 | 0 |
| abc · PfAbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAbc.srs) | 同左 | 0 |
| adjust · PfAdjust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdjust.srs) | 同左 | 0 |
| anaconda · PfAnaconda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAnaconda.srs) | 同左 | 0 |
| Android · PfAndroid | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAndroid.srs) | 同左 | 0 |
| apple-podcasts · PfApplePodcasts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfApplePodcasts.srs) | 同左 | 0 |
| archiveofourown · PfArchiveofourown | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfArchiveofourown.srs) | 同左 | 0 |
| arphic · PfArphic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfArphic.srs) | 同左 | 0 |
| asus · PfAsus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAsus.srs) | 同左 | 0 |
| barrons · PfBarrons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBarrons.srs) | 同左 | 0 |
| bilibili2 · PfBilibili2 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBilibili2.srs) | 同左 | 0 |
| boboporn · PfBoboporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBoboporn.srs) | 同左 | 0 |
| bttzyw · PfBttzyw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBttzyw.srs) | 同左 | 0 |
| cityu-hk · PfCityuHk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCityuHk.srs) | 同左 | 0 |
| cloudcone · PfCloudcone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCloudcone.srs) | 同左 | 0 |
| collabora · PfCollabora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCollabora.srs) | 同左 | 0 |
| comfy · PfComfy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfComfy.srs) | 同左 | 0 |
| coursera · PfCoursera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCoursera.srs) | 同左 | 0 |
| creativecommons · PfCreativecommons | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCreativecommons.srs) | 同左 | 0 |
| dcard · PfDcard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDcard.srs) | 同左 | 0 |
| disqus · PfDisqus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDisqus.srs) | 同左 | 0 |
| dlercloud · PfDlercloud | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDlercloud.srs) | 同左 | 0 |
| dowjones · PfDowjones | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDowjones.srs) | 同左 | 0 |
| dzen · PfDzen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDzen.srs) | 同左 | 0 |
| economist · PfEconomist | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEconomist.srs) | 同左 | 0 |
| embark · PfEmbark | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEmbark.srs) | 同左 | 0 |
| emojipedia · PfEmojipedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEmojipedia.srs) | 同左 | 0 |
| envato · PfEnvato | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEnvato.srs) | 同左 | 0 |
| ethereum · PfEthereum | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEthereum.srs) | 同左 | 0 |
| f-droid · PfFDroid | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFDroid.srs) | 同左 | 0 |
| fonbet · PfFonbet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFonbet.srs) | 同左 | 0 |
| fontshop · PfFontshop | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFontshop.srs) | 同左 | 0 |
| gimy · PfGimy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGimy.srs) | 同左 | 0 |
| hentaivn · PfHentaivn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHentaivn.srs) | 同左 | 0 |
| hku · PfHku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHku.srs) | 同左 | 0 |
| hkust · PfHkust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkust.srs) | 同左 | 0 |
| imperialcollege · PfImperialcollege | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImperialcollege.srs) | 同左 | 0 |
| intercom · PfIntercom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIntercom.srs) | 同左 | 0 |
| japonx · PfJaponx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJaponx.srs) | 同左 | 0 |
| jfrog · PfJfrog | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJfrog.srs) | 同左 | 0 |
| justmysocks · PfJustmysocks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJustmysocks.srs) | 同左 | 0 |
| kaggle · PfKaggle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKaggle.srs) | 同左 | 0 |
| lastfm · PfLastfm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLastfm.srs) | 同左 | 0 |
| ligastavok · PfLigastavok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLigastavok.srs) | 同左 | 0 |
| madshi · PfMadshi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMadshi.srs) | 同左 | 0 |
| magnit · PfMagnit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMagnit.srs) | 同左 | 0 |
| mailcom · PfMailcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMailcom.srs) | 同左 | 0 |
| matters · PfMatters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMatters.srs) | 同左 | 0 |
| Messenger · PfMessenger | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMessenger.srs) | 同左 | 0 |
| mikrotik · PfMikrotik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMikrotik.srs) | 同左 | 0 |
| mit · PfMit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMit.srs) | 同左 | 0 |
| momo · PfMomo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMomo.srs) | 同左 | 0 |
| nationalgeographic · PfNationalgeographic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNationalgeographic.srs) | 同左 | 0 |
| newsmax · PfNewsmax | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNewsmax.srs) | 同左 | 0 |
| nhk · PfNhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNhk.srs) | 同左 | 0 |
| nic-ru · PfNicRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNicRu.srs) | 同左 | 0 |
| nudevista · PfNudevista | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNudevista.srs) | 同左 | 0 |
| okko · PfOkko | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOkko.srs) | 同左 | 0 |
| onekey · PfOnekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOnekey.srs) | 同左 | 0 |
| opensourceinsights · PfOpensourceinsights | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpensourceinsights.srs) | 同左 | 0 |
| openspeedtest · PfOpenspeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenspeedtest.srs) | 同左 | 0 |
| patreon · PfPatreon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPatreon.srs) | 同左 | 0 |
| piratebay · PfPiratebay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPiratebay.srs) | 同左 | 0 |
| plex · PfPlex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPlex.srs) | 同左 | 0 |
| projectmoon · PfProjectmoon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfProjectmoon.srs) | 同左 | 0 |
| projectpoi · PfProjectpoi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfProjectpoi.srs) | 同左 | 0 |
| pubg · PfPubg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPubg.srs) | 同左 | 0 |
| purikonejp · PfPurikonejp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPurikonejp.srs) | 同左 | 0 |
| qwant · PfQwant | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQwant.srs) | 同左 | 0 |
| readthedocs · PfReadthedocs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfReadthedocs.srs) | 同左 | 0 |
| regru · PfRegru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRegru.srs) | 同左 | 0 |
| reuters · PfReuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfReuters.srs) | 同左 | 0 |
| rust · PfRust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRust.srs) | 同左 | 0 |
| rutube · PfRutube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRutube.srs) | 同左 | 0 |
| segment · PfSegment | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSegment.srs) | 同左 | 0 |
| sentry · PfSentry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSentry.srs) | 同左 | 0 |
| snk · PfSnk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSnk.srs) | 同左 | 0 |
| sourceforge · PfSourceforge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSourceforge.srs) | 同左 | 0 |
| standardchartered · PfStandardchartered | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStandardchartered.srs) | 同左 | 0 |
| supersonic · PfSupersonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSupersonic.srs) | 同左 | 0 |
| swift · PfSwift | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSwift.srs) | 同左 | 0 |
| taylorfrancis · PfTaylorfrancis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTaylorfrancis.srs) | 同左 | 0 |
| tex · PfTex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTex.srs) | 同左 | 0 |
| tmdb · PfTmdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTmdb.srs) | 同左 | 0 |
| tubi · PfTubi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTubi.srs) | 同左 | 0 |
| ubuntu · PfUbuntu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUbuntu.srs) | 同左 | 0 |
| udn · PfUdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUdn.srs) | 同左 | 0 |
| unext · PfUnext | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUnext.srs) | 同左 | 0 |
| uoliv · PfUoliv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUoliv.srs) | 同左 | 0 |
| webflow · PfWebflow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWebflow.srs) | 同左 | 0 |
| windsurf · PfWindsurf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWindsurf.srs) | 同左 | 0 |
| wisekey · PfWisekey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWisekey.srs) | 同左 | 0 |
| xda · PfXda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXda.srs) | 同左 | 0 |
| zb · PfZb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZb.srs) | 同左 | 0 |
| amc · PfAmc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAmc.srs) | 同左 | 0 |
| apple-intelligence · PfAppleIntelligence | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAppleIntelligence.srs) | 同左 | 0 |
| attwatchtv · PfAttwatchtv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAttwatchtv.srs) | 同左 | 0 |
| autoru · PfAutoru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAutoru.srs) | 同左 | 0 |
| avito · PfAvito | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAvito.srs) | 同左 | 0 |
| awempire · PfAwempire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAwempire.srs) | 同左 | 0 |
| bahamut · PfBahamut | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBahamut.srs) | 同左 | 0 |
| bitwarden · PfBitwarden | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBitwarden.srs) | 同左 | 0 |
| bongacams · PfBongacams | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBongacams.srs) | 同左 | 0 |
| borneoschematics · PfBorneoschematics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBorneoschematics.srs) | 同左 | 0 |
| boylove · PfBoylove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBoylove.srs) | 同左 | 0 |
| brazzers · PfBrazzers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBrazzers.srs) | 同左 | 0 |
| buypass · PfBuypass | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBuypass.srs) | 同左 | 0 |
| cabletv · PfCabletv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCabletv.srs) | 同左 | 0 |
| chatwhores · PfChatwhores | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfChatwhores.srs) | 同左 | 0 |
| clarivate · PfClarivate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfClarivate.srs) | 同左 | 0 |
| cnet · PfCnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCnet.srs) | 同左 | 0 |
| corel · PfCorel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCorel.srs) | 同左 | 0 |
| Cursor · PfCursor | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCursor.srs) | 同左 | 0 |
| duolingo · PfDuolingo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDuolingo.srs) | 同左 | 0 |
| dyna · PfDyna | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDyna.srs) | 同左 | 0 |
| fansta · PfFansta | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFansta.srs) | 同左 | 0 |
| flickr · PfFlickr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFlickr.srs) | 同左 | 0 |
| forza · PfForza | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfForza.srs) | 同左 | 0 |
| framer · PfFramer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFramer.srs) | 同左 | 0 |
| gannett · PfGannett | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGannett.srs) | 同左 | 0 |
| GitLab · PfGitlab | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGitlab.srs) | 同左 | 0 |
| godaddy · PfGodaddy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGodaddy.srs) | 同左 | 0 |
| hinet-eca · PfHinetEca | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHinetEca.srs) | 同左 | 0 |
| imdb · PfImdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfImdb.srs) | 同左 | 0 |
| javdb · PfJavdb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJavdb.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfJavdb.srs) | 0 |
| jkf · PfJkf | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJkf.srs) | 同左 | 0 |
| kinopoisk · PfKinopoisk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKinopoisk.srs) | 同左 | 0 |
| kkbox · PfKkbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKkbox.srs) | 同左 | 0 |
| kodik · PfKodik | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKodik.srs) | 同左 | 0 |
| launchpad · PfLaunchpad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLaunchpad.srs) | 同左 | 0 |
| metart · PfMetart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMetart.srs) | 同左 | 0 |
| mxroute · PfMxroute | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMxroute.srs) | 同左 | 0 |
| netcraze · PfNetcraze | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNetcraze.srs) | 同左 | 0 |
| oan · PfOan | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOan.srs) | 同左 | 0 |
| openx · PfOpenx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenx.srs) | 同左 | 0 |
| panasonic · PfPanasonic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPanasonic.srs) | 同左 | 0 |
| perl · PfPerl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPerl.srs) | 同左 | 0 |
| Perplexity · PfPerplexity | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPerplexity.srs) | 同左 | 0 |
| PlayStation · PfPlaystation | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPlaystation.srs) | 同左 | 0 |
| polyu · PfPolyu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPolyu.srs) | 同左 | 0 |
| redotpay · PfRedotpay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRedotpay.srs) | 同左 | 0 |
| redtube · PfRedtube | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRedtube.srs) | 同左 | 0 |
| remnawave · PfRemnawave | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRemnawave.srs) | 同左 | 0 |
| sling · PfSling | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSling.srs) | 同左 | 0 |
| springer · PfSpringer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpringer.srs) | 同左 | 0 |
| symantec-pki · PfSymantecPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSymantecPki.srs) | 同左 | 0 |
| teamviewer · PfTeamviewer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTeamviewer.srs) | 同左 | 0 |
| tver · PfTver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTver.srs) | 同左 | 0 |
| wink · PfWink | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWink.srs) | 同左 | 0 |
| xAI · Grok · PfXai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXai.srs) | 同左 | 0 |
| xnxx · PfXnxx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXnxx.srs) | 同左 | 0 |
| xvideos · PfXvideos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXvideos.srs) | 同左 | 0 |
| zhimeishe · PfZhimeishe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZhimeishe.srs) | 同左 | 0 |
| 2kgames · Pf2kgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf2kgames.srs) | 同左 | 0 |
| amd · PfAmd | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAmd.srs) | 同左 | 0 |
| amp · PfAmp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAmp.srs) | 同左 | 0 |
| apkpure · PfApkpure | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfApkpure.srs) | 同左 | 0 |
| archlinux · PfArchlinux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfArchlinux.srs) | 同左 | 0 |
| bethesda · PfBethesda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBethesda.srs) | 同左 | 0 |
| braveux · PfBraveux | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBraveux.srs) | 同左 | 0 |
| cambridge · PfCambridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCambridge.srs) | 同左 | 0 |
| canva · PfCanva | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCanva.srs) | 同左 | 0 |
| cygames · PfCygames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCygames.srs) | 同左 | 0 |
| digitalocean · PfDigitalocean | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDigitalocean.srs) | 同左 | 0 |
| Docker · PfDocker | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDocker.srs) | 同左 | 0 |
| fedora · PfFedora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFedora.srs) | 同左 | 0 |
| ficbook · PfFicbook | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFicbook.srs) | 同左 | 0 |
| gemfury · PfGemfury | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGemfury.srs) | 同左 | 0 |
| hentaichen · PfHentaichen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHentaichen.srs) | 同左 | 0 |
| hinet · PfHinet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHinet.srs) | 同左 | 0 |
| hkbn · PfHkbn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkbn.srs) | 同左 | 0 |
| hotstar · PfHotstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHotstar.srs) | 同左 | 0 |
| icable · PfIcable | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIcable.srs) | 同左 | 0 |
| jwplayer · PfJwplayer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJwplayer.srs) | 同左 | 0 |
| lumion · PfLumion | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLumion.srs) | 同左 | 0 |
| meadjohnson · PfMeadjohnson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMeadjohnson.srs) | 同左 | 0 |
| microsoft-pki · PfMicrosoftPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMicrosoftPki.srs) | 同左 | 0 |
| mojang · PfMojang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMojang.srs) | 同左 | 0 |
| nexon · PfNexon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNexon.srs) | 同左 | 0 |
| nikke · PfNikke | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNikke.srs) | 同左 | 0 |
| nikkei · PfNikkei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNikkei.srs) | 同左 | 0 |
| now · PfNow | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNow.srs) | 同左 | 0 |
| oreilly · PfOreilly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOreilly.srs) | 同左 | 0 |
| picsee · PfPicsee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPicsee.srs) | 同左 | 0 |
| progress · PfProgress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfProgress.srs) | 同左 | 0 |
| python · PfPython | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPython.srs) | 同左 | 0 |
| quora · PfQuora | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQuora.srs) | 同左 | 0 |
| roku · PfRoku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRoku.srs) | 同左 | 0 |
| sci-hub · PfSciHub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSciHub.srs) | 同左 | 0 |
| sonemic · PfSonemic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSonemic.srs) | 同左 | 0 |
| starplus · PfStarplus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStarplus.srs) | 同左 | 0 |
| tilda · PfTilda | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTilda.srs) | 同左 | 0 |
| tutanota · PfTutanota | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTutanota.srs) | 同左 | 0 |
| viber · PfViber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfViber.srs) | 同左 | 0 |
| wbgames · PfWbgames | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWbgames.srs) | 同左 | 0 |
| yunlaopo · PfYunlaopo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYunlaopo.srs) | 同左 | 0 |
| zendesk · PfZendesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZendesk.srs) | 同左 | 0 |
| 6park · Pf6park | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf6park.srs) | 同左 | 0 |
| 9to5 · Pf9to5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf9to5.srs) | 同左 | 0 |
| aljazeera · PfAljazeera | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAljazeera.srs) | 同左 | 0 |
| archivetoday · PfArchivetoday | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfArchivetoday.srs) | 同左 | 0 |
| asahi · PfAsahi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAsahi.srs) | 同左 | 0 |
| avaxhome · PfAvaxhome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAvaxhome.srs) | 同左 | 0 |
| bandwagonhost · PfBandwagonhost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBandwagonhost.srs) | 同左 | 0 |
| cdprojekt · PfCdprojekt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCdprojekt.srs) | 同左 | 0 |
| cern · PfCern | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCern.srs) | 同左 | 0 |
| cian · PfCian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCian.srs) | 同左 | 0 |
| copymanga · PfCopymanga | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCopymanga.srs) | 同左 | 0 |
| embl · PfEmbl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEmbl.srs) | 同左 | 0 |
| familymart · PfFamilymart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFamilymart.srs) | 同左 | 0 |
| gigabyte · PfGigabyte | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGigabyte.srs) | 同左 | 0 |
| gismeteo · PfGismeteo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGismeteo.srs) | 同左 | 0 |
| GitHub Copilot · PfGithubCopilot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGithubCopilot.srs) | 同左 | 0 |
| gucci · PfGucci | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGucci.srs) | 同左 | 0 |
| kontur · PfKontur | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKontur.srs) | 同左 | 0 |
| mega · PfMega | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMega.srs) | 同左 | 0 |
| missav · PfMissav | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMissav.srs) | 同左 | 0 |
| movefree · PfMovefree | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMovefree.srs) | 同左 | 0 |
| nodeseek · PfNodeseek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNodeseek.srs) | 同左 | 0 |
| Notion · PfNotion | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNotion.srs) | 同左 | 0 |
| pikpak · PfPikpak | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPikpak.srs) | 同左 | 0 |
| rockstar · PfRockstar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRockstar.srs) | 同左 | 0 |
| skyperfect · PfSkyperfect | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSkyperfect.srs) | 同左 | 0 |
| terabox · PfTerabox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTerabox.srs) | 同左 | 0 |
| theporndude · PfTheporndude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTheporndude.srs) | 同左 | 0 |
| thesun · PfThesun | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfThesun.srs) | 同左 | 0 |
| viu · PfViu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfViu.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfViu.srs) | 0 |
| wholefoodsmarket · PfWholefoodsmarket | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWholefoodsmarket.srs) | 同左 | 0 |
| woolite · PfWoolite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWoolite.srs) | 同左 | 0 |
| annas-archive · PfAnnasArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAnnasArchive.srs) | 同左 | 0 |
| Apple TV+ · PfAppleTvplus | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAppleTvplus.srs) | 同左 | 0 |
| cuhk · PfCuhk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCuhk.srs) | 同左 | 0 |
| dazn · PfDazn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDazn.srs) | 同左 | 0 |
| ehentai · PfEhentai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEhentai.srs) | 同左 | 0 |
| farfetch · PfFarfetch | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFarfetch.srs) | 同左 | 0 |
| firefox · PfFirefox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFirefox.srs) | 同左 | 0 |
| gateio · PfGateio | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGateio.srs) | 同左 | 0 |
| GOG · PfGog | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGog.srs) | 同左 | 0 |
| golang · PfGolang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGolang.srs) | 同左 | 0 |
| hashicorp · PfHashicorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHashicorp.srs) | 同左 | 0 |
| headhunter · PfHeadhunter | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHeadhunter.srs) | 同左 | 0 |
| hooligapps · PfHooligapps | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHooligapps.srs) | 同左 | 0 |
| idg · PfIdg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIdg.srs) | 同左 | 0 |
| libgen · PfLibgen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLibgen.srs) | 同左 | 0 |
| limelight · PfLimelight | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLimelight.srs) | 同左 | 0 |
| meta-ai · PfMetaAi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMetaAi.srs) | 同左 | 0 |
| metabrainz · PfMetabrainz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMetabrainz.srs) | 同左 | 0 |
| mrbeast · PfMrbeast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMrbeast.srs) | 同左 | 0 |
| mucinex · PfMucinex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMucinex.srs) | 同左 | 0 |
| muji · PfMuji | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMuji.srs) | 同左 | 0 |
| qnap · PfQnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQnap.srs) | 同左 | 0 |
| sb · PfSb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSb.srs) | 同左 | 0 |
| shopify · PfShopify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfShopify.srs) | 同左 | 0 |
| signal · PfSignal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSignal.srs) | 同左 | 0 |
| soundofhope · PfSoundofhope | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSoundofhope.srs) | 同左 | 0 |
| stripe · PfStripe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStripe.srs) | 同左 | 0 |
| technogym · PfTechnogym | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTechnogym.srs) | 同左 | 0 |
| transtelecom · PfTranstelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTranstelecom.srs) | 同左 | 0 |
| youporn · PfYouporn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYouporn.srs) | 同左 | 0 |
| bohemia · PfBohemia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBohemia.srs) | 同左 | 0 |
| cnn · PfCnn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCnn.srs) | 同左 | 0 |
| comssone · PfComssone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfComssone.srs) | 同左 | 0 |
| eset · PfEset | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEset.srs) | 同左 | 0 |
| genotek-ru · PfGenotekRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGenotekRu.srs) | 同左 | 0 |
| itiger · PfItiger | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfItiger.srs) | 同左 | 0 |
| ixbt · PfIxbt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIxbt.srs) | 同左 | 0 |
| kyodonews · PfKyodonews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKyodonews.srs) | 同左 | 0 |
| lysol · PfLysol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLysol.srs) | 同左 | 0 |
| matrix · PfMatrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMatrix.srs) | 同左 | 0 |
| mdn · PfMdn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMdn.srs) | 同左 | 0 |
| nytimes · PfNytimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNytimes.srs) | 同左 | 0 |
| olevod · PfOlevod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOlevod.srs) | 同左 | 0 |
| openstreetmap · PfOpenstreetmap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenstreetmap.srs) | 同左 | 0 |
| origin · PfOrigin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOrigin.srs) | 同左 | 0 |
| pixnet · PfPixnet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPixnet.srs) | 同左 | 0 |
| pornhub · PfPornhub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPornhub.srs) | 同左 | 0 |
| protonmail · PfProtonmail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfProtonmail.srs) | 同左 | 0 |
| razer · PfRazer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRazer.srs) | 同左 | 0 |
| rutracker · PfRutracker | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRutracker.srs) | 同左 | 0 |
| schwab · PfSchwab | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSchwab.srs) | 同左 | 0 |
| snap · PfSnap | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSnap.srs) | 同左 | 0 |
| talkatone · PfTalkatone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTalkatone.srs) | 同左 | 0 |
| theguardian · PfTheguardian | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTheguardian.srs) | 同左 | 0 |
| thetimes · PfThetimes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfThetimes.srs) | 同左 | 0 |
| vilavpn · PfVilavpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVilavpn.srs) | 同左 | 0 |
| vixengroup · PfVixengroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVixengroup.srs) | 同左 | 0 |
| wix · PfWix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWix.srs) | 同左 | 0 |
| yostar · PfYostar | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYostar.srs) | 同左 | 0 |
| zeetv · PfZeetv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZeetv.srs) | 同左 | 0 |
| 1337x · Pf1337x | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf1337x.srs) | 同左 | 0 |
| dlsite · PfDlsite | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDlsite.srs) | 同左 | 0 |
| entrust · PfEntrust | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEntrust.srs) | 同左 | 0 |
| Google Play · PfGooglePlay | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGooglePlay.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfGooglePlay.srs) | 0 |
| huobi · PfHuobi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHuobi.srs) | 同左 | 0 |
| lg · PfLg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLg.srs) | 同左 | 0 |
| mainichi · PfMainichi | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMainichi.srs) | 同左 | 0 |
| marvel · PfMarvel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMarvel.srs) | 同左 | 0 |
| mudvod · PfMudvod | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMudvod.srs) | 同左 | 0 |
| netlify · PfNetlify | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNetlify.srs) | 同左 | 0 |
| niconico · PfNiconico | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNiconico.srs) | 同左 | 0 |
| okx · PfOkx | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOkx.srs) | 同左 | 0 |
| timeweb · PfTimeweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTimeweb.srs) | 同左 | 0 |
| walmart · PfWalmart | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWalmart.srs) | 同左 | 0 |
| Atlassian · PfAtlassian | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAtlassian.srs) | 同左 | 0 |
| bitrix · PfBitrix | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBitrix.srs) | 同左 | 0 |
| espn · PfEspn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEspn.srs) | 同左 | 0 |
| fluxer · PfFluxer | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFluxer.srs) | 同左 | 0 |
| litv · PfLitv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLitv.srs) | 同左 | 0 |
| mortein · PfMortein | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMortein.srs) | 同左 | 0 |
| ngrok · PfNgrok | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNgrok.srs) | 同左 | 0 |
| OneDrive · PfOnedrive | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOnedrive.srs) | 同左 | 0 |
| pixiv · PfPixiv | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPixiv.srs) | 同左 | 0 |
| roborock · PfRoborock | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRoborock.srs) | 同左 | 0 |
| Slack · PfSlack | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSlack.srs) | 同左 | 0 |
| tesla · PfTesla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTesla.srs) | 同左 | 0 |
| unity · PfUnity | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUnity.srs) | 同左 | 0 |
| vodafone · PfVodafone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVodafone.srs) | 同左 | 0 |
| WhatsApp · PfWhatsapp | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWhatsapp.srs) | 同左 | 0 |
| canonical · PfCanonical | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCanonical.srs) | 同左 | 0 |
| drweb · PfDrweb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDrweb.srs) | 同左 | 0 |
| fandom · PfFandom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFandom.srs) | 同左 | 0 |
| google-trust-services · PfGoogleTrustServices | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleTrustServices.srs) | 同左 | 0 |
| Google FCM · PfGooglefcm | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGooglefcm.srs) | 同左 | 0 |
| greatfire · PfGreatfire | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGreatfire.srs) | 同左 | 0 |
| heroku · PfHeroku | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHeroku.srs) | 同左 | 0 |
| LinkedIn · PfLinkedin | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLinkedin.srs) | 同左 | 0 |
| longbridge · PfLongbridge | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLongbridge.srs) | 同左 | 0 |
| manorama · PfManorama | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfManorama.srs) | 同左 | 0 |
| otpbank · PfOtpbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOtpbank.srs) | 同左 | 0 |
| overclockers-ru · PfOverclockersRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOverclockersRu.srs) | 同左 | 0 |
| pchome · PfPchome | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPchome.srs) | 同左 | 0 |
| squareup · PfSquareup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSquareup.srs) | 同左 | 0 |
| wargaming · PfWargaming | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWargaming.srs) | 同左 | 0 |
| wordpress · PfWordpress | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWordpress.srs) | 同左 | 0 |
| xtom · PfXtom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXtom.srs) | 同左 | 0 |
| erolabs · PfErolabs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfErolabs.srs) | 同左 | 0 |
| gaijin · PfGaijin | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGaijin.srs) | 同左 | 0 |
| google-registry · PfGoogleRegistry | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleRegistry.srs) | 同左 | 0 |
| hketgroup · PfHketgroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHketgroup.srs) | 同左 | 0 |
| hkt · PfHkt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHkt.srs) | 同左 | 0 |
| logitech · PfLogitech | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLogitech.srs) | 同左 | 0 |
| nixos · PfNixos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNixos.srs) | 同左 | 0 |
| openjsfoundation · PfOpenjsfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenjsfoundation.srs) | 同左 | 0 |
| picacg · PfPicacg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPicacg.srs) | 同左 | 0 |
| Reddit · PfReddit | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfReddit.srs) | 同左 | 0 |
| rostelecom · PfRostelecom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRostelecom.srs) | 同左 | 0 |
| sky · PfSky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSky.srs) | 同左 | 0 |
| ubiquiti · PfUbiquiti | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUbiquiti.srs) | 同左 | 0 |
| wsj · PfWsj | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWsj.srs) | 同左 | 0 |
| yomiuri · PfYomiuri | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYomiuri.srs) | 同左 | 0 |
| zoho · PfZoho | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZoho.srs) | 同左 | 0 |
| 2gis · Pf2gis | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf2gis.srs) | 同左 | 0 |
| 9news · Pf9news | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf9news.srs) | 同左 | 0 |
| beget · PfBeget | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBeget.srs) | 同左 | 0 |
| brightcove · PfBrightcove | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBrightcove.srs) | 同左 | 0 |
| elsevier · PfElsevier | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfElsevier.srs) | 同左 | 0 |
| ifast · PfIfast | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIfast.srs) | 同左 | 0 |
| monotype · PfMonotype | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMonotype.srs) | 同左 | 0 |
| sonypictures · PfSonypictures | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSonypictures.srs) | 同左 | 0 |
| tvb · PfTvb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTvb.srs) | 同左 | 0 |
| visualarts · PfVisualarts | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVisualarts.srs) | 同左 | 0 |
| wantmedia · PfWantmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWantmedia.srs) | 同左 | 0 |
| agilebits · PfAgilebits | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAgilebits.srs) | 同左 | 0 |
| hetzner · PfHetzner | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHetzner.srs) | 同左 | 0 |
| mts-ru · PfMtsRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMtsRu.srs) | 同左 | 0 |
| smartone · PfSmartone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSmartone.srs) | 同左 | 0 |
| verizon · PfVerizon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVerizon.srs) | 同左 | 0 |
| garena · PfGarena | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGarena.srs) | 同左 | 0 |
| grapheneos · PfGrapheneos | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGrapheneos.srs) | 同左 | 0 |
| hdrezka · PfHdrezka | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHdrezka.srs) | 同左 | 0 |
| hpe · PfHpe | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHpe.srs) | 同左 | 0 |
| insider · PfInsider | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfInsider.srs) | 同左 | 0 |
| kanzhongguo · PfKanzhongguo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKanzhongguo.srs) | 同左 | 0 |
| raiffeisenbank · PfRaiffeisenbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRaiffeisenbank.srs) | 同左 | 0 |
| voxmedia · PfVoxmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVoxmedia.srs) | 同左 | 0 |
| webex · PfWebex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWebex.srs) | 同左 | 0 |
| dailymail · PfDailymail | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDailymail.srs) | 同左 | 0 |
| haitang · PfHaitang | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHaitang.srs) | 同左 | 0 |
| intel-dev · PfIntelDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIntelDev.srs) | 同左 | 0 |
| megafon · PfMegafon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMegafon.srs) | 同左 | 0 |
| oculus · PfOculus | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOculus.srs) | 同左 | 0 |
| realclear · PfRealclear | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRealclear.srs) | 同左 | 0 |
| rossiyasegodnya · PfRossiyasegodnya | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRossiyasegodnya.srs) | 同左 | 0 |
| take-two · PfTakeTwo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTakeTwo.srs) | 同左 | 0 |
| thelinuxfoundation · PfThelinuxfoundation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfThelinuxfoundation.srs) | 同左 | 0 |
| vimeo · PfVimeo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVimeo.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfVimeo.srs) | 0 |
| zscaler · PfZscaler | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZscaler.srs) | 同左 | 0 |
| archive · PfArchive | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfArchive.srs) | 同左 | 0 |
| dmm · PfDmm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDmm.srs) | 同左 | 0 |
| faronics · PfFaronics | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFaronics.srs) | 同左 | 0 |
| huffpost · PfHuffpost | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHuffpost.srs) | 同左 | 0 |
| rarbg · PfRarbg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRarbg.srs) | 同左 | 0 |
| sberbank · PfSberbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSberbank.srs) | 同左 | 0 |
| singtaonewscorp · PfSingtaonewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSingtaonewscorp.srs) | 同左 | 0 |
| snapp · PfSnapp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSnapp.srs) | 同左 | 0 |
| Wikimedia · Wikipedia · PfWikimedia | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWikimedia.srs) | 同左 | 0 |
| adguard · PfAdguard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdguard.srs) | 同左 | 0 |
| Apple Music · PfAppleMusic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAppleMusic.srs) | 同左 | 0 |
| calgoncarbon · PfCalgoncarbon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCalgoncarbon.srs) | 同左 | 0 |
| hamivideo · PfHamivideo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHamivideo.srs) | 同左 | 0 |
| kinopub · PfKinopub | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKinopub.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfKinopub.srs) | 0 |
| konami · PfKonami | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKonami.srs) | 同左 | 0 |
| ok · PfOk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOk.srs) | 同左 | 0 |
| oracle · PfOracle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOracle.srs) | 同左 | 0 |
| xhamster · PfXhamster | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXhamster.srs) | 同左 | 0 |
| xingkongwuxianmedia · PfXingkongwuxianmedia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXingkongwuxianmedia.srs) | 同左 | 0 |
| harpercollins · PfHarpercollins | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHarpercollins.srs) | 同左 | 0 |
| ibm · PfIbm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIbm.srs) | 同左 | 0 |
| kindle · PfKindle | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKindle.srs) | 同左 | 0 |
| line · PfLine | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLine.srs) | 同左 | 0 |
| softbank · PfSoftbank | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSoftbank.srs) | 同左 | 0 |
| synology · PfSynology | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSynology.srs) | 同左 | 0 |
| abema · PfAbema | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAbema.srs) | 同左 | 0 |
| activision · PfActivision | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfActivision.srs) | 同左 | 0 |
| Anthropic · Claude · PfAnthropic | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAnthropic.srs) | 同左 | 0 |
| apple-update · PfAppleUpdate | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAppleUpdate.srs) | 同左 | 0 |
| dynu · PfDynu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDynu.srs) | 同左 | 0 |
| envybox · PfEnvybox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEnvybox.srs) | 同左 | 0 |
| futu · PfFutu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFutu.srs) | 同左 | 0 |
| globalsign · PfGlobalsign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGlobalsign.srs) | 同左 | 0 |
| guo · PfGuo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGuo.srs) | 同左 | 0 |
| ibkr · PfIbkr | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIbkr.srs) | 同左 | 0 |
| mediachinesegroup · PfMediachinesegroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMediachinesegroup.srs) | 同左 | 0 |
| msn · PfMsn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMsn.srs) | 同左 | 0 |
| sectigo · PfSectigo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSectigo.srs) | 同左 | 0 |
| shopee · PfShopee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfShopee.srs) | 同左 | 0 |
| speedtest · PfSpeedtest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpeedtest.srs) | 同左 | 0 |
| amplitude · PfAmplitude | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAmplitude.srs) | 同左 | 0 |
| bybit · PfBybit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBybit.srs) | 同左 | 0 |
| ft · PfFt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFt.srs) | 同左 | 0 |
| mindbox · PfMindbox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMindbox.srs) | 同左 | 0 |
| Telegram · PfTelegram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTelegram.srs) | 同左 | 0 |
| uu-chat · PfUuChat | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUuChat.srs) | 同左 | 0 |
| zee · PfZee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZee.srs) | 同左 | 0 |
| carrotquest · PfCarrotquest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCarrotquest.srs) | 同左 | 0 |
| firebase · PfFirebase | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFirebase.srs) | 同左 | 0 |
| supercell · PfSupercell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSupercell.srs) | 同左 | 0 |
| westerndigital · PfWesterndigital | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWesterndigital.srs) | 同左 | 0 |
| JetBrains · PfJetbrains | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfJetbrains.srs) | 同左 | 0 |
| netcup · PfNetcup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNetcup.srs) | 同左 | 0 |
| Amazon Prime Video · PfPrimevideo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPrimevideo.srs) | 同左 | 0 |
| selectel · PfSelectel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSelectel.srs) | 同左 | 0 |
| Dropbox · PfDropbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDropbox.srs) | 同左 | 0 |
| gettyimages · PfGettyimages | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGettyimages.srs) | 同左 | 0 |
| motorola · PfMotorola | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMotorola.srs) | 同左 | 0 |
| stackexchange · PfStackexchange | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStackexchange.srs) | 同左 | 0 |
| vatsim · PfVatsim | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVatsim.srs) | 同左 | 0 |
| Blizzard · PfBlizzard | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBlizzard.srs) | 同左 | 0 |
| X · Twitter · PfTwitter | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTwitter.srs) | 同左 | 0 |
| samsung · PfSamsung | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSamsung.srs) | 同左 | 0 |
| vokino · PfVokino | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVokino.srs) | 同左 | 0 |
| bbc · PfBbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBbc.srs) | 同左 | 0 |
| Discord · PfDiscord | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDiscord.srs) | 同左 | 0 |
| Netflix · PfNetflix | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNetflix.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfNetflix.srs) | 0 |
| nurofen · PfNurofen | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNurofen.srs) | 同左 | 0 |
| Spotify · PfSpotify | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSpotify.srs) | 同左 | 0 |
| cbs · PfCbs | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCbs.srs) | 同左 | 0 |
| illusion-nonofficial · PfIllusionNonofficial | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIllusionNonofficial.srs) | 同左 | 0 |
| oup · PfOup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOup.srs) | 同左 | 0 |
| group-ib · PfGroupIb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGroupIb.srs) | 同左 | 0 |
| OpenAI · ChatGPT · PfOpenai | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOpenai.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfOpenai.srs) | 0 |
| pccw · PfPccw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPccw.srs) | 同左 | 0 |
| rakuten · PfRakuten | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRakuten.srs) | 同左 | 0 |
| rferl · PfRferl | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRferl.srs) | 同左 | 0 |
| sankei · PfSankei | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSankei.srs) | 同左 | 0 |
| enfa · PfEnfa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEnfa.srs) | 同左 | 0 |
| swisssign · PfSwisssign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSwisssign.srs) | 同左 | 0 |
| Ubisoft · PfUbisoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUbisoft.srs) | 同左 | 0 |
| appledaily · PfAppledaily | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAppledaily.srs) | 同左 | 0 |
| bushiroad · PfBushiroad | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBushiroad.srs) | 同左 | 0 |
| misskey-universe · PfMisskeyUniverse | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMisskeyUniverse.srs) | 同左 | 0 |
| reagroup · PfReagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfReagroup.srs) | 同左 | 0 |
| thomsonreuters · PfThomsonreuters | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfThomsonreuters.srs) | 同左 | 0 |
| anexia · PfAnexia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAnexia.srs) | 同左 | 0 |
| Epic Games · PfEpicgames | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEpicgames.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfEpicgames.srs) | 0 |
| nbcuniversal · PfNbcuniversal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNbcuniversal.srs) | 同左 | 0 |
| strepsils · PfStrepsils | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStrepsils.srs) | 同左 | 0 |
| verisign · PfVerisign | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVerisign.srs) | 同左 | 0 |
| misskey · PfMisskey | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMisskey.srs) | 同左 | 0 |
| vercel · PfVercel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVercel.srs) | 同左 | 0 |
| dettol · PfDettol | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDettol.srs) | 同左 | 0 |
| intuit · PfIntuit | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIntuit.srs) | 同左 | 0 |
| likee · PfLikee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfLikee.srs) | 同左 | 0 |
| Twitch · PfTwitch | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTwitch.srs) | 同左 | 0 |
| x5 · PfX5 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfX5.srs) | 同左 | 0 |
| miniso · PfMiniso | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMiniso.srs) | 同左 | 0 |
| test-ipv6 · PfTestIpv6 | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTestIpv6.srs) | 同左 | 0 |
| ucoz · PfUcoz | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfUcoz.srs) | 同左 | 0 |
| airwick · PfAirwick | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAirwick.srs) | 同左 | 0 |
| globo · PfGlobo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGlobo.srs) | 同左 | 0 |
| Bing · PfBing | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBing.srs) | 同左 | 0 |
| finish · PfFinish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFinish.srs) | 同左 | 0 |
| salesforce · PfSalesforce | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSalesforce.srs) | 同左 | 0 |
| Xbox · PfXbox | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfXbox.srs) | 同左 | 0 |
| mcdonalds · PfMcdonalds | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMcdonalds.srs) | 同左 | 0 |
| duckduckgo · PfDuckduckgo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDuckduckgo.srs) | 同左 | 0 |
| facebook-dev · PfFacebookDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFacebookDev.srs) | 同左 | 0 |
| veet · PfVeet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVeet.srs) | 同左 | 0 |
| binance · PfBinance | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBinance.srs) | 同左 | 0 |
| mindgeek-porn · PfMindgeekPorn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMindgeekPorn.srs) | 同左 | 0 |
| Apple Developer · PfAppleDev | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAppleDev.srs) | 同左 | 0 |
| mindgeek · PfMindgeek | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMindgeek.srs) | 同左 | 0 |
| vanish · PfVanish | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVanish.srs) | 同左 | 0 |
| hsbc · PfHsbc | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHsbc.srs) | 同左 | 0 |
| hulu · PfHulu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHulu.srs) | 同左 | 0 |
| voanews · PfVoanews | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVoanews.srs) | 同左 | 0 |
| z-library · PfZLibrary | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfZLibrary.srs) | 同左 | 0 |
| naver · PfNaver | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNaver.srs) | 同左 | 0 |
| qualcomm · PfQualcomm | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfQualcomm.srs) | 同左 | 0 |
| verisign-pki · PfVerisignPki | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVerisignPki.srs) | 同左 | 0 |
| roblox · PfRoblox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRoblox.srs) | 同左 | 0 |
| 18comic · Pf18comic | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/Pf18comic.srs) | 同左 | 0 |
| pinterest · PfPinterest | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPinterest.srs) | 同左 | 0 |
| vk · PfVk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVk.srs) | 同左 | 0 |
| iCloud · PfIcloud | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIcloud.srs) | 同左 | 0 |
| ieee · PfIeee | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIeee.srs) | 同左 | 0 |
| kakao · PfKakao | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKakao.srs) | 同左 | 0 |
| bloomberg · PfBloomberg | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBloomberg.srs) | 同左 | 0 |
| Steam 全球 · PfSteam | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSteam.srs) | 同左 | 0 |
| durex · PfDurex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDurex.srs) | 同左 | 0 |
| ozon · PfOzon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfOzon.srs) | 同左 | 0 |
| Google Gemini · PfGoogleGemini | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleGemini.srs) | 同左 | 0 |
| GitHub · PfGithub | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGithub.srs) | 同左 | 0 |
| hbo · PfHbo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHbo.srs) | 同左 | 0 |
| starbucks · PfStarbucks | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfStarbucks.srs) | 同左 | 0 |
| epochmediagroup · PfEpochmediagroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEpochmediagroup.srs) | 同左 | 0 |
| canon · PfCanon | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCanon.srs) | 同左 | 0 |
| mozilla · PfMozilla | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMozilla.srs) | 同左 | 0 |
| digicert · PfDigicert | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDigicert.srs) | 同左 | 0 |
| Instagram · PfInstagram | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfInstagram.srs) | 同左 | 0 |
| blogspot · PfBlogspot | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBlogspot.srs) | 同左 | 0 |
| Google Scholar · PfGoogleScholar | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleScholar.srs) | 同左 | 0 |
| Riot Games · PfRiot | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRiot.srs) | 同左 | 0 |
| microsoft-dev · PfMicrosoftDev | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMicrosoftDev.srs) | 同左 | 0 |
| bestbuy · PfBestbuy | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBestbuy.srs) | 同左 | 0 |
| airbnb · PfAirbnb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAirbnb.srs) | 同左 | 0 |
| noip · PfNoip | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNoip.srs) | 同左 | 0 |
| adidas · PfAdidas | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdidas.srs) | 同左 | 0 |
| pearson · PfPearson | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPearson.srs) | 同左 | 0 |
| ikea · PfIkea | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIkea.srs) | 同左 | 0 |
| bridgestone · PfBridgestone | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBridgestone.srs) | 同左 | 0 |
| sber · PfSber | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSber.srs) | 同左 | 0 |
| itunes · PfItunes | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfItunes.srs) | 同左 | 0 |
| vmware · PfVmware | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVmware.srs) | 同左 | 0 |
| broadcom · PfBroadcom | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBroadcom.srs) | 同左 | 0 |
| thescoregroup · PfThescoregroup | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfThescoregroup.srs) | 同左 | 0 |
| rt · PfRt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRt.srs) | 同左 | 0 |
| tbank-ru · PfTbankRu | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfTbankRu.srs) | 同左 | 0 |
| wildberries · PfWildberries | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfWildberries.srs) | 同左 | 0 |
| cisco · PfCisco | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCisco.srs) | 同左 | 0 |
| Nintendo · PfNintendo | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNintendo.srs) | 同左 | 0 |
| adobe-activation · PfAdobeActivation | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdobeActivation.srs) | 同左 | 0 |
| Adobe · PfAdobe | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAdobe.srs) | 同左 | 0 |
| falungong · PfFalungong | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFalungong.srs) | 同左 | 0 |
| kaspersky · PfKaspersky | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfKaspersky.srs) | 同左 | 0 |
| att · PfAtt | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAtt.srs) | 同左 | 0 |
| gmo-internet · PfGmoInternet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGmoInternet.srs) | 同左 | 0 |
| newscorp · PfNewscorp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNewscorp.srs) | 同左 | 0 |
| yandex · PfYandex | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYandex.srs) | 同左 | 0 |
| hp · PfHp | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfHp.srs) | 同左 | 0 |
| visa · PfVisa | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVisa.srs) | 同左 | 0 |
| Electronic Arts · PfEa | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEa.srs) | 同左 | 0 |
| yahoo · PfYahoo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYahoo.srs) | 同左 | 0 |
| mastercard · PfMastercard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMastercard.srs) | 同左 | 0 |
| YouTube · PfYoutube | 大流量节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfYoutube.srs) | 同左 | 0 |
| nike · PfNike | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNike.srs) | 同左 | 0 |
| dell · PfDell | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDell.srs) | 同左 | 0 |
| volvo · PfVolvo | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfVolvo.srs) | 同左 | 0 |
| mini · PfMini | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMini.srs) | 同左 | 0 |
| Disney+ · PfDisney | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDisney.srs) | 同左 | 0 |
| fox · PfFox | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFox.srs) | 同左 | 0 |
| paypal · PfPaypal | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfPaypal.srs) | 同左 | 0 |
| intel · PfIntel | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfIntel.srs) | 同左 | 0 |
| mailru · PfMailru | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMailru.srs) | 同左 | 0 |
| ebay · PfEbay | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfEbay.srs) | 同左 | 0 |
| Facebook · PfFacebook | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFacebook.srs) | 同左 | 0 |
| rb · PfRb | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfRb.srs) | 同左 | 0 |
| Meta · PfMeta | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMeta.srs) | 同左 | 0 |
| autodesk · PfAutodesk | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAutodesk.srs) | 同左 | 0 |
| beats · PfBeats | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBeats.srs) | 同左 | 0 |
| bmw · PfBmw | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfBmw.srs) | 同左 | 0 |
| Google · PfGoogle | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogle.srs) | 同左 | 0 |
| Apple · PfApple | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfApple.srs) | 同左 | 0 |
| Cloudflare · PfCloudflare | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfCloudflare.srs) | 同左 | 0 |
| Amazon Web Services · PfAws | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAws.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfAws.srs) | 0 |
| Azure · PfAzure | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAzure.srs) | 同左 | 0 |
| Amazon · PfAmazon | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAmazon.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfAmazon.srs) | 0 |
| Microsoft · PfMicrosoft | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfMicrosoft.srs) | 同左 | 0 |
| activision-blizzard · PfActivisionBlizzard | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfActivisionBlizzard.srs) | 同左 | 0 |
| nvidia · PfNvidia | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfNvidia.srs) | 同左 | 0 |
| sony · PfSony | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfSony.srs) | 同左 | 0 |
| alphabet · PfAlphabet | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAlphabet.srs) | 同左 | 0 |
| fastly · PfFastly | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfFastly.srs) | 同左 | 0 |
| akamai · PfAkamai | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfAkamai.srs) | 同左 | 0 |
| google-registry-tld · PfGoogleRegistryTld | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfGoogleRegistryTld.srs) | 同左 | 0 |
| 国内域名兜底 · PfDomainsCn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDomainsCn.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfDomainsCn.srs) | 0 |
| 海外域名兜底 · PfDomainsWorld | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/PfDomainsWorld.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/PfDomainsWorld.srs) | 0 |
| education-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/education-direct.srs) | 同左 | 0 |
| cn-supplement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cn-supplement.srs) | 同左 | 0 |
| ads | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/ads.srs) | 同左 | 0 |
| cn-bgp-agreement | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cn-bgp-agreement.srs) | 同左 | 0 |
| gov-direct | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-direct.srs) | 同左 | 0 |
| cn-ip | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cn-ip.srs) | 同左 | 0 |
| 终端联网检测 · net-check-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/net-check-cn.srs) | 同左 | 0 |
| 境内校时 · ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/ntp-cn.srs) | 同左 | 0 |
| Tailscale、ZeroTier 与 QuickConnect · mesh-vpn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/mesh-vpn.srs) | 同左 | 0 |
| 动态域名及 DDNS · dynamic-dns | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/dynamic-dns.srs) | 同左 | 0 |
| PT 站点 · pt-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/pt-trackers.srs) | 同左 | 0 |
| BT 公共 Tracker · public-trackers | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/public-trackers.srs) | 同左 | 0 |
| 国内 PCDN 服务域 · pcdn-cn | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/pcdn-cn.srs) | 同左 | 0 |
| 大陆 App HTTPDNS · httpdns-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/httpdns-cn.srs) | 同左 | 0 |
| 省级政务窗口 · gov-provinces-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-provinces-cn.srs) | 同左 | 0 |
| 市级办事与医疗交管 · gov-city-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-city-cn.srs) | 同左 | 0 |
| 社保、医保与交通管理 · gov-social-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/gov-social-cn.srs) | 同左 | 0 |
| 公立医院与健康服务 · hospitals-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/hospitals-cn.srs) | 同左 | 0 |
| 银行与城商行 · bank-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/bank-cn.srs) | 同左 | 0 |
| 证券交易 · securities-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/securities-cn.srs) | 同左 | 0 |
| 高校与在线学习 · campus-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/campus-cn.srs) | 同左 | 0 |
| 大陆学术数据库及知网 · academic-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/academic-cn.srs) | 同左 | 0 |
| IEEE Xplore · academic-ieee | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/academic-ieee.srs) | 同左 | 0 |
| 国际学术数据库 · academic-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/academic-global.srs) | 同左 | 0 |
| 国际出版物校内授权 · academic-license | 继承 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/academic-license.srs) | 同左 | 0 |
| 铁路与出行 · rail-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/rail-cn.srs) | 同左 | 0 |
| 国内航司 · air-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/air-cn.srs) | 同左 | 0 |
| 快递与物流 · logistics-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/logistics-cn.srs) | 同左 | 0 |
| 阿里云国内 OSS · oss-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/oss-cn.srs) | 同左 | 0 |
| 腾讯云国内 COS · cos-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cos-cn.srs) | 同左 | 0 |
| 七牛、网宿与大陆 CDN · cdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cdn-cn.srs) | 同左 | 0 |
| 大陆云服务 · cloud-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/cloud-cn.srs) | 同左 | 0 |
| 国内个人云盘 · storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/storage-cn.srs) | 同左 | 0 |
| 高校镜像与软件源 · mirrors-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/mirrors-cn.srs) | 同左 | 0 |
| 国产 AI · ai-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/ai-cn.srs) | 同左 | 0 |
| 大陆音视频版权 · video-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/video-cn.srs) | 同左 | 0 |
| 体育版权与直播 · sport-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/sport-cn.srs) | 同左 | 0 |
| 国内电商 · shopping-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/shopping-cn.srs) | 同左 | 0 |
| 大陆支付 · payment-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/payment-cn.srs) | 同左 | 0 |
| 智能家居 · home-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/home-cn.srs) | 同左 | 0 |
| 车机与汽车服务 · auto-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/auto-cn.srs) | 同左 | 0 |
| Tesla 中国 · tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/tesla-cn.srs) | 同左 | 0 |
| 国服平台与主机下载 · game-launch-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/game-launch-cn.srs) | 同左 | 0 |
| 腾讯国服与下载 · game-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/game-tencent-cn.srs) | 同左 | 0 |
| 网易国服与下载 · game-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/game-netease-cn.srs) | 同左 | 0 |
| 米哈游国服 · game-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/game-mihoyo-cn.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/game-mihoyo-cn.srs) | 0 |
| 游戏安全与反作弊 · anticheat-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/anticheat-cn.srs) | 同左 | 0 |
| 大陆游戏 · games-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/games-cn.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/games-cn.srs) | 0 |
| Apple 中国 · apple-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/apple-cn.srs) | 同左 | 0 |
| 微软下载及更新 · microsoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/microsoft-download-cn.srs) | 同左 | 0 |
| 飞书国内版 · feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/feishu-cn.srs) | 同左 | 0 |
| 全球电商 · shopping-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/shopping-global.srs) | 同左 | 0 |
| 国际支付 · payments-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/payments-global.srs) | 同左 | 0 |
| 海外 AI 服务 · ai-global | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/ai-global.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/ai-global.srs) | 0 |
| 中国香港 · hong-kong | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/hong-kong.srs) | 同左 | 0 |
| 中国澳门 · macao | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/macao.srs) | 同左 | 0 |
| 中国台湾 · taiwan | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/taiwan.srs) | 同左 | 0 |
| 非大陆域名与归属地址 · non-mainland | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/non-mainland.srs) | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/shared/sing-box/non-mainland.srs) | 0 |
| 本地网络与组网 · local-net | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/local-net.srs) | 同左 | 0 |
| rtc-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/rtc-cn.srs) | 同左 | 0 |
| rtc-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/rtc-world.srs) | 同左 | 0 |
| dns-public-cn | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/dns-public-cn.srs) | 同左 | 0 |
| dns-public-world | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/dns-public-world.srs) | 同左 | 0 |
| firefox-canary | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/firefox-canary.srs) | 同左 | 0 |
| rtc-world-reject | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/rtc-world-reject.srs) | 同左 | 0 |
| ads-cn-extra | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/ads-cn-extra.srs) | 同左 | 0 |
| 大陆父域下的海外服务 · reviewed-world-specific | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/reviewed-world-specific.srs) | 同左 | 0 |
| 已核实的大陆服务 · reviewed-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/reviewed-cn.srs) | 同左 | 0 |
| 海外父域下的大陆服务 · reviewed-cn-specific | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/reviewed-cn-specific.srs) | 同左 | 0 |
| 大陆地区规则中的海外服务 · reviewed-world | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/reviewed-world.srs) | 同左 | 0 |
| 国内域名兜底中的海外服务 · reviewed-world-late | 默认节点 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/sing-box/reviewed-world-late.srs) | 同左 | 0 |
