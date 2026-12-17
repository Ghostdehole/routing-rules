"""Check the actual exported route and DNS programs against named sentinels."""
import argparse
import ipaddress
from pathlib import Path
from collections import Counter

from routing_rules.clients.feeds import compact, read
from routing_rules.policy.replay import Matcher
from routing_rules.mainland.policy import suffixes
from routing_rules.security.ad_guards import AD_PROFILES, TAG_PREFIX
from routing_rules.security.web_controls import is_control

ROOT = Path(__file__).resolve().parents[2]
# Ad protection consumes only explicitly reviewed 'cases'. General regional
# regression fixtures must never silently grow an advertising allowlist.
_CASES = read(ROOT/'policies/route-dns-cases.json')
CHECKS = _CASES['cases'] + _CASES['route_only']
CRITICAL = set('connectivitycheck.gstatic.com connectivitycheck.android.com mtalk.google.com '
    'chatgpt.com api.openai.com claude.ai gemini.google.com www.perplexity.ai grok.com '
    'api.githubcopilot.com github.com www.youtube.com www.netflix.com www.tiktok.com '
    'api.telegram.org gateway.discord.gg web.whatsapp.com chat.signal.org line.me'.split())


def validate_cases(cases):
    labels=[host for case in cases for host in case['hosts']]
    proxy={host for case in cases if case['direction']=='proxy' for host in case['hosts']}
    if (not CRITICAL<=proxy or len(labels)!=len(set(labels)) or
            any(case['direction'] not in ('proxy','direct') for case in cases)):
        raise ValueError('Missing, duplicated or redirected route_dns_consistency sentinel')


def check_retries(rows):
    # A remote-only backup placed before an earlier domestic exception also
    # leaks DNS. Check its position, predicate and positive/negative answers.
    due=0
    for i,row in enumerate(rows):
        if due>i:
            continue
        if row['action']=='evaluate':
            tags=row.get('rule_set')
            pred={'rule_set':tags} if tags else {}
            if (row.keys()-{'rule_set','action','server','timeout'} or row.get('server')!='remote-alt'
                    or ('rule_set' in row and not tags) or i+2>=len(rows)):
                raise ValueError('Unsafe DNS retry')
            for offset,code in enumerate(('NOERROR','NXDOMAIN'),1):
                if rows[i+offset]!={**pred,'action':'respond','match_response':True,'response_rcode':code}:
                    raise ValueError('DNS retry condition or answer diverges')
            due=i+3
            if tags:
                if due==len(rows) or rows[due]!={**pred,'action':'route','server':'remote'}:
                    raise ValueError('route_dns_consistency: DNS retry and primary disagree')
                due+=1
            elif due!=len(rows):
                raise ValueError('Unconditional retry shadows a DNS rule')
        elif row['action']=='respond' or row.get('server')=='remote':
            raise ValueError('Missing corresponding DNS retry block')
    if not rows or due!=len(rows) or rows[-1].get('rule_set') is not None:
        raise ValueError('Missing final remote-only DNS fallback')


