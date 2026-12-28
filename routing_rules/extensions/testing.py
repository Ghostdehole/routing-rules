"""Program-level acceptance. A file or a selector alone never proves a hit."""
import collections
import ipaddress
from itertools import product
from pathlib import Path

from routing_rules.extensions.catalog import COMBINED, COMBO, game_keys
from routing_rules.core.telegram_proof import REVIEWED, ENDPOINT, union_hash
from routing_rules.extensions.policy import refs, render_program, REGIONS
from routing_rules.clients.feeds import read, curated_rows, digest
from routing_rules.policy.replay import Matcher, wechat_cases
from routing_rules.checks.route_dns_consistency import check as dns_check, directions
from routing_rules.policy.routing import render
from routing_rules.policy.slots import SLOTS, activate, indexed
from routing_rules.security.web_controls import replay
from routing_rules.core.supplement import intervals, intersection

FAMILIES = {
    'messaging':'PfTelegram PfDiscord PfWhatsapp PfSignal PfLine',
    'protocol':'local-net mesh-vpn PfTailscale dynamic-dns pt-trackers public-trackers pcdn-cn '
               'storage-cn ntp-cn net-check-cn PfGoogleConnectivity rtc-cn rtc-world rtc-world-reject',
    'mainland':'ai-cn video-cn sport-cn mirrors-cn rail-cn bank-cn payment-cn home-cn auto-cn',
    'brand':'PfAppleUpdate PfAppleIntelligence apple-cn PfMicrosoftCopilot PfOnedrive '
            'microsoft-download-cn PfGooglefcm PfGooglefcmIntl feishu-cn PfLarkGlobal tesla-cn PfTesla',
}
UDP = [('games-xbox','user.auth.xboxlive.com',3074),
       ('games-steam-login','api.steampowered.com',27015),
       ('im-discord-voice','test.discord.media',50003),
       ('games-psn','np.playstation.net',3074),
       ('im-whatsapp','web.whatsapp.com',50001),
       ('games-mihoyo-cn','ys.mihoyo.com',22102),
       ('games-tencent-cn','game.qq.com',7001)]
# Independent witnesses for the fourteen official DC networks. This is an audit,
# not another input to the geo database. Addresses come from PfTelegram only.
DC_WITNESSES = ('91.108.56.1','91.108.4.1','91.108.8.1','91.108.16.1','91.108.12.1',
                '149.154.167.51','91.105.192.1','91.108.20.1','185.76.151.1',
                '2001:b28:f23d::1','2001:b28:f23f::1','2001:67c:4e8::1',
                '2001:b28:f23c::1','2a0a:f280::1')


def baseline(core,inputs):
    report={}
    rg=read(core.clients/'regression.json')['cases']
    counts=collections.Counter(c['winner'] for c in rg if c['profile']=='default')
    active=collections.defaultdict(list)
    for r in core.base['order']:
        active[r['id']].append(r['priority'])
    for family,keys in [('games',game_keys(core,inputs)),*((k,v.split()) for k,v in FAMILIES.items())]:
        rows=[]
        for key in keys:
            group=core.by_id[key]
            files=group['files']
            ready=all((core.clients/files[k]).is_file() for k in ('sing-box','srs'))
            if not ready:
                raise ValueError('Missing single-file baseline '+key)
            rows.append({'id':key,'single_file':ready,'json':files['sing-box'],'srs':files['srs'],
                         'outbound':group['outbound'],'positions':active[key],
                         'sample_hits':counts[key],'matches':group['matchers']})
        report[family]={'catalog':len(core.groups),'count':len(rows),'rows':rows,
                        'with_file':sum(r['single_file'] for r in rows),
                        'with_order':sum(bool(r['positions']) for r in rows),
                        'with_winner':sum(bool(r['sample_hits']) for r in rows)}
    return report


