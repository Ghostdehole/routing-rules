"""Diff against the pinned core and last good sidecar. Never count optional data as active."""
from collections import Counter
from pathlib import Path

from routing_rules.extensions.build import LIMIT
from routing_rules.policy.github_actions import approved_growth
from routing_rules.extensions.catalog import COMBINED, COMBO, stable
from routing_rules.extensions.inputs import ROOT
from routing_rules.extensions.overlap import read_sets, summarize
from routing_rules.extensions.protection import TELEMETRY
from routing_rules.clients.feeds import read, write, compact
from routing_rules.delivery.router_package import PASSWALL
from routing_rules.security.ad_guards import GUARD_LIMIT, ad_suffixes, guards
from routing_rules.security.guard_evidence import inventory


def stats(index):
    groups=index['groups']
    pieces=[p for g in groups.values() for p in g['shards']]
    return {'packs':len(groups),'default_enabled':sum(g['enabled'] for g in groups.values()),
            'ad_guards':{k['id']:{'hosts':k['count'],'srs_bytes':k['files']['srs']['bytes']} for k in guards(groups)},
            'families':dict(Counter(g['family'] for g in groups.values())),
            'shards':len(pieces),'max_bytes':{k:max(p['files'][k]['bytes'] for p in pieces)
                                              for k in ('sing-box','srs','mrs')},
            'combined':{k:groups[COMBINED][k] for k in ('count','stats','srs_bytes')},
            'adg_bytes':index['adg_filter_bytes']}


# (matches, bytes, SHA-256) for the original and replacement sing-box JSON.
# The TapTap suffix and the five original Copilot entries stay intact.
REVIEWED_GROWTH = {
    'games-taptap-global': (
        (1, 56, '6554070f95ed66a4cd36f78ee8b73719953277a6e6f54640a31d72563680d704'),
        (2, 88, 'fd1ede817712dc130ceff2e2fad2b0aee4c9f69ab38bdab7d2e6d8bfdb0d8d45')),
    'ai-copilot': (
        (5, 250, '8e33f2ce33e7f6ec359bcefe75bf91d545f66d5852ebf0e2bd1d0336929e688f'),
        (13, 646, '57e12e6f951f252057695583b92bcc582c5fe1918312625eb1169cb1875e794a')),
}


def reviewed_growth(key, prior, current):
    """Credit only reviewed deltas. Never relax the size limit for small groups."""
    if key == 'dev-github':
        return approved_growth(prior, current)
    pins = REVIEWED_GROWTH.get(key)
    if not pins:
        return 0
    for group, (count, size, digest) in zip((prior, current), pins):
        if not isinstance(group, dict):
            return 0
        parts = group.get('shards', [])
        if (type(group.get('count')) is not int or group['count'] != count or group.get('part') != 'names'
                or group.get('enabled') is not False or group.get('policy') != 'proxy'
                or group.get('choices') != ['default', 'hy2'] or not isinstance(parts, list) or len(parts) != 1):
            return 0
        piece = parts[0]
        if not isinstance(piece, dict) or not isinstance(piece.get('files'), dict):
            return 0
        file = piece['files'].get('sing-box')
        if (piece.get('id') != key + '-001' or type(piece.get('count')) is not int or piece['count'] != count
                or piece.get('part') != 'names' or not isinstance(file, dict)
                or file.get('path') != 'sing-box/' + key + '-001.json'
                or type(file.get('bytes')) is not int or file['bytes'] != size or file.get('sha256') != digest):
            return 0
    return pins[1][0] - pins[0][0]


def previous(groups,old):
    before=old['groups'] if old else {}
    if before.keys()-groups.keys():
        raise ValueError('Review dropped packages '+str(sorted(before.keys()-groups.keys())))
    changes={}
    for k,g in groups.items():
        prior=before.get(k)
        if prior:
            growth = reviewed_growth(k, prior, g)
            stable(k,g['count'],prior['count'] + growth)
            campus=(k.startswith('academic-') and prior['choices']==['default','hy2']
                    and g['choices']==['default','hy2','direct'])
            if (g['choices']!=prior['choices'] and not campus) or g['part']!=prior['part']:
                raise ValueError('Public selector type changed '+k)
        changes[k]={'matches_before':prior['count'] if prior else None,
                    'matches_now':g['count'],'delta':g['count']-prior['count'] if prior else None,
                    'shards':len(g['shards']),'bytes':g['srs_bytes'],
                    'choices_changed':bool(prior and prior['choices']!=g['choices']),
                    'window_changed':bool(prior and prior.get('validity')!=g.get('validity')),
                    'changed':not prior or [p['files']['srs']['sha256'] for p in g['shards']]!=
                              [p['files']['srs']['sha256'] for p in prior['shards']]}
    return {'previous':old.get('tag') if old else None,'changes':changes,
            'changed':sum(x['changed'] for x in changes.values()),'removed':0,
            'choices_changed':sum(x['choices_changed'] for x in changes.values()),
            'window_changed':sum(x['window_changed'] for x in changes.values())}


