# Mihomo / Clash Verge Rev

[订阅首页](../README.md) · [机器可读清单](mihomo.json)

各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。

扩展默认关闭。正向拦截表已剔除与[广告例外](../ad-exceptions.json)冲突的项。精确豁免请用原生逻辑模板。时效包需按[索引](../index.json)到期停用。
单独订阅 PRO、PRO++、秋风或三合一时，在独立威胁判断之后、广告规则之前保留 PfLocalDirect 对同程 file.40017.cn、js.40017.cn、pic3.40017.cn、pic4.40017.cn、pic5.40017.cn 五个精确主机的动作。不得豁免整个 40017.cn 或跳过威胁判断。

| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |
|---|---|---|---|---:|
| academic-acm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-acm-001.domain.mrs) | 同左 | 0 |
| academic-arxiv | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-arxiv-001.domain.mrs) | 同左 | 0 |
| academic-elsevier | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-elsevier-001.domain.mrs) | 同左 | 0 |
| academic-ieee | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-ieee-001.domain.mrs) | 同左 | 0 |
| academic-jstor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-jstor-001.domain.mrs) | 同左 | 0 |
| academic-sciencedirect | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-sciencedirect-001.domain.mrs) | 同左 | 0 |
| academic-springer | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-springer-001.domain.mrs) | 同左 | 0 |
| academic-wiley | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/academic-wiley-001.domain.mrs) | 同左 | 0 |
| ai-claude | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-claude-001.domain.mrs) | 同左 | 0 |
| ai-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-copilot-001.domain.mrs) | 同左 | 0 |
| ai-cursor | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-cursor-001.domain.mrs) | 同左 | 0 |
| ai-gemini | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-gemini-001.domain.mrs) | 同左 | 0 |
| ai-grok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-grok-001.domain.mrs) | 同左 | 0 |
| ai-huggingface | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-huggingface-001.domain.mrs) | 同左 | 0 |
| ai-openai | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-openai-001.domain.mrs) | 同左 | 0 |
| ai-perplexity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/ai-perplexity-001.domain.mrs) | 同左 | 0 |
| apple-intelligence | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/apple-intelligence-001.domain.mrs) | 同左 | 0 |
| apple-private-relay | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/apple-private-relay-001.domain.mrs) | 同左 | 0 |
| apple-update | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/apple-update-001.domain.mrs) | 同左 | 0 |
| brand-feishu-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-feishu-cn-001.domain.mrs) | 同左 | 0 |
| brand-google-fcm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-google-fcm-001.domain.mrs) | 同左 | 0 |
| brand-lark | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-lark-001.domain.mrs) | 同左 | 0 |
| brand-ms-copilot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-ms-copilot-001.domain.mrs) | 同左 | 0 |
| brand-onedrive | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-onedrive-001.domain.mrs) | 同左 | 0 |
| brand-tesla-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-tesla-cn-001.domain.mrs) | 同左 | 0 |
| brand-tesla-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-tesla-global-001.domain.mrs) | 同左 | 0 |
| brand-windows-update | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/brand-windows-update-001.domain.mrs) | 同左 | 0 |
| bulk-pcdn-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/bulk-pcdn-cn-001.domain.mrs) | 同左 | 0 |
| bulk-storage-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/bulk-storage-cn-001.domain.mrs) | 同左 | 0 |
| bulk-tracker-private | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/bulk-tracker-private-001.domain.mrs) | 同左 | 0 |
| bulk-tracker-public | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/bulk-tracker-public-001.domain.mrs) | 同左 | 0 |
| cloud-control-aws | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cloud-control-aws-001.domain.mrs) | 同左 | 0 |
| cloud-control-azure | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cloud-control-azure-001.domain.mrs) | 同左 | 0 |
| cloud-control-cloudflare | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cloud-control-cloudflare-001.domain.mrs) | 同左 | 0 |
| cloud-control-gcp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cloud-control-gcp-001.domain.mrs) | 同左 | 0 |
| dev-crates | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/dev-crates-001.domain.mrs) | 同左 | 0 |
| dev-docker | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/dev-docker-001.domain.mrs) | 同左 | 0 |
| dev-github | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/dev-github-001.domain.mrs) | 同左 | 0 |
| dev-gitlab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/dev-gitlab-001.domain.mrs) | 同左 | 0 |
| dev-npm | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/dev-npm-001.domain.mrs) | 同左 | 0 |
| dev-pypi | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/dev-pypi-001.domain.mrs) | 同左 | 0 |
| badware-hoster | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/badware-hoster-001.domain.mrs) | 同左 | 0 |
| balanced-combined | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-001.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-002.domain.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-003.domain.mrs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-004.domain.mrs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-005.domain.mrs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-006.domain.mrs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-007.domain.mrs) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-008.domain.mrs) [9](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/balanced-combined-009.domain.mrs) | 同左 | 48 |
| betting-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/betting-mini-001.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/betting-mini-002.domain.mrs) | 同左 | 0 |
| bypass-strict | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/bypass-strict-001.domain.mrs) | 同左 | 0 |
| cn-app-lite | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/cn-app-lite-001.domain.mrs) | 同左 | 3 |
| doh-ip | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/doh-ip-001.ipcidr.mrs) | 同左 | 0 |
| doh-names | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/doh-names-001.domain.mrs) | 同左 | 0 |
| dynamic-hosts | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/dynamic-hosts-001.domain.mrs) | 同左 | 0 |
| fraud | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/fraud-001.domain.mrs) | 同左 | 0 |
| gateway-threat-ipv4 | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/gateway-threat-ipv4-001.ipcidr.mrs) | 同左 | 0 |
| global-pro | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-001.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-002.domain.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-003.domain.mrs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-004.domain.mrs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-005.domain.mrs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-006.domain.mrs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-007.domain.mrs) | 同左 | 48 |
| global-pro-plus | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-001.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-002.domain.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-003.domain.mrs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-004.domain.mrs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-005.domain.mrs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-006.domain.mrs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-007.domain.mrs) [8](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/shared/mrs/global-pro-plus-008.domain.mrs) | 同左 | 51 |
| native-amazon | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-amazon-001.domain.mrs) | 同左 | 0 |
| native-apple | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-apple-001.domain.mrs) | 同左 | 0 |
| native-huawei | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-huawei-001.domain.mrs) | 同左 | 0 |
| native-lgwebos | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-lgwebos-001.domain.mrs) | 同左 | 0 |
| native-oppo-realme | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-oppo-realme-001.domain.mrs) | 同左 | 0 |
| native-roku | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-roku-001.domain.mrs) | 同左 | 0 |
| native-samsung | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-samsung-001.domain.mrs) | 同左 | 0 |
| native-tiktok | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-tiktok-001.domain.mrs) | 同左 | 0 |
| native-tiktok-extended | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-tiktok-extended-001.domain.mrs) | 同左 | 0 |
| native-vivo | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-vivo-001.domain.mrs) | 同左 | 0 |
| native-winoffice | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-winoffice-001.domain.mrs) | 同左 | 0 |
| native-xiaomi | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/native-xiaomi-001.domain.mrs) | 同左 | 0 |
| phishing-active | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/phishing-active-001.domain.mrs) | 同左 | 0 |
| popup | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/popup-001.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/popup-002.domain.mrs) | 同左 | 0 |
| short-links | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/short-links-001.domain.mrs) | 同左 | 0 |
| threat-medium | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-medium-001.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-medium-002.domain.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-medium-003.domain.mrs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-medium-004.domain.mrs) [5](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-medium-005.domain.mrs) [6](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-medium-006.domain.mrs) [7](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-medium-007.domain.mrs) | 同左 | 0 |
| threat-mini | 拒绝 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-mini-001.domain.mrs) [2](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-mini-002.domain.mrs) [3](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-mini-003.domain.mrs) [4](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/threat-mini-004.domain.mrs) | 同左 | 0 |
| broker-fidelity | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/broker-fidelity-001.domain.mrs) | 同左 | 0 |
| broker-ibkr | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/broker-ibkr-001.domain.mrs) | 同左 | 0 |
| broker-schwab | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/broker-schwab-001.domain.mrs) | 同左 | 0 |
| crypto-binance | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/crypto-binance-001.domain.mrs) | 同左 | 0 |
| crypto-coinbase | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/crypto-coinbase-001.domain.mrs) | 同左 | 0 |
| crypto-kraken | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/crypto-kraken-001.domain.mrs) | 同左 | 0 |
| crypto-okx | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/crypto-okx-001.domain.mrs) | 同左 | 0 |
| payments-paypal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/payments-paypal-001.domain.mrs) | 同左 | 0 |
| payments-stripe | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/payments-stripe-001.domain.mrs) | 同左 | 0 |
| payments-wise | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/payments-wise-001.domain.mrs) | 同左 | 0 |
| games-ace-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-ace-cn-001.domain.mrs) | 同左 | 0 |
| games-battlenet | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-battlenet-001.domain.mrs) | 同左 | 0 |
| games-battlenet-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-battlenet-cn-001.domain.mrs) | 同左 | 0 |
| games-battlenet-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-battlenet-download-001.domain.mrs) | 同左 | 0 |
| games-battlenet-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-battlenet-download-cn-001.domain.mrs) | 同左 | 0 |
| games-ea | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-ea-001.domain.mrs) | 同左 | 0 |
| games-ea-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-ea-download-001.domain.mrs) | 同左 | 0 |
| games-epic | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-epic-001.domain.mrs) | 同左 | 0 |
| games-epic-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-epic-download-001.domain.mrs) | 同左 | 0 |
| games-epic-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-epic-download-cn-001.domain.mrs) | 同左 | 0 |
| games-hoyoverse | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-hoyoverse-001.domain.mrs) | 同左 | 0 |
| games-mihoyo-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-mihoyo-cn-001.domain.mrs) | 同左 | 0 |
| games-netease-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-netease-cn-001.domain.mrs) | 同左 | 0 |
| games-nintendo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-nintendo-001.domain.mrs) | 同左 | 0 |
| games-nintendo-eshop | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-nintendo-eshop-001.domain.mrs) | 同左 | 0 |
| games-psn | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-psn-001.domain.mrs) | 同左 | 0 |
| games-psn-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-psn-download-001.domain.mrs) | 同左 | 0 |
| games-riot | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-riot-001.domain.mrs) | 同左 | 0 |
| games-riot-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-riot-download-001.domain.mrs) | 同左 | 0 |
| games-steam-china | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-steam-china-001.domain.mrs) | 同左 | 0 |
| games-steam-community | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-steam-community-001.domain.mrs) | 同左 | 0 |
| games-steam-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-steam-download-001.domain.mrs) | 同左 | 0 |
| games-steam-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-steam-download-cn-001.domain.mrs) | 同左 | 0 |
| games-steam-login | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-steam-login-001.domain.mrs) | 同左 | 0 |
| games-steam-store | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-steam-store-001.domain.mrs) | 同左 | 0 |
| games-taptap-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-taptap-cn-001.domain.mrs) | 同左 | 0 |
| games-taptap-global | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-taptap-global-001.domain.mrs) | 同左 | 0 |
| games-tencent-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-tencent-cn-001.domain.mrs) | 同左 | 0 |
| games-ubisoft | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-ubisoft-001.domain.mrs) | 同左 | 0 |
| games-ubisoft-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-ubisoft-download-001.domain.mrs) | 同左 | 0 |
| games-ubisoft-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-ubisoft-download-cn-001.domain.mrs) | 同左 | 0 |
| games-wanmei-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-wanmei-cn-001.domain.mrs) | 同左 | 0 |
| games-wegame-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-wegame-cn-001.domain.mrs) | 同左 | 0 |
| games-xbox | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-xbox-001.domain.mrs) | 同左 | 0 |
| games-xbox-download | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-xbox-download-001.domain.mrs) | 同左 | 0 |
| games-xbox-download-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/games-xbox-download-cn-001.domain.mrs) | 同左 | 0 |
| cdn-static | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cdn-static-001.domain.mrs) | 同左 | 0 |
| speedtest | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/speedtest-001.domain.mrs) | 同左 | 0 |
| cn-ai | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cn-ai-001.domain.mrs) | 同左 | 0 |
| cn-apple-cdn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cn-apple-cdn-001.domain.mrs) | 同左 | 0 |
| cn-ecommerce | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cn-ecommerce-001.domain.mrs) | 同左 | 0 |
| cn-iot-auto | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cn-iot-auto-001.domain.mrs) | 同左 | 0 |
| cn-learning | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cn-learning-001.domain.mrs) | 同左 | 0 |
| cn-storage-mirrors | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cn-storage-mirrors-001.domain.mrs) | 同左 | 0 |
| cn-video | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/cn-video-001.domain.mrs) | 同左 | 0 |
| stream-disney | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/stream-disney-001.domain.mrs) | 同左 | 0 |
| stream-netflix | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/stream-netflix-001.domain.mrs) | 同左 | 0 |
| stream-primevideo | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/stream-primevideo-001.domain.mrs) | 同左 | 0 |
| stream-spotify | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/stream-spotify-001.domain.mrs) | 同左 | 0 |
| stream-tiktok | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/stream-tiktok-001.domain.mrs) | 同左 | 0 |
| stream-twitch | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/stream-twitch-001.domain.mrs) | 同左 | 0 |
| stream-youtube | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/stream-youtube-001.domain.mrs) | 同左 | 0 |
| mesh-ddns | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/mesh-ddns-001.domain.mrs) | 同左 | 0 |
| mesh-quickconnect | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/mesh-quickconnect-001.domain.mrs) | 同左 | 0 |
| mesh-tailscale | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/mesh-tailscale-001.domain.mrs) | 同左 | 0 |
| mesh-zerotier | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/mesh-zerotier-001.domain.mrs) | 同左 | 0 |
| im-discord | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/im-discord-001.domain.mrs) | 同左 | 0 |
| im-discord-voice | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/im-discord-voice-001.domain.mrs) | 同左 | 0 |
| im-line | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/im-line-001.domain.mrs) | 同左 | 0 |
| im-signal | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/im-signal-001.domain.mrs) | 同左 | 0 |
| im-telegram | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/im-telegram-001.domain.mrs) | 同左 | 0 |
| im-telegram-dc | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/im-telegram-dc-001.ipcidr.mrs) | 同左 | 0 |
| im-whatsapp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/im-whatsapp-001.domain.mrs) | 同左 | 0 |
| time-ntp-cn | 直连 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/time-ntp-cn-001.domain.mrs) | 同左 | 0 |
| media-eu | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/media-eu-001.domain.mrs) | 同左 | 0 |
| media-gb | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/media-gb-001.domain.mrs) | 同左 | 0 |
| media-hk | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/media-hk-001.domain.mrs) | 同左 | 0 |
| media-jp | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/media-jp-001.domain.mrs) | 同左 | 0 |
| media-sg | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/media-sg-001.domain.mrs) | 同左 | 0 |
| media-tw | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/media-tw-001.domain.mrs) | 同左 | 0 |
| media-us | 代理 | [1](https://raw.githubusercontent.com/Ghostdehole/routing-rules/extensions/mrs/media-us-001.domain.mrs) | 同左 | 0 |
