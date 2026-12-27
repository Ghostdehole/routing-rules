"""One catalogue and explicit per-client capabilities. Do not change router defaults."""
from collections import Counter
from pathlib import Path
import hashlib
import re
import shutil

from routing_rules.clients.feeds import (REPO, FORMATS, client_group, compact, curated_rows,
                                         digest, read, write)
from routing_rules.clients.feeds_quantumult import qx_context, qx_terms, qx_gap_reason
from routing_rules.clients.native import compile_clients
from routing_rules.delivery.toolchain import tool

CLIENTS = {
    'sing-box':('sing-box / PassWall2 / GUI.for.SingBox','srs'),
    'mihomo':('Mihomo / Clash Verge Rev','mrs'),
    'clash':('Clash 经典格式','classical-yaml'),
    'stash':('Stash','mihomo'),
    'surge':('Surge','surge'),
    'loon':('Loon','classical'),
    'shadowrocket':('Shadowrocket','classical'),
    'quantumult-x':('Quantumult X','quantumult-x'),
    'egern':('Egern','egern'),
    'xray':('Xray / V2Ray','v2ray-routing'),
}
ACTIONS={'default':'默认节点','proxy':'代理','hy2':'大流量节点','direct':'直连',
         'inherit':'继承','reject':'拒绝','disabled':'关闭'}
Q_TYPES={q:k for k,(_,q) in FORMATS.items()}
SAFE=re.compile(r'[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*')
REQUIRED={'sing-box','srs','classical','classical-yaml','quantumult-x','egern','mihomo','v2ray-routing'}


def shared_terms(entries):
    # Match on the *same* DNS host and CIDR vocabulary across the whole
    # device family. Exact bounded expansions can be large, so export these
    # separately. An unsupported pattern never becomes a wider suffix.
    ctx=qx_context(entries)
    chosen=set()
    skipped=[]
    expanded=0
    for kind,v in sorted(entries):
        pieces=qx_terms(kind,v,ctx)
        if pieces is None:
            skipped.append({'kind':kind,'value':v,'reason':qx_gap_reason(kind,v)})
            continue
        if kind=='domain_regex':
            expanded+=len(pieces)
            if expanded>300_000:
                raise ValueError('Review aggregate regular expression expansion')
        chosen.update((Q_TYPES[k],x) for k,x in pieces)
    if not chosen:
        raise ValueError('Empty shared rule set, review the service before publishing')
    return chosen,skipped,expanded


def verify_text(files,base,chosen,action):
    # Check actual serialized content, including IPv6 names and the QX policy
    # field. Both list formats must describe exactly the common matchers.
    classic={FORMATS[k][0]+','+v for k,v in chosen}
    quantum={FORMATS[k][1]+','+v+','+action for k,v in chosen}
    for fmt,want in (('classical',classic),('quantumult-x',quantum)):
        lines=(base/files[fmt]).read_text(encoding='utf8').splitlines()
        if len(lines)!=len(want) or set(lines)!=want:
            raise ValueError('Client serialization changed matching '+fmt)
    if curated_rows(read(base/files['sing-box']))!=chosen:
        raise ValueError('Changed common rule set')


def surge_alternatives(skipped):
    # Surge explicitly documents that * spans dots and ? matches one
    # character. Never claim those semantics for a different glob engine.
    # https://manual.nssurge.com/rules/domain.html
    patterns=set()
    left=[]
    for row in skipped:
        p=row['value']
        if row.get('kind','domain_regex')!='domain_regex':
            left.append(row)
            continue
        m=re.fullmatch(r'\^\.\+(-[a-z0-9-]+(?:\\\.[a-z0-9-]+)+)\$',p)
        if m:
            patterns.add('?*'+m[1].replace(r'\.','.'))
        elif p in (r'.+\.awsdns-[0-9][0-9]\.(co\.uk|com|net|org)$',
                   r'.+\.awsdns-cn-[0-9][0-9]\.(biz|com|net|top)$',
                   r'.+\.awsdns-cn-[0-9][a-e0-9]\.cn$'):
            # *.example deliberately excludes the apex of the suffix.
            for host in qx_terms('domain_regex','^'+p[4:]):
                patterns.add('*.'+host[1])
        elif p.startswith(r'(^|\.)'):
            # Match a literal prefix and optional literal tail around one .+.
            # Emit both label boundaries. ?* requires at least one character,
            # and escaped dots in literals must stay dots in the wildcard.
            body=p.removeprefix(r'(^|\.)')
            match=re.fullmatch(r'((?:[a-z0-9-]|\\\.)+)\.\+((?:[a-z0-9-]|\\\.)*)\$',body)
            if not match:
                left.append(row)
                continue
            wildcard='?*'.join(s.replace(r'\.','.') for s in match.groups())
            patterns.update((wildcard,'*.'+wildcard))
        else:
            left.append(row)
    return sorted(patterns),left