def service_conflicts(groups):
    """Source-row counts, before deduplication. Never publish incident hostnames."""
    result={}
    for key in ('threat-mini','threat-medium','phishing-active'):
        stats=groups[key]['stats']
        counts={field:stats.get(field,0) for field in
                ('kept_ddns','kept_pages','held_root','held_anchor','held_service')}
        if (any(type(n) is not int or n<0 for n in counts.values())
                or sum(counts[k] for k in ('held_root','held_anchor','held_service'))
                !=stats.get('protected_domain',0)):
            raise ValueError('Unclassified service conflicts in '+key)
        result[key]=counts
    return result


def guard_capacity(hosts):
    # The inventory cap applies before a TIF match can remove an exception.
    # Counting only the emitted SRS would overstate the remaining capacity.
    from routing_rules.security.ad_guards import REGIONS, pack_guards
    original={k:{h for h,entry in hosts.items() if entry['region']==k} for k in REGIONS}
    slots=pack_guards(original)
    moved=sum(len(original[k]-slots[k]) for k in REGIONS)
    return '，'.join(f"{label} {len(original[k]):,} 个，{k} 片 {len(slots[k]):,}/{GUARD_LIMIT:,}"
                    for k,label in (('cn','国内'),('world','海外'))) + (
        f"。跨片存放 {moved:,} 个，共余 {GUARD_LIMIT*len(REGIONS)-len(hosts):,} 个位置")


