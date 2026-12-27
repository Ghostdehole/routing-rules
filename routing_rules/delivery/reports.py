"""Measure input and routing deltas against the last verified public release."""
from collections import Counter
import ipaddress
from pathlib import Path

from routing_rules.clients.feeds import read, digest, domain_tag, curated_rows, verified_release, write, compact
from routing_rules.core.geo import tags, cidrs
from routing_rules.mainland.policy import Replay, government_samples, public_summary, summarize
from routing_rules.core.sources import ROOT
from routing_rules.delivery.replay_diff import decisions, delta, platform_samples
from routing_rules.policy.protected_services import PRECEDENCE
from routing_rules.core.supplement import intervals, intersection, check_regional_metrics, check_exclusion_metrics

LIMIT = PRECEDENCE['limits']
MIN_SIZE = {
    'accelerated-domains.china.conf':1500000, 'ads-cn.txt':850000,'ads-light.txt':850000,
    'apnic.txt':2000000, 'china.txt':30000, 'china6.txt':10000, 'geosite.dat':5000000,
    'geoip-only-cn-private.dat':100000, 'country.csv.gz':2000000,
    'domain-source.tar.gz':130000,'github-meta.json':75000,'google-cloud.json':40000,
}
SCOPES = ('authentication','teaching','library','vpn','official','ipv4','ipv6','routed_homepages','all_required')


def upstream_guard(manifest, previous):
    current=manifest.get('cn_supplement')
    prior=previous.get('cn_supplement',{})
    if not isinstance(current,dict) or not isinstance(prior,dict) or ('ip_inputs' in prior and prior['ip_inputs'] is None):
        raise ValueError('Malformed regional input manifest')
    # Only an older comparison release can omit these metrics.
    check_regional_metrics(current.get('ip_inputs'),prior.get('ip_inputs'))
    for key, limit in MIN_SIZE.items():
        value=manifest['sources'][key]['size']
        before=previous.get('sources',{}).get(key,{}).get('size',value)
        if value<limit or value < LIMIT['minimum_source_ratio']*before or value>LIMIT['max_growth_ratio']*before:
            raise ValueError(f'Upstream size changed abruptly: {key} ({before} -> {value})')
    for key in ('geoip_tags','geosite_tags'):
        if len(set(previous.get(key,[])) - set(manifest[key])) > max(2,.05*len(previous.get(key,[]))):
            raise ValueError('Unexpected group removals '+key)
    if 'cn-without-bgp' in {k.lower() for k in manifest['geoip_tags']}:
        raise ValueError('Forbidden mainland dataset')


def redundant_hosts(before, after):
    """Prove strict removal of unannotated names under unchanged suffixes."""
    if not after.keys() < before.keys() or any(before[k] != attrs for k, attrs in after.items()):
        return False
    for kind, host in before.keys() - after.keys():
        if kind != 'domain' or before[kind, host] or not host or '..' in host or host.strip('.') != host:
            return False
        labels = host.split('.')
        if not any(('domain_suffix', '.'.join(labels[i:])) in after for i in range(len(labels))):
            return False
    return True


def compacted_group(key, sizes, releases):
    # Restrict the proof to the same single, unfiltered GeoSite selector in
    # two verified releases. Never infer coverage of a generated or IP group.
    terms = []
    specs = []
    for root, size in zip(releases, sizes, strict=True):
        rows = [r for name in ('policy.json', 'catalog.json') for r in read(root/name) if r['id'] == key]
        if len(rows) != 1 or rows[0]['ips'] or len(rows[0]['domains']) != 1:
            return False
        row = rows[0]
        specs.append({k:v for k,v in row.items() if k != 'rank'})
        kind, _, tag = row['domains'][0].partition(':')
        if kind != 'geosite' or '@' in tag:
            return False
        dataset = tags((root/'geosite.dat').read_bytes())
        if tag not in dataset:
            return False
        terms.append(domain_tag(dataset[tag]))
        if len(terms[-1]) != size:
            return False
    return specs[0] == specs[1] and redundant_hosts(*terms)