def build_shared(root,groups,sing_box):
    folder=root/'shared'
    compiled=[]
    records={}
    for g in groups:
        key=g['id']
        if REQUIRED<=set(g['files']):
            continue
        original=curated_rows(read(root/g['files']['sing-box']))
        chosen,missing,expanded=shared_terms(original)
        files=client_group(folder,key,chosen,g['outbound'])
        action={'direct':'direct','reject':'reject'}.get(g['outbound'],'proxy')
        verify_text(files,folder,chosen,action)
        compiled.append({'id':key,'files':files})
        patterns,left=surge_alternatives(missing)
        if patterns:
            rel='surge/'+key+'.list'
            data=(folder/files['classical']).read_text(encoding='utf8')
            write(root/rel,data+''.join('DOMAIN-WILDCARD,'+x+'\n' for x in patterns))
            g['files']['surge']=rel
        records[key]={'source_count':len(original),'shared_count':len(chosen),'expanded':expanded,
                      'excluded':missing,'surge_excluded':left,'surge_wildcards':len(patterns)}
    if compiled:
        compile_clients(folder,None,compiled,sing_box)
    changes={}
    for group in compiled:
        key=group['id']
        changes[key]={k:'shared/'+v for k,v in group['files'].items()}
    report={'schema':1,'scope':'common domain and IP matches only','groups':records,
            'omitted_unique':len({(s['kind'],s['value']) for g in records.values() for s in g['excluded']}),
            'omitted_occurrences':sum(len(g['excluded']) for g in records.values()),
            'expanded_rows':sum(g['expanded'] for g in records.values())}
    write(root/'parity.json',compact(report)+'\n')
    return changes,records


def mirror_portable(direct,portable,groups):
    # Maintain one checked copy per distinct path. Clients with the same
    # grammar reuse the same URL and never need to unpack a tar file.
    seen={}
    for g in groups.values():
        for part in g['shards']:
            for asset in part['archive'].values():
                path=asset['path']
                if not SAFE.fullmatch(path) or '..' in path or not path.split('/')[0] in {
                       'classical','classical-yaml','quantumult-x','egern','v2ray-routing','mihomo'}:
                    raise ValueError('Unapproved portable file '+path)
                if path in seen:
                    if seen[path]!=asset:
                        raise ValueError('Divergent portable alias')
                    continue
                seen[path]=asset
                if digest(portable/path)!=asset['sha256']:
                    raise ValueError('Corrupt portable resource')
                (direct/path).parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(portable/path,direct/path)
    return seen


def resolve(files,fmt):
    if fmt=='mrs':
        return [files[k] for k in ('mrs','mrs-domain','mrs-ipcidr','mrs-residual') if k in files]
    if fmt=='surge':
        fmt='surge' if 'surge' in files else 'classical'
    return [files[fmt]] if fmt in files else []