def check_ad_order(rows):
    """Enforce first-match policy even if both generated projections drift together."""
    positions={(r['id'],r['part']):i for i,r in enumerate(rows)}
    for before,after in [
        ('PfWechat','PfEducationBistu'),('PfWechat','PfEducationChaoxing'),
        ('PfWechat','education-direct'),('PfLocalDirect','education-direct'),
        ('PfSteamDownloadCn','PfSteamDownloadWorld'),('PfSteamDownloadWorld','PfSteam'),
        ('PfYoutube','PfGoogle'),('PfGoogle','PfAlphabet'),('PfPlaystation','PfSony'),
        ('PfBlizzard','PfActivisionBlizzard'),('PfHuggingface','PfNvidia')]:
        if (before,'names') in positions and (after,'names') in positions:
            if positions[before,'names']>=positions[after,'names']:
                raise ValueError('First-match order inverted: '+before+' / '+after)
    for area in ('education-direct','PfEducationBistu','PfEducationChaoxing'):
        for part in ('names','ranges'):
            if ('PfWechat',part) in positions and (area,'ranges') in positions:
                if positions['PfWechat',part]>=positions[area,'ranges']:
                    raise ValueError('Campus address precedes WeChat')
    previous=0
    for row in rows:
        key=row['id']
        if key.startswith(TAG_PREFIX) or Path(row.get('file','')).name.startswith(TAG_PREFIX):
            raise ValueError('Advertising exceptions cannot be standalone rules')
        if row['part']!='names':
            continue
        group=key.rsplit('-',1)[0]
        if key in ('PfWechat','rtc-cn','PfLocalDirect','PfEducationBistu','PfEducationChaoxing','education-direct'):
            if (row['outbound'],row['dns'])!=('direct','adg'):
                raise ValueError('Protected messaging direction changed')
            stage=1
        elif is_control(key):
            stage=2
        elif group in ('phishing-active','threat-mini','threat-medium','fraud','badware-hoster'):
            stage=3
        elif group in AD_PROFILES:
            if not row.get('exclude_ad_hosts'):
                raise ValueError('Unguarded advertising profile '+key)
            stage=4
        elif key=='ads-cn-extra':
            stage=5
        elif key=='PfAdsSafe':
            stage=6
        elif key.startswith('Pf'):
            # A platform-specific proxy or direct rule must not swallow an
            # earlier reject. Enforce this even when both projections agree.
            stage=7
        else:
            continue
        if 2<=stage<=5 and (row['outbound'],row['dns'])!=('reject','reject'):
            raise ValueError('Non-blocking filter '+key)
        if stage<previous:
            raise ValueError('Unsafe advertising precedence at '+key)
        previous=stage


def directions(config,program):
    check_ad_order(program['order'])
    route,dns = config['route'],config['dns']
    if (route['final']!='proxy' or route['default_domain_resolver']!='remote'
            or dns['final']!='remote' or program['dns_final']!='remote' or program['final']!='default'):
        raise ValueError('Unclassified route or DNS no longer defaults to proxy')
    servers = {s['tag']:s for s in dns['servers']}
    if len(servers)!=len(dns['servers']) or set(servers)!={'remote','remote-alt','adg'}:
        raise ValueError('Review additional DNS upstreams')
    for tag in ('remote','remote-alt'):
        transport=servers[tag]
        if (transport.get('detour')!='proxy' or transport.get('type')!='https'
                or not ipaddress.ip_address(transport['server']).is_global
                or transport.get('tls',{}).get('enabled') is not True
                or not transport['tls'].get('server_name') or transport['tls'].get('insecure')):
            raise ValueError('Invalid proxy DNS detour '+tag)
    if (servers['adg']!={'tag':'adg','type':'udp','server':'127.0.0.1','server_port':3053}):
        raise ValueError('ADG upstream changed')
    paths = {x['tag']:x['path'] for x in route['rule_set']}
    declared = {r['id']+'-'+r['part']:r for r in program['order'] if 'file' in r}
    excluded={}
    guards={}
    for tag,item in declared.items():
        if 'exclude_ad_hosts' in item:
            refs=item['exclude_ad_hosts']
            if (set(refs)!={'ad-guard-cn','ad-guard-world'} or item['part']!='names'
                    or item['outbound']!='reject' or item['dns']!='reject'
                    or item['id'].rsplit('-',1)[0] not in AD_PROFILES
                    or any(guards.setdefault(k,v)!=v or Path(v).name!=k+'.srs' for k,v in refs.items())):
                raise ValueError('Unsafe guard projection')
            excluded[tag]=sorted(refs)
    def unwrap(row):
        if row.get('type')=='logical':
            rules=row.get('rules',[])
            if len(rules)!=2 or len(rules[0].get('rule_set',[]))!=1:
                raise ValueError('Invalid ad predicate')
            tag=rules[0]['rule_set'][0]
            if (tag not in excluded or row.get('mode')!='and'
                    or rules!=[{'rule_set':[tag]},{'rule_set':excluded[tag],'invert':True}]
                    or row.get('action') not in ('reject','predefined')):
                raise ValueError('Guard is not confined to advertising')
            return {'rule_set':[tag],**{k:v for k,v in row.items() if k not in ('type','mode','rules')}}
        if any(k in excluded for k in row.get('rule_set',())):
            raise ValueError('Missing guarded ad condition')
        return row
    if (len(paths)!=len(route['rule_set']) or paths!={**{k:r['file'] for k,r in declared.items()},**guards}
            or len(declared)!=sum('file' in r for r in program['order'])):
        raise ValueError('Ambiguous or missing compiled reference')
    # A DNS projection must preserve both precedence and terminal action. Check
    # the rendered JSON rather than trusting the source item's dns annotation.
    if (any(x.get('type')!='local' or x.get('format')!='binary' for x in route['rule_set'])
            or route['rules'][:2]!=[{'action':'sniff','timeout':'300ms'},
                                  {'protocol':'dns','action':'hijack-dns'}]):
        raise ValueError('Unexpected rule source or DNS interception')
    routed,dns_rows,all_tags = [],[],[]
    for r in route['rules'][2:]:
        r=unwrap(r)
        if r.get('protocol')=='stun' and r in ({'protocol':'stun','action':'reject'},
                                               {'protocol':'stun','action':'route','outbound':'proxy'}):
            continue
        if not r.get('rule_set'):
            raise ValueError('Unbounded route override')
        if 'network' in r:
            if (r['network'],r['port'],r['action'])!=('udp',443,'reject') or any(
                    not declared[t].get('reject_udp443') for t in r['rule_set']):
                raise ValueError('Unknown conditional route')
            continue
        if r.keys()-{'rule_set','action','outbound'}:
            raise ValueError('Unreviewed conditional route')
        for tag in r['rule_set']:
            all_tags.append(tag)
            item = declared[tag]
            action = r.get('outbound') if r['action']=='route' else 'reject'
            if r['action'] not in ('route','reject') or action!={'default':'proxy'}.get(
                    item['outbound'],item['outbound']):
                raise ValueError('Unexpected route action '+tag)
            if item['part']=='names':
                routed.append((tag,{'proxy':'remote','hy2':'remote','direct':'adg','reject':'reject'}[action]))
    expected=[(r['id']+'-names',r['dns']) for r in program['order'] if r['part']=='names']
    if routed!=expected or all_tags!=list(declared):
        raise ValueError('Source DNS and active route disagree')
    check_retries(dns['rules'])
    for r in dns['rules']:
        r=unwrap(r)
        action = r['action']
        tags = r.get('rule_set',[])
        if action in ('respond','evaluate'):
            continue
        elif action in ('route','predefined') and tags:
            server = r['server'] if action=='route' else 'reject'
            if (action=='predefined' and r.get('rcode')!='NXDOMAIN') or set(r)-{'action','server','rule_set','rcode'}:
                raise ValueError('Unreviewed conditional DNS rule')
            dns_rows.extend((tag,server) for tag in tags)
        else:
            raise ValueError('Untagged DNS override')
    if dns_rows!=routed:
        raise ValueError('route_dns_consistency: projected DNS actions or priority diverged')
    return [(declared[tag]['id'],dest) for tag,dest in dns_rows]