def guard_groups(current, previous, releases=None):
    proved = {}
    if len(current) < LIMIT['minimum_srs_groups']:
        raise ValueError('Client group set too small')
    if not previous:
        return proved
    for key,n in previous.items():
        if key not in current:
            raise ValueError('Prior group missing: '+key)
        if n>=100 and current[key] < n*LIMIT['minimum_group_ratio']:
            if releases and compacted_group(key, (n, current[key]), releases):
                proved[key] = {'before':n, 'after':current[key], 'redundant_hosts':n-current[key]}
                continue
            raise ValueError(f'Matcher count dropped for {key} ({n} -> {current[key]})')
    return proved


def set_change(a,b):
    return {'before':len(a),'after':len(b),'added':len(b-a),'removed':len(a-b)}


def ip_changes(old,src):
    a,b=(tags((p/'geoip.dat').read_bytes()) for p in (old,src))
    details={}
    same=0
    merged={}
    for key in sorted(a.keys()|b.keys()):
        pre=set(cidrs(a[key])) if key in a else set()
        post=set(cidrs(b[key])) if key in b else set()
        if key in ('cn','us','hk','mo','tw'):
            merged[key]=intervals(post)
        equal=pre==post or intervals(pre)==intervals(post)
        same+=int(equal)
        if pre!=post or key in ('cn','us','hk','mo','tw'):
            details[key]={**set_change(pre,post),'same_union':equal,
                          'ipv4':sum(n.version==4 for n in post),'ipv6':sum(n.version==6 for n in post)}
        if key in ('cn','us') and len(pre) and not len(post):
            raise ValueError('Empty critical country group')
    overlaps={}
    for region in ('us','hk','mo','tw'):
        overlaps[region]={str(v):len(list(intersection(merged['cn'][v],merged[region][v]))) for v in (4,6)}
        if any(overlaps[region].values()):
            raise ValueError('CN country conflict vs '+region)
    return {'tags':set_change(a.keys(),b.keys()),'identical_address_unions':same,
            'changed_groups':[k for k,v in details.items() if not v['same_union']],
            'prefix_counts':details,'cn_overlap_intervals':overlaps}


def site_changes(old,src):
    a,b=(tags((p/'geosite.dat').read_bytes()) for p in (old,src))
    details={}
    for key in sorted(a.keys()|b.keys()):
        if a.get(key) == b.get(key):
            continue
        def terms(data):
            return {(k,v,tuple(sorted(attrs))) for (k,v),attrs in domain_tag(data.get(key,b'')).items()}
        before,after=terms(a),terms(b)
        if before!=after:
            details[key]=set_change(before,after)
        if key in ('cn','geolocation-cn','geolocation-!cn','category-ads-all','tencent','google','bilibili') and (
                len(after) < len(before)*LIMIT['minimum_source_ratio']):
            raise ValueError('Large semantic loss in '+key)
    return {'tags':set_change(a.keys(),b.keys()),'changed_groups':details}


def previous_sizes(report, expected):
    sizes = report.get('group_sizes') if isinstance(report, dict) else None
    if (not isinstance(sizes, dict) or report.get('schema') != 2
            or report.get('canonical_tag') != expected or report.get('groups') != len(sizes)
            or len(sizes) < LIMIT['minimum_srs_groups']
            or any(type(value) is not int or value <= 0 for value in sizes.values())):
        raise ValueError('Missing, incomplete or mismatched group baseline')
    return sizes