def catalog(root,tag,groups,*,portable=None,sing_box=None):
    extensions=portable is not None
    branch='extensions' if extensions else 'feeds'
    raw='https://raw.githubusercontent.com/'+REPO+'/'+branch+'/'
    if extensions:
        from routing_rules.clients.guarded import protected_deny_lists
        mirror_portable(root,portable,groups)
        replacements,profiles=protected_deny_lists(root,groups)
        shared,losses={},{}
        items=[]
        for k,g in sorted(groups.items(),key=lambda p:(p[1]['family'],p[0])):
            parts=[replacements.get(s['id'],{fmt:a['path'] for fmt,a in {**s['files'],**s['archive']}.items()})
                   for s in g['shards']]
            items.append((k,k,g['policy'],g['family'],parts))
    else:
        profiles={}
        shared,losses=build_shared(root,groups,sing_box or tool('sing-box'))
        items=[(g['id'],g.get('label',g['id']),g['outbound'],g['program'],[g['files']]) for g in groups]
    signature=hashlib.sha256(compact([row[:4] for row in items]).encode()).hexdigest()
    result={'schema':1,'branch':branch,'canonical_tag':tag,'count':len(items),'order_sha256':signature,
            'raw':raw,'clients':{},'scope':'matcher files, not a full client configuration'}
    available=set(f.relative_to(root).as_posix() for f in root.rglob('*') if f.is_file() and not f.is_symlink())
    if len({g[0] for g in items})!=len(items):
        raise ValueError('Duplicate cross-client group ID')
    for key,(label,fmt) in CLIENTS.items():
        rows=[]
        lines=['# '+label,'','[订阅首页](../README.md) · [机器可读清单]('+key+'.json)','',
               '各链接指向规则文件。分组顺序仅用于查找，执行优先级以 [policy.json](../policy.json) 为准。'
               '同组有多片须一起使用。跨端一致列仅对齐域名和地址条件，协议、DNS、进程与动作仍由客户端执行。','']
        lines += (['扩展默认关闭。正向拦截表已剔除与[广告例外](../ad-exceptions.json)冲突的项。'
                    '精确豁免请用原生逻辑模板。时效包需按[索引](../index.json)到期停用。',
                    '单独订阅 PRO、PRO++、秋风或三合一时，在独立威胁判断之后、广告规则之前保留 PfLocalDirect 对同程 '
                    'file.40017.cn、js.40017.cn、pic3.40017.cn、pic4.40017.cn、pic5.40017.cn '
                    '五个精确主机的动作。不得豁免整个 40017.cn 或跳过威胁判断。',''] if extensions else
                  ['[精度差异](../parity.json) 逐项记录未表达的条件。原生列保留设备支持的附加匹配。',
                   '公共 DNS 建议沿用通用默认配置。开启公共加密 DNS 拦截时，国内与海外组均拒绝。'
                   '关闭该选项时，国内组直连，海外组走默认代理。设备自选配置独立生效。',''])
        lines+=['| 服务 / ID | 建议 | 原生 | 跨端一致 | 差异条数 |','|---|---|---|---|---:|']
        def md(paths):
            return ' '.join('['+str(i+1)+']('+raw+v+')' for i,v in enumerate(paths))
        for id_,name,action,family,parts in items:
            common=[shared[id_]] if id_ in shared else parts
            exact=[p for part in parts for p in resolve(part,fmt)]
            same=[p for part in common for p in resolve(part,fmt)]
            original=bool(exact)
            if not exact:
                exact=same
            if not exact or not same or not set(exact+same)<=available:
                raise ValueError('Missing '+key+' subscription '+id_)
            loss=losses.get(id_,{})
            gap=len(loss.get('surge_excluded',[])) if fmt=='surge' else 0 if original else len(loss.get('excluded',[]))
            over=profiles.get(id_,{}).get('suffix_losses',0)
            row={'id':id_,'label':name,'action':action,'family':family,'files':exact,'common':same,
                 'omitted':gap+over,'common_omitted':len(loss.get('excluded',[]))+over}
            if id_ in profiles:
                row['ad_exceptions']='ad-exceptions.json'
            if extensions and groups[id_].get('validity'):
                row['validity']=groups[id_]['validity']
            rows.append(row)
            labeltext=(name+' · '+id_ if name!=id_ else name).replace('|',' ').replace('\n',' ')
            lines.append('| '+labeltext+' | '+ACTIONS[action]+' | '+md(exact)+' | '+
                         ('同左' if same==exact else md(same))+' | '+str(row['omitted'])+' |')
        if signature!=hashlib.sha256(compact([(g['id'],g['label'],g['action'],g['family']) for g in rows]).encode()).hexdigest():
            raise ValueError('Cross-client identity or action mismatch')
        target='subscriptions/'+key
        write(root/(target+'.json'),compact({'schema':1,'client':key,'canonical_tag':tag,'base':raw,
                       'order_sha256':signature,'groups':rows})+'\n')
        write(root/(target+'.md'),'\n'.join(lines)+'\n')
        result['clients'][key]={'name':label,'format':fmt,'exact':sum(not r['omitted'] for r in rows),
                'count':len(rows),'index':target+'.json','list':target+'.md'}
    write(root/'subscriptions.json',compact(result)+'\n')
    return result