def telegram_check(core):
    # Bind review evidence to the exact official file used by the core, then
    # compare the union after collapse rather than comparing the number of lines.
    manifest=read(core.dist/'manifest.json')
    source=manifest['sources']['telegram.txt']
    proof=manifest.get('telegram_dc',REVIEWED)
    networks=[ipaddress.ip_network(v) for k,v in core.rows('PfTelegram') if k in ('ipv4','ipv6')]
    digest=union_hash(networks)
    if (source['url']!=ENDPOINT or source['sha256']!=proof['source_sha256']
            or digest!=proof['union_sha256']):
        raise ValueError('Review Telegram DC additions or losses against the official list')
    # Check the entire CIDR union, including addresses not used by probes.
    direct={r['id'] for p in (core.base,core.strict) for r in p['order']
            if r['part']=='ranges' and r['outbound']=='direct'} | {'cn-bgp-agreement'}
    dc=intervals(networks)
    for group in direct:
        ranges=intervals(ipaddress.ip_network(v) for k,v in core.rows(group) if k in ('ipv4','ipv6'))
        if any(any(intersection(dc[v],ranges[v])) for v in (4,6)):
            raise ValueError('Direct address group overlaps Telegram DCs: '+group)
    return {**source, **proof,'collapsed_prefixes':len(networks),'direct_overlap':0,
            'compared_direct_groups':sorted(direct),
            'coverage':'identical union','ipv4':sum(n.version==4 for n in networks),
            'ipv6':sum(n.version==6 for n in networks)}


def matcher_for(core,root,groups):
    extra=refs(groups)
    for g in extra:
        path = g['files']['sing-box']
        g['files']['sing-box'] = str((root/path).resolve())
    return Matcher(core.clients,[*core.groups,*extra])


def assert_match(m,p,winner,want,**q):
    key,actual=m.evaluate(p,**q)
    if (winner and key!=winner) or actual!=want:
        raise ValueError(f'Probe {q} expected {winner or "any"}/{want}, got {key}/{actual}')
    return key


def assert_pair(m,program,query,choice,winner=None):
    actual={'default':'proxy','hy2':'proxy'}.get(choice,choice)
    key=assert_match(m,program,winner,actual,**query)
    rule=next(r for r in program['order'] if r['id']==key)
    if rule['outbound']!=choice:
        raise ValueError(f'Wrong selector binding {key}, expected {choice}')
    dns=None
    if 'host' in query:
        dns={'proxy':'remote','direct':'adg','reject':'reject'}[actual]
        assert_match(m,program,key,dns,dns=True,**query)
    return key,dns


def states(key,source,choices,queries,hits):
    return {'id':key,'file':source,'selectable':bool(choices),'choices':choices,'referenced':True,
            'sample_hit':True,'sample':queries,'winners':hits}


def slots(core,m):
    results=[]
    for s in SLOTS:
        k=s['id']
        selector=core.by_id[k]
        options=s['choices']
        if s['probe']=='from-verified-set':
            # Do not assume that the first candidate beats an earlier protected group.
            def find():
                p=activate(indexed(core.base,core.groups),{k:options[0]})
                for kind,val in sorted(core.rows(k))[:500]:
                    q={'ip':val.split('/')[0]} if kind.startswith('ipv') else {'host':val}
                    if m.evaluate(p,**q)[0]==k:
                        return q
                raise ValueError('No winning slot sample '+k)
            query=find()
        else:
            query={'host':s['probe']}
        hits=[]
        for mode in options:
            p=activate(indexed(core.base,core.groups),{k:mode})
            key,dns=assert_pair(m,p,query,mode,k)
            hits.append({'id':key,'outbound':mode,'dns':dns})
        results.append(states(k,selector['files']['srs'],options,query,hits))
    return results


