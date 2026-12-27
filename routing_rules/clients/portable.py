"""Client subscriptions. A partial source must never be counted as a complete group."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from routing_rules.clients.feeds import read, write, compact, curated_rows, SHARED_TYPES, REPO
from routing_rules.clients.feeds_quantumult import qx_terms, qx_context
from routing_rules.clients.subscriptions import surge_alternatives
from routing_rules.policy.scenarios import ADDRESS, ROOT

BASE = 'https://raw.githubusercontent.com/'+REPO+'/feeds/'
DEST = {'default':'PROXY','hy2':'PROXY','reject':'REJECT','direct':'DIRECT'}


def index_pac(program, loader):
    # PAC has no negative RULE-SET. Precompute the winning *other* action
    # just for exact guarded names, keeping all original suffixes intact.
    exceptions={name for rule in program['order'] for name in rule.get('exclude_ad_hosts',{})}
    guards={key:{v for k,v in loader(key) if k=='domain'} for key in exceptions}
    reviewed={h:None for hosts in guards.values() for h in hosts}
    protected={}
    for h in reviewed:
        for i in range(h.count('.')+1):
            protected.setdefault('.'.join(h.split('.')[i:]),set()).add(h)
    indexes = {'domain':{},'domain_suffix':{}}
    omitted = Counter()
    overlaps = Counter()
    samples = []
    for rule in program['order']:
        if rule['part']!='names':
            continue
        key = rule['id']
        action = {'direct':1,'reject':2}.get(rule['outbound'],0)
        code = rule['priority'] * 4 + action
        for kind,name in sorted(loader(key)):
            if kind in ADDRESS:
                continue
            if kind not in indexes or not re.fullmatch(r'[a-zA-Z0-9._-]+',name):
                omitted[kind]+=1
                continue
            label='#'+name.lower()
            if name in protected:
                for h in protected[name]:
                    if (reviewed[h] is None and (kind=='domain_suffix' or name==h)
                            and not any(h in guards[t] for t in rule.get('exclude_ad_hosts',{}))):
                        reviewed[h]=action
            original=indexes[kind].setdefault(label,code)
            if original!=code:
                conflict = original%4 != action
                overlaps['opposite' if conflict else 'same'] += 1
                if conflict and len(samples)<40:
                    winner=program['order'][original//4-1]['id']
                    samples.append({'match':name,'kind':kind,'winner':winner,'lower_priority':key})
    # A parent suffix may shadow an exact child of either action. Preserve the
    # earliest matched priority in PAC and across every ordered client template.
    parents=Counter()
    for kind,rows in indexes.items():
        for name,code in rows.items():
            labels=name[1:].split('.')
            best=code
            for i in range(int(kind=='domain_suffix'),len(labels)):
                other=indexes['domain_suffix'].get('#'+'.'.join(labels[i:]))
                if other is not None and other<best:
                    best=other
            if best<code:
                parents['opposite' if best%4!=code%4 else 'same']+=1
    template=(ROOT/'templates/proxy.pac.in').read_text(encoding='utf-8')
    if reviewed:
        table=compact({'#'+h:n or 0 for h,n in reviewed.items()})
        template=template.replace('var EXACT =','var GUARDED = '+table+';\nvar EXACT =')
        template=template.replace('    var best =','    var a = GUARDED["#" + key];\n'
            '    if (a !== undefined) return a === 1 ? "DIRECT" : a === 2 ? REJECT_ROUTE : PROXY_ROUTE;\n'
            '    var best =')
    text=template.replace('@@EXACT@@', compact(indexes['domain'])).replace('@@SUFFIX@@',compact(indexes['domain_suffix']))
    return text, {'terms':{k:len(v) for k,v in indexes.items()}, 'unsupported':dict(omitted),
                  'same_matchers':dict(overlaps),'earlier_parent':dict(parents),'samples':samples,
                  'resolution':'earliest priority wins, including against later, longer suffixes'}


def filtered_lists(clients, group, part, action, entries, missing):
    key=group['id']
    files=group['files']
    if ('srs-names' not in files and 'classical' in files and 'quantumult-x' in files):
        return files['classical'],files['quantumult-x'],files['classical-yaml'],files['classical']
    ctx=qx_context(entries)
    lines,classic,skipped=[],[],[]
    gap=Counter()
    for kind, value in sorted(entries):
        if (kind in ADDRESS)!=(part=='ranges'):
            continue
        terms=qx_terms(kind,value,ctx)
        if terms is None:
            gap['quantumult-x']+=1
        else:
            lines.extend(f'{k},{v},{action.lower()}' for k,v in terms)
        if terms is None or not all(k in SHARED_TYPES for k,_ in terms):
            gap['classical']+=1
            skipped.append({'kind':kind,'value':value})
        else:
            classic.extend(SHARED_TYPES[k]+','+v for k,v in terms)
    # Translate only this part, never the entire mixed domain/IP selector.
    # Shadowrocket and Loon retain the shared list without Surge-only syntax.
    patterns,unmatched=surge_alternatives(skipped)
    if unmatched:
        gap['surge']=len(unmatched)
    if gap:
        missing.append({'id':key,'part':part,'omitted':dict(gap)})
    stem=f'portable/{key}.{part}'
    if classic:
        classic=list(dict.fromkeys(classic))
        write(clients/(stem+'.list'),'\n'.join(classic)+'\n')
        write(clients/(stem+'.yaml'),'payload:\n'+''.join('  - '+json.dumps(x)+'\n' for x in classic))
    if lines:
        write(clients/(stem+'.qx.list'),'\n'.join(dict.fromkeys(lines))+'\n')
    surge=stem+'.list' if classic else None
    if patterns:
        surge=stem+'.surge.list'
        write(clients/surge,'\n'.join(classic+['DOMAIN-WILDCARD,'+p for p in patterns])+'\n')
    return (stem+'.list' if classic else None,stem+'.qx.list' if lines else None,
            stem+'.yaml' if classic else None,surge)


def generate(clients, groups, program, providers):
    by_id={g['id']:g for g in groups}
    def entries(key):
        return curated_rows(read(clients/by_id[key]['files']['sing-box']))
    pac, detail=index_pac(program,entries)
    write(clients/'pac/proxy.pac',pac)
    write(clients/'conflicts.json',compact(detail)+'\n')
    partial=[]
    header='# Domain/IP policy. See portable-coverage.json before use. Transport controls require a separate adapter.'
    surge=[header,'[Rule]']
    shadowrocket=[header,'[Rule]']
    loon=[header,'[Remote Rule]']
    qx=[header,'[filter_remote]']
    yaml_providers,classic_rules={},[]
    mrs_rules=[]
    remote={}
    for name, provider in providers.items():
        path=provider['path'].removeprefix('./')
        remote[name]={**provider,'type':'http','url':BASE+path,'interval':86400,
                      'path':'./providers/'+path}
    for item in program['order']:
        part=item['part']
        if part not in ('names','ranges'):
            continue
        key=item['id']
        group=by_id[key]
        ref=key+'-'+part
        action=DEST[item['outbound']]
        for tail in (('domain','residual') if part=='names' else ('ipcidr',)):
            ident=key+'-'+tail
            if ident in remote:
                mrs_rules.append('RULE-SET,'+ident+','+action+(',no-resolve' if part=='ranges' else ''))
        classic,qxl,yaml,surge_list=filtered_lists(clients,group,part,action,entries(key),partial)
        if surge_list:
            surge.append(f'RULE-SET,{BASE}{surge_list},{action}'+(',no-resolve' if part=='ranges' else ''))
        if classic:
            shadowrocket.append(f'RULE-SET,{BASE}{classic},{action}'+(',no-resolve' if part=='ranges' else ''))
            loon.append(f'{BASE}{classic}, policy={action}, tag={ref}, enabled=true')
        if qxl:
            qx.append(f'{BASE}{qxl}, tag={ref}, force-policy={action.lower()}, update-interval=86400, opt-parser=false, enabled=true')
        if yaml:
            yaml_providers[ref]={'type':'http','behavior':'classical','url':BASE+yaml,
                                 'path':f'./providers/{ref}.yaml','interval':86400}
            classic_rules.append(f'RULE-SET,{ref},{action}'+(',no-resolve' if part=='ranges' else ''))
    # All snippets require a local PROXY selector. No server passwords or nodes.
    for name,rows in (('surge',surge),('shadowrocket',shadowrocket)):
        write(clients/f'{name}/rules.conf','\n'.join(rows+['FINAL,PROXY'])+'\n')
    write(clients/'loon/rules.conf','\n'.join(loon+['','[Rule]','FINAL,PROXY'])+'\n')
    write(clients/'quantumult-x/rules.conf','\n'.join(qx+['','[filter_local]','final,proxy'])+'\n')
    write(clients/'mihomo/rule-providers.yaml',compact({'rule-providers':remote})+'\n')
    chosen={r.split(',')[1] for r in mrs_rules}
    write(clients/'mihomo/rules.yaml',compact({'rule-providers':{k:remote[k] for k in sorted(chosen)},
                                              'rules':mrs_rules+['MATCH,PROXY']})+'\n')
    for client in ('clash','stash'):
        write(clients/f'{client}/rules.yaml',compact({'rule-providers':yaml_providers,
                                                       'rules':classic_rules+['MATCH,PROXY']})+'\n')
    write(clients/'portable-coverage.json',compact({
        'policy':'domain and address fragments only, per-client PROXY selector required',
        'partial':partial,'pac_omissions':detail['unsupported'],
        'unsupported':['protocol sniff','transparent interception','DNS detour','conditional UDP port rejection'],
        'policy_limitations':['No automatic DNS leak protection via portable lists',
                              'A proxy reject action in PAC is advisory; no IP or DNS lookups'],
        'profiles':{'mihomo':len(mrs_rules),'classical-yaml':len(classic_rules),
                    'surge':len(surge)-2,'shadowrocket':len(shadowrocket)-2,
                    'loon':len(loon)-2,'quantumult-x':len(qx)-2}})+'\n')
    return detail
