"""Independent zero-collision gate on the published format, separate from generation."""
import ipaddress
from pathlib import Path

from routing_rules.core.advertising import parents
from routing_rules.extensions.catalog import game_keys
from routing_rules.extensions.policy import render_program
from routing_rules.extensions.testing import DC_WITNESSES, matcher_for, profiles
from routing_rules.clients.feeds import read, curated_rows, digest
from routing_rules.policy.protected_services import wechat
from routing_rules.policy.replay import wechat_cases
from routing_rules.policy.scenarios import NETWORK

# The actual operator's DNS upstream must not be broken by a downloaded blocklist.
PINNED_DNS = ('1.1.1.1','8.8.8.8','9.9.9.9')
PINNED_SNI = ('cloudflare-dns.com','dns.google','dns.quad9.net')
ESSENTIAL = {'long.weixin.qq.com','dns.weixin.qq.com','mp.weixin.qq.com','weixin.qq.com',
             'servicewechat.com','wx.qq.com','pay.weixin.qq.com','stun.weixin.qq.com',
             'mmbiz.qpic.cn','mmsns.qpic.cn','voip.weixin.qq.com','tenpay.com',
             'steamcommunity.com','login.steampowered.com','api.steampowered.com',
             'store.steampowered.com','steampowered.com','xboxlive.com','xboxlive.cn',
             'game.qq.com','gameace.qq.com','ace.qq.com','wechat.com','game.163.com',
             'mihoyo.com','hoyoverse.com','dl.playstation.net','account.battle.net',
             'discord.media','discord.gg','telegram.org','signal.org','line.me','whatsapp.com'}


def protected_sets(core,inputs,groups):
    names=ESSENTIAL | set(PINNED_SNI)
    addresses=set(IP for IP in (*PINNED_DNS,*DC_WITNESSES))
    for kind,v in wechat():
        if kind.startswith('ipv'):
            addresses.add(v.split('/')[0])
        else:
            names.add(v)
    for key in ('dns-public-cn','dns-public-world','rtc-cn'):
        item=NETWORK['policies'][key]
        names.update(item.get('host',[]))
        addresses.update(i.split('/')[0] for i in item.get('ip',[]))
    for key in game_keys(core,inputs):
        names.update(v for kind,v in core.rows(key) if kind in ('domain','domain_suffix') and '.' in v)
    for s in groups.values():
        if s['family'] in ('games','messaging') and s['part']=='names':
            names.add(s['probe'])
    return names,[ipaddress.ip_address(v) for v in addresses]


def raw_collisions(rows,roots,ancestors,addresses):
    hits=set()
    for kind,value in rows:
        if kind.startswith('ipv'):
            net=ipaddress.ip_network(value)
            if any(ip in net for ip in addresses):
                hits.add(value)
        elif kind in ('domain','domain_suffix'):
            if ((kind=='domain_suffix' and value in ancestors)
                    or any(h in roots for h in parents(value))):
                hits.add(value)
        else:
            raise ValueError('Unreviewed blocker expression')
    return hits


def audit(core,out):
    root=out/'direct'
    groups=read(root/'packs.json')['groups']
    names,addresses=protected_sets(core,out/'source/inputs',groups)
    stems={s for host in names for s in parents(host)}
    filters=0
    records=0
    for k,g in groups.items():
        if g['policy']!='reject':
            continue
        filters+=1
        for shard in g['shards']:
            ref=shard['files']['sing-box']
            if digest(root/ref['path'])!=ref['sha256']:
                raise ValueError('Changed source '+k)
            rows=curated_rows(read(root/ref['path']))
            # Independent check of the generated data, not the ingest counters.
            # Only these source-specific pairs are on hold, never a whole
            # shared domain suffix across other security packs.
            if ((k=='badware-hoster' and ('domain_suffix','126.com') in rows)
                    or (k=='phishing-active' and any(
                        kind!='domain' or h=='store.steamchina.queniuam.com'
                        for kind,h in rows))):
                raise ValueError('Shared service review mismatch: '+k)
            hits=raw_collisions(rows,names,stems,addresses)
            if hits:
                raise ValueError('Blocklist hits a protected game, DC, WeChat or resolver: '+k+' '+str(sorted(hits)[:4]))
            records+=len(rows)
    from routing_rules.extensions.inputs import LOCK
    if filters!=len(LOCK['blocklists'])+1:
        raise ValueError('Unexpected protection matrix')
    cases=list(wechat_cases())
    if len({k for k,_,_ in cases})!=7:
        raise ValueError('Incomplete WeChat case families')
    m=matcher_for(core,root,groups)
    runs={}
    for label,p in profiles(core,groups):
        for _,v,kind in cases:
            q={'host':v} if kind=='domain' else {'ip':v}
            for udp,port,proto in [(True,3478,'stun'),(False,443,'')]:
                if m.evaluate(p,udp=udp,port=port,protocol=proto,**q)!=('PfWechat','direct'):
                    raise ValueError('Protected service route changed: '+label+' '+v)
            if kind=='domain' and m.evaluate(p,dns=True,**q)!=('PfWechat','adg'):
                raise ValueError('Protected service DNS changed: '+label+' '+v)
        runs[label]=len(cases)
    return {'chains':7,'profiles':runs,'filter_packs':filters,'checked_atoms':records,
            'protected_names':len(names),'protected_addresses':len(addresses),
            'raw_collisions':0,'adg_bytes':0}
