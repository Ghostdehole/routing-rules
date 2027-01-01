# sing-box / PassWall2 / GUI.for.SingBox

[订阅首页](../README.md) · [机器可读清单](sing-box.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

扩展默认关闭。正向拦截表已剔除与[广告例外](../ad-exceptions.json)冲突的项。精确豁免请用原生逻辑模板。时效包需按[索引](../index.json)到期停用。
单独订阅 PRO、PRO++、秋风或三合一时，在独立威胁判断之后、广告规则之前保留 PfLocalDirect 对同程 file.40017.cn、js.40017.cn、pic3.40017.cn、pic4.40017.cn、pic5.40017.cn 五个精确主机的动作。不得豁免整个 40017.cn 或跳过威胁判断。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| academic-acm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-acm-001.srs) | 同左 | 0 |
| academic-arxiv | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-arxiv-001.srs) | 同左 | 0 |
| academic-elsevier | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-elsevier-001.srs) | 同左 | 0 |
| academic-ieee | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-ieee-001.srs) | 同左 | 0 |
| academic-jstor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-jstor-001.srs) | 同左 | 0 |
| academic-sciencedirect | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-sciencedirect-001.srs) | 同左 | 0 |
| academic-springer | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-springer-001.srs) | 同左 | 0 |
| academic-wiley | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/academic-wiley-001.srs) | 同左 | 0 |
| ai-claude | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-claude-001.srs) | 同左 | 0 |
| ai-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-copilot-001.srs) | 同左 | 0 |
| ai-cursor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-cursor-001.srs) | 同左 | 0 |
| ai-gemini | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-gemini-001.srs) | 同左 | 0 |
| ai-grok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-grok-001.srs) | 同左 | 0 |
| ai-huggingface | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-huggingface-001.srs) | 同左 | 0 |
| ai-openai | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-openai-001.srs) | 同左 | 0 |
| ai-perplexity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/ai-perplexity-001.srs) | 同左 | 0 |
| apple-intelligence | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/apple-intelligence-001.srs) | 同左 | 0 |
| apple-private-relay | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/apple-private-relay-001.srs) | 同左 | 0 |
| apple-update | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/apple-update-001.srs) | 同左 | 0 |
| brand-feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-feishu-cn-001.srs) | 同左 | 0 |
| brand-google-fcm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-google-fcm-001.srs) | 同左 | 0 |
| brand-lark | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-lark-001.srs) | 同左 | 0 |
| brand-ms-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-ms-copilot-001.srs) | 同左 | 0 |
| brand-onedrive | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-onedrive-001.srs) | 同左 | 0 |
| brand-tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-tesla-cn-001.srs) | 同左 | 0 |
| brand-tesla-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-tesla-global-001.srs) | 同左 | 0 |
| brand-windows-update | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/brand-windows-update-001.srs) | 同左 | 0 |
| bulk-pcdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/bulk-pcdn-cn-001.srs) | 同左 | 0 |
| bulk-storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/bulk-storage-cn-001.srs) | 同左 | 0 |
| bulk-tracker-private | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/bulk-tracker-private-001.srs) | 同左 | 0 |
| bulk-tracker-public | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/bulk-tracker-public-001.srs) | 同左 | 0 |
| cloud-control-aws | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cloud-control-aws-001.srs) | 同左 | 0 |
| cloud-control-azure | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cloud-control-azure-001.srs) | 同左 | 0 |
| cloud-control-cloudflare | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cloud-control-cloudflare-001.srs) | 同左 | 0 |
| cloud-control-gcp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cloud-control-gcp-001.srs) | 同左 | 0 |
| dev-crates | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/dev-crates-001.srs) | 同左 | 0 |
| dev-docker | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/dev-docker-001.srs) | 同左 | 0 |
| dev-github | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/dev-github-001.srs) | 同左 | 0 |
| dev-gitlab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/dev-gitlab-001.srs) | 同左 | 0 |
| dev-npm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/dev-npm-001.srs) | 同左 | 0 |
| dev-pypi | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/dev-pypi-001.srs) | 同左 | 0 |
| badware-hoster | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/badware-hoster-001.srs) | 同左 | 0 |
| balanced-combined | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-001.srs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-002.srs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-003.srs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-004.srs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-005.srs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-006.srs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-007.srs) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-008.srs) [9](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/balanced-combined-009.srs) | 同左 | 50 |
| betting-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/betting-mini-001.srs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/betting-mini-002.srs) | 同左 | 0 |
| bypass-strict | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/bypass-strict-001.srs) | 同左 | 0 |
| cn-app-lite | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/cn-app-lite-001.srs) | 同左 | 3 |
| doh-ip | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/doh-ip-001.srs) | 同左 | 0 |
| doh-names | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/doh-names-001.srs) | 同左 | 0 |
| dynamic-hosts | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/dynamic-hosts-001.srs) | 同左 | 0 |
| fraud | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/fraud-001.srs) | 同左 | 0 |
| gateway-threat-ipv4 | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/gateway-threat-ipv4-001.srs) | 同左 | 0 |
| global-pro | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-001.srs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-002.srs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-003.srs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-004.srs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-005.srs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-006.srs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-007.srs) | 同左 | 50 |
| global-pro-plus | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-001.srs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-002.srs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-003.srs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-004.srs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-005.srs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-006.srs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-007.srs) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/sing-box/global-pro-plus-008.srs) | 同左 | 52 |
| native-amazon | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-amazon-001.srs) | 同左 | 0 |
| native-apple | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-apple-001.srs) | 同左 | 0 |
| native-huawei | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-huawei-001.srs) | 同左 | 0 |
| native-lgwebos | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-lgwebos-001.srs) | 同左 | 0 |
| native-oppo-realme | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-oppo-realme-001.srs) | 同左 | 0 |
| native-roku | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-roku-001.srs) | 同左 | 0 |
| native-samsung | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-samsung-001.srs) | 同左 | 0 |
| native-tiktok | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-tiktok-001.srs) | 同左 | 0 |
| native-tiktok-extended | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-tiktok-extended-001.srs) | 同左 | 0 |
| native-vivo | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-vivo-001.srs) | 同左 | 0 |
| native-winoffice | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-winoffice-001.srs) | 同左 | 0 |
| native-xiaomi | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/native-xiaomi-001.srs) | 同左 | 0 |
| phishing-active | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/phishing-active-001.srs) | 同左 | 0 |
| popup | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/popup-001.srs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/popup-002.srs) | 同左 | 0 |
| short-links | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/short-links-001.srs) | 同左 | 0 |
| threat-medium | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-medium-001.srs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-medium-002.srs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-medium-003.srs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-medium-004.srs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-medium-005.srs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-medium-006.srs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-medium-007.srs) | 同左 | 0 |
| threat-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-mini-001.srs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-mini-002.srs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-mini-003.srs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/threat-mini-004.srs) | 同左 | 0 |
| broker-fidelity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/broker-fidelity-001.srs) | 同左 | 0 |
| broker-ibkr | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/broker-ibkr-001.srs) | 同左 | 0 |
| broker-schwab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/broker-schwab-001.srs) | 同左 | 0 |
| crypto-binance | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/crypto-binance-001.srs) | 同左 | 0 |
| crypto-coinbase | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/crypto-coinbase-001.srs) | 同左 | 0 |
| crypto-kraken | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/crypto-kraken-001.srs) | 同左 | 0 |
| crypto-okx | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/crypto-okx-001.srs) | 同左 | 0 |
| payments-paypal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/payments-paypal-001.srs) | 同左 | 0 |
| payments-stripe | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/payments-stripe-001.srs) | 同左 | 0 |
| payments-wise | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/payments-wise-001.srs) | 同左 | 0 |
| games-ace-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-ace-cn-001.srs) | 同左 | 0 |
| games-battlenet | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-battlenet-001.srs) | 同左 | 0 |
| games-battlenet-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-battlenet-cn-001.srs) | 同左 | 0 |
| games-battlenet-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-battlenet-download-001.srs) | 同左 | 0 |
| games-battlenet-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-battlenet-download-cn-001.srs) | 同左 | 0 |
| games-ea | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-ea-001.srs) | 同左 | 0 |
| games-ea-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-ea-download-001.srs) | 同左 | 0 |
| games-epic | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-epic-001.srs) | 同左 | 0 |
| games-epic-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-epic-download-001.srs) | 同左 | 0 |
| games-epic-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-epic-download-cn-001.srs) | 同左 | 0 |
| games-hoyoverse | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-hoyoverse-001.srs) | 同左 | 0 |
| games-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-mihoyo-cn-001.srs) | 同左 | 0 |
| games-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-netease-cn-001.srs) | 同左 | 0 |
| games-nintendo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-nintendo-001.srs) | 同左 | 0 |
| games-nintendo-eshop | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-nintendo-eshop-001.srs) | 同左 | 0 |
| games-psn | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-psn-001.srs) | 同左 | 0 |
| games-psn-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-psn-download-001.srs) | 同左 | 0 |
| games-riot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-riot-001.srs) | 同左 | 0 |
| games-riot-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-riot-download-001.srs) | 同左 | 0 |
| games-steam-china | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-steam-china-001.srs) | 同左 | 0 |
| games-steam-community | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-steam-community-001.srs) | 同左 | 0 |
| games-steam-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-steam-download-001.srs) | 同左 | 0 |
| games-steam-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-steam-download-cn-001.srs) | 同左 | 0 |
| games-steam-login | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-steam-login-001.srs) | 同左 | 0 |
| games-steam-store | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-steam-store-001.srs) | 同左 | 0 |
| games-taptap-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-taptap-cn-001.srs) | 同左 | 0 |
| games-taptap-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-taptap-global-001.srs) | 同左 | 0 |
| games-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-tencent-cn-001.srs) | 同左 | 0 |
| games-ubisoft | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-ubisoft-001.srs) | 同左 | 0 |
| games-ubisoft-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-ubisoft-download-001.srs) | 同左 | 0 |
| games-ubisoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-ubisoft-download-cn-001.srs) | 同左 | 0 |
| games-wanmei-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-wanmei-cn-001.srs) | 同左 | 0 |
| games-wegame-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-wegame-cn-001.srs) | 同左 | 0 |
| games-xbox | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-xbox-001.srs) | 同左 | 0 |
| games-xbox-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-xbox-download-001.srs) | 同左 | 0 |
| games-xbox-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/games-xbox-download-cn-001.srs) | 同左 | 0 |
| cdn-static | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cdn-static-001.srs) | 同左 | 0 |
| speedtest | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/speedtest-001.srs) | 同左 | 0 |
| cn-ai | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cn-ai-001.srs) | 同左 | 0 |
| cn-apple-cdn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cn-apple-cdn-001.srs) | 同左 | 0 |
| cn-ecommerce | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cn-ecommerce-001.srs) | 同左 | 0 |
| cn-iot-auto | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cn-iot-auto-001.srs) | 同左 | 0 |
| cn-learning | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cn-learning-001.srs) | 同左 | 0 |
| cn-storage-mirrors | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cn-storage-mirrors-001.srs) | 同左 | 0 |
| cn-video | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/cn-video-001.srs) | 同左 | 0 |
| stream-disney | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/stream-disney-001.srs) | 同左 | 0 |
| stream-netflix | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/stream-netflix-001.srs) | 同左 | 0 |
| stream-primevideo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/stream-primevideo-001.srs) | 同左 | 0 |
| stream-spotify | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/stream-spotify-001.srs) | 同左 | 0 |
| stream-tiktok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/stream-tiktok-001.srs) | 同左 | 0 |
| stream-twitch | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/stream-twitch-001.srs) | 同左 | 0 |
| stream-youtube | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/stream-youtube-001.srs) | 同左 | 0 |
| mesh-ddns | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/mesh-ddns-001.srs) | 同左 | 0 |
| mesh-quickconnect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/mesh-quickconnect-001.srs) | 同左 | 0 |
| mesh-tailscale | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/mesh-tailscale-001.srs) | 同左 | 0 |
| mesh-zerotier | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/mesh-zerotier-001.srs) | 同左 | 0 |
| im-discord | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/im-discord-001.srs) | 同左 | 0 |
| im-discord-voice | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/im-discord-voice-001.srs) | 同左 | 0 |
| im-line | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/im-line-001.srs) | 同左 | 0 |
| im-signal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/im-signal-001.srs) | 同左 | 0 |
| im-telegram | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/im-telegram-001.srs) | 同左 | 0 |
| im-telegram-dc | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/im-telegram-dc-001.srs) | 同左 | 0 |
| im-whatsapp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/im-whatsapp-001.srs) | 同左 | 0 |
| time-ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/time-ntp-cn-001.srs) | 同左 | 0 |
| media-eu | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/media-eu-001.srs) | 同左 | 0 |
| media-gb | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/media-gb-001.srs) | 同左 | 0 |
| media-hk | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/media-hk-001.srs) | 同左 | 0 |
| media-jp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/media-jp-001.srs) | 同左 | 0 |
| media-sg | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/media-sg-001.srs) | 同左 | 0 |
| media-tw | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/media-tw-001.srs) | 同左 | 0 |
| media-us | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/sing-box/media-us-001.srs) | 同左 | 0 |