def format_report(report,index,delta):
    tally=report['summary']
    lines=['# 扩展覆盖与变更报告','',
        '所有扩展默认关闭。原始数量按分组计数，分级包有重叠，不能相加当作全网去重总量。','',
        f"- 核心版本 `{index['core']['canonical_tag']}`，订阅快照 `{index['core']['feed_tag']}`。",
        f"- 保留 {len(PASSWALL)} 项PassWall 核心接口及 17 个核心附件。ADG 过滤器新增 0 字节。",
        f"- {tally['packs']} 个可选包，{tally['shards']} 个分片。最大 SRS 为 {tally['max_bytes']['srs']:,} 字节。",
        f"- PRO、TIF Mini、秋风的去重组合含 {tally['combined']['count']:,} 条，SRS 共 {tally['combined']['srs_bytes']:,} 字节。",
        f"- 精确广告例外共 {sum(v['hosts'] for v in tally['ad_guards'].values())} 个主机。命中后继续原有分流，TIF Mini 命中者剔除，仿冒防护单独判断。",
        f"- 扣除威胁命中前，广告例外按来源统计为{guard_capacity(inventory())}。两片合用，不指定出口。总量超限时中止发布。",
        f"- 另有 {len(ad_suffixes())} 个经审核的广告例外后缀。只在合并威胁源前扣除广告项。",
        f"- 用 {index['ad_review']['checked_service_terms']:,} 个服务域名条件核查 PRO，实际冲突已保护 {len(index['ad_review']['corrected']['global-pro'])} 个主机。另有 {index['ad_review']['unverified']:,} 个重叠候选，仅供复核。详见 ad-review.json。",
        f"- {len(report['slots'])} 个已补策略位和 {len(report['extensions'])} 个扩展均完成四项检查。每个选项另有实际命中记录。",
        f"- {len(report['controls'])} 个可选软件与安全组，{sum(c['conditions'] for c in report['controls'].values())} 条匹配条件，已验证全部同时启用时的路由与 DNS 优先级。",
        '- 海外未命中域名走代理和远程 DNS。路由与 DNS 检查覆盖已知样例，不证明所有域名都正确。',
        '- 本报告只含离线验证。UDP 测试不代表真实游戏会话、语音或 IPv6 出口测试。','',
        '## 改造前的真实覆盖','',
        '| 专项 | 相关组 | 有单文件 | 进入默认顺序 | 旧样例胜出 |',
        '|---|---:|---:|---:|---:|']
    if public:=index.get('public_allowlists'):
        lines.insert(5,f"- 公开白名单核查 {public['projects']} 个项目，读到 {public['files']} 份文件，"
                       f"合并为 {public['exact_names']:,} 个不同主机名。与 PRO 待核项重合 {public['pro_leads']} 个，自动放行 0 个。"
                       f"各源状态见 allowlists.json。{compact(public['status'])}")
    if search:=report.get('search_services'):
        lines.insert(6,f"- 搜索与视频验收覆盖 {search['normal']} 个正常主机、{search['ad_controls']} 个广告或上报主机，"
                       f"{len(search['observe_only'])} 个仅观察。对比 {len(search['profiles'])} 种组合的路由与 DNS。")
    for name,s in report['before'].items():
        lines.append(f"| {name} | {s['count']} | {s['with_file']} | {s['with_order']} | {s['with_winner']} |")
    lines+=['','同一服务可能属于多个专项。旧样例按默认配置的最终胜出者计，不能用它推断是否有文件。','',
            '## 联机与 DNS','',
            '| 场景 | 路由与 DNS 配对 | 网络与端口 | 同时生效的业务组 |',
            '|---|---:|---:|---:|']
    for name,s in report['profiles'].items():
        lines.append(f"| {name} | {len(s['route_dns'])} | {len(s['transport'])} | {s['coexist']} |")
    lines+=['','每个内核都只向本地模拟上游发包，使用合成结果测试正常查询、主备切换和两路同时失败。','']
    for version,proof in report['native']['sing-box'].items():
        cases=sum(r['queries'] for r in proof['loopback'].values())
        leaked=sum(r['adg_unexpected'] for r in proof['loopback'].values())
        lines.append(f"- sing-box {version} 完成 {cases} 项本地解析，意外进入模拟 ADG 的请求为 {leaked}。")
    lines+=['',f"- {report['specific_before_region']} 个单平台优先于所属地区的组合通过验证。同时启用 {report['coexisting_slots']} 个旧策略位时，各自样例均命中。",
            f"- Telegram 专用段仅作代理选择。官方地址并集与 {len(report['telegram']['compared_direct_groups'])} 个直连地址组无重叠，另有 14 个 IPv4 / IPv6 地址样例分别验证 TCP 和 UDP。",
            '- 严格 STUN 拦截优先于游戏。海外 P2P、NAT 打洞及部分语音可能受到影响。',
            '- PSN 未确认大陆专用 CDN，保留独立全球下载选择。Steam 与 Xbox 国区独立处理。',
            '- 米哈游两条旧遥测记录属于已标注的日志端点，登录、匹配和游戏更新独立核验。',
            '', '## 威胁包时效','',
            '以下均为 UTC。过期后重新生成选择时会跳过相关情报，组合包只保留 PRO 和秋风。已加载的静态文件无法自行撤销。','',
            '| 包 | 来源修改 | 建议刷新 | 停用 |','|---|---|---|---|']
    for k,g in sorted(index['groups'].items()):
        if 'validity' in g:
            t=g['validity']
            lines.append(f"| {k} | {t['source_utc']} | {t['refresh_utc']} | {t['expires_utc']} |")
    lines+=['', '## 共享服务复核','',
            '暂缓下列来源中的冲突条件，不给域名新增放行或指定出站。独立威胁来源仍生效。','']
    for k in ('phishing-active','badware-hoster','bypass-strict'):
        n=index['groups'][k]['stats'].get('review_held',0)
        lines.append(f"- `{k}` 本轮暂缓 {n} 条。")
    if conflicts:=report.get('service_conflicts'):
        lines+=['','具体租户指标只按对应威胁源及其有效期生效。下表按去重前的来源行统计，'
                '业务冲突暂缓项需另行复核。上游排除与人工暂缓单独统计。','',
                '| 威胁包 | 保留 DDNS 子域 | 保留 Pages 子域 | 暂缓服务根域 | 暂缓关键主机及上级 | 暂缓其他业务冲突 |',
                '|---|---:|---:|---:|---:|---:|']
        for key,c in sorted(conflicts.items()):
            lines.append(f"| `{key}` | {c['kept_ddns']} | {c['kept_pages']} | "
                         f"{c['held_root']} | {c['held_anchor']} | {c['held_service']} |")
    lines+=['', '广告后缀例外在威胁包合并前生效，按 DNS 标签覆盖主域和子域。']
    lines.append(' · '.join(f'`{s}`' for s in sorted(ad_suffixes())))
    for k,g in sorted(index['groups'].items()):
        if n:=g.get('stats',{}).get('ad_suffix_excluded'):
            lines.append(f"- `{k}` 从原始广告源扣除 {n} 条。")
    u=report['filter_coverage']
    lines+=['','## 可选防护的实际重合范围','',
            f"- {u['domain_groups']} 个域名包共有 {u['raw_domains']:,} 条，按类型和值去重后有 {u['distinct_domains']:,} 条。"
            f"再去掉已被父域后缀覆盖的条件，剩 {u['suffixes']:,} 条后缀、{u['exact']:,} 条精确主机。",
            f"- {u['ip_groups']} 个 IPv4 包共有 {u['raw_prefixes']:,} 条网段。并集归并到 {u['prefixes']:,} 条网段，覆盖 {u['addresses']:,} 个地址。",
            f"- 跨包并集共 {u['union_conditions']:,} 条。统计包括互斥选项，不能作为推荐配置或路由器已启用数量。",
            '', '下表对照同版 PRO、TIF Mini、秋风组合。只统计该组合未完全覆盖的域名条件。'
            '单条后缀可能覆盖多个主机。各行可重叠，不能相加，也不能据此判断误拦或威胁数量。','',
            '| 域名包 | 精确主机 | 后缀 | 组合未覆盖 | 与组合的关系 |',
            '|---|---:|---:|---:|---|']
    for k,r in sorted(u['groups'].items()):
        if 'outside_reference' in r:
            choice='比较基准' if k==COMBINED else '互斥' if r['exclusive_with_reference'] else '单独可选'
            lines.append(f"| `{k}` | {r['exact']:,} | {r['suffixes']:,} | {r['outside_reference']:,} | {choice} |")
    lines+=['', '## 分包与差异','',
            '首发没有对照的扩展以 “新增” 表示。SRS 字节数按单包所有分片相加。','',
            '| 标识 | 方向 | 匹配项 | 增减 | 分片 | SRS 字节 |',
            '|---|---|---:|---:|---:|---:|']
    for k,g in sorted(index['groups'].items()):
        d=delta['changes'][k]
        diff='新增' if d['delta'] is None else f"{d['delta']:+d}"
        lines.append(f"| `{k}` | {g['policy']} | {g['count']:,} | {diff} | {d['shards']} | {g['srs_bytes']:,} |")
    lines+=['','## 启用后会改变出口的业务样例','',
            '下列差异只在主动选择相应扩展时出现。过滤包的单项差异见 coverage.json。','',
            '| 扩展 | 原命中 | 原方向 | 选择后 |','|---|---|---|---|']
    for r in report['extensions']:
        current=index['groups'][r['id']]
        if current['family']!='filter' and r['changed_if_selected']:
            lines.append(f"| {r['id']} | {r['before']['winner']} | {r['before']['direction']} | {current['policy']} |")
    lines+=['','## 旧策略位与样例','',
            '| 组 | 可选值 | 验证样例 |','|---|---|---|']
    for item in report['slots']:
        lines.append(f"| `{item['id']}` | {', '.join(item['choices'])} | `{next(iter(item['sample'].values()))}` |")
    return '\n'.join(lines)+'\n'