def compare(src, previous, tag, coverage, replay, prior_coverage, prior_replay):
    current=read(src/'manifest.json')
    if previous is None:
        raise ValueError('The publisher requires a verified comparison release')
    before,old=verified_release(previous)
    upstream_guard(current,old)
    check_exclusion_metrics(current['cn_supplement'], old.get('cn_supplement'))
    sizes=previous_sizes(prior_coverage,before)
    compactions=guard_groups(coverage['group_sizes'],sizes,(previous,src))
    report={'schema':2,'from':before,'to':tag,'geoip':ip_changes(previous,src),
            'geosite':site_changes(previous,src),'passwall':{},'sets':{},'universities':{},
            'verified_compactions':compactions,
            'coverage_baseline':before,
            'size_changes': {k:[n,coverage['group_sizes'][k]] for k,n in sizes.items() if n!=coverage['group_sizes'][k]},
            'new_groups':sorted(coverage['group_sizes'].keys()-sizes.keys())}
    for filename in ('policy.json','catalog.json'):
        def index(path):
            return {r['id']:{k:v for k,v in r.items() if k!='rank'} for r in read(path/filename)}
        a,b=index(previous),index(src)
        common = a.keys() & b.keys()
        same_order = ([k for k in a if k in common] == [k for k in b if k in common])
        report['passwall'][filename]={'before':len(a),'after':len(b),'new':sorted(b.keys()-a.keys()),
            'missing':sorted(a.keys()-b.keys()),'existing_spec_changed':sorted(k for k in common if a[k]!=b[k]),
            'retained_relative_order':same_order}
        if not a.keys()<=b.keys():
            raise ValueError('A prior selector disappeared: '+filename)
    for key in ('ads','education-direct','cn-supplement'):
        report['sets'][key]={**set_change(*(curated_rows(read(path/(key+'.json'))) for path in (previous,src))),
                             'srs_unchanged':digest(previous/(key+'.srs'))==digest(src/(key+'.srs'))}
    report['sets']['cn-supplement']['without_bgp'] = current['cn_supplement']['without_bgp']
    for field in ('schools',*SCOPES):
        report['universities'][field]=[s['universities'].get(field) for s in (old,current)]
    report['source_changes']=sorted(key for key,value in current['sources'].items() if
        old['sources'].get(key,{}).get('sha256')!=value['sha256'])
    report['files']={f.name:{'previous':digest(previous/f.name) if (previous/f.name).is_file() else None,
                        'current':digest(f),'bytes':f.stat().st_size}
                    for f in sorted(src.iterdir()) if f.is_file()}
    report['sample_winner_changes'],report['current_overlays']=platform_samples(Replay(previous),Replay(src),replay)
    report['effective_decisions']=delta(decisions(prior_replay,prior_coverage),decisions(replay,coverage))
    return report


def public_coverage(matcher, programs, subjects):
    """Replay every cited hostname against both delivered client policies."""
    if set(programs) != {'default','strict'}:
        raise ValueError('Incomplete public-service replay profiles')
    failures = []
    hosts = sorted({r['host'] for r in subjects if r['host']})
    queries = (('tcp443', {}, 'direct'), ('udp443', {'udp':True}, 'direct'), ('dns', {'dns':True}, 'adg'))
    for host in hosts:
        for name, program in programs.items():
            for kind, params, expected in queries:
                rule, result = matcher.evaluate(program, host=host, **params)
                if result != expected:
                    failures.append(dict(profile=name, host=host, query=kind, rule=rule,
                                         expected=expected, actual=result))
    missed = {item['host'] for item in failures}
    rows = [{**row, 'status':'unknown' if not row['host'] else 'review' if row['host'] in missed else 'covered'}
            for row in subjects]
    counts = summarize(rows)
    return {**{k:counts[k] for k in ('public','cities','all')},
            'probes':len(hosts)*len(programs)*len(queries), 'failures':failures}


