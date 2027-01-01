// routing-rules/gui-platforms
// GUI.for.SingBox · 配置副本 → 混入和脚本 → 脚本操作。完整复制本文件。
// https://github.com/Ghostdehole/routing-rules/tree/main/clients/gui-for-singbox
const onGenerate = async (config) => {
  // 默认沿用远程 DNS 的代理出口。自定义配置可填已有出站的准确标签。
  const proxyTag = "";
  const localDNS = "Local-DNS";
  const remoteDNS = "Remote-DNS";
  const expectedNodes = 0; // 0 为自动。首次验收可临时填入订阅节点数，日常更新请改回 0。
  const base = "https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/";

  // BEGIN PLATFORM DATA
  const fullNative = false;
  const protectionSeed = null, shield = null, reserves = [];
  const regionalPlatforms = new Set();
  // 只调整显示顺序。每个正式平台对应一个选择器，标签也是本机选择缓存的键。
  const labels = {
    "PfWechat": "常用 · 微信 · 消息、支付与通话",
    "PfEducationBistu": "常用 · 北信科",
    "PfEducationChaoxing": "常用 · 超星学习通",
    "PfLocalDirect": "常用 · 自定义直连",
    "PfAdsSafe": "常用 · 广告与跟踪",
    "PfGoogle": "谷歌 · Google",
    "PfYoutube": "谷歌 · YouTube",
    "PfGooglePlay": "谷歌 · Google Play 商店",
    "PfAndroid": "谷歌 · Android",
    "PfGooglefcm": "谷歌 · Google FCM 推送",
    "PfGstatic": "谷歌 · Google 静态资源",
    "PfGoogleScholar": "谷歌 · Google 学术",
    "PfGoogleGemini": "谷歌 · Gemini",
    "PfGoogleConnectivity": "谷歌 · Google 联网检测",
    "PfOpenai": "智能助手 · OpenAI · ChatGPT",
    "PfAnthropic": "智能助手 · Anthropic · Claude",
    "PfPerplexity": "智能助手 · Perplexity",
    "PfXai": "智能助手 · xAI · Grok",
    "PfHuggingface": "智能助手 · Hugging Face",
    "PfCursor": "智能助手 · Cursor",
    "PfMicrosoft": "微软 · 微软",
    "PfBing": "微软 · Bing 搜索",
    "PfMicrosoftCopilot": "微软 · Microsoft Copilot",
    "PfOnedrive": "微软 · OneDrive",
    "PfAzure": "微软 · Azure",
    "PfLinkedin": "微软 · 领英",
    "PfXbox": "微软 · Xbox",
    "PfApple": "苹果 · Apple",
    "PfAppleDev": "苹果 · Apple 开发者",
    "PfIcloud": "苹果 · iCloud",
    "PfAppleMusic": "苹果 · Apple Music",
    "PfAppleTvplus": "苹果 · Apple TV+",
    "PfGithub": "开发 · GitHub",
    "PfGithubCopilot": "开发 · GitHub Copilot",
    "PfGithub1s": "开发 · GitHub1s",
    "PfGitlab": "开发 · GitLab",
    "PfDocker": "开发 · Docker",
    "PfJetbrains": "开发 · JetBrains",
    "PfCloudflare": "开发 · Cloudflare",
    "PfAws": "开发 · 亚马逊云 AWS",
    "PfAtlassian": "开发 · Atlassian",
    "PfSteam": "游戏 · Steam 商店与社区",
    "PfCiticsHk": "金融出海 · 中信证券香港",
    "PfHkFinanceWeb": "金融出海 · 香港银行与券商官网",
    "PfHkPublicWeb": "国际业务 · 香港公共服务官网",
    "PfHkMobileWeb": "运营商 · 移动国际与香港官网",
    "PfFutuWeb": "金融出海 · 富途香港官网与静态资源",
    "PfFinanceWeb": "金融出海 · 海外金融网站入口",
    "PfSteamDownloadCn": "游戏 · Steam 大陆下载",
    "PfSteamDownloadWorld": "游戏 · Steam 全球下载",
    "PfEpicgames": "游戏 · Epic Games",
    "PfPlaystation": "游戏 · PlayStation",
    "PfNintendo": "游戏 · 任天堂",
    "PfBlizzard": "游戏 · 暴雪",
    "PfRiot": "游戏 · Riot Games",
    "PfEa": "游戏 · EA",
    "PfUbisoft": "游戏 · 育碧",
    "PfGog": "游戏 · GOG",
    "PfHoyoverse": "游戏 · 米哈游国际服",
    "PfTencentGamesIntl": "游戏 · 腾讯游戏国际服",
    "PfNetflix": "影音 · Netflix",
    "PfDisney": "影音 · Disney+",
    "PfPrimevideo": "影音 · 亚马逊 Prime Video",
    "PfSpotify": "影音 · Spotify",
    "PfTwitch": "影音 · Twitch",
    "PfTiktok": "影音 · TikTok",
    "PfCapcut": "影音 · CapCut",
    "PfBilibiliIntl": "影音 · 哔哩哔哩国际版",
    "PfIqiyiIntl": "影音 · 爱奇艺国际版",
    "PfWetv": "影音 · WeTV",
    "PfYoukuIntl": "影音 · 优酷国际版",
    "PfWebnovel": "影音 · 起点国际",
    "PfTelegram": "社交 · Telegram",
    "PfDiscord": "社交 · Discord",
    "PfWhatsapp": "社交 · WhatsApp",
    "PfTwitter": "社交 · X · Twitter",
    "PfReddit": "社交 · Reddit",
    "PfMeta": "社交 · Meta",
    "PfFacebook": "社交 · Facebook",
    "PfMessenger": "社交 · Messenger",
    "PfInstagram": "社交 · Instagram",
    "PfThreads": "社交 · Threads",
    "PfSlack": "协作 · Slack",
    "PfZoom": "协作 · Zoom",
    "PfNotion": "协作 · Notion",
    "PfFigma": "协作 · Figma",
    "PfAdobe": "协作 · Adobe",
    "PfDropbox": "协作 · Dropbox",
    "PfLarkGlobal": "协作 · Lark 国际版",
    "PfWikimedia": "协作 · 维基百科及姊妹项目",
    "PfAmazon": "国际业务 · 亚马逊",
    "PfNeteaseIntl": "国际业务 · 网易",
    "PfSinaIntl": "国际业务 · 新浪",
    "PfAlibabaIntl": "国际业务 · 阿里巴巴",
    "PfBytedanceIntl": "国际业务 · 字节跳动",
    "PfQcloudIntl": "国际业务 · 腾讯云",
    "PfTencentIntl": "国际业务 · 腾讯",
    "PfDomesticRegion": "区域 · 已标注中国服务",
    "PfOverseasRegion": "区域 · 其他已标注海外业务",
    "PfDomainsCn": "区域 · 国内域名兜底",
    "PfDomainsWorld": "区域 · 海外域名兜底"
  };
  const parent = {
    PfSteamStore: "PfSteam",
    PfSteamCommunity: "PfSteam",
    PfAppleIntelligence: "PfApple"
  };

  // 下表按 feeds/policy.json 的 priority 顺序排列。内容由独立校验比对正式发布。
  // 每行依次为策略 ID、匹配维度、初始方向、二进制相对路径或协议。
  const plan = [
    ["local-net","ranges","direct","split/local-net.ranges.srs"],
    ["PfWechat","ranges","direct","split/PfWechat.ranges.srs"],
    ["PfWechat","names","direct","split/PfWechat.names.srs"],
    ["rtc-cn","names","direct","sing-box/rtc-cn.srs"],
    ["PfEducationBistu","ranges","direct","split/PfEducationBistu.ranges.srs"],
    ["education-direct","ranges","direct","split/education-direct.ranges.srs"],
    ["firefox-canary","names","reject","sing-box/firefox-canary.srs"],
    ["dns-public-world","names","reject","split/dns-public-world.names.srs"],
    ["dns-public-world","ranges","reject","split/dns-public-world.ranges.srs"],
    ["dns-public-cn","names","reject","split/dns-public-cn.names.srs"],
    ["dns-public-cn","ranges","reject","split/dns-public-cn.ranges.srs"],
    ["dot-doq","transport","reject","network/dot-doq.srs"],
    ["rtc-world","names","default","sing-box/rtc-world.srs"],
    ["stun-protocol","protocol","default","stun"],
    ["stun-turn-ports","transport","default","network/stun-turn-ports.srs"],
    ["local-net","names","direct","split/local-net.names.srs"],
    ["PfLocalDirect","names","direct","sing-box/PfLocalDirect.srs"],
    ["PfEducationBistu","names","direct","split/PfEducationBistu.names.srs"],
    ["PfEducationChaoxing","names","direct","sing-box/PfEducationChaoxing.srs"],
    ["education-direct","names","direct","split/education-direct.names.srs"],
    ["gov-direct","names","direct","sing-box/gov-direct.srs"],
    ["gov-city-cn","names","direct","sing-box/gov-city-cn.srs"],
    ["gov-provinces-cn","names","direct","sing-box/gov-provinces-cn.srs"],
    ["gov-social-cn","names","direct","sing-box/gov-social-cn.srs"],
    ["net-check-cn","names","direct","sing-box/net-check-cn.srs"],
    ["payment-cn","names","direct","sing-box/payment-cn.srs"],
    ["PfAdsSafe","names","reject","sing-box/PfAdsSafe.srs"],
    ["PfGoogleConnectivity","names","default","sing-box/PfGoogleConnectivity.srs"],
    ["PfMicrosoftCopilot","names","default","sing-box/PfMicrosoftCopilot.srs"],
    ["PfCiticsHk","names","direct","sing-box/PfCiticsHk.srs"],
    ["PfHkFinanceWeb","names","direct","sing-box/PfHkFinanceWeb.srs"],
    ["PfHkPublicWeb","names","direct","sing-box/PfHkPublicWeb.srs"],
    ["PfHkMobileWeb","names","direct","sing-box/PfHkMobileWeb.srs"],
    ["PfFutuWeb","names","default","sing-box/PfFutuWeb.srs"],
    ["PfFinanceWeb","names","default","sing-box/PfFinanceWeb.srs"],
    ["PfSteamDownloadCn","names","direct","sing-box/PfSteamDownloadCn.srs"],
    ["PfSteamDownloadWorld","names","default","sing-box/PfSteamDownloadWorld.srs"],
    ["PfAppleIntelligence","names","default","sing-box/PfAppleIntelligence.srs"],
    ["PfSteamStore","names","default","sing-box/PfSteamStore.srs"],
    ["PfSteamCommunity","names","default","sing-box/PfSteamCommunity.srs"],
    ["PfBilibiliIntl","names","default","sing-box/PfBilibiliIntl.srs"],
    ["PfCapcut","names","default","sing-box/PfCapcut.srs"],
    ["PfGstatic","names","default","sing-box/PfGstatic.srs"],
    ["PfHoyoverse","names","default","sing-box/PfHoyoverse.srs"],
    ["PfIqiyiIntl","names","default","sing-box/PfIqiyiIntl.srs"],
    ["PfLarkGlobal","names","default","sing-box/PfLarkGlobal.srs"],
    ["PfTencentGamesIntl","names","default","sing-box/PfTencentGamesIntl.srs"],
    ["PfTiktok","names","default","sing-box/PfTiktok.srs"],
    ["PfWebnovel","names","default","sing-box/PfWebnovel.srs"],
    ["PfWetv","names","default","sing-box/PfWetv.srs"],
    ["PfYoukuIntl","names","default","sing-box/PfYoukuIntl.srs"],
    ["PfNeteaseIntl","names","default","sing-box/PfNeteaseIntl.srs"],
    ["PfSinaIntl","names","default","sing-box/PfSinaIntl.srs"],
    ["PfAlibabaIntl","names","default","sing-box/PfAlibabaIntl.srs"],
    ["PfBytedanceIntl","names","default","sing-box/PfBytedanceIntl.srs"],
    ["PfQcloudIntl","names","default","sing-box/PfQcloudIntl.srs"],
    ["PfTencentIntl","names","default","sing-box/PfTencentIntl.srs"],
    ["PfOverseasRegion","names","default","sing-box/PfOverseasRegion.srs"],
    ["microsoft-download-cn","names","direct","sing-box/microsoft-download-cn.srs"],
    ["tesla-cn","names","direct","sing-box/tesla-cn.srs"],
    ["apple-cn","names","direct","sing-box/apple-cn.srs"],
    ["game-launch-cn","names","direct","sing-box/game-launch-cn.srs"],
    ["feishu-cn","names","direct","sing-box/feishu-cn.srs"],
    ["game-mihoyo-cn","names","direct","sing-box/game-mihoyo-cn.srs"],
    ["game-tencent-cn","names","direct","sing-box/game-tencent-cn.srs"],
    ["game-netease-cn","names","direct","sing-box/game-netease-cn.srs"],
    ["anticheat-cn","names","direct","sing-box/anticheat-cn.srs"],
    ["hong-kong","names","default","split/hong-kong.names.srs"],
    ["macao","names","default","split/macao.names.srs"],
    ["taiwan","names","default","split/taiwan.names.srs"],
    ["academic-ieee","names","default","sing-box/academic-ieee.srs"],
    ["academic-global","names","default","sing-box/academic-global.srs"],
    ["ntp-cn","names","direct","sing-box/ntp-cn.srs"],
    ["httpdns-cn","names","direct","sing-box/httpdns-cn.srs"],
    ["hospitals-cn","names","direct","sing-box/hospitals-cn.srs"],
    ["bank-cn","names","direct","sing-box/bank-cn.srs"],
    ["securities-cn","names","direct","sing-box/securities-cn.srs"],
    ["campus-cn","names","direct","sing-box/campus-cn.srs"],
    ["academic-cn","names","direct","sing-box/academic-cn.srs"],
    ["rail-cn","names","direct","sing-box/rail-cn.srs"],
    ["air-cn","names","direct","sing-box/air-cn.srs"],
    ["logistics-cn","names","direct","sing-box/logistics-cn.srs"],
    ["oss-cn","names","direct","sing-box/oss-cn.srs"],
    ["cos-cn","names","direct","sing-box/cos-cn.srs"],
    ["cdn-cn","names","direct","sing-box/cdn-cn.srs"],
    ["cloud-cn","names","direct","sing-box/cloud-cn.srs"],
    ["storage-cn","names","direct","sing-box/storage-cn.srs"],
    ["mirrors-cn","names","direct","sing-box/mirrors-cn.srs"],
    ["ai-cn","names","direct","sing-box/ai-cn.srs"],
    ["video-cn","names","direct","sing-box/video-cn.srs"],
    ["sport-cn","names","direct","sing-box/sport-cn.srs"],
    ["reviewed-world-specific","names","default","sing-box/reviewed-world-specific.srs"],
    ["reviewed-cn-specific","names","direct","sing-box/reviewed-cn-specific.srs"],
    ["reviewed-world","names","default","sing-box/reviewed-world.srs"],
    ["shopping-cn","names","direct","sing-box/shopping-cn.srs"],
    ["home-cn","names","direct","sing-box/home-cn.srs"],
    ["auto-cn","names","direct","sing-box/auto-cn.srs"],
    ["games-cn","names","direct","sing-box/games-cn.srs"],
    ["PfDomesticRegion","names","direct","split/PfDomesticRegion.names.srs"],
    ["PfFigma","names","default","sing-box/PfFigma.srs"],
    ["PfGithub1s","names","default","sing-box/PfGithub1s.srs"],
    ["PfThreads","names","default","sing-box/PfThreads.srs"],
    ["PfHuggingface","names","default","sing-box/PfHuggingface.srs"],
    ["PfZoom","names","default","sing-box/PfZoom.srs"],
    ["PfAndroid","names","default","sing-box/PfAndroid.srs"],
    ["PfMessenger","names","default","sing-box/PfMessenger.srs"],
    ["PfCursor","names","default","sing-box/PfCursor.srs"],
    ["PfGitlab","names","default","sing-box/PfGitlab.srs"],
    ["PfPerplexity","names","default","sing-box/PfPerplexity.srs"],
    ["PfPlaystation","names","default","sing-box/PfPlaystation.srs"],
    ["PfXai","names","default","sing-box/PfXai.srs"],
    ["PfDocker","names","default","sing-box/PfDocker.srs"],
    ["PfGithubCopilot","names","default","sing-box/PfGithubCopilot.srs"],
    ["PfNotion","names","default","sing-box/PfNotion.srs"],
    ["PfAppleTvplus","names","default","sing-box/PfAppleTvplus.srs"],
    ["PfGog","names","default","sing-box/PfGog.srs"],
    ["PfGooglePlay","names","default","sing-box/PfGooglePlay.srs"],
    ["PfAtlassian","names","default","sing-box/PfAtlassian.srs"],
    ["PfOnedrive","names","default","sing-box/PfOnedrive.srs"],
    ["PfSlack","names","default","sing-box/PfSlack.srs"],
    ["PfWhatsapp","names","default","sing-box/PfWhatsapp.srs"],
    ["PfGooglefcm","names","default","sing-box/PfGooglefcm.srs"],
    ["PfLinkedin","names","default","sing-box/PfLinkedin.srs"],
    ["PfReddit","names","default","sing-box/PfReddit.srs"],
    ["PfWikimedia","names","default","sing-box/PfWikimedia.srs"],
    ["PfAppleMusic","names","default","sing-box/PfAppleMusic.srs"],
    ["PfAnthropic","names","default","sing-box/PfAnthropic.srs"],
    ["PfTelegram","names","default","split/PfTelegram.names.srs"],
    ["PfJetbrains","names","default","sing-box/PfJetbrains.srs"],
    ["PfPrimevideo","names","default","sing-box/PfPrimevideo.srs"],
    ["PfTwitter","names","default","split/PfTwitter.names.srs"],
    ["PfBlizzard","names","default","sing-box/PfBlizzard.srs"],
    ["PfDropbox","names","default","sing-box/PfDropbox.srs"],
    ["PfDiscord","names","default","sing-box/PfDiscord.srs"],
    ["PfNetflix","names","default","split/PfNetflix.names.srs"],
    ["PfSpotify","names","default","sing-box/PfSpotify.srs"],
    ["PfOpenai","names","default","sing-box/PfOpenai.srs"],
    ["PfUbisoft","names","default","sing-box/PfUbisoft.srs"],
    ["PfEpicgames","names","default","sing-box/PfEpicgames.srs"],
    ["PfTwitch","names","default","sing-box/PfTwitch.srs"],
    ["PfBing","names","default","sing-box/PfBing.srs"],
    ["PfXbox","names","default","sing-box/PfXbox.srs"],
    ["PfAppleDev","names","default","sing-box/PfAppleDev.srs"],
    ["PfIcloud","names","default","sing-box/PfIcloud.srs"],
    ["PfGoogleGemini","names","default","sing-box/PfGoogleGemini.srs"],
    ["PfSteam","names","default","sing-box/PfSteam.srs"],
    ["PfGithub","names","default","split/PfGithub.names.srs"],
    ["PfInstagram","names","default","sing-box/PfInstagram.srs"],
    ["PfGoogleScholar","names","default","sing-box/PfGoogleScholar.srs"],
    ["PfRiot","names","default","sing-box/PfRiot.srs"],
    ["PfNintendo","names","default","sing-box/PfNintendo.srs"],
    ["PfAdobe","names","default","sing-box/PfAdobe.srs"],
    ["PfEa","names","default","sing-box/PfEa.srs"],
    ["PfYoutube","names","hy2","sing-box/PfYoutube.srs"],
    ["PfDisney","names","default","sing-box/PfDisney.srs"],
    ["PfFacebook","names","default","sing-box/PfFacebook.srs"],
    ["PfMeta","names","default","split/PfMeta.names.srs"],
    ["PfGoogle","names","default","split/PfGoogle.names.srs"],
    ["PfApple","names","default","sing-box/PfApple.srs"],
    ["PfCloudflare","names","default","sing-box/PfCloudflare.srs"],
    ["PfAws","names","default","sing-box/PfAws.srs"],
    ["PfAzure","names","default","sing-box/PfAzure.srs"],
    ["PfAmazon","names","default","sing-box/PfAmazon.srs"],
    ["PfMicrosoft","names","default","sing-box/PfMicrosoft.srs"],
    ["shopping-global","names","default","sing-box/shopping-global.srs"],
    ["payments-global","names","default","sing-box/payments-global.srs"],
    ["ai-global","names","default","sing-box/ai-global.srs"],
    ["reviewed-world-late","names","default","sing-box/reviewed-world-late.srs"],
    ["PfDomainsCn","names","direct","sing-box/PfDomainsCn.srs"],
    ["PfDomainsWorld","names","default","sing-box/PfDomainsWorld.srs"],
    ["cn-supplement","names","direct","split/cn-supplement.names.srs"],
    ["non-mainland","names","default","split/non-mainland.names.srs"],
    ["PfDomesticRegion","ranges","direct","split/PfDomesticRegion.ranges.srs"],
    ["PfTelegram","ranges","default","split/PfTelegram.ranges.srs"],
    ["PfTwitter","ranges","default","split/PfTwitter.ranges.srs"],
    ["PfNetflix","ranges","default","split/PfNetflix.ranges.srs"],
    ["PfGithub","ranges","default","split/PfGithub.ranges.srs"],
    ["PfMeta","ranges","default","split/PfMeta.ranges.srs"],
    ["PfGoogle","ranges","default","split/PfGoogle.ranges.srs"],
    ["cn-supplement","ranges","direct","split/cn-supplement.ranges.srs"],
    ["cn-ip","ranges","direct","sing-box/cn-ip.srs"],
    ["hong-kong","ranges","default","split/hong-kong.ranges.srs"],
    ["macao","ranges","default","split/macao.ranges.srs"],
    ["taiwan","ranges","default","split/taiwan.ranges.srs"],
    ["non-mainland","ranges","default","split/non-mainland.ranges.srs"]
  ];

  // 来自正式版 catalog.json。每行包含服务 ID、标题、插入锚点和可选搜索词。
  const catalog = [
    ["PfOptQihooHome","360 · 官网入口","PfAdsSafe","奇虎"],
    ["PfOptQihooBrowser","360 · 安全与极速浏览器","PfAdsSafe","奇虎"],
    ["PfOptQihooShop","360 · 软件管家与宝库","PfAdsSafe","软件商店"],
    ["PfOptQihooMobile","360 · 手机助手","PfAdsSafe"],
    ["PfOptQihooZip","360 · 360 压缩","PfAdsSafe"],
    ["PfOptQihooDriver","360 · 驱动大师","PfAdsSafe"],
    ["PfOptQihooRenew","360 · 重装大师","PfAdsSafe"],
    ["PfOptQihooWifi","360 · 随身及免费 WiFi","PfAdsSafe"],
    ["PfOptQihooGames","360 · 游戏大厅","PfAdsSafe"],
    ["PfOptQihooHao","360 · 网址导航","PfAdsSafe"],
    ["PfOptQihooSearch","360 · 搜索入口","PfAdsSafe"],
    ["PfOptQihooUnion","360 · 推广联盟","PfAdsSafe","推广"],
    ["PfOptQihooMarketing","360 · 营销平台","PfAdsSafe"],
    ["PfOptQihooFiles","360 · 软件分发节点","PfAdsSafe","下载链路"],
    ["PfOptQihooStat","360 · 统计与推广素材","PfAdsSafe","统计 广告"],
    ["PfOptQihooFront","360 · 安全产品介绍页","PfAdsSafe","安全卫士"],
    ["PfOptNavHome","2345 · 网址导航","PfAdsSafe"],
    ["PfOptNavUnion","2345 · 推广与积分","PfAdsSafe","推广联盟"],
    ["PfOptNavBrowser","2345 · 加速和手机浏览器","PfAdsSafe"],
    ["PfOptNavBird","2345 · 青鸟浏览器","PfAdsSafe"],
    ["PfOptNavZip","2345 · 好压","PfAdsSafe"],
    ["PfOptNavPic","2345 · 看图王","PfAdsSafe"],
    ["PfOptNavInput","2345 · 王牌输入法","PfAdsSafe"],
    ["PfOptNavPdf","2345 · PDF 与 OCR 工具","PfAdsSafe"],
    ["PfOptNavMobile","2345 · 手机助手与清理","PfAdsSafe"],
    ["PfOptNavFiles","2345 · 移动产品下载","PfAdsSafe"],
    ["PfOptNavWeather","2345 · 天气王","PfAdsSafe"],
    ["PfOptNavSafe","2345 · 安全卫士介绍页","PfAdsSafe"],
    ["PfOptNavAsset","2345 · 产品共用 CDN","PfAdsSafe","资源"],
    ["PfOptToolKing","软件产品 · 金山毒霸产品页","PfAdsSafe"],
    ["PfOptToolKingpdf","软件产品 · 金山 PDF 产品页","PfAdsSafe"],
    ["PfOptToolLds","软件产品 · 鲁大师入口","PfAdsSafe","硬件检测"],
    ["PfOptToolDriver","软件产品 · 驱动精灵","PfAdsSafe"],
    ["PfOptToolDriverlife","软件产品 · 驱动人生","PfAdsSafe"],
    ["PfOptToolZip","软件产品 · 快压入口","PfAdsSafe","压缩"],
    ["PfOptToolQq","软件产品 · 腾讯电脑管家与软件中心","PfAdsSafe"],
    ["PfOptToolQb","软件产品 · QQ 浏览器","PfAdsSafe"],
    ["PfOptToolStore","软件产品 · 腾讯应用宝","PfAdsSafe"],
    ["PfOptToolSogou","软件产品 · 搜狗浏览器与下载入口","PfAdsSafe"],
    ["PfOptToolInput","软件产品 · 搜狗输入法产品页","PfAdsSafe"],
    ["PfOptToolThunder","软件产品 · 迅雷产品与分发","PfAdsSafe"],
    ["PfOptToolWandou","软件产品 · 豌豆荚","PfAdsSafe"],
    ["PfOptToolPp","软件产品 · PP 助手","PfAdsSafe"],
    ["PfOptToolMi","软件产品 · 小米应用商店网页","PfAdsSafe"],
    ["PfOptToolGuide","软件产品 · 常见网址导航","PfAdsSafe","首页"],
    ["PfOptPuaDown","下载链路 · 下载之家分发主机","PfAdsSafe","高速下载 普通下载也可能受影响"],
    ["PfOptPuaPc","下载链路 · PC 下载网素材分发","PfAdsSafe"],
    ["PfOptPuaXia","下载链路 · 当下软件园资源","PfAdsSafe"],
    ["PfOptPuaStat","下载链路 · 下载站行为统计","PfAdsSafe","归因"],
    ["PfOptPuaMedia","下载链路 · ZOL 页面推广素材","PfAdsSafe"],
    ["PfOptDepotHuajun","下载站 · 华军软件园","PfAdsSafe","高速下载 下载器"],
    ["PfOptDepotZhi","下载站 · 下载之家","PfAdsSafe","高速下载 下载器"],
    ["PfOptDepotPc","下载站 · PC 下载网","PfAdsSafe","高速下载 下载器"],
    ["PfOptDepotSoft188","下载站 · 188 软件园","PfAdsSafe","高速下载 下载器"],
    ["PfOptDepotDuo","下载站 · 多特软件站","PfAdsSafe","2345 高速下载 下载器"],
    ["PfOptDepotZol","下载站 · 中关村在线下载频道","PfAdsSafe","ZOL"],
    ["PfOptDepotPconline","下载站 · 太平洋下载频道","PfAdsSafe"],
    ["PfOptDepotYesky","下载站 · 天极下载","PfAdsSafe"],
    ["PfOptDepotPchome","下载站 · 电脑之家下载频道","PfAdsSafe"],
    ["PfOptDepotChinaz","下载站 · 站长之家下载频道","PfAdsSafe"],
    ["PfOptDepotPcsix","下载站 · PC6 下载站","PfAdsSafe"],
    ["PfOptDepotCrsky","下载站 · 非凡软件站","PfAdsSafe"],
    ["PfOptDepotCc","下载站 · 绿色资源网","PfAdsSafe"],
    ["PfOptDepotXitong","下载站 · 系统之家","PfAdsSafe"],
    ["PfOptDepotXia","下载站 · 当下软件园","PfAdsSafe"],
    ["PfOptDepotDd","下载站 · 多多软件站","PfAdsSafe"],
    ["PfOptDepotKuai","下载站 · 当快软件园","PfAdsSafe"],
    ["PfOptDepotSan","下载站 · 3322 软件站","PfAdsSafe"],
    ["PfOptDepotHe","下载站 · 河东下载站","PfAdsSafe"],
    ["PfOptDepotBa","下载站 · 下载吧","PfAdsSafe"],
    ["PfOptDepotXd","下载站 · 绿盟软件站","PfAdsSafe"],
    ["PfOptDepotXing","下载站 · 下载星与相关入口","PfAdsSafe"],
    ["PfOptDepotOther","下载站 · 其他下载入口","PfAdsSafe"],
    ["PfOptStatBaidu","网页跟踪 · 百度统计","PfAdsSafe","网站分析"],
    ["PfOptStatCnzz","网页跟踪 · CNZZ 统计","PfAdsSafe","站长统计"],
    ["PfOptStatLa","网页跟踪 · 51LA 统计脚本","PfAdsSafe","站长统计"],
    ["PfOptStatQq","网页跟踪 · 腾讯分析脚本","PfAdsSafe"],
    ["PfOptStatTrs","网页跟踪 · 页面访问统计","PfAdsSafe"],
    ["PfOptStatG","网页跟踪 · Google Analytics","PfAdsSafe","谷歌分析 GA"],
    ["PfOptStatGtm","网页跟踪 · Google Tag Manager","PfAdsSafe","标签管理"],
    ["PfOptStatClarity","网页跟踪 · 微软 Clarity 录屏","PfAdsSafe","会话回放"],
    ["PfOptStatHotjar","网页跟踪 · Hotjar 热图与回放","PfAdsSafe","session replay"],
    ["PfOptStatFullstory","网页跟踪 · FullStory 回放","PfAdsSafe","录屏"],
    ["PfOptStatMix","网页跟踪 · Mixpanel 事件采集","PfAdsSafe"],
    ["PfOptStatSegment","网页跟踪 · Segment 事件采集","PfAdsSafe"],
    ["PfOptStatPosthog","网页跟踪 · PostHog 云端采集","PfAdsSafe"],
    ["PfOptStatAmp","网页跟踪 · Amplitude 统计","PfAdsSafe"],
    ["PfOptStatCf","网页跟踪 · Cloudflare 浏览洞察","PfAdsSafe"],
    ["PfOptStatFb","网页跟踪 · 社交广告像素","PfAdsSafe","Pixel Twitter TikTok LinkedIn"],
    ["PfOptStatAds","网页跟踪 · 广告重定向与竞价","PfAdsSafe","RTB DSP"],
    ["PfOptStatFingerprint","网页跟踪 · 指纹识别 SDK","PfAdsSafe","设备指纹 风控"],
    ["PfOptStatLogger","网页跟踪 · 链接 IP 记录服务","PfAdsSafe","IP Logger 点击跟踪 防跟踪"],
    ["PfOptMobileUmeng","应用跟踪 · 友盟统计","PfAdsSafe"],
    ["PfOptMobileTd","应用跟踪 · TalkingData 采集","PfAdsSafe"],
    ["PfOptMobileGrowing","应用跟踪 · GrowingIO 云采集","PfAdsSafe"],
    ["PfOptMobileZhuge","应用跟踪 · 诸葛统计采集","PfAdsSafe"],
    ["PfOptMobileAdjust","应用跟踪 · Adjust 安装归因","PfAdsSafe"],
    ["PfOptMobileAppsflyer","应用跟踪 · AppsFlyer 归因","PfAdsSafe"],
    ["PfOptMobileBranch","应用跟踪 · Branch 事件与深链","PfAdsSafe"],
    ["PfOptMobileInstall","应用跟踪 · OpenInstall 安装归因","PfAdsSafe","安装来源 含官网"],
    ["PfOptMobileKochava","应用跟踪 · Kochava 移动归因","PfAdsSafe"],
    ["PfOptMobileLog","应用跟踪 · 友盟以外的应用统计","PfAdsSafe"],
    ["PfOptMobileAli","应用跟踪 · 阿里应用统计","PfAdsSafe"],
    ["PfOptMobileTencent","应用跟踪 · 腾讯应用遥测","PfAdsSafe"],
    ["PfOptMobileByte","应用跟踪 · 字节应用遥测","PfAdsSafe"],
    ["PfOptMobileMi","应用跟踪 · 小米系统遥测","PfAdsSafe"],
    ["PfOptMobileTv","应用跟踪 · 电视与大屏遥测","PfAdsSafe"],
    ["PfOptMobileStream","应用跟踪 · 音视频与社区遥测","PfAdsSafe"],
    ["PfOptDiagBugly","诊断与遥测 · 腾讯 Bugly 上报","PfAdsSafe","崩溃日志"],
    ["PfOptDiagNet","诊断与遥测 · 网易崩溃与统计","PfAdsSafe"],
    ["PfOptDiagCrash","诊断与遥测 · Firebase 崩溃与日志","PfAdsSafe","Crashlytics"],
    ["PfOptDiagSentry","诊断与遥测 · Sentry 云端错误上报","PfAdsSafe","崩溃日志"],
    ["PfOptDiagWin","诊断与遥测 · Windows 诊断上报","PfAdsSafe","微软"],
    ["PfOptDiagAzure","诊断与遥测 · Azure 应用洞察","PfAdsSafe"],
    ["PfOptDiagDev","诊断与遥测 · 开发工具遥测","PfAdsSafe"],
    ["PfOptDiagFirefox","诊断与遥测 · Mozilla 及雷鸟遥测","PfAdsSafe"],
    ["PfOptDiagAi","诊断与遥测 · AI 服务诊断","PfAdsSafe","Claude ChatGPT"],
    ["PfOptAdBaidu","平台广告 · 百度广告","PfAdsSafe"],
    ["PfOptAdByte","平台广告 · 字节与穿山甲","PfAdsSafe"],
    ["PfOptAdAli","平台广告 · 阿里营销","PfAdsSafe"],
    ["PfOptAdSogou","平台广告 · 搜狗广告","PfAdsSafe"],
    ["PfOptAdTx","平台广告 · 腾讯广告","PfAdsSafe"],
    ["PfOptAdJd","平台广告 · 京东广告","PfAdsSafe"],
    ["PfOptAdXiaomi","平台广告 · 小米广告","PfAdsSafe"],
    ["PfOptAdHuawei","平台广告 · 华为广告","PfAdsSafe"],
    ["PfOptAdSina","平台广告 · 新浪广告","PfAdsSafe"],
    ["PfOptAdNetease","平台广告 · 网易广告","PfAdsSafe"],
    ["PfOptAdKuaishou","平台广告 · 快手广告","PfAdsSafe"],
    ["PfOptAdVideo","平台广告 · 爱奇艺与优酷广告","PfAdsSafe"],
    ["PfOptAdGoogle","平台广告 · 谷歌广告","PfAdsSafe"],
    ["PfOptAdMs","平台广告 · 微软广告","PfAdsSafe"],
    ["PfOptAdMeta","平台广告 · Meta 广告","PfAdsSafe"],
    ["PfOptAdApple","平台广告 · Apple 广告","PfAdsSafe"],
    ["PfOptDeskBroker","桌面软件与分发 · 推广结算平台入口","PfAdsSafe","鲁大师 杏仁桉"],
    ["PfOptDeskRedirect","桌面软件与分发 · 购物链接重定向","PfAdsSafe","购物返佣 链接跳转"],
    ["PfOptDeskBird","桌面软件与分发 · 小鸟壁纸电脑版入口","PfAdsSafe","桌面壁纸"],
    ["PfOptDeskBirdapp","桌面软件与分发 · 小鸟壁纸移动版入口","PfAdsSafe","手机壁纸"],
    ["PfOptDeskReader","桌面软件与分发 · 迅读 PDF 入口","PfAdsSafe","迅读PDF 阅读器"],
    ["PfOptDeskJunk","桌面软件与分发 · GO 垃圾清理入口","PfAdsSafe","GO垃圾清理"],
    ["PfOptDeskPackage","桌面软件与分发 · 下载器推广配置主机","PfAdsSafe","安装器 360推广"],
    ["PfOptDeskLoader","桌面软件与分发 · 重打包软件分发主机","PfAdsSafe","推广下载 安装器"],
    ["PfOptDeskInstaller","桌面软件与分发 · 毒霸安装组件分发主机","PfAdsSafe","金山毒霸 捆绑 3DM 安全下载 可能影响正常安装"],
    ["PfOptDeskWpstool","桌面软件与分发 · WPS 桌面组件下载主机","PfAdsSafe","WPS Office 可能影响正常组件下载"],
    ["PfOptDeskCad","桌面软件与分发 · 浩辰 CAD 看图王官网入口","PfAdsSafe","CAD看图王 可能影响正常网站和云服务"],
    ["PfOptStoreVault","商店应用独立站 · Secure PasswordVault","PfAdsSafe","密码管理"],
    ["PfOptStoreKeeper","商店应用独立站 · PrivacyKeeper","PfAdsSafe","隐私保护"],
    ["PfOptStorePrivacy","商店应用独立站 · PrivacyBrowse","PfAdsSafe"],
    ["PfOptStoreBrowse","商店应用独立站 · SafeBrowse","PfAdsSafe"],
    ["PfOptStoreGuard","商店应用独立站 · SafeGuard Browser","PfAdsSafe"],
    ["PfOptStoreShield","商店应用独立站 · PrivacyShield Browser","PfAdsSafe"],
    ["PfOptStoreStealth","商店应用独立站 · StealthGuard","PfAdsSafe"],
    ["PfOptStoreSecuri","商店应用独立站 · SecuriGuard","PfAdsSafe"],
    ["PfOptStoreGlider","商店应用独立站 · GuardGlider","PfAdsSafe"],
    ["PfOptStoreMate","商店应用独立站 · GuardMate","PfAdsSafe"],
    ["PfOptStoreNet","商店应用独立站 · NetGuard 同名商店应用站点","PfAdsSafe","Windows"],
    ["PfOptStoreMail","商店应用独立站 · SafeMail","PfAdsSafe"],
    ["PfOptStoreDomain","商店应用独立站 · SafeDomain Guardian","PfAdsSafe"],
    ["PfOptStoreSb","商店应用独立站 · StealthBrowse","PfAdsSafe"],
    ["PfOptStoreRegister","商店应用独立站 · 安装登记接口","PfAdsSafe","Windows 激活统计"],
    ["PfOptStoreLanding","商店应用独立站 · 安装落地页","PfAdsSafe","Windows 安装器"],
    ["PfOptStoreSearch","商店应用独立站 · 搜索跳转","PfAdsSafe","Windows 搜索重定向"],
    ["PfOptAddonAi","浏览器扩展风险 · 仿冒 Perplexity 的搜索跳转","PfAdsSafe","Chromium 微软安全通报 搜索重定向"],
    ["PfOptAddonWallet","浏览器扩展风险 · 仿冒钱包扩展落地页","PfAdsSafe","Firefox 钱包"],
    ["PfOptAddonCtrl","浏览器扩展风险 · ShadyPanda 配置服务","PfAdsSafe","Chrome Edge 扩展配置"],
    ["PfOptAddonReport","浏览器扩展风险 · ShadyPanda 数据上传","PfAdsSafe","Chrome Edge 浏览器跟踪"],
    ["PfOptAddonTab","浏览器扩展风险 · ShadyPanda 新标签页","PfAdsSafe","新标签页"],
    ["PfOptAddonSpoof","浏览器扩展风险 · ShadyPanda 仿冒接口","PfAdsSafe","AI 仿冒"],
    ["PfOptAlertClone","安全通报 · 仿冒火绒下载页","PfAdsSafe","假冒 仿冒 钓鱼 历史样本"],
    ["PfBilibiliCdnIntl","bilibili-cdn 国际业务","PfOverseasRegion"],
    ["PfBocIntl","boc 国际业务","PfOverseasRegion"],
    ["PfDewuIntl","dewu 国际业务","PfOverseasRegion"],
    ["PfEastmoneyIntl","eastmoney 国际业务","PfOverseasRegion"],
    ["PfIpipIntl","ipip 国际业务","PfOverseasRegion"],
    ["PfOppoIntl","oppo 国际业务","PfOverseasRegion","oneplus"],
    ["PfPinganIntl","pingan 国际业务","PfOverseasRegion"],
    ["PfVivoIntl","vivo 国际业务","PfOverseasRegion"],
    ["PfXdIntl","xd 国际业务","PfOverseasRegion","taptap"],
    ["PfCcbIntl","ccb 国际业务","PfOverseasRegion"],
    ["PfChinamobileIntl","chinamobile 国际业务","PfOverseasRegion"],
    ["PfCmbIntl","cmb 国际业务","PfOverseasRegion"],
    ["PfDeepinIntl","deepin 国际业务","PfOverseasRegion"],
    ["PfXiaomiIntl","xiaomi 国际业务","PfOverseasRegion"],
    ["PfCiticIntl","citic 国际业务","PfOverseasRegion"],
    ["PfEspressifIntl","espressif 国际业务","PfOverseasRegion"],
    ["PfXiaohongshuIntl","xiaohongshu 国际业务","PfOverseasRegion"],
    ["PfDidiIntl","didi 国际业务","PfOverseasRegion"],
    ["PfDola","dola 国际业务","PfOverseasRegion"],
    ["PfJdIntl","jd 国际业务","PfOverseasRegion"],
    ["PfChinaunicomIntl","chinaunicom 国际业务","PfOverseasRegion"],
    ["PfCtexcel","ctexcel 国际业务","PfOverseasRegion"],
    ["PfKurogamesIntl","kurogames 国际业务","PfOverseasRegion"],
    ["PfHypergryphIntl","hypergryph 国际业务","PfOverseasRegion"],
    ["PfAnkerIntl","anker 国际业务","PfOverseasRegion"],
    ["PfAuxgroupIntl","auxgroup 国际业务","PfOverseasRegion"],
    ["PfBytedanceAiCn","bytedance-ai-!cn 国际业务","PfOverseasRegion"],
    ["PfChinatelecomIntl","chinatelecom 国际业务","PfOverseasRegion"],
    ["PfGooglefcmIntl","googlefcm 国际业务","PfOverseasRegion"],
    ["PfAlibabacloudIntl","alibabacloud 国际业务","PfOverseasRegion"],
    ["PfCtripIntl","ctrip 国际业务","PfOverseasRegion"],
    ["PfAliyunIntl","aliyun 国际业务","PfOverseasRegion"],
    ["PfAirchinaIntl","airchina 国际业务","PfOverseasRegion"],
    ["PfHuaweicloudIntl","huaweicloud 国际业务","PfOverseasRegion"],
    ["PfIcbcIntl","icbc 国际业务","PfOverseasRegion"],
    ["PfHuaweiIntl","huawei 国际业务","PfOverseasRegion"],
    ["PfGithubTelemetry","GitHub · 遥测","hong-kong"],
    ["PfGoogleDrive","Google Drive · 云端硬盘","hong-kong"],
    ["PfGoogleGmail","Gmail · 邮箱","hong-kong"],
    ["PfGoogleMaps","Google Maps · 地图","hong-kong"],
    ["PfMicrosoft365","Microsoft 365 · 门户与 Office 网页版","hong-kong"],
    ["PfYoutubeMusic","YouTube Music · 音乐入口","hong-kong"],
    ["PfSteamCommunity","Steam 社区",""],
    ["PfSteamStore","Steam 商店",""],
    ["Pf0x0","0x0","hong-kong"],
    ["Pf4pda","4pda","hong-kong"],
    ["PfAdblockplus","adblockplus","hong-kong"],
    ["PfAddtoany","addtoany","hong-kong"],
    ["PfAnandtech","anandtech","hong-kong"],
    ["PfApkcombo","apkcombo","hong-kong"],
    ["PfAptoide","aptoide","hong-kong"],
    ["PfBetterexplained","betterexplained","hong-kong"],
    ["PfBrilliant","brilliant","hong-kong"],
    ["PfBtdig","btdig","hong-kong"],
    ["PfCasimages","casimages","hong-kong"],
    ["PfCerebras","cerebras","hong-kong"],
    ["PfChatango","chatango","hong-kong"],
    ["PfChinapower","chinapower","hong-kong"],
    ["PfCloudconvert","cloudconvert","hong-kong"],
    ["PfCode","code","hong-kong"],
    ["PfCodecademy","codecademy","hong-kong"],
    ["PfCodeforces","codeforces","hong-kong"],
    ["PfComfyUiLauncher","comfy-ui-launcher","hong-kong"],
    ["PfCraigslist","craigslist","hong-kong"],
    ["PfCuttly","cuttly","hong-kong"],
    ["PfDecryptipastore","decryptipastore","hong-kong"],
    ["PfDemonoid","demonoid","hong-kong"],
    ["PfEbuyer","ebuyer","hong-kong"],
    ["PfEgghead","egghead","hong-kong"],
    ["PfElectron","electron","hong-kong"],
    ["PfEpicbrowser","epicbrowser","hong-kong"],
    ["PfEvernote","evernote","hong-kong"],
    ["PfFanfiction","fanfiction","hong-kong"],
    ["PfFaststone","faststone","hong-kong"],
    ["PfFeedly","feedly","hong-kong"],
    ["PfFontexplorer","fontexplorer","hong-kong"],
    ["PfFontsinuse","fontsinuse","hong-kong"],
    ["PfFreecodecamp","freecodecamp","hong-kong"],
    ["PfFreenode","freenode","hong-kong"],
    ["PfGandi","gandi","hong-kong"],
    ["PfGfycat","gfycat","hong-kong"],
    ["PfGlyphs","glyphs","hong-kong"],
    ["PfGofundme","gofundme","hong-kong"],
    ["PfGravatar","gravatar","hong-kong"],
    ["PfGroq","groq","hong-kong"],
    ["PfHuanghuagang","huanghuagang","hong-kong"],
    ["PfHurricaneelectric","hurricaneelectric","hong-kong"],
    ["PfIina","iina","hong-kong"],
    ["PfImagebam","imagebam","hong-kong"],
    ["PfImagetwist","imagetwist","hong-kong"],
    ["PfInfrapedia","infrapedia","hong-kong"],
    ["PfInoreader","inoreader","hong-kong"],
    ["PfJiyukobo","jiyukobo","hong-kong"],
    ["PfKernel","kernel","hong-kong"],
    ["PfKick","kick","hong-kong"],
    ["PfKindle4rss","kindle4rss","hong-kong"],
    ["PfLaracasts","laracasts","hong-kong"],
    ["PfLavteam","lavteam","hong-kong"],
    ["PfLifewire","lifewire","hong-kong"],
    ["PfLinotype","linotype","hong-kong"],
    ["PfLinux","linux","hong-kong"],
    ["PfLowiro","lowiro","hong-kong"],
    ["PfMasterclass","masterclass","hong-kong"],
    ["PfMetacritic","metacritic","hong-kong"],
    ["PfMiraheze","miraheze","hong-kong"],
    ["PfMocha","mocha","hong-kong"],
    ["PfModrinth","modrinth","hong-kong"],
    ["PfMytvsuper","mytvsuper","hong-kong"],
    ["PfMzed","mzed","hong-kong"],
    ["PfNeuralink","neuralink","hong-kong"],
    ["PfNodejs","nodejs","hong-kong"],
    ["PfOpencollective","opencollective","hong-kong"],
    ["PfPaskoocheh","paskoocheh","hong-kong"],
    ["PfPastebin","pastebin","hong-kong"],
    ["PfPbs","pbs","hong-kong"],
    ["PfPingpe","pingpe","hong-kong"],
    ["PfPixhost","pixhost","hong-kong"],
    ["PfPstorage","pstorage","hong-kong"],
    ["PfQuantil","quantil","hong-kong"],
    ["PfReurl","reurl","hong-kong"],
    ["PfRsshub","rsshub","hong-kong"],
    ["PfSetapp","setapp","hong-kong"],
    ["PfSharethis","sharethis","hong-kong"],
    ["PfShorturl","shorturl","hong-kong"],
    ["PfSitepoint","sitepoint","hong-kong"],
    ["PfSkillshare","skillshare","hong-kong"],
    ["PfSmena","smena","hong-kong"],
    ["PfSpacemail","spacemail","hong-kong"],
    ["PfStarfieldtech","starfieldtech","hong-kong"],
    ["PfSteamunlocked","steamunlocked","hong-kong"],
    ["PfSteemit","steemit","hong-kong"],
    ["PfSvp","svp","hong-kong"],
    ["PfTaboola","taboola","hong-kong"],
    ["PfTechtimes","techtimes","hong-kong"],
    ["PfTempMail","temp-mail","hong-kong"],
    ["PfTheboringcompany","theboringcompany","hong-kong"],
    ["PfTidelift","tidelift","hong-kong"],
    ["PfTinyurl","tinyurl","hong-kong"],
    ["PfTorproject","torproject","hong-kong"],
    ["PfTrustwallet","trustwallet","hong-kong"],
    ["PfTrustwave","trustwave","hong-kong"],
    ["PfTsquare","tsquare","hong-kong"],
    ["PfTumblr","tumblr","hong-kong"],
    ["PfTvdb","tvdb","hong-kong"],
    ["PfTwca","twca","hong-kong"],
    ["PfTypenetwork","typenetwork","hong-kong"],
    ["PfTypography","typography","hong-kong"],
    ["PfUdacity","udacity","hong-kong"],
    ["PfVultr","vultr","hong-kong"],
    ["PfW3schools","w3schools","hong-kong"],
    ["PfWebtype","webtype","hong-kong"],
    ["PfWikihow","wikihow","hong-kong"],
    ["PfWindy","windy","hong-kong"],
    ["PfWish","wish","hong-kong"],
    ["PfXdty","xdty","hong-kong"],
    ["PfXingrz","xingrz","hong-kong"],
    ["PfYnoproject","ynoproject","hong-kong"],
    ["PfZotero","zotero","hong-kong"],
    ["Pf4plebs","4plebs","hong-kong"],
    ["Pf7tv","7tv","hong-kong"],
    ["Pf928plus","928plus","hong-kong"],
    ["PfAccuweather","accuweather","hong-kong"],
    ["PfActalis","actalis","hong-kong"],
    ["PfAdblock","adblock","hong-kong"],
    ["PfAfp","afp","hong-kong"],
    ["PfAnonV","anon-v","hong-kong"],
    ["PfAp","ap","hong-kong"],
    ["PfApa","apa","hong-kong"],
    ["PfApkmirror","apkmirror","hong-kong"],
    ["PfArtstation","artstation","hong-kong"],
    ["PfAsproex","asproex","hong-kong"],
    ["PfBandcamp","bandcamp","hong-kong"],
    ["PfBdsmhub","bdsmhub","hong-kong"],
    ["PfBetboom","betboom","hong-kong"],
    ["PfBitflyer","bitflyer","hong-kong"],
    ["PfBlurams","blurams","hong-kong"],
    ["PfBooks","books","hong-kong"],
    ["PfBoomerang","boomerang","hong-kong"],
    ["PfBootstrap","bootstrap","hong-kong"],
    ["PfBoslife","boslife","hong-kong"],
    ["PfBoxun","boxun","hong-kong"],
    ["PfBuymeacoffee","buymeacoffee","hong-kong"],
    ["PfCSpan","c-span","hong-kong"],
    ["PfCamwhores","camwhores","hong-kong"],
    ["PfCatchplay","catchplay","hong-kong"],
    ["PfCdn77","cdn77","hong-kong"],
    ["PfCeno","ceno","hong-kong"],
    ["PfCertinomis","certinomis","hong-kong"],
    ["PfChegg","chegg","hong-kong"],
    ["PfChesscom","chesscom","hong-kong"],
    ["PfCitizenlab","citizenlab","hong-kong"],
    ["PfCloudflareIpfs","cloudflare-ipfs","hong-kong"],
    ["PfCloudinary","cloudinary","hong-kong"],
    ["PfCloudns","cloudns","hong-kong"],
    ["PfCodeberg","codeberg","hong-kong"],
    ["PfComodo","comodo","hong-kong"],
    ["PfContentful","contentful","hong-kong"],
    ["PfCoupang","coupang","hong-kong"],
    ["PfCsis","csis","hong-kong"],
    ["PfCuinc","cuinc","hong-kong"],
    ["PfCurseforge","curseforge","hong-kong"],
    ["PfCybertrust","cybertrust","hong-kong"],
    ["PfCylink","cylink","hong-kong"],
    ["PfDandanplay","dandanplay","hong-kong"],
    ["PfDandanzan","dandanzan","hong-kong"],
    ["PfDeezer","deezer","hong-kong"],
    ["PfDeribit","deribit","hong-kong"],
    ["PfDigitalplayground","digitalplayground","hong-kong"],
    ["PfDmit","dmit","hong-kong"],
    ["PfDoi","doi","hong-kong"],
    ["PfDribbble","dribbble","hong-kong"],
    ["PfDuyaoss","duyaoss","hong-kong"],
    ["PfDw","dw","hong-kong"],
    ["PfEdx","edx","hong-kong"],
    ["PfEneba","eneba","hong-kong"],
    ["PfEntermediadb","entermediadb","hong-kong"],
    ["PfFans66","fans66","hong-kong"],
    ["PfFastlane","fastlane","hong-kong"],
    ["PfFilimo","filimo","hong-kong"],
    ["PfFlatpak","flatpak","hong-kong"],
    ["PfFlibusta","flibusta","hong-kong"],
    ["PfFlowwow","flowwow","hong-kong"],
    ["PfFontawesome","fontawesome","hong-kong"],
    ["PfFonts","fonts","hong-kong"],
    ["PfForbes","forbes","hong-kong"],
    ["PfFreebuff","freebuff","hong-kong"],
    ["PfFzdm","fzdm","hong-kong"],
    ["PfGgsel","ggsel","hong-kong"],
    ["PfGiffgaff","giffgaff","hong-kong"],
    ["PfGitbook","gitbook","hong-kong"],
    ["PfGlobalvoices","globalvoices","hong-kong"],
    ["PfGoodreads","goodreads","hong-kong"],
    ["PfGoqsystem","goqsystem","hong-kong"],
    ["PfGrafanalabs","grafanalabs","hong-kong"],
    ["PfHabr","habr","hong-kong"],
    ["PfHaveibeenpwned","haveibeenpwned","hong-kong"],
    ["PfHeyzo","heyzo","hong-kong"],
    ["PfHitun","hitun","hong-kong"],
    ["PfHkgolden","hkgolden","hong-kong"],
    ["PfHm","hm","hong-kong"],
    ["PfHomebrew","homebrew","hong-kong"],
    ["PfHomedepot","homedepot","hong-kong"],
    ["PfHongkongpost","hongkongpost","hong-kong"],
    ["PfHubblephone","hubblephone","hong-kong"],
    ["PfHumblebundle","humblebundle","hong-kong"],
    ["PfIllgames","illgames","hong-kong"],
    ["PfIllusion","illusion","hong-kong"],
    ["PfImageshack","imageshack","hong-kong"],
    ["PfImgix","imgix","hong-kong"],
    ["PfIsgd","isgd","hong-kong"],
    ["PfItchio","itchio","hong-kong"],
    ["PfIxsystems","ixsystems","hong-kong"],
    ["PfIyf","iyf","hong-kong"],
    ["PfJavcc","javcc","hong-kong"],
    ["PfJavwide","javwide","hong-kong"],
    ["PfJohren","johren","hong-kong"],
    ["PfKeybase","keybase","hong-kong"],
    ["PfKhanacademy","khanacademy","hong-kong"],
    ["PfKingkonglive","kingkonglive","hong-kong"],
    ["PfKodi","kodi","hong-kong"],
    ["PfKonachan","konachan","hong-kong"],
    ["PfKraken","kraken","hong-kong"],
    ["PfKubakuba","kubakuba","hong-kong"],
    ["PfKubernetes","kubernetes","hong-kong"],
    ["PfKucoin","kucoin","hong-kong"],
    ["PfLantern","lantern","hong-kong"],
    ["PfLethalhardcore","lethalhardcore","hong-kong"],
    ["PfLiberapay","liberapay","hong-kong"],
    ["PfLibrewolf","librewolf","hong-kong"],
    ["PfLihkg","lihkg","hong-kong"],
    ["PfLinguee","linguee","hong-kong"],
    ["PfLinuxdo","linuxdo","hong-kong"],
    ["PfLisiku","lisiku","hong-kong"],
    ["PfLivejournal","livejournal","hong-kong"],
    ["PfLiveperson","liveperson","hong-kong"],
    ["PfLocalbitcoins","localbitcoins","hong-kong"],
    ["PfLondonreal","londonreal","hong-kong"],
    ["PfLtn","ltn","hong-kong"],
    ["PfManhuagui","manhuagui","hong-kong"],
    ["PfManoto","manoto","hong-kong"],
    ["PfManus","manus","hong-kong"],
    ["PfMapbox","mapbox","hong-kong"],
    ["PfMedium","medium","hong-kong"],
    ["PfMeduza","meduza","hong-kong"],
    ["PfMobile01","mobile01","hong-kong"],
    ["PfMongodb","mongodb","hong-kong"],
    ["PfMorisawa","morisawa","hong-kong"],
    ["PfMosmetro","mosmetro","hong-kong"],
    ["PfMoxing","moxing","hong-kong"],
    ["PfMsi","msi","hong-kong"],
    ["PfMubi","mubi","hong-kong"],
    ["PfMusixmatch","musixmatch","hong-kong"],
    ["PfMydirtyhobby","mydirtyhobby","hong-kong"],
    ["PfMyfonts","myfonts","hong-kong"],
    ["PfMyofficeRu","myoffice-ru","hong-kong"],
    ["PfMyradio","myradio","hong-kong"],
    ["PfNeowin","neowin","hong-kong"],
    ["PfNewegg","newegg","hong-kong"],
    ["PfNewgrounds","newgrounds","hong-kong"],
    ["PfNexo","nexo","hong-kong"],
    ["PfNexusmods","nexusmods","hong-kong"],
    ["PfNginx","nginx","hong-kong"],
    ["PfNikkanGendai","nikkan-gendai","hong-kong"],
    ["PfNist","nist","hong-kong"],
    ["PfNordstrom","nordstrom","hong-kong"],
    ["PfNordvpn","nordvpn","hong-kong"],
    ["PfNutaku","nutaku","hong-kong"],
    ["PfNyaa","nyaa","hong-kong"],
    ["PfOkaapps","okaapps","hong-kong"],
    ["PfOp","op","hong-kong"],
    ["PfOpenrec","openrec","hong-kong"],
    ["PfOpenweather","openweather","hong-kong"],
    ["PfOpenwrt","openwrt","hong-kong"],
    ["PfOrganicmaps","organicmaps","hong-kong"],
    ["PfOskelly","oskelly","hong-kong"],
    ["PfPagecdn","pagecdn","hong-kong"],
    ["PfPandanet","pandanet","hong-kong"],
    ["PfPaofuyun","paofuyun","hong-kong"],
    ["PfPawchive","pawchive","hong-kong"],
    ["PfOsu","osu","hong-kong"],
    ["PfPeppy","peppy","hong-kong"],
    ["PfPinggy","pinggy","hong-kong"],
    ["PfPingsx","pingsx","hong-kong"],
    ["PfPinkcore","pinkcore","hong-kong"],
    ["PfPlaycover","playcover","hong-kong"],
    ["PfPlutotv","plutotv","hong-kong"],
    ["PfPocketcasts","pocketcasts","hong-kong"],
    ["PfPoe","poe","hong-kong"],
    ["PfPolocloud","polocloud","hong-kong"],
    ["PfPolymer","polymer","hong-kong"],
    ["PfPornpros","pornpros","hong-kong"],
    ["PfPostimages","postimages","hong-kong"],
    ["PfProjectsekai","projectsekai","hong-kong"],
    ["PfProquest","proquest","hong-kong"],
    ["PfPubmatic","pubmatic","hong-kong"],
    ["PfQt","qt","hong-kong"],
    ["PfReabble","reabble","hong-kong"],
    ["PfRealitykings","realitykings","hong-kong"],
    ["PfRealtype","realtype","hong-kong"],
    ["PfRebrandly","rebrandly","hong-kong"],
    ["PfRedhat","redhat","hong-kong"],
    ["PfRedis","redis","hong-kong"],
    ["PfRthk","rthk","hong-kong"],
    ["PfRuby","ruby","hong-kong"],
    ["PfRuleoflaw","ruleoflaw","hong-kong"],
    ["PfRumble","rumble","hong-kong"],
    ["PfRuten","ruten","hong-kong"],
    ["PfSafepal","safepal","hong-kong"],
    ["PfScala","scala","hong-kong"],
    ["PfSciencedirect","sciencedirect","PfOverseasRegion"],
    ["PfScmp","scmp","hong-kong"],
    ["PfSehuatang","sehuatang","hong-kong"],
    ["PfServicepipe","servicepipe","hong-kong"],
    ["PfSetn","setn","hong-kong"],
    ["PfShadowsockscom","shadowsockscom","hong-kong"],
    ["PfShireyishunjian","shireyishunjian","hong-kong"],
    ["PfShowtimeanytime","showtimeanytime","hong-kong"],
    ["PfSkyeng","skyeng","hong-kong"],
    ["PfSmtiaojiaoshi","smtiaojiaoshi","hong-kong"],
    ["PfSnapcraft","snapcraft","hong-kong"],
    ["PfSoftether","softether","hong-kong"],
    ["PfSokolov","sokolov","hong-kong"],
    ["PfSourcehut","sourcehut","hong-kong"],
    ["PfSoyjakparty","soyjakparty","hong-kong"],
    ["PfSpaceship","spaceship","hong-kong"],
    ["PfSpacex","spacex","hong-kong"],
    ["PfSpiceworks","spiceworks","hong-kong"],
    ["PfSquirrelvpn","squirrelvpn","hong-kong"],
    ["PfSslcom","sslcom","hong-kong"],
    ["PfSt","st","hong-kong"],
    ["PfStackpath","stackpath","hong-kong"],
    ["PfStartpage","startpage","hong-kong"],
    ["PfStreamable","streamable","hong-kong"],
    ["PfSubscene","subscene","hong-kong"],
    ["PfSurflite","surflite","hong-kong"],
    ["PfSurugaYa","suruga-ya","hong-kong"],
    ["PfSymantec","symantec","hong-kong"],
    ["PfTechpowerup","techpowerup","hong-kong"],
    ["PfTed","ted","hong-kong"],
    ["PfTheinitium","theinitium","hong-kong"],
    ["PfTokyoSports","tokyo-sports","hong-kong"],
    ["PfTranslatewiki","translatewiki","hong-kong"],
    ["PfTrello","trello","hong-kong"],
    ["PfTube8","tube8","hong-kong"],
    ["PfTypekit","typekit","hong-kong"],
    ["PfUdemy","udemy","hong-kong"],
    ["PfUsersdrive","usersdrive","hong-kong"],
    ["PfV8","v8","hong-kong"],
    ["PfVolmoe","volmoe","hong-kong"],
    ["PfWallhaven","wallhaven","hong-kong"],
    ["PfWatchout","watchout","hong-kong"],
    ["PfWhoosh","whoosh","hong-kong"],
    ["PfWikidot","wikidot","hong-kong"],
    ["PfWise","wise","PfOverseasRegion"],
    ["PfWwe","wwe","hong-kong"],
    ["PfWynd","wynd","hong-kong"],
    ["PfYcombinator","ycombinator","hong-kong"],
    ["PfYoujizz","youjizz","hong-kong"],
    ["PfZ3xTeam","z3x-team","hong-kong"],
    ["PfZeplin","zeplin","hong-kong"],
    ["Pf4chan","4chan","hong-kong"],
    ["Pf5ch","5ch","hong-kong"],
    ["PfAcer","acer","hong-kong"],
    ["PfAddthis","addthis","hong-kong"],
    ["PfAerogard","aerogard","hong-kong"],
    ["PfAmazontrust","amazontrust","hong-kong"],
    ["PfAparat","aparat","hong-kong"],
    ["PfAsobo","asobo","hong-kong"],
    ["PfAviasales","aviasales","hong-kong"],
    ["PfAvmoo","avmoo","hong-kong"],
    ["PfBamtech","bamtech","hong-kong"],
    ["PfBangumi","bangumi","hong-kong"],
    ["PfBestchange","bestchange","hong-kong"],
    ["PfBitly","bitly","hong-kong"],
    ["PfBitsquare","bitsquare","hong-kong"],
    ["PfBlender","blender","hong-kong"],
    ["PfBluearchive","bluearchive","hong-kong"],
    ["PfBluesky","bluesky","hong-kong"],
    ["PfBooking","booking","hong-kong"],
    ["PfCavporn","cavporn","hong-kong"],
    ["PfCdek","cdek","hong-kong"],
    ["PfCertum","certum","hong-kong"],
    ["PfCk101","ck101","hong-kong"],
    ["PfClearasil","clearasil","hong-kong"],
    ["PfClearbit","clearbit","hong-kong"],
    ["PfClips4sale","clips4sale","hong-kong"],
    ["PfClubhouse","clubhouse","hong-kong"],
    ["PfCnbc","cnbc","hong-kong"],
    ["PfCnbeta","cnbeta","hong-kong"],
    ["PfCoinone","coinone","hong-kong"],
    ["PfCoomer","coomer","hong-kong"],
    ["PfCostco","costco","hong-kong"],
    ["PfDailymotion","dailymotion","hong-kong"],
    ["PfDart","dart","hong-kong"],
    ["PfDebian","debian","hong-kong"],
    ["PfDeviantart","deviantart","hong-kong"],
    ["PfDiscourse","discourse","hong-kong"],
    ["PfDiscoveryplus","discoveryplus","hong-kong"],
    ["PfDivar","divar","hong-kong"],
    ["PfDmmPorn","dmm-porn","hong-kong"],
    ["PfDslreports","dslreports","hong-kong"],
    ["PfDsnHost","dsn-host","hong-kong"],
    ["PfEduhk","eduhk","hong-kong"],
    ["PfElevenlabs","elevenlabs","hong-kong"],
    ["PfEmbedly","embedly","hong-kong"],
    ["PfEscapefromtarkov","escapefromtarkov","hong-kong"],
    ["PfEsri","esri","hong-kong"],
    ["PfFaceit","faceit","hong-kong"],
    ["PfFflogs","fflogs","hong-kong"],
    ["PfFibank","fibank","hong-kong"],
    ["PfFlutter","flutter","hong-kong"],
    ["PfFlyio","flyio","hong-kong"],
    ["PfFormula1","formula1","hong-kong"],
    ["PfFtv","ftv","hong-kong"],
    ["PfFunpay","funpay","hong-kong"],
    ["PfGamesplanet","gamesplanet","hong-kong"],
    ["PfHaskell","haskell","hong-kong"],
    ["PfHcaptcha","hcaptcha","hong-kong"],
    ["PfHkbu","hkbu","hong-kong"],
    ["PfHkedcity","hkedcity","hong-kong"],
    ["PfIcloudprivaterelay","icloudprivaterelay","PfOverseasRegion"],
    ["PfIdecoRu","ideco-ru","hong-kong"],
    ["PfIdentrust","identrust","hong-kong"],
    ["PfImagecurl","imagecurl","hong-kong"],
    ["PfImgbb","imgbb","hong-kong"],
    ["PfImgur","imgur","hong-kong"],
    ["PfInfowars","infowars","hong-kong"],
    ["PfInshot","inshot","hong-kong"],
    ["PfInternetArchive","internet-archive","hong-kong"],
    ["PfJable","jable","hong-kong"],
    ["PfJava","java","hong-kong"],
    ["PfJavbus","javbus","hong-kong"],
    ["PfJetbrainsAi","jetbrains-ai","hong-kong"],
    ["PfJquery","jquery","hong-kong"],
    ["PfJsdelivr","jsdelivr","hong-kong"],
    ["PfJustav","justav","hong-kong"],
    ["PfKemono","kemono","hong-kong"],
    ["PfKktv","kktv","hong-kong"],
    ["PfLastpass","lastpass","hong-kong"],
    ["PfLetsencrypt","letsencrypt","hong-kong"],
    ["PfLighter","lighter","hong-kong"],
    ["PfLocalizejs","localizejs","hong-kong"],
    ["PfLouisvuitton","louisvuitton","hong-kong"],
    ["PfMixi","mixi","hong-kong"],
    ["PfMvideo","mvideo","hong-kong"],
    ["PfN26","n26","hong-kong"],
    ["PfN3ro","n3ro","hong-kong"],
    ["PfNetflav","netflav","hong-kong"],
    ["PfNexitally","nexitally","hong-kong"],
    ["PfNicegram","nicegram","hong-kong"],
    ["PfNpmjs","npmjs","PfOverseasRegion"],
    ["PfNypost","nypost","hong-kong"],
    ["PfOgury","ogury","hong-kong"],
    ["PfPlayboy","playboy","hong-kong"],
    ["PfPositiveTechnologies","positive-technologies","hong-kong"],
    ["PfPtt","ptt","hong-kong"],
    ["PfPugpig","pugpig","hong-kong"],
    ["PfQuip","quip","hong-kong"],
    ["PfRadiko","radiko","hong-kong"],
    ["PfRegru","regru","hong-kong"],
    ["PfScaleflex","scaleflex","hong-kong"],
    ["PfScenesource","scenesource","hong-kong"],
    ["PfScp","scp","hong-kong"],
    ["PfSecom","secom","hong-kong"],
    ["PfSlideshare","slideshare","hong-kong"],
    ["PfSoundcloud","soundcloud","hong-kong"],
    ["PfSpankbang","spankbang","hong-kong"],
    ["PfSsrcloud","ssrcloud","hong-kong"],
    ["PfSteaminventoryhelper","steaminventoryhelper","hong-kong"],
    ["PfStraitsx","straitsx","hong-kong"],
    ["PfStrikingly","strikingly","hong-kong"],
    ["PfSwag","swag","hong-kong"],
    ["PfT2Ru","t2-ru","hong-kong"],
    ["PfTailscale","tailscale","hong-kong"],
    ["PfTarget","target","hong-kong"],
    ["PfTeamspeak","teamspeak","hong-kong"],
    ["PfTelekom","telekom","hong-kong"],
    ["PfTermux","termux","hong-kong"],
    ["PfThetype","thetype","hong-kong"],
    ["PfTidal","tidal","hong-kong"],
    ["PfTokyoToshokan","tokyo-toshokan","hong-kong"],
    ["PfTonec","tonec","hong-kong"],
    ["PfTor","tor","hong-kong"],
    ["PfTrackernetwork","trackernetwork","hong-kong"],
    ["PfTruyenHentai","truyen-hentai","hong-kong"],
    ["PfTwilio","twilio","hong-kong"],
    ["PfUber","uber","hong-kong"],
    ["PfV2ray","v2ray","hong-kong"],
    ["PfVpngate","vpngate","hong-kong"],
    ["PfVrcdn","vrcdn","hong-kong"],
    ["PfVrchat","vrchat","hong-kong"],
    ["PfWinline","winline","hong-kong"],
    ["PfWistia","wistia","hong-kong"],
    ["PfYoumind","youmind","hong-kong"],
    ["PfZaobao","zaobao","hong-kong"],
    ["PfZynga","zynga","hong-kong"],
    ["Pf2ch","2ch","hong-kong"],
    ["Pf54647","54647","hong-kong"],
    ["PfAbc","abc","hong-kong"],
    ["PfAdjust","adjust","hong-kong"],
    ["PfAnaconda","anaconda","hong-kong"],
    ["PfApplePodcasts","apple-podcasts","hong-kong"],
    ["PfArchiveofourown","archiveofourown","hong-kong"],
    ["PfArphic","arphic","hong-kong"],
    ["PfAsus","asus","hong-kong"],
    ["PfBarrons","barrons","hong-kong"],
    ["PfBilibili2","bilibili2","hong-kong"],
    ["PfBoboporn","boboporn","hong-kong"],
    ["PfBttzyw","bttzyw","hong-kong"],
    ["PfCityuHk","cityu-hk","hong-kong"],
    ["PfCloudcone","cloudcone","hong-kong"],
    ["PfCollabora","collabora","hong-kong"],
    ["PfComfy","comfy","hong-kong"],
    ["PfCoursera","coursera","hong-kong"],
    ["PfCreativecommons","creativecommons","hong-kong"],
    ["PfDcard","dcard","hong-kong"],
    ["PfDisqus","disqus","hong-kong"],
    ["PfDlercloud","dlercloud","hong-kong"],
    ["PfDowjones","dowjones","hong-kong"],
    ["PfDzen","dzen","hong-kong"],
    ["PfEconomist","economist","hong-kong"],
    ["PfEmbark","embark","hong-kong"],
    ["PfEmojipedia","emojipedia","hong-kong"],
    ["PfEnvato","envato","hong-kong"],
    ["PfEthereum","ethereum","hong-kong"],
    ["PfFDroid","f-droid","hong-kong"],
    ["PfFonbet","fonbet","hong-kong"],
    ["PfFontshop","fontshop","hong-kong"],
    ["PfGimy","gimy","hong-kong"],
    ["PfHentaivn","hentaivn","hong-kong"],
    ["PfHku","hku","hong-kong"],
    ["PfHkust","hkust","hong-kong"],
    ["PfImperialcollege","imperialcollege","hong-kong"],
    ["PfIntercom","intercom","hong-kong"],
    ["PfJaponx","japonx","hong-kong"],
    ["PfJfrog","jfrog","hong-kong"],
    ["PfJustmysocks","justmysocks","hong-kong"],
    ["PfKaggle","kaggle","hong-kong"],
    ["PfLastfm","lastfm","hong-kong"],
    ["PfLigastavok","ligastavok","hong-kong"],
    ["PfMadshi","madshi","hong-kong"],
    ["PfMagnit","magnit","hong-kong"],
    ["PfMailcom","mailcom","hong-kong"],
    ["PfMatters","matters","hong-kong"],
    ["PfMikrotik","mikrotik","hong-kong"],
    ["PfMit","mit","hong-kong"],
    ["PfMomo","momo","hong-kong"],
    ["PfNationalgeographic","nationalgeographic","hong-kong"],
    ["PfNewsmax","newsmax","hong-kong"],
    ["PfNhk","nhk","hong-kong"],
    ["PfNicRu","nic-ru","hong-kong"],
    ["PfNudevista","nudevista","hong-kong"],
    ["PfOkko","okko","hong-kong"],
    ["PfOnekey","onekey","hong-kong"],
    ["PfOpensourceinsights","opensourceinsights","hong-kong"],
    ["PfOpenspeedtest","openspeedtest","hong-kong"],
    ["PfPatreon","patreon","hong-kong"],
    ["PfPiratebay","piratebay","hong-kong"],
    ["PfPlex","plex","hong-kong"],
    ["PfProjectmoon","projectmoon","hong-kong"],
    ["PfProjectpoi","projectpoi","hong-kong"],
    ["PfPubg","pubg","hong-kong"],
    ["PfPurikonejp","purikonejp","hong-kong"],
    ["PfQwant","qwant","hong-kong"],
    ["PfReadthedocs","readthedocs","hong-kong"],
    ["PfReuters","reuters","hong-kong"],
    ["PfRust","rust","PfOverseasRegion"],
    ["PfRutube","rutube","hong-kong"],
    ["PfSegment","segment","hong-kong"],
    ["PfSentry","sentry","hong-kong"],
    ["PfSnk","snk","hong-kong"],
    ["PfSourceforge","sourceforge","hong-kong"],
    ["PfStandardchartered","standardchartered","hong-kong"],
    ["PfSupersonic","supersonic","hong-kong"],
    ["PfSwift","swift","hong-kong"],
    ["PfTaylorfrancis","taylorfrancis","hong-kong"],
    ["PfTex","tex","hong-kong"],
    ["PfTmdb","tmdb","hong-kong"],
    ["PfTubi","tubi","hong-kong"],
    ["PfUbuntu","ubuntu","hong-kong"],
    ["PfUdn","udn","hong-kong"],
    ["PfUnext","unext","hong-kong"],
    ["PfUoliv","uoliv","hong-kong"],
    ["PfWebflow","webflow","hong-kong"],
    ["PfWindsurf","windsurf","hong-kong"],
    ["PfWisekey","wisekey","hong-kong"],
    ["PfXda","xda","hong-kong"],
    ["PfZb","zb","hong-kong"],
    ["PfAmc","amc","hong-kong"],
    ["PfAppleIntelligence","apple-intelligence",""],
    ["PfAttwatchtv","attwatchtv","hong-kong"],
    ["PfAutoru","autoru","hong-kong"],
    ["PfAvito","avito","hong-kong"],
    ["PfAwempire","awempire","hong-kong"],
    ["PfBahamut","bahamut","PfOverseasRegion"],
    ["PfBitwarden","bitwarden","hong-kong"],
    ["PfBongacams","bongacams","hong-kong"],
    ["PfBorneoschematics","borneoschematics","hong-kong"],
    ["PfBoylove","boylove","hong-kong"],
    ["PfBrazzers","brazzers","hong-kong"],
    ["PfBuypass","buypass","hong-kong"],
    ["PfCabletv","cabletv","hong-kong"],
    ["PfChatwhores","chatwhores","hong-kong"],
    ["PfClarivate","clarivate","hong-kong"],
    ["PfCnet","cnet","hong-kong"],
    ["PfCorel","corel","hong-kong"],
    ["PfDuolingo","duolingo","hong-kong"],
    ["PfDyna","dyna","hong-kong"],
    ["PfFansta","fansta","hong-kong"],
    ["PfFlickr","flickr","hong-kong"],
    ["PfForza","forza","hong-kong"],
    ["PfFramer","framer","hong-kong"],
    ["PfGannett","gannett","hong-kong"],
    ["PfGodaddy","godaddy","hong-kong"],
    ["PfHinetEca","hinet-eca","hong-kong"],
    ["PfImdb","imdb","hong-kong"],
    ["PfJavdb","javdb","hong-kong"],
    ["PfJkf","jkf","hong-kong"],
    ["PfKinopoisk","kinopoisk","hong-kong"],
    ["PfKkbox","kkbox","hong-kong"],
    ["PfKodik","kodik","hong-kong"],
    ["PfLaunchpad","launchpad","hong-kong"],
    ["PfMetart","metart","hong-kong"],
    ["PfMxroute","mxroute","hong-kong"],
    ["PfNetcraze","netcraze","hong-kong"],
    ["PfOan","oan","hong-kong"],
    ["PfOpenx","openx","hong-kong"],
    ["PfPanasonic","panasonic","hong-kong"],
    ["PfPerl","perl","hong-kong"],
    ["PfPolyu","polyu","hong-kong"],
    ["PfRedotpay","redotpay","hong-kong"],
    ["PfRedtube","redtube","hong-kong"],
    ["PfRemnawave","remnawave","hong-kong"],
    ["PfSling","sling","hong-kong"],
    ["PfSpringer","springer","PfOverseasRegion"],
    ["PfSymantecPki","symantec-pki","hong-kong"],
    ["PfTeamviewer","teamviewer","hong-kong"],
    ["PfTver","tver","PfOverseasRegion"],
    ["PfWink","wink","hong-kong"],
    ["PfXnxx","xnxx","hong-kong"],
    ["PfXvideos","xvideos","hong-kong"],
    ["PfZhimeishe","zhimeishe","hong-kong"],
    ["Pf2kgames","2kgames","hong-kong"],
    ["PfAmd","amd","hong-kong"],
    ["PfAmp","amp","hong-kong"],
    ["PfApkpure","apkpure","hong-kong"],
    ["PfArchlinux","archlinux","hong-kong"],
    ["PfBethesda","bethesda","hong-kong"],
    ["PfBraveux","braveux","hong-kong"],
    ["PfCambridge","cambridge","hong-kong"],
    ["PfCanva","canva","hong-kong"],
    ["PfCygames","cygames","hong-kong"],
    ["PfDigitalocean","digitalocean","hong-kong"],
    ["PfFedora","fedora","hong-kong"],
    ["PfFicbook","ficbook","hong-kong"],
    ["PfGemfury","gemfury","hong-kong"],
    ["PfHentaichen","hentaichen","hong-kong"],
    ["PfHinet","hinet","hong-kong"],
    ["PfHkbn","hkbn","hong-kong"],
    ["PfHotstar","hotstar","hong-kong"],
    ["PfIcable","icable","hong-kong"],
    ["PfJwplayer","jwplayer","hong-kong"],
    ["PfLumion","lumion","hong-kong"],
    ["PfMeadjohnson","meadjohnson","hong-kong"],
    ["PfMicrosoftPki","microsoft-pki","hong-kong"],
    ["PfMojang","mojang","hong-kong"],
    ["PfNexon","nexon","hong-kong"],
    ["PfNikke","nikke","hong-kong"],
    ["PfNikkei","nikkei","hong-kong"],
    ["PfNow","now","hong-kong"],
    ["PfOreilly","oreilly","hong-kong"],
    ["PfPicsee","picsee","hong-kong"],
    ["PfProgress","progress","hong-kong"],
    ["PfPython","python","PfOverseasRegion"],
    ["PfQuora","quora","hong-kong"],
    ["PfRoku","roku","hong-kong"],
    ["PfSciHub","sci-hub","hong-kong"],
    ["PfSonemic","sonemic","hong-kong"],
    ["PfStarplus","starplus","hong-kong"],
    ["PfTilda","tilda","hong-kong"],
    ["PfTutanota","tutanota","hong-kong"],
    ["PfViber","viber","hong-kong"],
    ["PfWbgames","wbgames","hong-kong"],
    ["PfYunlaopo","yunlaopo","hong-kong"],
    ["PfZendesk","zendesk","hong-kong"],
    ["Pf6park","6park","hong-kong"],
    ["Pf9to5","9to5","hong-kong"],
    ["PfAljazeera","aljazeera","hong-kong"],
    ["PfArchivetoday","archivetoday","hong-kong"],
    ["PfAsahi","asahi","hong-kong"],
    ["PfAvaxhome","avaxhome","hong-kong"],
    ["PfBandwagonhost","bandwagonhost","hong-kong"],
    ["PfCdprojekt","cdprojekt","hong-kong"],
    ["PfCern","cern","hong-kong"],
    ["PfCian","cian","hong-kong"],
    ["PfCopymanga","copymanga","hong-kong"],
    ["PfEmbl","embl","hong-kong"],
    ["PfFamilymart","familymart","hong-kong"],
    ["PfGigabyte","gigabyte","hong-kong"],
    ["PfGismeteo","gismeteo","hong-kong"],
    ["PfGucci","gucci","hong-kong"],
    ["PfKontur","kontur","hong-kong"],
    ["PfMega","mega","hong-kong"],
    ["PfMissav","missav","hong-kong"],
    ["PfMovefree","movefree","hong-kong"],
    ["PfNodeseek","nodeseek","hong-kong"],
    ["PfPikpak","pikpak","hong-kong"],
    ["PfRockstar","rockstar","hong-kong"],
    ["PfSkyperfect","skyperfect","hong-kong"],
    ["PfTerabox","terabox","hong-kong"],
    ["PfTheporndude","theporndude","hong-kong"],
    ["PfThesun","thesun","hong-kong"],
    ["PfViu","viu","PfOverseasRegion"],
    ["PfWholefoodsmarket","wholefoodsmarket","hong-kong"],
    ["PfWoolite","woolite","hong-kong"],
    ["PfAnnasArchive","annas-archive","hong-kong"],
    ["PfCuhk","cuhk","hong-kong"],
    ["PfDazn","dazn","hong-kong"],
    ["PfEhentai","ehentai","hong-kong"],
    ["PfFarfetch","farfetch","hong-kong"],
    ["PfFirefox","firefox","hong-kong"],
    ["PfGateio","gateio","hong-kong"],
    ["PfGolang","golang","hong-kong"],
    ["PfHashicorp","hashicorp","hong-kong"],
    ["PfHeadhunter","headhunter","hong-kong"],
    ["PfHooligapps","hooligapps","hong-kong"],
    ["PfIdg","idg","hong-kong"],
    ["PfLibgen","libgen","hong-kong"],
    ["PfLimelight","limelight","hong-kong"],
    ["PfMetaAi","meta-ai","hong-kong"],
    ["PfMetabrainz","metabrainz","hong-kong"],
    ["PfMrbeast","mrbeast","hong-kong"],
    ["PfMucinex","mucinex","hong-kong"],
    ["PfMuji","muji","hong-kong"],
    ["PfQnap","qnap","hong-kong"],
    ["PfSb","sb","hong-kong"],
    ["PfShopify","shopify","hong-kong"],
    ["PfSignal","signal","hong-kong"],
    ["PfSoundofhope","soundofhope","hong-kong"],
    ["PfStripe","stripe","PfOverseasRegion"],
    ["PfTechnogym","technogym","hong-kong"],
    ["PfTranstelecom","transtelecom","hong-kong"],
    ["PfYouporn","youporn","hong-kong"],
    ["PfBohemia","bohemia","hong-kong"],
    ["PfCnn","cnn","hong-kong"],
    ["PfComssone","comssone","hong-kong"],
    ["PfEset","eset","hong-kong"],
    ["PfGenotekRu","genotek-ru","hong-kong"],
    ["PfItiger","itiger","hong-kong"],
    ["PfIxbt","ixbt","hong-kong"],
    ["PfKyodonews","kyodonews","hong-kong"],
    ["PfLysol","lysol","hong-kong"],
    ["PfMatrix","matrix","hong-kong"],
    ["PfMdn","mdn","hong-kong"],
    ["PfNytimes","nytimes","hong-kong"],
    ["PfOlevod","olevod","hong-kong"],
    ["PfOpenstreetmap","openstreetmap","hong-kong"],
    ["PfOrigin","origin","hong-kong"],
    ["PfPixnet","pixnet","hong-kong"],
    ["PfPornhub","pornhub","hong-kong"],
    ["PfProtonmail","protonmail","hong-kong"],
    ["PfRazer","razer","hong-kong"],
    ["PfRutracker","rutracker","hong-kong"],
    ["PfSchwab","schwab","PfOverseasRegion"],
    ["PfSnap","snap","hong-kong"],
    ["PfTalkatone","talkatone","hong-kong"],
    ["PfTheguardian","theguardian","hong-kong"],
    ["PfThetimes","thetimes","hong-kong"],
    ["PfVilavpn","vilavpn","hong-kong"],
    ["PfVixengroup","vixengroup","hong-kong"],
    ["PfWix","wix","hong-kong"],
    ["PfYostar","yostar","hong-kong"],
    ["PfZeetv","zeetv","hong-kong"],
    ["Pf1337x","1337x","hong-kong"],
    ["PfDlsite","dlsite","hong-kong"],
    ["PfEntrust","entrust","hong-kong"],
    ["PfHuobi","huobi","hong-kong"],
    ["PfLg","lg","hong-kong"],
    ["PfMainichi","mainichi","hong-kong"],
    ["PfMarvel","marvel","hong-kong"],
    ["PfMudvod","mudvod","hong-kong"],
    ["PfNetlify","netlify","hong-kong"],
    ["PfNiconico","niconico","hong-kong"],
    ["PfOkx","okx","PfOverseasRegion"],
    ["PfTimeweb","timeweb","hong-kong"],
    ["PfWalmart","walmart","hong-kong"],
    ["PfWordpress","wordpress","hong-kong"],
    ["PfBitrix","bitrix","hong-kong"],
    ["PfEspn","espn","hong-kong"],
    ["PfFluxer","fluxer","hong-kong"],
    ["PfLitv","litv","hong-kong"],
    ["PfMortein","mortein","hong-kong"],
    ["PfNgrok","ngrok","hong-kong"],
    ["PfPixiv","pixiv","hong-kong"],
    ["PfTesla","tesla","hong-kong"],
    ["PfUnity","unity","hong-kong"],
    ["PfVodafone","vodafone","hong-kong"],
    ["PfCanonical","canonical","hong-kong"],
    ["PfDrweb","drweb","hong-kong"],
    ["PfFandom","fandom","hong-kong"],
    ["PfGoogleTrustServices","google-trust-services","hong-kong"],
    ["PfGreatfire","greatfire","hong-kong"],
    ["PfHeroku","heroku","hong-kong"],
    ["PfLongbridge","longbridge","hong-kong"],
    ["PfManorama","manorama","hong-kong"],
    ["PfOtpbank","otpbank","hong-kong"],
    ["PfOverclockersRu","overclockers-ru","hong-kong"],
    ["PfPchome","pchome","hong-kong"],
    ["PfSquareup","squareup","hong-kong"],
    ["PfWargaming","wargaming","hong-kong"],
    ["PfXtom","xtom","hong-kong"],
    ["PfErolabs","erolabs","hong-kong"],
    ["PfGaijin","gaijin","hong-kong"],
    ["PfGoogleRegistry","google-registry","hong-kong"],
    ["PfHketgroup","hketgroup","hong-kong"],
    ["PfHkt","hkt","hong-kong"],
    ["PfLogitech","logitech","hong-kong"],
    ["PfNixos","nixos","hong-kong"],
    ["PfOpenjsfoundation","openjsfoundation","hong-kong"],
    ["PfPicacg","picacg","hong-kong"],
    ["PfRostelecom","rostelecom","hong-kong"],
    ["PfSky","sky","hong-kong"],
    ["PfUbiquiti","ubiquiti","hong-kong"],
    ["PfWsj","wsj","hong-kong"],
    ["PfYomiuri","yomiuri","hong-kong"],
    ["PfZoho","zoho","hong-kong"],
    ["Pf2gis","2gis","hong-kong"],
    ["Pf9news","9news","hong-kong"],
    ["PfBeget","beget","hong-kong"],
    ["PfBrightcove","brightcove","hong-kong"],
    ["PfElsevier","elsevier","PfOverseasRegion"],
    ["PfIfast","ifast","hong-kong"],
    ["PfMonotype","monotype","hong-kong"],
    ["PfSonypictures","sonypictures","hong-kong"],
    ["PfTvb","tvb","PfOverseasRegion"],
    ["PfVisualarts","visualarts","hong-kong"],
    ["PfWantmedia","wantmedia","hong-kong"],
    ["PfAgilebits","agilebits","hong-kong"],
    ["PfHetzner","hetzner","hong-kong"],
    ["PfMtsRu","mts-ru","hong-kong"],
    ["PfSmartone","smartone","hong-kong"],
    ["PfVerizon","verizon","hong-kong"],
    ["PfGarena","garena","hong-kong"],
    ["PfGrapheneos","grapheneos","hong-kong"],
    ["PfHdrezka","hdrezka","hong-kong"],
    ["PfHpe","hpe","hong-kong"],
    ["PfInsider","insider","hong-kong"],
    ["PfKanzhongguo","kanzhongguo","hong-kong"],
    ["PfRaiffeisenbank","raiffeisenbank","hong-kong"],
    ["PfVoxmedia","voxmedia","hong-kong"],
    ["PfWebex","webex","hong-kong"],
    ["PfDailymail","dailymail","hong-kong"],
    ["PfHaitang","haitang","hong-kong"],
    ["PfIntelDev","intel-dev","hong-kong"],
    ["PfMegafon","megafon","hong-kong"],
    ["PfOculus","oculus","hong-kong"],
    ["PfRealclear","realclear","hong-kong"],
    ["PfRossiyasegodnya","rossiyasegodnya","hong-kong"],
    ["PfTakeTwo","take-two","hong-kong"],
    ["PfThelinuxfoundation","thelinuxfoundation","hong-kong"],
    ["PfVimeo","vimeo","hong-kong"],
    ["PfZscaler","zscaler","hong-kong"],
    ["PfArchive","archive","hong-kong"],
    ["PfDmm","dmm","hong-kong"],
    ["PfFaronics","faronics","hong-kong"],
    ["PfHuffpost","huffpost","hong-kong"],
    ["PfRarbg","rarbg","hong-kong"],
    ["PfSberbank","sberbank","hong-kong"],
    ["PfSingtaonewscorp","singtaonewscorp","hong-kong"],
    ["PfSnapp","snapp","hong-kong"],
    ["PfAdguard","adguard","hong-kong"],
    ["PfCalgoncarbon","calgoncarbon","hong-kong"],
    ["PfHamivideo","hamivideo","PfOverseasRegion"],
    ["PfKinopub","kinopub","hong-kong"],
    ["PfKonami","konami","hong-kong"],
    ["PfOk","ok","hong-kong"],
    ["PfOracle","oracle","hong-kong"],
    ["PfXhamster","xhamster","hong-kong"],
    ["PfXingkongwuxianmedia","xingkongwuxianmedia","hong-kong"],
    ["PfHarpercollins","harpercollins","hong-kong"],
    ["PfIbm","ibm","hong-kong"],
    ["PfKindle","kindle","hong-kong"],
    ["PfLine","line","hong-kong"],
    ["PfSoftbank","softbank","hong-kong"],
    ["PfSynology","synology","hong-kong"],
    ["PfAbema","abema","PfOverseasRegion"],
    ["PfActivision","activision","hong-kong"],
    ["PfAppleUpdate","apple-update","hong-kong"],
    ["PfDynu","dynu","hong-kong"],
    ["PfEnvybox","envybox","hong-kong"],
    ["PfFutu","futu","hong-kong"],
    ["PfGlobalsign","globalsign","hong-kong"],
    ["PfGuo","guo","hong-kong"],
    ["PfIbkr","ibkr","PfOverseasRegion"],
    ["PfMediachinesegroup","mediachinesegroup","hong-kong"],
    ["PfMsn","msn","hong-kong"],
    ["PfSectigo","sectigo","hong-kong"],
    ["PfShopee","shopee","hong-kong"],
    ["PfSpeedtest","speedtest","PfOverseasRegion","ookla-speedtest"],
    ["PfAmplitude","amplitude","hong-kong"],
    ["PfBybit","bybit","hong-kong"],
    ["PfFt","ft","hong-kong"],
    ["PfMindbox","mindbox","hong-kong"],
    ["PfUuChat","uu-chat","hong-kong"],
    ["PfZee","zee","hong-kong"],
    ["PfCarrotquest","carrotquest","hong-kong"],
    ["PfFirebase","firebase","hong-kong"],
    ["PfSupercell","supercell","hong-kong"],
    ["PfWesterndigital","westerndigital","hong-kong"],
    ["PfNetcup","netcup","hong-kong"],
    ["PfSelectel","selectel","hong-kong"],
    ["PfGettyimages","gettyimages","hong-kong"],
    ["PfMotorola","motorola","hong-kong"],
    ["PfStackexchange","stackexchange","hong-kong"],
    ["PfVatsim","vatsim","hong-kong"],
    ["PfSamsung","samsung","hong-kong"],
    ["PfVokino","vokino","hong-kong"],
    ["PfBbc","bbc","PfOverseasRegion"],
    ["PfNurofen","nurofen","hong-kong"],
    ["PfCbs","cbs","hong-kong"],
    ["PfIllusionNonofficial","illusion-nonofficial","hong-kong"],
    ["PfOup","oup","hong-kong"],
    ["PfGroupIb","group-ib","hong-kong"],
    ["PfPccw","pccw","hong-kong"],
    ["PfRakuten","rakuten","hong-kong"],
    ["PfRferl","rferl","hong-kong"],
    ["PfSankei","sankei","hong-kong"],
    ["PfEnfa","enfa","hong-kong"],
    ["PfSwisssign","swisssign","hong-kong"],
    ["PfAppledaily","appledaily","hong-kong"],
    ["PfBushiroad","bushiroad","hong-kong"],
    ["PfMisskeyUniverse","misskey-universe","hong-kong"],
    ["PfReagroup","reagroup","hong-kong"],
    ["PfThomsonreuters","thomsonreuters","hong-kong"],
    ["PfVercel","vercel","hong-kong"],
    ["PfAnexia","anexia","hong-kong"],
    ["PfNbcuniversal","nbcuniversal","hong-kong"],
    ["PfStrepsils","strepsils","hong-kong"],
    ["PfVerisign","verisign","hong-kong"],
    ["PfMisskey","misskey","hong-kong"],
    ["PfDettol","dettol","hong-kong"],
    ["PfIntuit","intuit","hong-kong"],
    ["PfLikee","likee","hong-kong"],
    ["PfX5","x5","hong-kong"],
    ["PfMiniso","miniso","hong-kong"],
    ["PfTestIpv6","test-ipv6","hong-kong"],
    ["PfUcoz","ucoz","hong-kong"],
    ["PfAirwick","airwick","hong-kong"],
    ["PfGlobo","globo","hong-kong"],
    ["PfFinish","finish","hong-kong"],
    ["PfSalesforce","salesforce","hong-kong"],
    ["PfMcdonalds","mcdonalds","hong-kong"],
    ["PfDuckduckgo","duckduckgo","hong-kong"],
    ["PfFacebookDev","facebook-dev","hong-kong"],
    ["PfBinance","binance","PfOverseasRegion"],
    ["PfVeet","veet","hong-kong"],
    ["PfMindgeekPorn","mindgeek-porn","hong-kong"],
    ["PfMindgeek","mindgeek","hong-kong"],
    ["PfVanish","vanish","hong-kong"],
    ["PfHsbc","hsbc","hong-kong"],
    ["PfHulu","hulu","PfOverseasRegion"],
    ["PfVoanews","voanews","hong-kong"],
    ["PfZLibrary","z-library","hong-kong"],
    ["PfNaver","naver","hong-kong"],
    ["PfQualcomm","qualcomm","hong-kong"],
    ["PfVerisignPki","verisign-pki","hong-kong"],
    ["PfRoblox","roblox","hong-kong"],
    ["Pf18comic","18comic","hong-kong"],
    ["PfPinterest","pinterest","hong-kong"],
    ["PfVk","vk","hong-kong"],
    ["PfIeee","ieee","PfOverseasRegion"],
    ["PfKakao","kakao","hong-kong"],
    ["PfBloomberg","bloomberg","hong-kong"],
    ["PfDurex","durex","hong-kong"],
    ["PfOzon","ozon","hong-kong"],
    ["PfHbo","hbo","hong-kong"],
    ["PfStarbucks","starbucks","hong-kong"],
    ["PfEpochmediagroup","epochmediagroup","hong-kong"],
    ["PfCanon","canon","hong-kong"],
    ["PfMozilla","mozilla","hong-kong"],
    ["PfDigicert","digicert","hong-kong"],
    ["PfBlogspot","blogspot","hong-kong"],
    ["PfMicrosoftDev","microsoft-dev","hong-kong"],
    ["PfBestbuy","bestbuy","hong-kong"],
    ["PfAirbnb","airbnb","hong-kong"],
    ["PfNoip","noip","hong-kong"],
    ["PfAdidas","adidas","hong-kong"],
    ["PfPearson","pearson","hong-kong"],
    ["PfIkea","ikea","hong-kong"],
    ["PfBridgestone","bridgestone","hong-kong"],
    ["PfSber","sber","hong-kong"],
    ["PfItunes","itunes","hong-kong"],
    ["PfVmware","vmware","hong-kong"],
    ["PfBroadcom","broadcom","hong-kong"],
    ["PfThescoregroup","thescoregroup","hong-kong"],
    ["PfRt","rt","hong-kong"],
    ["PfTbankRu","tbank-ru","hong-kong"],
    ["PfWildberries","wildberries","hong-kong"],
    ["PfCisco","cisco","hong-kong"],
    ["PfAdobeActivation","adobe-activation","hong-kong"],
    ["PfFalungong","falungong","hong-kong"],
    ["PfKaspersky","kaspersky","hong-kong"],
    ["PfAtt","att","hong-kong"],
    ["PfGmoInternet","gmo-internet","hong-kong"],
    ["PfNewscorp","newscorp","hong-kong"],
    ["PfYandex","yandex","hong-kong"],
    ["PfHp","hp","hong-kong"],
    ["PfVisa","visa","hong-kong"],
    ["PfYahoo","yahoo","hong-kong"],
    ["PfMastercard","mastercard","hong-kong"],
    ["PfNike","nike","hong-kong"],
    ["PfDell","dell","hong-kong"],
    ["PfVolvo","volvo","hong-kong"],
    ["PfMini","mini","hong-kong"],
    ["PfFox","fox","hong-kong"],
    ["PfPaypal","paypal","PfOverseasRegion"],
    ["PfIntel","intel","hong-kong"],
    ["PfMailru","mailru","hong-kong","mailru-group"],
    ["PfEbay","ebay","hong-kong"],
    ["PfRb","rb","hong-kong"],
    ["PfAutodesk","autodesk","hong-kong"],
    ["PfBeats","beats","hong-kong"],
    ["PfBmw","bmw","hong-kong"],
    ["PfActivisionBlizzard","activision-blizzard","hong-kong"],
    ["PfNvidia","nvidia","hong-kong"],
    ["PfSony","sony","hong-kong"],
    ["PfAlphabet","alphabet","hong-kong"],
    ["PfFastly","fastly","hong-kong"],
    ["PfAkamai","akamai","hong-kong"],
    ["PfGoogleRegistryTld","google-registry-tld","hong-kong"]
  ];

  // 精简脚本只在子服务开启时补规则。两个可选组同时开启才有父子顺序。
  // 全量副本由 full.cjs 按同一份已审核顺序生成。
  const compactChildren = {
    "PfBilibiliIntl": ["PfBilibiliCdnIntl"],
    "PfBytedanceIntl": ["PfDola", "PfBytedanceAiCn"],
    "PfAlibabaIntl": ["PfAlibabacloudIntl", "PfAliyunIntl"],
    "PfTvb": ["PfMytvsuper"],
    "PfVerisign": ["PfVerisignPki"]
  };
  function orderSelectedChildren(rows, choices) {
    for (const [parent, children] of Object.entries(compactChildren)) {
      const at = id => rows.findIndex(row => row[0] === id && row[1] === "names");
      if (choices[parent]?.kind === "off" || at(parent) < 0) continue;
      for (const child of children) {
        const src = at(child), dst = at(parent);
        if (src > dst) rows.splice(dst, 0, rows.splice(src, 1)[0]);
      }
    }
  }

  // END PLATFORM DATA
  function ensure(ok, reason) {
    if (!ok) throw new Error("平台出站 · " + reason);
  }
  const { outbounds: originalOutbounds, route, dns } = config;
  ensure(Array.isArray(originalOutbounds) && route && Array.isArray(dns?.servers),
    "请在 GUI 的配置副本上运行，保留原出站、路由和 DNS。");
  ensure(config.experimental?.clash_api?.external_controller,
    "请在配置副本启用本机 Clash API，供首页的控制器显示代理组。");
  let oldSets = route.rule_set ?? [];
  let oldRoutes = route.rules ?? [];
  let oldDNS = dns.rules ?? [];
  ensure([oldSets, oldRoutes, oldDNS].every(Array.isArray), "路由与 DNS 的规则应为数组。");
  const unique = (items, kind) => {
    const result = new Map();
    for (const item of items) {
      ensure(typeof item.tag === "string" && item.tag.trim() && !result.has(item.tag),
        kind + "标签为空或重名，请在副本中修正。");
      result.set(item.tag, item);
    }
    return result;
  };
  // 原生导入的副本先由 GUI 展开出站和引用。按实际 ID 读回有序绑定，
  // 后面只叠加目录选择及规则模式约束。拒绝缺项，避免悄悄生成另一套覆盖编辑器。
  const reserved = new Set(Object.values(labels));
  const native = oldSets.some(s => s.tag === "rr.local-net.ranges")
    && originalOutbounds.some(o => reserved.has(o.tag));
  const nativeSets = new Map(), nativeRoutes = new Map(), nativeDNS = new Map(), nativeGroups = new Map();
  let captured = new Map();
  if (native && shield) {
    ({ sets: oldSets, routes: oldRoutes, dns: oldDNS, captured } = shield.unwrap(oldSets, oldRoutes, oldDNS));
  }
  if (native) {
    const keys = plan.map(([id, part]) => "rr." + id + "." + part);
    const expected = new Set(keys);
    oldSets = oldSets.filter(s => {
      if (!expected.has(s.tag)) return true;
      ensure(!nativeSets.has(s.tag), "原生规则集重复，请核对副本。");
      nativeSets.set(s.tag, s);
      return false;
    });
    for (const [i, [, part, , file]] of plan.entries()) {
      if (part === "protocol") continue;
      const item = nativeSets.get(keys[i]);
      ensure(item?.type === "remote" && item.format === "binary" && item.url === base + file
        && item.update_interval === "1d", "请核对原生远程规则集 " + keys[i] + " 的地址、格式和更新周期。");
    }
    const unpack = (items, target, dnsMode) => {
      const wanted = keys.filter((_, i) => !dnsMode || plan[i][1] === "names");
      const start = items.findIndex(r => r.rule_set?.[0] === wanted[0]);
      ensure(start >= 0, "原生策略起始位置缺失。");
      for (const [i, k] of wanted.entries()) {
        const item = items[start + i];
        const valid = k.endsWith(".protocol") ? item?.protocol === "stun"
          : item?.rule_set?.length === 1 && item.rule_set[0] === k;
        ensure(valid && !item.invert, "原生匹配顺序或条件与模板不一致，请核对 " + k);
        target.set(k, item);
      }
      return [...items.slice(0, start), ...items.slice(start + wanted.length)];
    };
    oldRoutes = unpack(oldRoutes, nativeRoutes, false);
    oldDNS = unpack(oldDNS, nativeDNS, true);
  }
  const gui = globalThis.Plugins;
  const cacheId = config.experimental.cache_file?.cache_id;
  const profiles = gui?.useProfilesStore?.();
  const matches = profiles?.profiles?.filter(p => p.experimental?.cache_file?.cache_id === cacheId
    && p.script?.code?.includes("routing-rules/gui-platforms")) || [];
  ensure(matches.length < 2, "多个目录副本共用一个缓存 ID，请先为副本设置独立的缓存 ID。");
  const profile = matches[0];
  // 1.29.0 的顶层节点按首次引用去重。组内只剩标签，不能从各组的
  // 同名出现次序猜订阅。仅在重名时按 GUI 内存里的订阅和节点 ID 回放。
  const isNode = o => typeof o.server === "string" && o.server.trim()
    && !["selector", "urltest", "direct", "block", "dns"].includes(o.type);
  function resolveDuplicates() {
    const leaves = originalOutbounds.filter(isNode);
    const tags = new Set(leaves.map(n => n.tag));
    if (tags.size === leaves.length) return originalOutbounds;
    const check = ok => ensure(ok, "无法确定同名节点的订阅归属。请更新订阅并核对原有组，或设置不同订阅前缀。");
    const store = gui?.useSubscribesStore?.();
    check(cacheId && Array.isArray(profile?.outbounds) && store?.getSubscribeById && gui.createTextMatcher);
    const occupied = new Set(originalOutbounds.map(o => o.tag));
    const sources = new Map(), aliases = new Map(), mapped = new Map(), counts = new Map();
    const records = id => {
      if (!sources.has(id)) {
        const source = store.getSubscribeById(id);
        check(id && source?.id === id && Array.isArray(source.proxies));
        const ids = new Set();
        sources.set(id, source.proxies.map(({ id: node, tag, type }) => {
          check(node && tag && type && !ids.has(node));
          ids.add(node);
          return { key: JSON.stringify([id, node]), tag, type };
        }));
      }
      return sources.get(id);
    };
    function register(record) {
      if (!aliases.has(record.key)) {
        const leaf = leaves[aliases.size];
        check(leaf?.tag === record.tag && leaf.type === record.type);
        let n = (counts.get(leaf.tag) || 0) + 1;
        while (n > 1 && occupied.has(leaf.tag + " · 同名 " + n)) n++;
        counts.set(leaf.tag, n);
        const tag = n === 1 ? leaf.tag : leaf.tag + " · 同名 " + n;
        occupied.add(tag);
        aliases.set(record.key, tag);
        mapped.set(leaf, tag === leaf.tag ? leaf : { ...leaf, tag });
      }
      return aliases.get(record.key);
    }
    const groups = originalOutbounds.filter(o => ["selector", "urltest"].includes(o.type));
    const raw = profile.outbounds.filter(o => ["selector", "urltest"].includes(o.type));
    check(raw.length === groups.length);
    for (const [i, group] of raw.entries()) {
      const current = groups[i], members = [];
      check(group.tag === current.tag && group.type === current.type && Array.isArray(current.outbounds));
      const accepts = gui.createTextMatcher(group.include, group.exclude);
      const append = (name, alias) => {
        check(current.outbounds[members.length] === name);
        members.push(alias);
      };
      for (const ref of group.outbounds) {
        if (ref.type === "Built-in") {
          check(!tags.has(ref.tag));
          append(ref.tag, ref.tag);
        } else if (ref.type === "Subscription") {
          // GUI includes filtered leaves at the top level even when the group omits them.
          for (const record of records(ref.id)) {
            const name = register(record);
            if (accepts(record.tag)) append(record.tag, name);
          }
        } else {
          const choices = records(ref.type).filter(x => x.tag === ref.tag);
          check(choices.length <= 1);
          if (choices.length && accepts(ref.tag)) {
            check(!ref.id || choices[0].key === JSON.stringify([ref.type, ref.id]));
            append(ref.tag, register(choices[0]));
          }
        }
      }
      check(members.length === current.outbounds.length);
      mapped.set(current, { ...current, outbounds: members });
    }
    check(aliases.size === leaves.length);
    return originalOutbounds.map(o => mapped.get(o) || o);
  }
  let outbounds = resolveDuplicates();
  if (native) {
    outbounds = outbounds.filter(o => {
      if (!reserved.has(o.tag)) return true;
      ensure(o.type === "selector" && !nativeGroups.has(o.tag), "原生平台出站类型错误或重名。");
      nativeGroups.set(o.tag, o);
      return false;
    });
    ensure(nativeGroups.size === reserved.size, "原生平台出站不完整，请核对配置副本。");
  }
  const outboundByTag = unique(outbounds, "出站");
  const servers = unique(dns.servers, "DNS");
  const remote = servers.get(remoteDNS);
  ensure(localDNS !== remoteDNS && servers.has(localDNS) && remote,
    "请将脚本顶部的 localDNS、remoteDNS 对应到配置内两个已有的 DNS 标签。");
  ensure(dns.final === remoteDNS && ["tcp", "udp", "tls", "quic", "https", "h3"].includes(remote.type)
    && remote.server, "未知域名必须交给已有的远程 DNS。请核对最终 DNS 和服务器类型。");
  const fake = new Set(dns.servers.filter(s => s.type === "fakeip").map(s => s.tag));
  const usesFake = r => fake.has(r.server) || (r.rules ?? []).some(usesFake);
  ensure(!fake.has(dns.final) && !oldDNS.some(usesFake),
    "当前配置正在使用 FakeIP。请改用独立的普通 DNS 配置副本，避免改变原解析行为。");

  // GUI 的订阅组会按用户的筛选条件排除部分节点，但仍可能把它们留在顶层出站中。
  const groups = outbounds.filter(o => ["selector", "urltest"].includes(o.type));
  const exposed = new Set(groups.flatMap(o => o.outbounds ?? []));
  const nodes = outbounds.filter(o => isNode(o) && (!groups.length || exposed.has(o.tag))).map(o => o.tag);
  ensure(nodes.length, "未读到节点。请先让副本的代理组引用整份订阅并更新订阅。");
  ensure(!expectedNodes || nodes.length === expectedNodes,
    "期望 " + expectedNodes + " 个节点，实际 " + nodes.length + " 个。请检查是否只引用了部分节点。");
  const isProxy = (tag, seen = new Set()) => {
    if (nodes.includes(tag)) return true;
    const item = outboundByTag.get(tag);
    if (!item || seen.has(tag) || !["selector", "urltest"].includes(item.type)) return false;
    seen.add(tag);
    return (item.outbounds ?? []).some(t => isProxy(t, seen));
  };
  const preferred = proxyTag || remote.detour;
  ensure(isProxy(preferred), "请将 proxyTag 填成能选到真实节点的已有代理组名。");
  ensure(isProxy(remote.detour), "远程 DNS 需要经现有代理组查询。请在副本中检查远程 DNS 出站。");
  const builtin = type => {
    const items = outbounds.filter(o => o.type === type);
    const found = items.find(o => o.tag === type) || (items.length === 1 && items[0]);
    ensure(found, "请保留 GUI 内置的 " + type + " 出站。");
    return found.tag;
  };
  const initial = { direct: builtin("direct"), reject: builtin("block"), default: preferred, hy2: preferred };
  // 全量原生副本保留基础配置中的所有选择组、测速组与内置直连、拦截。
  const groupTags = fullNative ? groups.map(o => o.tag) : [];
  const baseTags = fullNative ? [...groupTags, initial.direct, initial.reject] : [];
  const nativeOptions = [...baseTags, ...nodes];
  if (fullNative) {
    const done = new Set(), visiting = new Set();
    const visit = tag => {
      if (done.has(tag)) return;
      const obj = outboundByTag.get(tag);
      ensure(obj && !visiting.has(tag), "基础出站有循环或失效引用。");
      visiting.add(tag);
      if (["selector", "urltest"].includes(obj.type)) obj.outbounds.forEach(visit);
      visiting.delete(tag);
      done.add(tag);
    };
    baseTags.forEach(visit);
  }
  // 目录只列出可编辑的服务。固定保护项仍使用正式策略的原始顺序和直连默认值。
  const protectedIds = new Set(["PfLocalDirect", "PfWechat", "PfEducationBistu", "PfEducationChaoxing"]);
  const groupNames = fullNative ? [] : [
    ["谷歌", "Google GoogleGmail GoogleDrive GoogleMaps GoogleScholar GoogleGemini Youtube YoutubeMusic Android GooglePlay Googlefcm GooglefcmIntl GoogleConnectivity Gstatic GoogleTrustServices GoogleRegistry GoogleRegistryTld Alphabet Firebase Flutter"],
    ["微软", "Microsoft Microsoft365 Onedrive Bing Linkedin MicrosoftCopilot Azure MicrosoftDev MicrosoftPki Msn Xbox Forza Mojang ActivisionBlizzard Activision Blizzard"],
    ["苹果", "Apple Icloud Icloudprivaterelay AppleMusic ApplePodcasts AppleTvplus AppleIntelligence AppleDev AppleUpdate Itunes Beats"],
    ["Steam", "Steam SteamStore SteamCommunity SteamDownloadCn SteamDownloadWorld"],
    ["开发", "Github Github1s GithubCopilot GithubTelemetry Gitlab Docker Codeberg Npmjs Python Rust Nodejs Golang Dart Java Ruby Jetbrains JetbrainsAi Atlassian Trello Maven Homebrew Jfrog"],
    ["智能助手", "Openai Anthropic Perplexity Huggingface Xai Cursor Groq Windsurf Elevenlabs Poe Kaggle Youmind Dola MetaAi"],
    ["聊天与社交", "Telegram Discord Whatsapp Facebook Messenger Instagram Threads Twitter Meta Snapchat Signal Line Kakao Viber Slack Zoom Matrix Reddit WechatIntl"],
    ["游戏", "Playstation Nintendo Riot Gog Ea Ubisoft Hoyoverse Epicgames TencentGamesIntl NeteaseIntl Rockstar Unity Snk Supercell Garena Bohemia Origin Itchio Roblox Sony"],
    ["影音", "Netflix Disney Primevideo Twitch Spotify Tiktok Wetv IqiyiIntl YoukuIntl BilibiliIntl Bilibili2 BilibiliCdnIntl Hulu Abema Tver Viu Bahamut Tidal Max Hbo Tvb Peacock Dazn Paramountplus"],
    ["金融支付", "Stripe Paypal Wise Ibkr Schwab Binance Okx Visa Mastercard Coinbase"],
    ["学术", "Ieee Springer Elsevier Sciencedirect Acm Wiley Wikimedia"],
    ["云与网络", "Cloudflare CloudflareIpfs Aws Cloudinary Vercel Akamai Fastly Speedtest Linode QcloudIntl Digitalocean Oracle Netlify Vultr"],
    ["系统与软件", "Linux Ubuntu Archlinux Debian Redhat Fedora Kernel DeepinIntl Mozilla Firefox Openwrt Microsoftedge Swift"],
    ["基础分区", "OverseasRegion DomesticRegion DomainsCn DomainsWorld AdsSafe"]
  ];
  const family = new Map();
  for (const [group, ids] of groupNames)
    for (const suffix of ids.split(" ")) family.set("Pf" + suffix, group);
  const directory = new Map();
  const orderDefaults = Object.fromEntries(plan.map(([id, , direction]) => [id, direction]));
  for (const [id, label] of Object.entries(labels)) {
    if (protectedIds.has(id)) continue;
    directory.set(id, { id, label, group: (fullNative ? null : family.get(id)) || label.split(" · ")[0],
      initial: orderDefaults[id] === "hy2" ? "default" : orderDefaults[id] });
  }
  for (const [id, title, before, alias] of catalog) {
    const control = before === "PfAdsSafe";
    const section = control ? title.split(" · ")[0] : (family.get(id) ||
      (id.endsWith("Intl") ? "国际业务" : "其他 " + (/^[a-z]/i.test(title) ? title[0].toUpperCase() : "服务")));
    const group = control ? "安全 · " + section : section;
    const label = control || title.startsWith("Steam ") ? title : group + " · " + title;
    directory.set(id, { id, label, group, alias, control, initial: "off" });
  }

  const storageKey = profile && "routing-rules/gui-platforms/" + profile.id;
  const read = () => storageKey ? globalThis.localStorage.getItem(storageKey) : null;
  const snapshot = read();
  const prefs = snapshot ? JSON.parse(snapshot) : { revision: 0, choices: {} };
  const choices = prefs.choices;
  ensure(Number.isSafeInteger(prefs.revision) && prefs.revision >= 0 && choices && typeof choices === "object",
    "本机目录数据不完整。请恢复之前保存的目录或使用新副本。");
  const missing = new Set();
  for (const [id, entry] of Object.entries(choices)) {
    const item = directory.get(id);
    ensure(item && Number.isSafeInteger(entry.revision) && entry.revision > 0 && entry.revision <= prefs.revision
      && (item.control ? ["off", "reject"] : ["off", "default", "direct", "reject", "node",
        ...(fullNative ? ["group"] : [])]).includes(entry.kind),
      "存在无效的本机选择。请检查脚本版本及配置副本。");
    if (entry.kind === "node" && !nodes.includes(entry.node)) missing.add(id);
    if (entry.kind === "group" && !groupTags.includes(entry.node)) missing.add(id);
  }
  // 只为明确选中的子服务加规则。未启用的三个预置子服务沿用主平台。
  const owner = id => parent[id] && (!choices[id] || choices[id].kind === "off") ? parent[id] : id;
  const additions = new Map();
  for (const [id, , before] of catalog) {
    if (!before || !choices[id] || choices[id].kind === "off") continue;
    // Explicit reject-only controls run before the whole protection block,
    // just like the router's deny slots. Compact profiles have no shield.
    const anchor = shield && before === "PfAdsSafe" ? "PfTaboola" : before;
    if (!additions.has(anchor)) additions.set(anchor, []);
    additions.get(anchor).push([id, "names", "default", "sing-box/" + id + ".srs"]);
  }
  const expanded = [];
  for (const [index, row] of plan.entries()) {
    // A deliberate "off" can expose a previously unreachable fallback.
    for (const [at, fallback, owners] of reserves) {
      if (at === index && owners.some(id => choices[id]?.kind === "off")) expanded.push(fallback);
    }
    if (additions.has(row[0])) {
      expanded.push(...additions.get(row[0]));
      additions.delete(row[0]);
    }
    expanded.push(row);
  }
  ensure(!additions.size, "目录缺少插入位置，请检查脚本版本。");
  orderSelectedChildren(expanded, choices);
  const active = new Map();
  for (const id of [...Object.keys(labels), ...catalog.map(row => row[0])]) {
    const item = directory.get(id);
    const entry = choices[id];
    if (item?.control || (entry?.kind ?? item?.initial) === "off") continue;
    // 只在目录显式调整该项时更换缓存键，避免旧缓存覆盖新选择。其他组保持原键。
    const label = (labels[id] || item.label) + (entry ? " 〔" + entry.revision + "〕" : "");
    active.set(id, label);
  }
  const defaults = new Map();
  const ruleSets = [];
  const routes = [];
  const dnsRules = [];
  const used = new Set(oldSets.map(s => s.tag));
  const mode = { clash_mode: "rule" };
  const edition = shield && await shield.refresh(gui, protectionSeed);
  const generatedAt = Date.now();
  for (const [id, part, original, value] of expanded) {
    // Both layers remain independent even when the corresponding selector is off.
    if (shield && part === "names" && (id === "PfTaboola" || id === "ads-cn-extra"))
      shield.apply(edition, captured, ruleSets, routes, dnsRules, id, generatedAt);
    const key = owner(id);
    const entry = choices[key];
    if (entry?.kind === "off") continue;
    const label = active.get(key);
    // 选择整个原有组时仍经远程 DNS。组可以随时改选，不能靠组名猜测直连或拦截。
    const nominated = entry?.kind === "node" || entry?.kind === "group";
    const direction = nominated ? "default" : entry?.kind || original;
    const target = nominated && !missing.has(key) ? entry.node : initial[direction];
    ensure(target && (!id.startsWith("Pf") || label || protectedIds.has(id) || directory.get(key)?.control),
      "策略缺少平台或方向映射，需更新桌面模板。");
    if (label) {
      ensure(!defaults.has(key) || defaults.get(key) === target, "同一平台有冲突的默认出口。");
      defaults.set(key, target);
    }
    const nativeKey = "rr." + id + "." + part;
    const raw = nativeRoutes.get(nativeKey);
    if (raw) {
      const expected = labels[parent[id] || id];
      const same = expected ? raw.outbound === expected : original === "reject" ? raw.action === "reject"
        : original === "direct" ? outboundByTag.get(raw.outbound)?.outbounds?.[0] === initial.direct
        : raw.outbound === preferred;
      ensure(same && raw.action === (original === "reject" && !expected ? "reject" : "route"),
        "请核对原生出站绑定 " + id + "。更改方向请通过平台目录保存。");
      if (part === "names") {
        const resolver = nativeDNS.get(nativeKey);
        ensure(original === "reject" ? resolver.action === "predefined" && resolver.rcode === "NXDOMAIN"
          : resolver.action === "route" && resolver.server === (original === "direct" ? localDNS : remoteDNS),
          "请核对原生 DNS 绑定 " + id);
      }
    }
    const condition = { ...raw, ...mode };
    if (part === "protocol") {
      condition.protocol = value;
    } else {
      const tag = "rr." + id + "." + part;
      ensure(!used.has(tag), "规则集重名。请从未套用脚本的原始配置生成一次。");
      used.add(tag);
      ruleSets.push(nativeSets.get(tag) || { type: "remote", tag, format: "binary", url: base + value, update_interval: "1d" });
      condition.rule_set = [tag];
    }
    routes.push(!label && direction === "reject"
      ? { ...condition, action: "reject" }
      : { ...condition, action: "route", outbound: label || target });
    // 仅域名参与 DNS。公共加密 DNS 和广告保持策略的 DNS 保护，不导入路由器地址。
    if (part === "names") {
      const dnsCondition = { ...mode, rule_set: condition.rule_set };
      const resolver = nativeDNS.get(nativeKey);
      if (resolver && !entry) dnsRules.push({ ...resolver, ...mode });
      else dnsRules.push(direction === "reject"
        ? { ...dnsCondition, action: "predefined", rcode: "NXDOMAIN" }
        : { ...dnsCondition, action: "route", server: direction === "direct" ? localDNS : remoteDNS });
    }
  }
  // Preserve the first *active* platform even when a later parent is selected.
  // Each saved choice is limited to the intersection of two remote SRS files.
  // A run of earlier, automatic services shares one direct rule. The remaining
  // automatic services use the original regional rule without extra rows.
  function applyRegionalChoices(rows, isDNS, id) {
    const tag = "rr." + id + ".names";
    const direct = id === "reviewed-cn";
    const at = rows.findIndex(r => r.rule_set?.[0] === tag);
    ensure(at > 0 && rows[at].action === "route" &&
      (isDNS ? rows[at].server === (direct ? localDNS : remoteDNS) :
        rows[at].outbound === (direct ? initial.direct : preferred)),
      "跨端区域规则与 DNS 的绑定无效。");
    const overrides = [];
    const overlap = (first, second, row) => {
      const action = !isDNS ? { action: "route", outbound: row.outbound }
        : row.action === "predefined" ? { action: "predefined", rcode: "NXDOMAIN" }
        : { action: "route", server: row.server };
      overrides.push({ type: "logical", mode: "and",
        rules: [{ ...mode, rule_set: [first] }, { rule_set: second }], ...action });
    };
    let automatic = [];
    for (let i = at + 1; i < rows.length; i++) {
      const row = rows[i];
      const name = row.rule_set?.[0];
      if (!name?.endsWith(".names")) continue;
      const id = name.split(".")[1];
      if (!regionalPlatforms.has(id)) continue;
      if (!choices[id]) {
        automatic.push(name);
        continue;
      }
      if (automatic.length) overlap(tag, automatic, rows[at]);
      automatic = [];
      overlap(name, [tag], row);
    }
    rows.splice(at, 0, ...overrides);
  }
  if (Object.keys(choices).some(id => regionalPlatforms.has(id) && active.has(id))) {
    for (const id of ["reviewed-world-specific", "reviewed-cn"]) {
      applyRegionalChoices(routes, false, id);
      applyRegionalChoices(dnsRules, true, id);
    }
  }
  const selectors = [...active].map(([id, tag]) => {
    ensure(!outboundByTag.has(tag), "平台名与已有出站冲突，请移除重复的脚本或改用干净副本。");
    const first = defaults.get(id);
    ensure(first, "有未绑定路由的平台，请更新模板。");
    const group = nativeGroups.get(labels[id]);
    if (group && !choices[id]) {
      const members = new Set(group.outbounds);
      ensure(group.outbounds[0] === first && members.size === group.outbounds.length
        && members.size === new Set([first, ...nativeOptions]).size && nativeOptions.every(n => members.has(n)),
        "原生选择器的订阅、筛选条件或初始方向不一致，请核对 " + id);
      return { ...group, default: first };
    }
    return {
      type: "selector", tag, default: first,
      outbounds: [...new Set([first, ...nativeOptions])], interrupt_exist_connections: false
    };
  });
  unique(selectors, "平台");
  // 仅为当前 GUI 副本添加一个本地入口。无插件安装、远程脚本、凭据读取或自动重启。
  if (storageKey && profiles.currentProfile?.id === profile.id && globalThis.Vue && gui.modal) {
    const { h, ref, watch } = globalThis.Vue;
    const app = gui.useAppStore();
    // GUI 1.29.0 会按动作 ID 复用按钮及其回调。每次生成绑定新的节点清单。
    const registry = globalThis[Symbol.for("routing-rules/gui-platforms/action")] ??= { sequence: 0 };
    registry.dispose?.();
    const generation = ++registry.sequence;
    const id = "routing-rules-platform-directory-" + generation;
    const target = "core_state";
    const current = () => registry.sequence === generation && profiles.currentProfile?.id === profile.id &&
      profiles.currentProfile?.script?.code?.includes("routing-rules/gui-platforms");
    const order = fullNative ? new Map(Object.keys(labels).map((id, i) => [id, i])) : new Map(groupNames.flatMap(([, list]) => list.split(" ")).map((key, i) => ["Pf" + key, i]));
    const weight = row => order.get(row.id) ?? (row.control ? 3000 : row.group.startsWith("其他 ") ? 4000 : 2000);
    const table = Array.from(directory.values()).sort((a, b) =>
      weight(a) - weight(b) || a.group.localeCompare(b.group, "zh-CN") || a.label.localeCompare(b.label, "zh-CN"));
    const nodeNames = nodes.slice();
    const display = kind => ({ auto: "按地区自动", off: "沿用后续规则", default: "默认节点", direct: "直连", reject: "拦截" })[kind];
    function open() {
      if (!current()) return gui.message.warn("请先切回使用此脚本的配置。");
      const before = read();
      const saved = before ? JSON.parse(before) : { revision: 0, choices: {} };
      const edits = ref({});
      const query = ref("");
      const scope = ref("all");
      const expandedGroup = ref("");
      const page = ref(0);
      const message = ref(before === snapshot ? "" : "已保存。重启当前副本的核心后生效。");
      const size = 12;
      const kernel = gui.useKernelApiStore();
      const now = row => kernel.running && kernel.proxies?.[active.get(row.id)]?.now;
      const base = row => {
        const entry = saved.choices[row.id];
        const actual = before === snapshot && now(row);
        // 全量版把运行时的临时出口单独展示。同步 DNS 的持久选择随下次生成生效。
        if (!fullNative && !row.control && actual && nodeNames.includes(actual))
          return { kind: "node", node: actual };
        return entry || { kind: regionalPlatforms.has(row.id) ? "auto" : row.initial };
      };
      const val = choice => ["node", "group"].includes(choice.kind) ? choice.kind + ":" + choice.node : choice.kind;
      const choice = row => edits.value[row.id] || base(row);
      const change = (row, value) => {
        const next = { ...edits.value };
        if (value === val(base(row))) delete next[row.id];
        else if (value.startsWith("group:")) next[row.id] = { kind: "group", node: value.slice(6) };
        else next[row.id] = value.startsWith("node:") ? { kind: "node", node: value.slice(5) } : { kind: value };
        edits.value = next;
      };
      const save = () => {
        if (!current() || read() !== before) {
          message.value = "配置或目录已在别处更改。请关闭后重新打开，不会覆盖。";
          return;
        }
        const revision = saved.revision + 1;
        const updated = { ...saved.choices };
        for (const [key, entry] of Object.entries(edits.value)) {
          if (entry.kind === "auto" && regionalPlatforms.has(key)) delete updated[key];
          else updated[key] = { ...entry, revision };
        }
        try {
          globalThis.localStorage.setItem(storageKey, JSON.stringify({ revision, choices: updated }));
        } catch {
          message.value = "本机存储不可写，尚未保存。";
          return;
        }
        modal.close();
        gui.message.success("已保存。请在 GUI 重启当前副本的核心，应用目录选择。", 6000);
      };
      function resetView() { expandedGroup.value = ""; page.value = 0; }
      const field = { border: "1px solid #8995a966", borderRadius: "7px", padding: "8px 10px",
        background: "transparent", color: "inherit", font: "inherit", boxSizing: "border-box", minWidth: "0" };
      const btn = (text, fn, active = false, disabled = false) => h("button", {
        type: "button", disabled, onClick: fn,
        style: { ...field, color: active ? "#fff" : "inherit", background: active ? "#305ed0" : "#8995a916",
          cursor: disabled ? "default" : "pointer", opacity: disabled ? ".5" : "1" }
      }, text);
      const flex = { display: "flex", flexWrap: "wrap", alignItems: "center", gap: "8px" };
      const option = (value, label, disabled = false) => h("option", { value, disabled,
        style: { color: "CanvasText", background: "Canvas" } }, label);
      const renderRow = row => {
        const value = val(choice(row));
        const absent = value.startsWith("group:") ? !groupTags.includes(value.slice(6))
          : value.startsWith("node:") && !nodeNames.includes(value.slice(5));
        const options = row.control ? ["off", "reject"] : ["off", "default", "direct", "reject"];
        if (regionalPlatforms.has(row.id)) options.unshift("auto");
        const changed = Object.hasOwn(edits.value, row.id);
        const desc = absent ? "所选出站已失效，暂用默认节点" :
          changed ? "待保存" : row.control ? "可选防护" : now(row) ? "运行中 · " + now(row) :
          row.initial === "off" ? "可单独指定出口" : "基础策略";
        return h("div", { key: row.id, style: { display: "grid", gap: "8px", alignItems: "center",
          gridTemplateColumns: "repeat(auto-fit,minmax(min(225px,100%),1fr))", padding: "10px 0",
          borderBottom: "1px solid #8995a939" } }, [
          h("div", { style: { overflowWrap: "anywhere" } }, [
            h("strong", { title: row.id }, row.label),
            h("div", { style: { opacity: ".82", fontSize: "12px", paddingTop: "3px" } }, desc)
          ]),
          h("select", { "data-platform": row.id, "aria-label": row.label, value,
            style: { ...field, width: "100%", borderColor: changed ? "#4489ff" : "#8995a966" },
            onChange: e => change(row, e.target.value) }, [
            ...options.map(k => option(k, k === "off" && !row.control ? "关闭此项 · 继续匹配" : display(k))),
            ...(absent ? [option(value, "已失效 · " + choice(row).node, true)] : []),
            ...(row.control || !groupTags.length ? [] : [h("optgroup", { label: "原有出站组" },
              groupTags.map(n => option("group:" + n, n)))]),
            ...(row.control ? [] : [h("optgroup", { label: "订阅节点 · " + nodeNames.length },
              nodeNames.map(n => option("node:" + n, n)))])
          ])
        ]);
      };
      const render = () => {
        const term = query.value.trim().toLowerCase();
        const pending = Object.keys(edits.value).length;
        const rows = table.filter(row => {
          const mode = scope.value;
          if (mode === "control" && !row.control) return false;
          if (mode === "service" && row.control) return false;
          if (mode === "active" && choice(row).kind === "off") return false;
          if (mode === "changed" && !edits.value[row.id]) return false;
          if (mode === "missing" && !missing.has(row.id)) return false;
          return !term || [row.label, row.group, row.alias, row.id].join(" ").toLowerCase().includes(term);
        });
        const groups = new Map();
        for (const row of rows) groups.set(row.group, (groups.get(row.group) || 0) + 1);
        const showGroups = !term && !expandedGroup.value && !["changed", "missing"].includes(scope.value);
        const items = expandedGroup.value ? rows.filter(row => row.group === expandedGroup.value) : rows;
        const pages = Math.max(1, Math.ceil(items.length / size));
        const index = Math.min(page.value, pages - 1);
        const tabs = [...(fullNative ? [["all", "全部 " + table.length], ["service", "平台 " + Object.keys(labels).length]]
          : [["all", "全部服务 " + table.length]]), ["active", "已启用"], ["control", "安全控制"],
          ["changed", "待保存 " + pending]];
        if (missing.size) tabs.push(["missing", (fullNative ? "出站失效 " : "节点失效 ") + missing.size]);
        return h("div", { style: { display: "grid", gap: "12px", fontSize: "14px", lineHeight: "1.5",
          minWidth: "0", textAlign: "left" } }, [
          h("div", { style: flex }, [
            h("input", { type: "search", placeholder: "搜索平台、子服务或编号", "aria-label": "搜索平台",
              style: { ...field, flex: "1 1 220px" }, value: query.value,
              onInput: e => { query.value = e.target.value; resetView(); } }),
            h("span", {}, nodeNames.length + " 个节点")
          ]),
          h("div", { style: flex }, tabs.map(([key, name]) =>
            btn(name, () => { scope.value = key; resetView(); }, scope.value === key))),
          message.value ? h("div", { role: "status" }, message.value) : null,
          showGroups ? h("div", { style: { display: "grid", gap: "8px", overflowY: "auto", maxHeight: "43vh",
            gridTemplateColumns: "repeat(auto-fill,minmax(158px,1fr))" } },
            [...groups].map(([name, n]) => btn(name + "  ·  " + n, () => { expandedGroup.value = name; page.value = 0; })))
            : h("div", { key: (term || expandedGroup.value) + index }, [
              h("div", { style: { ...flex, justifyContent: "space-between" } }, [
                expandedGroup.value ? btn("‹ 返回分类", resetView) : null,
                h("strong", {}, (expandedGroup.value || "匹配") + " · " + items.length + " 项"),
                pages > 1 ? h("div", { style: flex }, [
                  btn("上一页", () => page.value = index - 1, false, index === 0),
                  h("span", {}, (index + 1) + " / " + pages),
                  btn("下一页", () => page.value = index + 1, false, index + 1 === pages)
                ]) : null
              ]),
              h("div", { style: { overflowY: "auto", maxHeight: "39vh" } },
                items.length ? items.slice(index * size, (index + 1) * size).map(renderRow) :
                  h("p", {}, "没有匹配的服务。"))
            ]),
          h("div", { style: { ...flex, justifyContent: "space-between" } }, [
            h("span", { style: { flex: "1 1 220px", fontSize: "12px" } },
              regionalPlatforms.size ? "按地区自动只直连已核实的中国站。手选平台出口在下次生成时生效，直连和拦截同步调整 DNS。"
                : fullNative ? "选择下次启动的默认出站。直连和拦截同步调整 DNS，原有组使用远程 DNS。"
                : "保存后重启核心生效。代理节点之间可在首页「控制器」即时切换。"),
            btn(pending ? "放弃并关闭" : "关闭", () => modal.close()),
            btn("撤销更改", () => { edits.value = {}; }, false, !pending),
            btn("保存选择", save, true, !pending)
          ])
        ]);
      };
      const modal = gui.modal({ title: "平台出站目录", width: "87", maxHeight: "92",
        maskClosable: false, footer: false, destroyOnClose: true }, { default: render });
      modal.open();
    }
    const remove = app.addCustomActions(target, { id, component: "Button",
      componentProps: { type: "link", size: "small", onClick: open },
      componentSlots: { default: "平台出站目录" } });
    const dispose = () => {
      stop?.();
      remove();
      if (registry.dispose === dispose) delete registry.dispose;
    };
    const stop = watch?.(current, ok => { if (!ok) dispose(); });
    registry.dispose = dispose;
  }

  // 保留 GUI 的嗅探、DNS 接管与模式控制。仅在规则模式先匹配本仓库，再交回原配置。
  const insert = (before, added) => {
    const i = before.findIndex(r => !["sniff", "hijack-dns", "route-options"].includes(r.action)
      && !["global", "direct"].includes(r.clash_mode));
    const at = i === -1 ? before.length : i;
    return [...before.slice(0, at), ...added, ...before.slice(at)];
  };
  return {
    ...config,
    outbounds: [...outbounds, ...selectors],
    route: { ...route, rule_set: [...oldSets, ...ruleSets], rules: insert(oldRoutes, routes) },
    dns: { ...dns, rules: insert(oldDNS, dnsRules) }
  };
};