def test_services(core,m,groups):
    results=[]
    for k,group in groups.items():
        ip=group['part']=='ranges'
        query={'ip' if ip else 'host':group['probe']}
        ids={v['id'] for v in group['shards']}
        hits=[]
        for choice in group['choices']:
            p=render_program(core,groups,{k:choice})
            ids_used={r['id'] for r in p['order'] if r['outbound']==choice}
            if not ids<=ids_used:
                raise ValueError('A shard lacks a policy reference '+k)
            key,dns=assert_pair(m,p,query,choice)
            if key not in ids:
                raise ValueError('Selector shadowed '+k+' by '+key)
            hits.append({'id':key,'outbound':choice,'dns':dns})
        old=m.evaluate(core.base,**query)
        record=states(k,[p['files']['srs']['path'] for p in group['shards']],
                      group['choices'],query,hits)
        record['before']={'winner':old[0],'direction':old[1]}
        record['changed_if_selected']=old[1]!=group['policy']
        results.append(record)
    return sorted(results,key=lambda r:r['id'])


def simultaneous(groups):
    return {k:group['choices'][0] for k,group in groups.items() if group['family']!='filter'}


def check_service_boundaries(core,m,groups):
    """A broad selector must preserve a narrower match even if its pack is off."""
    cn,world='games-steam-download-cn','games-steam-download'
    for strict in (False,True):
        for cn_action,world_action in product([None,*groups[cn]['choices']], [None,*groups[world]['choices']]):
            choices={k:v for k,v in ((cn,cn_action),(world,world_action)) if v is not None}
            program=render_program(core,groups,choices,strict=strict)
            directions(render(program),program)
            for key,base,host,default in (
                    (cn,'PfSteamDownloadCn','alibaba.cdn.steampipe.steamcontent.com','direct'),
                    (world,'PfSteamDownloadWorld','cache1-lax1.steamcontent.com','default')):
                winner=groups[key]['shards'][0]['id'] if key in choices else base
                choice=choices.get(key,default)
                assert_pair(m,program,{'host':host},choice,winner)
                udp='direct' if choice=='direct' else 'reject' if strict and key==world else 'proxy'
                assert_match(m,program,winner,udp,host=host,udp=True,port=443)
        for preset in (None,'cn-lite','starter-cn'):
            program=render_program(core,groups,None if preset else {'cn-video':'direct'},
                                   [preset] if preset else (),strict=strict)
            directions(render(program),program)
            for host in ('international.iqiyi.com','www.international.iqiyi.com','www.iq.com'):
                assert_pair(m,program,{'host':host},'default','PfIqiyiIntl')
                assert_match(m,program,'PfIqiyiIntl','reject' if strict else 'proxy',
                             host=host,udp=True,port=443)
            for host in ('www.iqiyi.com','notinternational.iqiyi.com'):
                assert_pair(m,program,{'host':host},'direct',groups['cn-video']['shards'][0]['id'])


def profiles(core,groups):
    picks=simultaneous(groups)
    yield 'baseline', core.base
    yield 'strict', core.strict
    yield 'balanced',render_program(core,groups,picks,['balanced'])
    # Use the same selector path as the user. The domestic ad toggle is
    # independent of strict QUIC/STUN.
    enabled=render_program(core,groups,{**picks,'phishing-active':'reject'},['balanced'],
                           slots={'ads-cn-extra':'reject'})
    enabled['options']={**enabled['options'],'extra_ads':True}
    yield 'balanced-cn',enabled
    yield 'balanced-strict',render_program(core,groups,picks,['balanced'],strict=True)
    extreme={k:'reject' for k,g in groups.items() if g['family']=='filter'
             and k not in (*COMBO,COMBINED,'doh-names','native-tiktok')}
    extreme['cn-app-lite']='reject'
    yield 'heavy-strict',render_program(core,groups,{**picks,**extreme},strict=True)