def coverage(src, clients, bulk, tag, groups, definitions, replay, conflicts):
    from routing_rules.delivery.toolchain import VERSIONS
    from routing_rules.policy.replay import Matcher
    manifest=read(src/'manifest.json')
    _, _, subjects=government_samples(ROOT/'government')
    programs={'default':read(clients/'policy.json'), 'strict':read(clients/'strict-policy.json')}
    report={'schema':2,'canonical_tag':tag,'compilers':VERSIONS, 'counts':manifest['counts'],
            'groups':len(groups),'format_counts':dict(Counter(k for g in groups for k in g['files'])),
            'group_sizes':{g['id']:g['matchers'] for g in groups},
            'scenarios':len(definitions),'universities':manifest['universities'],
            'government_windows':len(read(bulk/'gov-direct-provenance.json')['records']),
            'government_samples':public_coverage(Matcher(clients,groups),programs,subjects),
            'ad_extension':next(g['matchers'] for g in groups if g['id']=='ads-cn-extra'),
            'regional_coverage':{}, 'regression':{k:v for k,v in replay.items() if k!='cases'},
            'pac':conflicts,'limits':LIMIT,'unverified_scope':[
                'native client UIs','router activation','IPv6 egress','real WeChat calls',
                'unknown DoH over shared HTTPS','relay outage on hardware','operator-exclusive IP attribution']}
    for group in groups:
        k=group['id']
        if k in definitions or k=='PfWechat':
            cnt=Counter(kind for kind,_ in curated_rows(read(clients/group['files']['sing-box'])))
            report['regional_coverage'][k]={'matchers':dict(cnt),
                'ip_evidence':'published subset or regional allocation' if 'ipv4' in cnt or 'ipv6' in cnt
                              else 'unverified, no exclusive IP assumption'}
    return report


