"""Check the actual exported route and DNS programs against named sentinels."""
import argparse
import ipaddress
from pathlib import Path
from collections import Counter

from routing_rules.clients.feeds import compact, read
from routing_rules.policy import regional
from routing_rules.policy.replay import Matcher
from routing_rules.mainland.policy import suffixes
from routing_rules.security.ad_guards import AD_PROFILES, TAG_PREFIX
from routing_rules.security.web_controls import is_control

ROOT = Path(__file__).resolve().parents[2]
# Ad protection consumes only explicitly reviewed 'cases'. General regional
# regression fixtures must never silently grow an advertising allowlist.
_CASES = read(ROOT/'policies/route-dns-cases.json')
CHECKS = _CASES['cases'] + _CASES['route_only']
CN_DOWNLOADS={r['id'] for r in read(ROOT/'policies/extension-games.json')['services']
              if r.get('segment')=='download-cn'}
CRITICAL = set('connectivitycheck.gstatic.com connectivitycheck.android.com mtalk.google.com '
    'chatgpt.com api.openai.com claude.ai gemini.google.com www.perplexity.ai grok.com '
    'api.githubcopilot.com github.com www.youtube.com www.netflix.com www.tiktok.com '
    'api.telegram.org gateway.discord.gg web.whatsapp.com chat.signal.org line.me '
    'account.apple.com idmsa.apple.com iforgot.apple.com setup.icloud.com accounts.google.com '
    'login.microsoftonline.com auth.openai.com api.github.com challenges.cloudflare.com'.split())


def validate_cases(cases):
    labels=[host for case in cases for host in case['hosts']]
    proxy={host for case in cases if case['direction']=='proxy' for host in case['hosts']}
    if (not CRITICAL<=proxy or len(labels)!=len(set(labels)) or
            any(case['direction'] not in ('proxy','direct') for case in cases)):
        raise ValueError('Missing, duplicated or redirected route_dns_consistency sentinel')
    for case in cases:
        fields = case.keys() & {'owner', 'desktop_owner', 'extension_owner'}
        if fields and ('owner' not in fields or
                       any(not isinstance(case[f], str) or not case[f].strip() for f in fields)):
            raise ValueError('Invalid first-match owner in ' + case['group'])


def validate_web_cases(routes, services):
    """A route-only marker must describe the same snapshot as its web selector."""
    for service in services:
        if 'host' not in service:
            continue  # A suffix has separate apex, www and child witnesses.
        name = service['key'].replace('-', '_')
        owner = service['id']
        expected = dict(group=name, owner=owner, hosts=service['host'],
                        direction='direct' if service['outbound'] == 'direct' else 'proxy')
        # Any split, duplicate, direction-only substitute or migration of a
        # test into 'cases' would weaken the check or create an ad exception.
        def belongs(row):
            return (row.get('group') == name or row.get('owner') == owner
                    or not set(expected['hosts']).isdisjoint(row['hosts']))

        if (any(belongs(row) for row in routes['cases'])
                or [row for row in routes['route_only'] if belongs(row)] != [expected]):
            raise ValueError('Mismatched public route/DNS snapshot for ' + owner)


def check_owner(case, host, winner, active):
    """A correct action alone cannot prove a user's independent exit still works."""
    owner = case.get('owner')
    if owner is None:
        return
    # Only a selected, explicitly reviewed subservice may supersede its base.
    overlay = case.get('extension_owner')
    expected = overlay if overlay in active else owner
    if winner != expected:
        raise ValueError(f'route_dns_consistency: {host} first matched {winner}, expected {expected}')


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
    names=[r['id'] for r in rows if r['part']=='names']
    if regional.CN in names:
        raise ValueError('Desktop regional exceptions entered the router program')
    for anchor, keys in (('shopping-cn', regional.EARLY), ('PfDomainsCn', (regional.LATE,))):
        present=[key for key in keys if key in names]
        if present and (anchor not in names or names[names.index(anchor)-len(present):names.index(anchor)]!=present):
            raise ValueError('Unexpected regional precedence before '+anchor)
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
        elif key.startswith('Pf') or key in regional.GROUPS:
            # A platform-specific proxy or direct rule must not swallow an
            # earlier reject. Enforce this even when both projections agree.
            stage=7
        else:
            continue
        if 2<=stage<=6 and (row['outbound'],row['dns'])!=('reject','reject'):
            raise ValueError('Non-blocking filter '+key)
        if stage<previous:
            raise ValueError('Unsafe advertising precedence at '+key)
        previous=stage


