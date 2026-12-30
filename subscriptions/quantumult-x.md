# Quantumult X

[订阅首页](../README.md) · [机器可读清单](quantumult-x.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

扩展默认关闭。正向拦截表已剔除与[广告例外](../ad-exceptions.json)冲突的项。精确豁免请用原生逻辑模板。时效包需按[索引](../index.json)到期停用。
单独订阅 PRO、PRO++、秋风或三合一时，在独立威胁判断之后、广告规则之前保留 PfLocalDirect 对同程 file.40017.cn、js.40017.cn、pic3.40017.cn、pic4.40017.cn、pic5.40017.cn 五个精确主机的动作。不得豁免整个 40017.cn 或跳过威胁判断。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| academic-acm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-acm-001.list) | 同左 | 0 |
| academic-arxiv | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-arxiv-001.list) | 同左 | 0 |
| academic-elsevier | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-elsevier-001.list) | 同左 | 0 |
| academic-ieee | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-ieee-001.list) | 同左 | 0 |
| academic-jstor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-jstor-001.list) | 同左 | 0 |
| academic-sciencedirect | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-sciencedirect-001.list) | 同左 | 0 |
| academic-springer | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-springer-001.list) | 同左 | 0 |
| academic-wiley | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/academic-wiley-001.list) | 同左 | 0 |
| ai-claude | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-claude-001.list) | 同左 | 0 |
| ai-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-copilot-001.list) | 同左 | 0 |
| ai-cursor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-cursor-001.list) | 同左 | 0 |
| ai-gemini | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-gemini-001.list) | 同左 | 0 |
| ai-grok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-grok-001.list) | 同左 | 0 |
| ai-huggingface | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-huggingface-001.list) | 同左 | 0 |
| ai-openai | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-openai-001.list) | 同左 | 0 |
| ai-perplexity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/ai-perplexity-001.list) | 同左 | 0 |
| apple-intelligence | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/apple-intelligence-001.list) | 同左 | 0 |
| apple-private-relay | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/apple-private-relay-001.list) | 同左 | 0 |
| apple-update | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/apple-update-001.list) | 同左 | 0 |
| brand-feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-feishu-cn-001.list) | 同左 | 0 |
| brand-google-fcm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-google-fcm-001.list) | 同左 | 0 |
| brand-lark | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-lark-001.list) | 同左 | 0 |
| brand-ms-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-ms-copilot-001.list) | 同左 | 0 |
| brand-onedrive | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-onedrive-001.list) | 同左 | 0 |
| brand-tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-tesla-cn-001.list) | 同左 | 0 |
| brand-tesla-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-tesla-global-001.list) | 同左 | 0 |
| brand-windows-update | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/brand-windows-update-001.list) | 同左 | 0 |
| bulk-pcdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/bulk-pcdn-cn-001.list) | 同左 | 0 |
| bulk-storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/bulk-storage-cn-001.list) | 同左 | 0 |
| bulk-tracker-private | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/bulk-tracker-private-001.list) | 同左 | 0 |
| bulk-tracker-public | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/bulk-tracker-public-001.list) | 同左 | 0 |
| cloud-control-aws | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cloud-control-aws-001.list) | 同左 | 0 |
| cloud-control-azure | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cloud-control-azure-001.list) | 同左 | 0 |
| cloud-control-cloudflare | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cloud-control-cloudflare-001.list) | 同左 | 0 |
| cloud-control-gcp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cloud-control-gcp-001.list) | 同左 | 0 |
| dev-crates | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/dev-crates-001.list) | 同左 | 0 |
| dev-docker | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/dev-docker-001.list) | 同左 | 0 |
| dev-github | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/dev-github-001.list) | 同左 | 0 |
| dev-gitlab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/dev-gitlab-001.list) | 同左 | 0 |
| dev-npm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/dev-npm-001.list) | 同左 | 0 |
| dev-pypi | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/dev-pypi-001.list) | 同左 | 0 |
| badware-hoster | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/badware-hoster-001.list) | 同左 | 0 |
| balanced-combined | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-001.list) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-002.list) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-003.list) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-004.list) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-005.list) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-006.list) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-007.list) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-008.list) [9](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/balanced-combined-009.list) | 同左 | 53 |
| betting-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/betting-mini-001.list) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/betting-mini-002.list) | 同左 | 0 |
| bypass-strict | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/bypass-strict-001.list) | 同左 | 0 |
| cn-app-lite | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/cn-app-lite-001.list) | 同左 | 3 |
| doh-ip | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/doh-ip-001.list) | 同左 | 0 |
| doh-names | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/doh-names-001.list) | 同左 | 0 |
| dynamic-hosts | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/dynamic-hosts-001.list) | 同左 | 0 |
| fraud | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/fraud-001.list) | 同左 | 0 |
| gateway-threat-ipv4 | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/gateway-threat-ipv4-001.list) | 同左 | 0 |
| global-pro | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-001.list) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-002.list) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-003.list) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-004.list) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-005.list) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-006.list) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-007.list) | 同左 | 53 |
| global-pro-plus | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-001.list) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-002.list) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-003.list) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-004.list) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-005.list) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-006.list) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-007.list) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/quantumult-x/global-pro-plus-008.list) | 同左 | 55 |
| native-amazon | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-amazon-001.list) | 同左 | 0 |
| native-apple | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-apple-001.list) | 同左 | 0 |
| native-huawei | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-huawei-001.list) | 同左 | 0 |
| native-lgwebos | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-lgwebos-001.list) | 同左 | 0 |
| native-oppo-realme | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-oppo-realme-001.list) | 同左 | 0 |
| native-roku | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-roku-001.list) | 同左 | 0 |
| native-samsung | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-samsung-001.list) | 同左 | 0 |
| native-tiktok | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-tiktok-001.list) | 同左 | 0 |
| native-tiktok-extended | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-tiktok-extended-001.list) | 同左 | 0 |
| native-vivo | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-vivo-001.list) | 同左 | 0 |
| native-winoffice | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-winoffice-001.list) | 同左 | 0 |
| native-xiaomi | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/native-xiaomi-001.list) | 同左 | 0 |
| phishing-active | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/phishing-active-001.list) | 同左 | 0 |
| popup | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/popup-001.list) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/popup-002.list) | 同左 | 0 |
| short-links | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/short-links-001.list) | 同左 | 0 |
| threat-medium | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-medium-001.list) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-medium-002.list) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-medium-003.list) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-medium-004.list) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-medium-005.list) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-medium-006.list) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-medium-007.list) | 同左 | 0 |
| threat-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-mini-001.list) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-mini-002.list) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-mini-003.list) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/threat-mini-004.list) | 同左 | 0 |
| broker-fidelity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/broker-fidelity-001.list) | 同左 | 0 |
| broker-ibkr | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/broker-ibkr-001.list) | 同左 | 0 |
| broker-schwab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/broker-schwab-001.list) | 同左 | 0 |
| crypto-binance | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/crypto-binance-001.list) | 同左 | 0 |
| crypto-coinbase | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/crypto-coinbase-001.list) | 同左 | 0 |
| crypto-kraken | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/crypto-kraken-001.list) | 同左 | 0 |
| crypto-okx | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/crypto-okx-001.list) | 同左 | 0 |
| payments-paypal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/payments-paypal-001.list) | 同左 | 0 |
| payments-stripe | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/payments-stripe-001.list) | 同左 | 0 |
| payments-wise | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/payments-wise-001.list) | 同左 | 0 |
| games-ace-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-ace-cn-001.list) | 同左 | 0 |
| games-battlenet | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-battlenet-001.list) | 同左 | 0 |
| games-battlenet-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-battlenet-cn-001.list) | 同左 | 0 |
| games-battlenet-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-battlenet-download-001.list) | 同左 | 0 |
| games-battlenet-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-battlenet-download-cn-001.list) | 同左 | 0 |
| games-ea | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-ea-001.list) | 同左 | 0 |
| games-ea-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-ea-download-001.list) | 同左 | 0 |
| games-epic | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-epic-001.list) | 同左 | 0 |
| games-epic-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-epic-download-001.list) | 同左 | 0 |
| games-epic-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-epic-download-cn-001.list) | 同左 | 0 |
| games-hoyoverse | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-hoyoverse-001.list) | 同左 | 0 |
| games-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-mihoyo-cn-001.list) | 同左 | 0 |
| games-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-netease-cn-001.list) | 同左 | 0 |
| games-nintendo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-nintendo-001.list) | 同左 | 0 |
| games-nintendo-eshop | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-nintendo-eshop-001.list) | 同左 | 0 |
| games-psn | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-psn-001.list) | 同左 | 0 |
| games-psn-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-psn-download-001.list) | 同左 | 0 |
| games-riot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-riot-001.list) | 同左 | 0 |
| games-riot-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-riot-download-001.list) | 同左 | 0 |
| games-steam-china | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-steam-china-001.list) | 同左 | 0 |
| games-steam-community | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-steam-community-001.list) | 同左 | 0 |
| games-steam-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-steam-download-001.list) | 同左 | 0 |
| games-steam-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-steam-download-cn-001.list) | 同左 | 0 |
| games-steam-login | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-steam-login-001.list) | 同左 | 0 |
| games-steam-store | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-steam-store-001.list) | 同左 | 0 |
| games-taptap-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-taptap-cn-001.list) | 同左 | 0 |
| games-taptap-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-taptap-global-001.list) | 同左 | 0 |
| games-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-tencent-cn-001.list) | 同左 | 0 |
| games-ubisoft | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-ubisoft-001.list) | 同左 | 0 |
| games-ubisoft-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-ubisoft-download-001.list) | 同左 | 0 |
| games-ubisoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-ubisoft-download-cn-001.list) | 同左 | 0 |
| games-wanmei-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-wanmei-cn-001.list) | 同左 | 0 |
| games-wegame-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-wegame-cn-001.list) | 同左 | 0 |
| games-xbox | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-xbox-001.list) | 同左 | 0 |
| games-xbox-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-xbox-download-001.list) | 同左 | 0 |
| games-xbox-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/games-xbox-download-cn-001.list) | 同左 | 0 |
| cdn-static | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cdn-static-001.list) | 同左 | 0 |
| speedtest | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/speedtest-001.list) | 同左 | 0 |
| cn-ai | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cn-ai-001.list) | 同左 | 0 |
| cn-apple-cdn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cn-apple-cdn-001.list) | 同左 | 0 |
| cn-ecommerce | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cn-ecommerce-001.list) | 同左 | 0 |
| cn-iot-auto | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cn-iot-auto-001.list) | 同左 | 0 |
| cn-learning | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cn-learning-001.list) | 同左 | 0 |
| cn-storage-mirrors | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cn-storage-mirrors-001.list) | 同左 | 0 |
| cn-video | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/cn-video-001.list) | 同左 | 0 |
| stream-disney | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/stream-disney-001.list) | 同左 | 0 |
| stream-netflix | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/stream-netflix-001.list) | 同左 | 0 |
| stream-primevideo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/stream-primevideo-001.list) | 同左 | 0 |
| stream-spotify | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/stream-spotify-001.list) | 同左 | 0 |
| stream-tiktok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/stream-tiktok-001.list) | 同左 | 0 |
| stream-twitch | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/stream-twitch-001.list) | 同左 | 0 |
| stream-youtube | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/stream-youtube-001.list) | 同左 | 0 |
| mesh-ddns | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/mesh-ddns-001.list) | 同左 | 0 |
| mesh-quickconnect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/mesh-quickconnect-001.list) | 同左 | 0 |
| mesh-tailscale | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/mesh-tailscale-001.list) | 同左 | 0 |
| mesh-zerotier | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/mesh-zerotier-001.list) | 同左 | 0 |
| im-discord | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/im-discord-001.list) | 同左 | 0 |
| im-discord-voice | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/im-discord-voice-001.list) | 同左 | 0 |
| im-line | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/im-line-001.list) | 同左 | 0 |
| im-signal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/im-signal-001.list) | 同左 | 0 |
| im-telegram | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/im-telegram-001.list) | 同左 | 0 |
| im-telegram-dc | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/im-telegram-dc-001.list) | 同左 | 0 |
| im-whatsapp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/im-whatsapp-001.list) | 同左 | 0 |
| time-ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/time-ntp-cn-001.list) | 同左 | 0 |
| media-eu | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/media-eu-001.list) | 同左 | 0 |
| media-gb | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/media-gb-001.list) | 同左 | 0 |
| media-hk | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/media-hk-001.list) | 同左 | 0 |
| media-jp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/media-jp-001.list) | 同左 | 0 |
| media-sg | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/media-sg-001.list) | 同左 | 0 |
| media-tw | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/media-tw-001.list) | 同左 | 0 |
| media-us | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/quantumult-x/media-us-001.list) | 同左 | 0 |
