# Clash 经典格式

[订阅首页](../README.md) · [机器可读清单](clash.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

扩展默认关闭。正向拦截表已剔除与[广告例外](../ad-exceptions.json)冲突的项。精确豁免请用原生逻辑模板。时效包需按[索引](../index.json)到期停用。
单独订阅 PRO、PRO++、秋风或三合一时，在独立威胁判断之后、广告规则之前保留 PfLocalDirect 对同程 file.40017.cn、js.40017.cn、pic3.40017.cn、pic4.40017.cn、pic5.40017.cn 五个精确主机的动作。不得豁免整个 40017.cn 或跳过威胁判断。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| academic-acm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-acm-001.yaml) | 同左 | 0 |
| academic-arxiv | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-arxiv-001.yaml) | 同左 | 0 |
| academic-elsevier | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-elsevier-001.yaml) | 同左 | 0 |
| academic-ieee | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-ieee-001.yaml) | 同左 | 0 |
| academic-jstor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-jstor-001.yaml) | 同左 | 0 |
| academic-sciencedirect | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-sciencedirect-001.yaml) | 同左 | 0 |
| academic-springer | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-springer-001.yaml) | 同左 | 0 |
| academic-wiley | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/academic-wiley-001.yaml) | 同左 | 0 |
| ai-claude | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-claude-001.yaml) | 同左 | 0 |
| ai-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-copilot-001.yaml) | 同左 | 0 |
| ai-cursor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-cursor-001.yaml) | 同左 | 0 |
| ai-gemini | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-gemini-001.yaml) | 同左 | 0 |
| ai-grok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-grok-001.yaml) | 同左 | 0 |
| ai-huggingface | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-huggingface-001.yaml) | 同左 | 0 |
| ai-openai | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-openai-001.yaml) | 同左 | 0 |
| ai-perplexity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/ai-perplexity-001.yaml) | 同左 | 0 |
| apple-intelligence | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/apple-intelligence-001.yaml) | 同左 | 0 |
| apple-private-relay | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/apple-private-relay-001.yaml) | 同左 | 0 |
| apple-update | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/apple-update-001.yaml) | 同左 | 0 |
| brand-feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-feishu-cn-001.yaml) | 同左 | 0 |
| brand-google-fcm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-google-fcm-001.yaml) | 同左 | 0 |
| brand-lark | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-lark-001.yaml) | 同左 | 0 |
| brand-ms-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-ms-copilot-001.yaml) | 同左 | 0 |
| brand-onedrive | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-onedrive-001.yaml) | 同左 | 0 |
| brand-tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-tesla-cn-001.yaml) | 同左 | 0 |
| brand-tesla-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-tesla-global-001.yaml) | 同左 | 0 |
| brand-windows-update | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/brand-windows-update-001.yaml) | 同左 | 0 |
| bulk-pcdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/bulk-pcdn-cn-001.yaml) | 同左 | 0 |
| bulk-storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/bulk-storage-cn-001.yaml) | 同左 | 0 |
| bulk-tracker-private | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/bulk-tracker-private-001.yaml) | 同左 | 0 |
| bulk-tracker-public | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/bulk-tracker-public-001.yaml) | 同左 | 0 |
| cloud-control-aws | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cloud-control-aws-001.yaml) | 同左 | 0 |
| cloud-control-azure | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cloud-control-azure-001.yaml) | 同左 | 0 |
| cloud-control-cloudflare | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cloud-control-cloudflare-001.yaml) | 同左 | 0 |
| cloud-control-gcp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cloud-control-gcp-001.yaml) | 同左 | 0 |
| dev-crates | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/dev-crates-001.yaml) | 同左 | 0 |
| dev-docker | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/dev-docker-001.yaml) | 同左 | 0 |
| dev-github | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/dev-github-001.yaml) | 同左 | 0 |
| dev-gitlab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/dev-gitlab-001.yaml) | 同左 | 0 |
| dev-npm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/dev-npm-001.yaml) | 同左 | 0 |
| dev-pypi | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/dev-pypi-001.yaml) | 同左 | 0 |
| badware-hoster | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/badware-hoster-001.yaml) | 同左 | 0 |
| balanced-combined | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-001.yaml) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-002.yaml) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-003.yaml) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-004.yaml) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-005.yaml) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-006.yaml) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-007.yaml) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-008.yaml) [9](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/balanced-combined-009.yaml) | 同左 | 53 |
| betting-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/betting-mini-001.yaml) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/betting-mini-002.yaml) | 同左 | 0 |
| bypass-strict | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/bypass-strict-001.yaml) | 同左 | 0 |
| cn-app-lite | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/cn-app-lite-001.yaml) | 同左 | 3 |
| doh-ip | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/doh-ip-001.yaml) | 同左 | 0 |
| doh-names | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/doh-names-001.yaml) | 同左 | 0 |
| dynamic-hosts | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/dynamic-hosts-001.yaml) | 同左 | 0 |
| fraud | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/fraud-001.yaml) | 同左 | 0 |
| gateway-threat-ipv4 | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/gateway-threat-ipv4-001.yaml) | 同左 | 0 |
| global-pro | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-001.yaml) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-002.yaml) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-003.yaml) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-004.yaml) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-005.yaml) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-006.yaml) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-007.yaml) | 同左 | 53 |
| global-pro-plus | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-001.yaml) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-002.yaml) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-003.yaml) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-004.yaml) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-005.yaml) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-006.yaml) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-007.yaml) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/classical-yaml/global-pro-plus-008.yaml) | 同左 | 55 |
| native-amazon | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-amazon-001.yaml) | 同左 | 0 |
| native-apple | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-apple-001.yaml) | 同左 | 0 |
| native-huawei | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-huawei-001.yaml) | 同左 | 0 |
| native-lgwebos | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-lgwebos-001.yaml) | 同左 | 0 |
| native-oppo-realme | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-oppo-realme-001.yaml) | 同左 | 0 |
| native-roku | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-roku-001.yaml) | 同左 | 0 |
| native-samsung | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-samsung-001.yaml) | 同左 | 0 |
| native-tiktok | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-tiktok-001.yaml) | 同左 | 0 |
| native-tiktok-extended | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-tiktok-extended-001.yaml) | 同左 | 0 |
| native-vivo | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-vivo-001.yaml) | 同左 | 0 |
| native-winoffice | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-winoffice-001.yaml) | 同左 | 0 |
| native-xiaomi | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/native-xiaomi-001.yaml) | 同左 | 0 |
| phishing-active | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/phishing-active-001.yaml) | 同左 | 0 |
| popup | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/popup-001.yaml) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/popup-002.yaml) | 同左 | 0 |
| short-links | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/short-links-001.yaml) | 同左 | 0 |
| threat-medium | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-medium-001.yaml) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-medium-002.yaml) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-medium-003.yaml) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-medium-004.yaml) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-medium-005.yaml) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-medium-006.yaml) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-medium-007.yaml) | 同左 | 0 |
| threat-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-mini-001.yaml) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-mini-002.yaml) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-mini-003.yaml) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/threat-mini-004.yaml) | 同左 | 0 |
| broker-fidelity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/broker-fidelity-001.yaml) | 同左 | 0 |
| broker-ibkr | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/broker-ibkr-001.yaml) | 同左 | 0 |
| broker-schwab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/broker-schwab-001.yaml) | 同左 | 0 |
| crypto-binance | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/crypto-binance-001.yaml) | 同左 | 0 |
| crypto-coinbase | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/crypto-coinbase-001.yaml) | 同左 | 0 |
| crypto-kraken | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/crypto-kraken-001.yaml) | 同左 | 0 |
| crypto-okx | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/crypto-okx-001.yaml) | 同左 | 0 |
| payments-paypal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/payments-paypal-001.yaml) | 同左 | 0 |
| payments-stripe | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/payments-stripe-001.yaml) | 同左 | 0 |
| payments-wise | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/payments-wise-001.yaml) | 同左 | 0 |
| games-ace-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-ace-cn-001.yaml) | 同左 | 0 |
| games-battlenet | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-battlenet-001.yaml) | 同左 | 0 |
| games-battlenet-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-battlenet-cn-001.yaml) | 同左 | 0 |
| games-battlenet-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-battlenet-download-001.yaml) | 同左 | 0 |
| games-battlenet-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-battlenet-download-cn-001.yaml) | 同左 | 0 |
| games-ea | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-ea-001.yaml) | 同左 | 0 |
| games-ea-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-ea-download-001.yaml) | 同左 | 0 |
| games-epic | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-epic-001.yaml) | 同左 | 0 |
| games-epic-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-epic-download-001.yaml) | 同左 | 0 |
| games-epic-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-epic-download-cn-001.yaml) | 同左 | 0 |
| games-hoyoverse | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-hoyoverse-001.yaml) | 同左 | 0 |
| games-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-mihoyo-cn-001.yaml) | 同左 | 0 |
| games-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-netease-cn-001.yaml) | 同左 | 0 |
| games-nintendo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-nintendo-001.yaml) | 同左 | 0 |
| games-nintendo-eshop | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-nintendo-eshop-001.yaml) | 同左 | 0 |
| games-psn | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-psn-001.yaml) | 同左 | 0 |
| games-psn-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-psn-download-001.yaml) | 同左 | 0 |
| games-riot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-riot-001.yaml) | 同左 | 0 |
| games-riot-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-riot-download-001.yaml) | 同左 | 0 |
| games-steam-china | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-steam-china-001.yaml) | 同左 | 0 |
| games-steam-community | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-steam-community-001.yaml) | 同左 | 0 |
| games-steam-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-steam-download-001.yaml) | 同左 | 0 |
| games-steam-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-steam-download-cn-001.yaml) | 同左 | 0 |
| games-steam-login | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-steam-login-001.yaml) | 同左 | 0 |
| games-steam-store | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-steam-store-001.yaml) | 同左 | 0 |
| games-taptap-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-taptap-cn-001.yaml) | 同左 | 0 |
| games-taptap-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-taptap-global-001.yaml) | 同左 | 0 |
| games-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-tencent-cn-001.yaml) | 同左 | 0 |
| games-ubisoft | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-ubisoft-001.yaml) | 同左 | 0 |
| games-ubisoft-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-ubisoft-download-001.yaml) | 同左 | 0 |
| games-ubisoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-ubisoft-download-cn-001.yaml) | 同左 | 0 |
| games-wanmei-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-wanmei-cn-001.yaml) | 同左 | 0 |
| games-wegame-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-wegame-cn-001.yaml) | 同左 | 0 |
| games-xbox | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-xbox-001.yaml) | 同左 | 0 |
| games-xbox-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-xbox-download-001.yaml) | 同左 | 0 |
| games-xbox-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/games-xbox-download-cn-001.yaml) | 同左 | 0 |
| cdn-static | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cdn-static-001.yaml) | 同左 | 0 |
| speedtest | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/speedtest-001.yaml) | 同左 | 0 |
| cn-ai | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cn-ai-001.yaml) | 同左 | 0 |
| cn-apple-cdn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cn-apple-cdn-001.yaml) | 同左 | 0 |
| cn-ecommerce | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cn-ecommerce-001.yaml) | 同左 | 0 |
| cn-iot-auto | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cn-iot-auto-001.yaml) | 同左 | 0 |
| cn-learning | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cn-learning-001.yaml) | 同左 | 0 |
| cn-storage-mirrors | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cn-storage-mirrors-001.yaml) | 同左 | 0 |
| cn-video | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/cn-video-001.yaml) | 同左 | 0 |
| stream-disney | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/stream-disney-001.yaml) | 同左 | 0 |
| stream-netflix | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/stream-netflix-001.yaml) | 同左 | 0 |
| stream-primevideo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/stream-primevideo-001.yaml) | 同左 | 0 |
| stream-spotify | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/stream-spotify-001.yaml) | 同左 | 0 |
| stream-tiktok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/stream-tiktok-001.yaml) | 同左 | 0 |
| stream-twitch | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/stream-twitch-001.yaml) | 同左 | 0 |
| stream-youtube | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/stream-youtube-001.yaml) | 同左 | 0 |
| mesh-ddns | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/mesh-ddns-001.yaml) | 同左 | 0 |
| mesh-quickconnect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/mesh-quickconnect-001.yaml) | 同左 | 0 |
| mesh-tailscale | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/mesh-tailscale-001.yaml) | 同左 | 0 |
| mesh-zerotier | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/mesh-zerotier-001.yaml) | 同左 | 0 |
| im-discord | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/im-discord-001.yaml) | 同左 | 0 |
| im-discord-voice | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/im-discord-voice-001.yaml) | 同左 | 0 |
| im-line | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/im-line-001.yaml) | 同左 | 0 |
| im-signal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/im-signal-001.yaml) | 同左 | 0 |
| im-telegram | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/im-telegram-001.yaml) | 同左 | 0 |
| im-telegram-dc | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/im-telegram-dc-001.yaml) | 同左 | 0 |
| im-whatsapp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/im-whatsapp-001.yaml) | 同左 | 0 |
| time-ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/time-ntp-cn-001.yaml) | 同左 | 0 |
| media-eu | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/media-eu-001.yaml) | 同左 | 0 |
| media-gb | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/media-gb-001.yaml) | 同左 | 0 |
| media-hk | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/media-hk-001.yaml) | 同左 | 0 |
| media-jp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/media-jp-001.yaml) | 同左 | 0 |
| media-sg | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/media-sg-001.yaml) | 同左 | 0 |
| media-tw | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/media-tw-001.yaml) | 同左 | 0 |
| media-us | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/classical-yaml/media-us-001.yaml) | 同左 | 0 |
