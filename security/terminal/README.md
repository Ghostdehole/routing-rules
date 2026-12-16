# 本机应用联网控制

仅供运行代理的设备选用。默认关闭，路由器不能从转发数据中识别手机包名或电脑进程。

| 设备与选择 | 条数 | sing-box | Mihomo |
| --- | ---: | --- | --- |
| Android · 工信部涉诈情况通报 | 36 | [SRS](miit-fraud-android.srs) · [JSON](miit-fraud-android.json) | [classical YAML](miit-fraud-android.yaml) · [文本](miit-fraud-android.list) |
| Windows · HP 推广通知进程 | 1 | [SRS](hp-media-windows.srs) · [JSON](hp-media-windows.json) | [classical YAML](hp-media-windows.yaml) · [文本](hp-media-windows.list) |

在本机客户端启用应用识别后，可把选中的规则集放在常规分流前，先记录匹配，再按需拒绝。未授权应用识别时无法保证命中。Mihomo 需支持进程识别，采用 classical，不使用仅能表达域名或 IP 的 MRS。

Android 包名只来自[工信部原件](../miit/README.md)。通报不能证明每个版本都有问题。记录缺少包名、仅有商店 ID 或只有用户权益问题时不生成终端拒绝项。

Windows 仅匹配 [HP 推广通知进程](https://www.windowsdigitals.com/turn-off-hp-sponsored-ad-notifications/)。不会屏蔽 HP、Microsoft 或 Windows Update 的域名。进程名不代表数字签名或恶意判定。