def text_reports(clients,bulk,report,diff):
    fmt=report['format_counts']
    old=diff['passwall']
    univ=report['universities']
    cn=diff['geoip']['cn_overlap_intervals']['us']
    gaps=read(clients/'format-coverage.json')['missing_groups']
    def emit(stem, data, lines):
        for parent in (clients,bulk):
            write(parent/(stem+'.json'),compact(data)+'\n')
            write(parent/(stem+'.md'),'\n'.join(lines)+'\n')
    lines=['# Coverage Report · 中国大陆场景覆盖','',f"核心版本 {report['canonical_tag']}",'',
         '| 格式 | 完整分组数 |','|---|---:|']
    for key in ('sing-box','srs','mihomo','classical','classical-yaml','quantumult-x','v2ray-routing','egern'):
        lines.append(f'| {key} | {fmt[key]} |')
    lines += ['',f"独立场景共 {report['scenarios']} 组。MRS 有 {fmt['mrs-domain']} 份域名文件和 "
               f"{fmt['mrs-ipcidr']} 份 IP 文件，另有 {fmt['mrs-residual']} 组需同时订阅残余文本。",
              f"路由回放 {report['regression']['tested']} 项，其中微信 {report['regression']['wechat']} 项。"
              f" 可选大陆广告补集 {report['ad_extension']} 条，默认关闭。",
              '', '## 教育与公共服务','',
              f"高校名单共 {univ['schools']} 所，有可路由官网证据的 {univ['routed_homepages']} 所，"
              f"全部必需项覆盖 {univ['all_required']} 所。各项按有相应来源的学校计数。", '',
              '| 字段 | 学校数 |','|---|---:|',*[f'| {k} | {univ[k]} |' for k in SCOPES],
              '',f"原政务窗口明细 {report['government_windows']} 条。默认和严格配置分别回放 TCP 443、UDP 443 直连及 DNS 交给 ADG，"
              f"共 {report['government_samples']['probes']} 次检查。",
              '',public_summary(report['government_samples']),
              '', '## 需要保留原始格式的分组','',
              '以下分组的部分表达式不能等价迁移。完整匹配优先使用 SRS 或 Mihomo 配套规则。','',
              *[f"- {g['id']} · {', '.join(g['absent'])}" for g in gaps],'',
              '## 证据边界','',
              '状态按源文件、静态证据和离线回放统计。真实出口、应用通话、原生客户端与路由器故障恢复留给实机验收。',
              '没有独占地址证据的服务保持域名模式，区域分配和共享 CDN 地址不代表某个 App 的独占 IP。']
    emit('coverage',report,lines)
    lines=['# Diff Report · 发布差异','',f"从 {diff['from']} 到 {diff['to']}",'',
           '| 核心文件 | 旧组数 | 新组数 | 丢失 ID | 原有选择内容变更 |',
           '|---|---:|---:|---:|---:|']
    for k,v in old.items():
        lines.append(f"| {k} | {v['before']} | {v['after']} | {len(v['missing'])} | {len(v['existing_spec_changed'])} |")
    lines+=['', '新增启用项为 '+('、'.join(old['policy.json']['new']) or '无')+'。',
            f"GeoIP 地址并集一致的分组有 {diff['geoip']['identical_address_unions']} 个，"
            f"变动 {len(diff['geoip']['changed_groups'])} 个。中美 IPv4 及 IPv6 交叠分别为 {cn['4']}、{cn['6']} 段。",
            f"GeoSite 语义变动 {len(diff['geosite']['changed_groups'])} 组。",
            '', '| 直链集合 | 新增 | 删除 | SRS 字节一致 |','|---|---:|---:|---|']
    lines.extend(f"| {k} | {v['added']} | {v['removed']} | {v['srs_unchanged']} |" for k,v in diff['sets'].items())
    lines += ['', '大陆 IP 补集先取 APNIC 与 BGP 的交集并扣除已有 CN，再按地址排除 CN-WITHOUT-BGP。', '',
              '| 地址族 | 候选地址数 | 排除地址数 | 保留地址数 |', '|---|---:|---:|---:|']
    for family in ('ipv4', 'ipv6'):
        row = diff['sets']['cn-supplement']['without_bgp'][family]
        lines.append(f"| {family} | {row['candidate_addresses']} | {row['removed_addresses']} | {row['retained_addresses']} |")
    for key, proof in diff.get('verified_compactions', {}).items():
        lines+=['',f"{key} 从 {proof['before']} 条缩减到 {proof['after']} 条。逐条核实了移除的 {proof['redundant_hosts']} 个完整主机名，全部仍由原有后缀覆盖。"]
    decisions_diff=diff['effective_decisions']
    lines+=['','## 两版有效策略回放','',
            f"按配置和完整查询去重后，可比较 {decisions_diff['compared']} 项，"
            f"其中 DNS {decisions_diff['dns_compared']} 项。首个命中组或动作变化 {len(decisions_diff['changed'])} 项，"
            f"其中动作变化 {decisions_diff['action_changes']} 项。新增样本 {len(decisions_diff['added'])} 项，"
            f"移出样本 {len(decisions_diff['removed'])} 项。",
            '回放使用仓库配置。设备自选节点、在线请求和真实出口需另外验收。']
    if decisions_diff['changed']:
        lines+=['','| 配置 | 查询条件 | 原命中与动作 | 新命中与动作 |','|---|---|---|---|']
        for row in decisions_diff['changed']:
            query=compact(row['query']).replace('|','&#124;')
            lines.append(f"| {row['profile']} | `{query}` | {' · '.join(row['previous'])} | {' · '.join(row['current'])} |")
    lines+=['','## 核心组变化','',
            f"默认平台样本中，核心命中变化 {len(diff['sample_winner_changes'])} 项。"
            f"另有 {len(diff['current_overlays'])} 项当前有效策略与本版核心不同，单独记录在 `current_overlays`。"
            '这两种比较可能涉及同一主机。是否改变最终动作以上面的跨版回放为准。',
            '启用组及候选组的比较忽略重新编号，完整哈希与顺序见 JSON。','',
            '| 样本 | 旧核心 | 新核心 | 当前有效策略 | 当前动作 |','|---|---|---|---|---|']
    lines.extend(f"| {row['host']} | {row['previous'][0]} | {row['canonical'][0]} | {row['effective'][0]} | {row['effective'][1]} |"
                 for row in diff['sample_winner_changes'])
    emit('diff',diff,lines)