def check_transport(program):
    """Validate the safety boundary even when the source and rendered rules drift together."""
    rows=program['order']
    options=program['options']
    if any(type(options.get(k)) is not bool for k in (
            'reject_foreign_stun','block_encrypted_dns','block_foreign_quic','firefox_canary')):
        raise ValueError('Missing or invalid transport switch')
    stun='reject' if options['reject_foreign_stun'] else 'default'
    encrypted='reject' if options['block_encrypted_dns'] else 'default'
    # Only known LAN and domestic call exceptions can preempt these guards.
    # An address-only campus exception is allowed after both WeChat matches.
    head=[
        ('local-net','ranges','direct'),('PfWechat','ranges','direct'),
        ('PfWechat','names','direct'),('rtc-cn','names','direct'),
        ('PfEducationBistu','ranges','direct'),('education-direct','ranges','direct')]
    optional_ranges={'PfWechat','PfEducationBistu','education-direct'}
    present={(r['id'],r['part']) for r in rows}
    expected=[r for r in head if r[1]!='ranges' or r[0] not in optional_ranges or r[:2] in present]
    if options['firefox_canary']:
        expected.append(('firefox-canary','names','reject'))
    for key in ('dns-public-world','dns-public-cn'):
        action='direct' if key=='dns-public-cn' and encrypted=='default' else encrypted
        expected.extend((key,part,action) for part in ('names','ranges'))
    expected.extend([
        ('dot-doq','transport',encrypted),
        ('rtc-world-reject' if stun=='reject' else 'rtc-world','names',stun),
        ('stun-protocol','protocol',stun),('stun-turn-ports','transport',stun)])
    if [(r['id'],r['part'],r['outbound']) for r in rows[:len(expected)]]!=expected:
        raise ValueError('Unsafe DNS/STUN action or precedence')
    for i,r in enumerate(rows):
        if i>=len(expected) and (r['part'] not in ('names','ranges') or
                r['id'] in ('rtc-world','rtc-world-reject','firefox-canary','dns-public-world','dns-public-cn')):
            raise ValueError('Unexpected transport guard after STUN')
        if r['part']=='transport' and r['file']!=program['transports'][r['id']]:
            raise ValueError('Swapped transport matcher')
        if r['part']=='protocol' and (r.get('protocol')!='stun' or 'file' in r):
            raise ValueError('Invalid STUN protocol predicate')
        download,_,shard=r['id'].rpartition('-')
        exempt=(r['id'] in ('local-net','dns-public-cn','PfSteamDownloadCn') or
                (shard.isdigit() and download in CN_DOWNLOADS))
        needs_quic=(options['block_foreign_quic'] and r['outbound'] in ('default','hy2')
                    and r['part'] in ('names','ranges') and not exempt)
        if r.get('reject_udp443',False) is not needs_quic:
            raise ValueError('Missing or unsafe QUIC predicate for '+r['id'])