def transport(m,p,groups,extended):
    strict=p['options']['reject_foreign_stun']
    checks=[]
    def verify(key,mode,**q):
        got=assert_match(m,p,key,mode,**q)
        checks.append({'match':got,'expected':mode,**q})
    for address in ('100.64.0.0','100.64.0.1','100.127.255.254','100.127.255.255'):
        verify('local-net','direct',ip=address,port=41641,udp=True)
    if any(m.evaluate(p,ip=h)[0]=='local-net' for h in ('100.63.255.255','100.128.0.0')):
        raise ValueError('CGNAT boundary widened')
    for host in ('captive.apple.com','connect.rom.miui.com','connectivitycheck.platform.hicloud.com'):
        verify('net-check-cn','direct',host=host)
    for host in ('connectivitycheck.gstatic.com','connectivitycheck.android.com'):
        verify('PfGoogleConnectivity','proxy',host=host)
    for address in DC_WITNESSES:
        for udp in (False,True):
            verify('im-telegram-dc-001' if extended else 'PfTelegram','proxy',
                   ip=address,port=5222,udp=udp)
    for k,host,port in UDP:
        if extended:
            verify(groups[k]['shards'][0]['id'],groups[k]['policy'],host=host,port=port,udp=True)
    if extended:
        for k,g in groups.items():
            if g['family']=='filter' or g['part']!='names':
                continue
            # The country lookup must not override an already matched service.
            ip='114.114.114.113' if g['policy']=='proxy' else '8.8.4.123'
            verify(g['shards'][0]['id'],g['policy'],host=g['probe'],ip=ip)
    for host in ('stun.weixin.qq.com.evil.invalid','weixin.qq.com.bad.invalid',
                 'mihoyo.com.example.invalid','assets1.xboxlive.cn.example.invalid'):
        verify(None,'proxy',host=host)
    for host in ('stun.weixin.qq.com','stun.miwifi.com','stun.qq.com'):
        verify(None,'direct',host=host,port=3478,udp=True,protocol='stun')
    for host in ('stun.l.google.com','stun.cloudflare.com','stun.services.mozilla.com',
                 'user.auth.xboxlive.com','test.discord.media','api.steampowered.com'):
        for port,proto in ((3478,''),(5349,''),(50999,'stun')):
            verify(None,'reject' if strict else 'proxy',host=host,port=port,udp=True,protocol=proto)
    for h in ('www.youtube.com','www.bilibili.com','www.12306.cn'):
        verify(None,('reject' if strict else 'proxy') if h=='www.youtube.com' else 'direct',
               host=h,port=443,udp=True)
    return checks