def export(core,root,index,report,old=None):
    coverage=summarize(read_sets(root,index['groups']))
    if coverage['raw_domains']+coverage['raw_prefixes']!=report['safety']['checked_atoms']:
        raise ValueError('Filter coverage and independent safety counts differ')
    report['filter_coverage']=coverage
    report['service_conflicts']=service_conflicts(index['groups'])
    report['summary']=stats(index)
    report['core']=index['core']
    report['unconfirmed']=read(ROOT/'policies/extension-games.json')['unconfirmed']
    report['upstream_telemetry']=sorted({host for k in ('ads','ads-cn-extra') for _,host
                                       in core.rows(k) if host in TELEMETRY})
    delta=previous(index['groups'],old)
    from routing_rules.security.ad_review import delta as ad_delta
    delta['ad_exceptions']=ad_delta(index['ad_review'],old)
    report['ad_review']=index['ad_review']
    if public:=index.get('public_allowlists'):
        report['public_allowlists']=public
        prior=(old or {}).get('public_allowlists')
        delta['public_allowlists']={k:{'from':prior.get(k) if prior else None,'to':public[k]}
            for k in ('projects','files','families','status','exact_names','matched','pro_leads')}
    delta.update({'core':index['core'],'changes_to_active_routes':0,'extra_adg_bytes':0,
                  'optional_slots':len(report['slots'])+len(report['controls']),
                  'security_controls':len(report['controls']),'passwall':list(PASSWALL)})
    write(root/'coverage.json',compact(report)+'\n')
    write(root/'diff.json',compact(delta)+'\n')
    write(root/'coverage.md',format_report(report,index,delta))