def check(program,config,matcher,checks=CHECKS):
    validate_cases(checks)
    try:
        projected = directions(config,program)
    except (KeyError,ValueError,TypeError) as err:
        raise ValueError('route_dns_consistency: '+str(err)) from err
    guards={row['id']:row['exclude_ad_hosts'] for row in program['order'] if 'exclude_ad_hosts' in row}
    results=[]
    for case in [*checks,{'group':'unknown','direction':'proxy','hosts':['unmapped.routing-rules.invalid']}]:
        for host in case['hosts']:
            target=case['direction']
            winner,actual=matcher.evaluate(program,host=host)
            labels = suffixes(host)
            dns_key,resolver = next(((k,server) for k,server in projected
                   if matcher.dataset(k,'names').matches(host,labels)
                   and not any(matcher.dataset(a,'names').matches(host,labels)
                               for a in guards.get(k,{}))), ('Final',config['dns']['final']))
            if ((actual,resolver)!=(target,{'direct':'adg','proxy':'remote'}[target])
                    or winner!=dns_key):
                raise ValueError(f'route_dns_consistency: {host} {winner}={actual} {dns_key}={resolver} expected {target}')
            results.append({'host':host,'group':case['group'],'winner':winner,
                            'route':actual,'dns':resolver})
    return results


def verify(clients):
    matcher = Matcher(clients,read(clients/'catalog.json')['groups'])
    result={}
    for mode,doc in [('policy','sing-box'),('strict-policy','strict')]:
        result[mode]=check(read(clients/f'{mode}.json'),read(clients/f'{doc}.json'),matcher)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('clients',type=Path)
    answers=verify(parser.parse_args().clients)
    print(compact({key:dict(Counter(s['dns'] for s in rows)) for key,rows in answers.items()}))