def coverage(core,root,groups):
    matcher=matcher_for(core,root,groups)
    check_service_boundaries(core,matcher,groups)
    from routing_rules.security.search_services import check as search_check
    if (render(render_program(core,groups))!=read(core.clients/'sing-box.json')
            or render(render_program(core,groups,strict=True))!=read(core.clients/'strict.json')):
        raise ValueError('Off profile changed')
    results={'telegram':telegram_check(core),'slots':slots(core,matcher),
             'search_services':search_check(core,groups,matcher),
             'controls':replay(core.clients,core.groups,core.base,matcher),
             'extensions':test_services(core,matcher,groups),'profiles':{}}
    # Also exercise every restored slot together without changing the base.
    together=activate(indexed(core.base,core.groups),{s['id']:s['choices'][-1] for s in SLOTS})
    for s in results['slots']:
        assert_pair(matcher,together,s['sample'],s['choices'][-1],s['id'])
    results['coexisting_slots']=len(results['slots'])
    region_choices={k:'default' for k in set(REGIONS.values())}
    mixed=render_program(core,groups,region_choices,slots=dict.fromkeys(REGIONS,'hy2'))
    for s in results['slots']:
        if s['id'] in REGIONS:
            assert_pair(matcher,mixed,s['sample'],'hy2',s['id'])
    results['specific_before_region']=len(REGIONS)
    for label,p in profiles(core,groups):
        extended=label not in ('baseline','strict')
        if label=='balanced-cn':
            from routing_rules.security.ad_guards import BILI_ROLES, guards, pack_guards, regions
            guard_slots=pack_guards(regions())
            for h in BILI_ROLES:
                assert_pair(matcher,p,{'host':h},'reject')
            for h in ('www.bilibili.com','api.bilibili.com','live.bilibili.com',
                      'pay.bilibili.com','passport.bilibili.com','video.cm.bilibili.com'):
                assert_pair(matcher,p,{'host':h},'direct')
            baseline=render_program(core,groups,{**simultaneous(groups),'phishing-active':'reject'})
            tested=0
            for guard in guards(groups):
                for kind,h in curated_rows(read(root/guard['files']['sing-box']['path'])):
                    if kind!='domain' or h not in guard_slots[guard['id'].removeprefix('ad-guard-')]:
                        raise ValueError('Unexpected guard matcher')
                    for dns in (True,False):
                        if matcher.evaluate(p,host=h,dns=dns)!=matcher.evaluate(baseline,host=h,dns=dns):
                            raise ValueError('Ad exception changed existing selection for '+h)
                    tested+=1
            results['ad_guard_replay']={'positive_pairs':tested,'negative_pairs':len(BILI_ROLES)}
            # Verify each independently selectable variant, not only the
            # combined preset. Exact guard hits must preserve the winner.
            from routing_rules.security.ad_guards import AD_PROFILES, ad_suffixes
            witnesses={'cms.iproyal.com','cdn-apid.iproyal.com','images.test.iproyal.com'}
            for name in ad_suffixes():
                witnesses.update((name,'sample.business.'+name))
            for key in sorted(AD_PROFILES):
                selected=render_program(core,groups,{**simultaneous(groups),'phishing-active':'reject',key:'reject'})
                for h in sorted(witnesses):
                    for dns in (True,False):
                        if matcher.evaluate(selected,host=h,dns=dns)!=matcher.evaluate(baseline,host=h,dns=dns):
                            raise ValueError('Advertising suffix changed routing or DNS '+key+' '+h)
                for guard in guards(groups):
                    for kind,h in curated_rows(read(root/guard['files']['sing-box']['path'])):
                        for dns in (True,False):
                            if matcher.evaluate(selected,host=h,dns=dns)!=matcher.evaluate(baseline,host=h,dns=dns):
                                raise ValueError('Single-profile guard changed '+key+' '+h)
            results['ad_guard_replay']['independent_profiles']=sorted(AD_PROFILES)
            results['ad_guard_replay']['suffix_witnesses']=len(witnesses)
            # Re-render after reversing the input. Reloads, UI ordering and the
            # order of JSON keys must never decide which filter wins.
            controls={s['id']:'reject' for s in p['optional_slots'] if s['id'].startswith('PfOpt')}
            if not controls:
                raise ValueError('Missing explicit software controls')
            controls['ads-cn-extra']='reject'
            picks=dict.fromkeys(('global-pro','threat-mini','cn-app-lite','phishing-active'),'reject')
            first=render_program(core,groups,picks,slots=controls)
            again=render_program(core,groups,dict(reversed(picks.items())),slots=dict(reversed(controls.items())))
            if first['order']!=again['order']:
                raise ValueError('Filter priority depends on selection order')
            dns_check(first,render(first),matcher)
            results['ad_guard_replay']['filter_order']=[
                r['id'] for r in first['order'] if r.get('dns')=='reject']
        n=0
        if extended:
            for k in simultaneous(groups):
                group=groups[k]
                q={'ip' if group['part']=='ranges' else 'host':group['probe']}
                key,_=assert_pair(matcher,p,q,group['choices'][0])
                if not any(x['id']==key for x in group['shards']):
                    raise ValueError(f'Concurrent selector shadowed {k} by {key}')
                n+=1
        results['profiles'][label]={'coexist':n,'route_dns':dns_check(p,render(p),matcher),
                                    'transport':transport(matcher,p,groups,extended)}
    return results
