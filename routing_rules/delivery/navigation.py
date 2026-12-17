"""Generate branch landing pages from the exact files included in their checksum trees."""
from collections import defaultdict
import re

from routing_rules.clients.feeds import REPO, read, write


SECTIONS = {
    'filter':'广告、隐私和安全', 'mainland':'中国大陆', 'region':'境外地区', 'media':'影音',
    'games':'游戏、账号和下载', 'messaging':'即时通讯', 'apple':'Apple', 'brand':'同品牌分区',
    'cloud':'云服务', 'development':'开发工具', 'ai':'人工智能', 'academic':'学术数据库',
    'finance':'金融与支付', 'mesh':'组网', 'bulk':'大流量下载', 'protocol':'网络协议',
    'infrastructure':'基础设施',
}
LABELS = {'sing-box':'sing-box 原生 SRS 与源文件', 'mrs':'Mihomo 二进制',
          'mihomo':'Mihomo 与 Clash', 'network':'端口和协议条件', 'split':'域名与 IP 独立匹配',
          'browser':'浏览器内容过滤', 'security':'软件与安全分类及广告例外',
          'portable':'跨客户端策略', 'adguard':'DNS 过滤文本', 'pac':'浏览器 PAC'}


def landing(root,tag,groups,*,extensions=False):
    if not re.fullmatch(r'rules-[0-9]{12}-[a-f0-9]{12}',tag):
        raise ValueError('Invalid snapshot identifier')
    repo='https://github.com/'+REPO
    branch='extensions' if extensions else 'feeds'
    other='feeds' if extensions else 'extensions'
    lines=['# '+('可选扩展' if extensions else '客户端订阅'), '',
           f'本批次 [{tag}]({repo}/releases/tag/{tag}) 收录 {len(groups):,} 组。此分支由主线构建生成，修改规则请前往 [main]({repo}/tree/main)。', '',
           f'[订阅索引](https://raw.githubusercontent.com/{REPO}/{branch}/index.json) · '
           f'[覆盖报告](coverage.md) · [校验清单](SHA256SUMS) · [授权说明](NOTICES.txt) · [{other}]({repo}/tree/{other})','']
    if extensions:
        lines += ['所有扩展默认关闭。[扩展清单](packs.json) 记录具体分片、许可、有效期和预设。'
                  '广告例外仅对索引中指定的广告包有效，命中后沿用原先的路由与 DNS。仿冒网站防护独立执行。','',
                  '[路由策略](policy.json) · [变更记录](diff.json) · [来源](upstream.json) · '
                  f'[使用说明]({repo}/blob/main/docs/extensions.md)','']
        if (root/'allowlists.json').exists():
            lines += ['[广告例外与候选](ad-review.json) · [公开白名单核对](allowlists.json)','']
    else:
        lines += ['先读 [清单](manifest.json) 和 [分组目录](catalog.json)。自动更新请锁定索引中的 pinned 地址，再核对文件摘要。','',
                  '[路由策略](policy.json) · [DNS](dns.json) · [网络选项](options.json) · '
                  '[原生选择器](native-selectors.json) · [变更记录](diff.md) · '
                  f'[路由器包]({repo}/releases/download/{tag}/router.tar.gz)','']
        lines += ['[工信部应用通报与处置记录](security/miit/README.md) · '
                  '[Android 与 Windows 终端可选规则](security/terminal/README.md)（默认关闭）','']
    directory=read(root/'subscriptions.json')
    lines += ['## 按客户端订阅','',f'[下载可搜索的离线目录]({repo}/releases/download/{tag}/subscriptions.html) · '
              '[全部客户端索引](subscriptions.json) · 选择客户端查看每组直链和实际精度。'
              '多个客户端共用同一文件时只存放一份。','',
              '| 客户端 | 可用分组 | 原生完整组 | 部分匹配组 | 清单 |','| --- | ---: | ---: | ---: | --- |']
    for client in directory['clients'].values():
        lines.append(f"| [{client['name']}]({client['list']}) | {client['count']} | {client['exact']} | "
                     f"{client['count']-client['exact']} | [JSON]({client['index']}) |")
    lines += ['','跨端一致模式使用相同的域名和 IP 条件。未支持的正则另列，不会自动扩大匹配。' if not extensions else
              '扩展包可直接订阅各格式分片。分片只包含匹配条件，使用广告包请同时处理广告例外。','',
              '## 文件入口','','| 目录 | 文件数 |','| --- | ---: |']
    for path in sorted(p for p in root.iterdir() if p.is_dir()):
        count=sum(p.is_file() for p in path.rglob('*'))
        if count:
            lines.append(f'| [{LABELS.get(path.name,path.name)}]({path.name}/) | {count:,} |')
    if extensions:
        by=defaultdict(list)
        for key,group in groups.items():
            by[group['family']].append(key)
        lines+=['','## 按用途查找','','| 分类 | 包数 | 可选 ID |','| --- | ---: | --- |']
        for family in sorted(by,key=lambda f:list(SECTIONS).index(f) if f in SECTIONS else len(SECTIONS)):
            names=by[family]
            lines+=['| '+SECTIONS.get(family,family)+' | '+str(len(names))+' | '+
                    '、'.join('`'+k+'`' for k in sorted(names))+' |']
    for link in re.findall(r'\]\(([^)]+)\)','\n'.join(lines)):
        if not link.startswith('https://') and link!='SHA256SUMS' and not (root/link).exists():
            raise ValueError('Missing branch documentation target '+link)
    write(root/'README.md','\n'.join(lines)+'\n')
