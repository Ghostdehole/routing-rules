# Xray / V2Ray

[订阅首页](../README.md) · [机器可读清单](xray.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

扩展默认关闭。正向拦截表已剔除与[广告例外](../ad-exceptions.json)冲突的项。精确豁免请用原生逻辑模板。时效包需按[索引](../index.json)到期停用。
单独订阅 PRO、PRO++、秋风或三合一时，在独立威胁判断之后、广告规则之前保留 PfLocalDirect 对同程 file.40017.cn、js.40017.cn、pic3.40017.cn、pic4.40017.cn、pic5.40017.cn 五个精确主机的动作。不得豁免整个 40017.cn 或跳过威胁判断。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| academic-acm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-acm-001.json) | 同左 | 0 |
| academic-arxiv | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-arxiv-001.json) | 同左 | 0 |
| academic-elsevier | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-elsevier-001.json) | 同左 | 0 |
| academic-ieee | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-ieee-001.json) | 同左 | 0 |
| academic-jstor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-jstor-001.json) | 同左 | 0 |
| academic-sciencedirect | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-sciencedirect-001.json) | 同左 | 0 |
| academic-springer | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-springer-001.json) | 同左 | 0 |
| academic-wiley | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/academic-wiley-001.json) | 同左 | 0 |
| ai-claude | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-claude-001.json) | 同左 | 0 |
| ai-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-copilot-001.json) | 同左 | 0 |
| ai-cursor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-cursor-001.json) | 同左 | 0 |
| ai-gemini | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-gemini-001.json) | 同左 | 0 |
| ai-grok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-grok-001.json) | 同左 | 0 |
| ai-huggingface | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-huggingface-001.json) | 同左 | 0 |
| ai-openai | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-openai-001.json) | 同左 | 0 |
| ai-perplexity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/ai-perplexity-001.json) | 同左 | 0 |
| apple-intelligence | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/apple-intelligence-001.json) | 同左 | 0 |
| apple-private-relay | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/apple-private-relay-001.json) | 同左 | 0 |
| apple-update | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/apple-update-001.json) | 同左 | 0 |
| brand-feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-feishu-cn-001.json) | 同左 | 0 |
| brand-google-fcm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-google-fcm-001.json) | 同左 | 0 |
| brand-lark | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-lark-001.json) | 同左 | 0 |
| brand-ms-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-ms-copilot-001.json) | 同左 | 0 |
| brand-onedrive | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-onedrive-001.json) | 同左 | 0 |
| brand-tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-tesla-cn-001.json) | 同左 | 0 |
| brand-tesla-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-tesla-global-001.json) | 同左 | 0 |
| brand-windows-update | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/brand-windows-update-001.json) | 同左 | 0 |
| bulk-pcdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/bulk-pcdn-cn-001.json) | 同左 | 0 |
| bulk-storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/bulk-storage-cn-001.json) | 同左 | 0 |
| bulk-tracker-private | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/bulk-tracker-private-001.json) | 同左 | 0 |
| bulk-tracker-public | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/bulk-tracker-public-001.json) | 同左 | 0 |
| cloud-control-aws | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cloud-control-aws-001.json) | 同左 | 0 |
| cloud-control-azure | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cloud-control-azure-001.json) | 同左 | 0 |
| cloud-control-cloudflare | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cloud-control-cloudflare-001.json) | 同左 | 0 |
| cloud-control-gcp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cloud-control-gcp-001.json) | 同左 | 0 |
| dev-crates | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/dev-crates-001.json) | 同左 | 0 |
| dev-docker | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/dev-docker-001.json) | 同左 | 0 |
| dev-github | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/dev-github-001.json) | 同左 | 0 |
| dev-gitlab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/dev-gitlab-001.json) | 同左 | 0 |
| dev-npm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/dev-npm-001.json) | 同左 | 0 |
| dev-pypi | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/dev-pypi-001.json) | 同左 | 0 |
| badware-hoster | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/badware-hoster-001.json) | 同左 | 0 |
| balanced-combined | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-001.json) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-002.json) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-003.json) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-004.json) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-005.json) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-006.json) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-007.json) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-008.json) [9](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/balanced-combined-009.json) | 同左 | 51 |
| betting-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/betting-mini-001.json) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/betting-mini-002.json) | 同左 | 0 |
| bypass-strict | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/bypass-strict-001.json) | 同左 | 0 |
| cn-app-lite | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/cn-app-lite-001.json) | 同左 | 3 |
| doh-ip | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/doh-ip-001.json) | 同左 | 0 |
| doh-names | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/doh-names-001.json) | 同左 | 0 |
| dynamic-hosts | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/dynamic-hosts-001.json) | 同左 | 0 |
| fraud | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/fraud-001.json) | 同左 | 0 |
| gateway-threat-ipv4 | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/gateway-threat-ipv4-001.json) | 同左 | 0 |
| global-pro | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-001.json) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-002.json) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-003.json) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-004.json) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-005.json) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-006.json) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-007.json) | 同左 | 51 |
| global-pro-plus | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-001.json) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-002.json) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-003.json) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-004.json) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-005.json) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-006.json) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-007.json) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/v2ray-routing/global-pro-plus-008.json) | 同左 | 54 |
| native-amazon | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-amazon-001.json) | 同左 | 0 |
| native-apple | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-apple-001.json) | 同左 | 0 |
| native-huawei | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-huawei-001.json) | 同左 | 0 |
| native-lgwebos | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-lgwebos-001.json) | 同左 | 0 |
| native-oppo-realme | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-oppo-realme-001.json) | 同左 | 0 |
| native-roku | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-roku-001.json) | 同左 | 0 |
| native-samsung | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-samsung-001.json) | 同左 | 0 |
| native-tiktok | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-tiktok-001.json) | 同左 | 0 |
| native-tiktok-extended | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-tiktok-extended-001.json) | 同左 | 0 |
| native-vivo | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-vivo-001.json) | 同左 | 0 |
| native-winoffice | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-winoffice-001.json) | 同左 | 0 |
| native-xiaomi | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/native-xiaomi-001.json) | 同左 | 0 |
| phishing-active | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/phishing-active-001.json) | 同左 | 0 |
| popup | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/popup-001.json) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/popup-002.json) | 同左 | 0 |
| short-links | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/short-links-001.json) | 同左 | 0 |
| threat-medium | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-medium-001.json) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-medium-002.json) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-medium-003.json) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-medium-004.json) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-medium-005.json) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-medium-006.json) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-medium-007.json) | 同左 | 0 |
| threat-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-mini-001.json) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-mini-002.json) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-mini-003.json) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/threat-mini-004.json) | 同左 | 0 |
| broker-fidelity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/broker-fidelity-001.json) | 同左 | 0 |
| broker-ibkr | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/broker-ibkr-001.json) | 同左 | 0 |
| broker-schwab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/broker-schwab-001.json) | 同左 | 0 |
| crypto-binance | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/crypto-binance-001.json) | 同左 | 0 |
| crypto-coinbase | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/crypto-coinbase-001.json) | 同左 | 0 |
| crypto-kraken | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/crypto-kraken-001.json) | 同左 | 0 |
| crypto-okx | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/crypto-okx-001.json) | 同左 | 0 |
| payments-paypal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/payments-paypal-001.json) | 同左 | 0 |
| payments-stripe | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/payments-stripe-001.json) | 同左 | 0 |
| payments-wise | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/payments-wise-001.json) | 同左 | 0 |
| games-ace-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-ace-cn-001.json) | 同左 | 0 |
| games-battlenet | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-battlenet-001.json) | 同左 | 0 |
| games-battlenet-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-battlenet-cn-001.json) | 同左 | 0 |
| games-battlenet-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-battlenet-download-001.json) | 同左 | 0 |
| games-battlenet-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-battlenet-download-cn-001.json) | 同左 | 0 |
| games-ea | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-ea-001.json) | 同左 | 0 |
| games-ea-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-ea-download-001.json) | 同左 | 0 |
| games-epic | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-epic-001.json) | 同左 | 0 |
| games-epic-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-epic-download-001.json) | 同左 | 0 |
| games-epic-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-epic-download-cn-001.json) | 同左 | 0 |
| games-hoyoverse | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-hoyoverse-001.json) | 同左 | 0 |
| games-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-mihoyo-cn-001.json) | 同左 | 0 |
| games-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-netease-cn-001.json) | 同左 | 0 |
| games-nintendo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-nintendo-001.json) | 同左 | 0 |
| games-nintendo-eshop | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-nintendo-eshop-001.json) | 同左 | 0 |
| games-psn | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-psn-001.json) | 同左 | 0 |
| games-psn-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-psn-download-001.json) | 同左 | 0 |
| games-riot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-riot-001.json) | 同左 | 0 |
| games-riot-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-riot-download-001.json) | 同左 | 0 |
| games-steam-china | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-steam-china-001.json) | 同左 | 0 |
| games-steam-community | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-steam-community-001.json) | 同左 | 0 |
| games-steam-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-steam-download-001.json) | 同左 | 0 |
| games-steam-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-steam-download-cn-001.json) | 同左 | 0 |
| games-steam-login | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-steam-login-001.json) | 同左 | 0 |
| games-steam-store | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-steam-store-001.json) | 同左 | 0 |
| games-taptap-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-taptap-cn-001.json) | 同左 | 0 |
| games-taptap-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-taptap-global-001.json) | 同左 | 0 |
| games-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-tencent-cn-001.json) | 同左 | 0 |
| games-ubisoft | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-ubisoft-001.json) | 同左 | 0 |
| games-ubisoft-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-ubisoft-download-001.json) | 同左 | 0 |
| games-ubisoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-ubisoft-download-cn-001.json) | 同左 | 0 |
| games-wanmei-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-wanmei-cn-001.json) | 同左 | 0 |
| games-wegame-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-wegame-cn-001.json) | 同左 | 0 |
| games-xbox | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-xbox-001.json) | 同左 | 0 |
| games-xbox-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-xbox-download-001.json) | 同左 | 0 |
| games-xbox-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/games-xbox-download-cn-001.json) | 同左 | 0 |
| cdn-static | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cdn-static-001.json) | 同左 | 0 |
| speedtest | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/speedtest-001.json) | 同左 | 0 |
| cn-ai | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cn-ai-001.json) | 同左 | 0 |
| cn-apple-cdn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cn-apple-cdn-001.json) | 同左 | 0 |
| cn-ecommerce | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cn-ecommerce-001.json) | 同左 | 0 |
| cn-iot-auto | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cn-iot-auto-001.json) | 同左 | 0 |
| cn-learning | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cn-learning-001.json) | 同左 | 0 |
| cn-storage-mirrors | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cn-storage-mirrors-001.json) | 同左 | 0 |
| cn-video | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/cn-video-001.json) | 同左 | 0 |
| stream-disney | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/stream-disney-001.json) | 同左 | 0 |
| stream-netflix | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/stream-netflix-001.json) | 同左 | 0 |
| stream-primevideo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/stream-primevideo-001.json) | 同左 | 0 |
| stream-spotify | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/stream-spotify-001.json) | 同左 | 0 |
| stream-tiktok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/stream-tiktok-001.json) | 同左 | 0 |
| stream-twitch | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/stream-twitch-001.json) | 同左 | 0 |
| stream-youtube | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/stream-youtube-001.json) | 同左 | 0 |
| mesh-ddns | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/mesh-ddns-001.json) | 同左 | 0 |
| mesh-quickconnect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/mesh-quickconnect-001.json) | 同左 | 0 |
| mesh-tailscale | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/mesh-tailscale-001.json) | 同左 | 0 |
| mesh-zerotier | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/mesh-zerotier-001.json) | 同左 | 0 |
| im-discord | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/im-discord-001.json) | 同左 | 0 |
| im-discord-voice | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/im-discord-voice-001.json) | 同左 | 0 |
| im-line | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/im-line-001.json) | 同左 | 0 |
| im-signal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/im-signal-001.json) | 同左 | 0 |
| im-telegram | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/im-telegram-001.json) | 同左 | 0 |
| im-telegram-dc | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/im-telegram-dc-001.json) | 同左 | 0 |
| im-whatsapp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/im-whatsapp-001.json) | 同左 | 0 |
| time-ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/time-ntp-cn-001.json) | 同左 | 0 |
| media-eu | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/media-eu-001.json) | 同左 | 0 |
| media-gb | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/media-gb-001.json) | 同左 | 0 |
| media-hk | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/media-hk-001.json) | 同左 | 0 |
| media-jp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/media-jp-001.json) | 同左 | 0 |
| media-sg | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/media-sg-001.json) | 同左 | 0 |
| media-tw | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/media-tw-001.json) | 同左 | 0 |
| media-us | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/v2ray-routing/media-us-001.json) | 同左 | 0 |
