# 分流策略

固定决策、每日输入与实际匹配的验收方法见[维护说明](../docs/maintenance.md)。

[场景清单](scenarios.json) 与 [网络策略](network.json) 用于生成分流订阅。[微信保护](wechat.json) 覆盖关键直连名称和地址。[使用说明](../docs/router.md) 列出了默认行为、可选开关、各客户端限制和恢复方案。

## 北信科与超星学习通

`education.json` 保存两组直连规则。字段 `domain_suffix` 匹配根域名及其所有子域，`domain` 只匹配完整主机名，`ip_cidr` 用于访问 IP 字面值，`geosite` 引用当期 GeoSite 数据库中的完整分类。

| 服务 | 收录依据 |
| --- | --- |
| 北信科信息门户、教务、VPN、图书馆、邮件和有线/无线认证 | 学校使用 `bistu.edu.cn` 及其下级域名。例如 `smart.bistu.edu.cn`、`kc.bistu.edu.cn`、`vpn.bistu.edu.cn`、`lan.bistu.edu.cn`。见[信息服务](https://www.bistu.edu.cn/xyfw/xxfw/)和[学生门户使用手册](https://inc.bistu.edu.cn/docs/2024-03/W020231027633165761508.pdf)。 |
| 毕业设计管理系统 | 教务处公布了字面地址 `211.82.96.101`，规则收录为 `/32`。页面同时说明校外访问可能需要学校 VPN。见[教务处入口](https://jxgl.bistu.edu.cn/dblj/kstd/e85e7034701443cdb833d4deb00fef75.htm)。 |
| 学习通登录、课程、考试、云盘、学术资源、音视频 | 随每次发布展开 `chaoxing` 分类，保留上游规则类型。常用后缀包括 `chaoxing.com`、`cldisk.com` 和 `ssvideo.cn`。见[上游域名定义](https://github.com/v2fly/domain-list-community/blob/master/data/chaoxing)和[北信科教学平台指南](https://jxgl.bistu.edu.cn/docs/2025-03/50d8b7cc35cd4545ae768d849c350ca2.pdf)。 |
| 学银在线 | 单独维护 `xueyinonline.com`。2026-12-02 核对的上游学习通分类缺少这一项。见[学银在线](https://www.xueyinonline.com/)和[济宁学院教务处的课程上线通知](https://jiaowu.jnxy.edu.cn/info/1023/3084.htm)。 |

**地址归属。** 校方 2026 年教育网采购公告列出 16,384 个公网 IPv4 地址，没有公布确切网段。APNIC 对上述教务地址返回教育骨干网的登记范围；该记录不足以将整个范围认定为北信科。学校网站也支持 IPv6，域名后缀规则适用于可识别域名的双栈流量。将来增加学校专用 IPv4 或 IPv6 前缀时，应在此记下校方或教育网运营方给出的精确 CIDR 及日期。[2026 年采购公告](https://www.bistu.edu.cn/tzgg/19c8da58c0f447dd86076f61c9cde2fd.html) · [APNIC 登记](https://rdap.apnic.net/ip/211.82.96.101) · [学校 IPv6 建设说明](https://inc.bistu.edu.cn/xwgg/zxxw/d8c0bd981c5c4052bf5722e9aed3a04a.html)

校园网认证地址仅在对应校区的内网中有意义。同一私网地址在酒店、家里和其他学校可以指向完全不同的设备，因此公共规则仅收录认证域名。校内使用者可按所在校区在本地添加精确端点，外出时跟随当地网络配置。直连策略选择本地出口，能否访问内网仍由校园接入和 VPN 状态决定。[北信科校园网认证说明](https://inc.bistu.edu.cn/docs/2024-03/P020231117544491328075.pdf)

在仓库根目录运行 `python policies/test_education.py` 可检查正例、近似域名、子域名边界和 IP 范围。