def directions(config,program):
    check_ad_order(program['order'])
    if 'transports' in program or program.get('scope')=='forwarded-clients':
        check_transport(program)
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
    # Keep conditional actions in the execution sequence. Skipping them lets
    # a reject move above WeChat, disappear, or follow its own terminal route.
    required=[]
    for item in program['order']:
        if item['part']=='protocol':
            if item.get('protocol')!='stun' or item['outbound'] not in ('reject','default'):
                raise ValueError('Unsafe STUN action')
            required.append(('stun',item['outbound']))
            continue
        tag=item['id']+'-'+item['part']
        if item.get('reject_udp443'):
            required.append(('quic',tag))
        required.append(('match',tag))
    routed,dns_rows,steps = [],[],[]
    for r in route['rules'][2:]:
        r=unwrap(r)
        if r.get('protocol')=='stun' and r in ({'protocol':'stun','action':'reject'},
                                               {'protocol':'stun','action':'route','outbound':'proxy'}):
            steps.append(('stun','reject' if r['action']=='reject' else 'default'))
            continue
        if not r.get('rule_set'):
            raise ValueError('Unbounded route override')
        if 'network' in r:
            if (len(r['rule_set'])!=1 or r!={'network':'udp','port':443,
                    'rule_set':r['rule_set'],'action':'reject'}):
                raise ValueError('Unknown conditional route')
            steps.append(('quic',r['rule_set'][0]))
            continue
        if r.keys()-{'rule_set','action','outbound'}:
            raise ValueError('Unreviewed conditional route')
        for tag in r['rule_set']:
            steps.append(('match',tag))
            item = declared[tag]
            action = {'default':'proxy'}.get(item['outbound'],item['outbound'])
            dispatch = {'action':'reject'} if action=='reject' else {'action':'route','outbound':action}
            if r!={'rule_set':r['rule_set'],**dispatch}:
                raise ValueError('Unexpected route action '+tag)
            if item['part']=='names':
                routed.append((tag,{'proxy':'remote','hy2':'remote','direct':'adg','reject':'reject'}[action]))
    expected=[(r['id']+'-names',r['dns']) for r in program['order'] if r['part']=='names']
    if steps!=required:
        raise ValueError('Route predicate, action or priority diverged')
    if routed!=expected:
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
            if (action=='predefined' and r!={'action':'predefined','rcode':'NXDOMAIN','rule_set':tags}
                    or action=='route' and (server not in ('remote','adg') or
                        set(r)!={'action','server','rule_set'})):
                raise ValueError('Unreviewed conditional DNS rule')
            dns_rows.extend((tag,server) for tag in tags)
        else:
            raise ValueError('Untagged DNS override')
    if dns_rows!=routed:
        raise ValueError('route_dns_consistency: projected DNS actions or priority diverged')
    return [(declared[tag]['id'],dest) for tag,dest in dns_rows]


def check_address_fallbacks(program, matcher, known):
    """A known name must retain its service when an IP fallback also matches.

    Select numeric test inputs from this build, without resolving or contacting
    any service. Avoid addresses owned by higher-priority, dedicated policies.
    """
    for key, direction in (('cn-ip', 'direct'), ('non-mainland', 'proxy')):
        space = matcher.dataset(key, 'ranges')
        for version, constructor in ((4, ipaddress.IPv4Address), (6, ipaddress.IPv6Address)):
            starts, ends = space.bounds[version]
            for start, end in zip(starts, ends):
                address = constructor((start + end) // 2)
                if address.is_global and matcher.evaluate(program, ip=str(address)) == (key, direction):
                    break
            else:
                raise ValueError(f'route_dns_consistency: no independent IPv{version} control for {key}')
            for result in known:
                host = result['host']
                mixed = matcher.evaluate(program, host=host, ip=str(address))
                expected = result['winner'], result['route']
                if mixed != expected:
                    raise ValueError(f'route_dns_consistency: {host} plus {key} IPv{version} '
                                     f'changed {expected} to {mixed}')


def check(program,config,matcher,checks=CHECKS):
    validate_cases(checks)
    if checks is CHECKS:
        from routing_rules.policy.public_web import SERVICES
        validate_web_cases(_CASES, SERVICES)
    try:
        projected = directions(config,program)
    except (KeyError,ValueError,TypeError) as err:
        raise ValueError('route_dns_consistency: '+str(err)) from err
    guards={row['id']:row['exclude_ad_hosts'] for row in program['order'] if 'exclude_ad_hosts' in row}
    active = {row['id'] for row in program['order'] if row['part'] == 'names'}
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
            check_owner(case, host, winner, active)
            results.append({'host':host,'group':case['group'],'winner':winner,
                            'route':actual,'dns':resolver})
    # The last row has no known service. Its DNS must be remote while its
    # subsequent connection may legitimately use a verified mainland address.
    check_address_fallbacks(program, matcher, results[:-1])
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
