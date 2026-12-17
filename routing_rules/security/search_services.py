"""Keep ordinary search and shared media usable without promoting ad landing pages."""
from datetime import date
from urllib.parse import urlsplit

from routing_rules.clients.feeds import read
from routing_rules.core.sources import ROOT
from routing_rules.security.ad_guards import BILI_ROLES, valid

POLICY = 'policies/search-services.json'
REQUIRED = {'baidu','so','sogou','shenma','toutiao','chinaso','quark','bing-cn',
            'bing-global','bilibili','wechat'}


def samples(doc=None):
    if doc is None:
        doc = read(ROOT/POLICY)
    date.fromisoformat(doc['reviewed_on'])
    observed=set(doc['observe_only'])
    if (doc['schema']!=1 or doc['scope']!='exact-ad-exceptions-and-regression'
            or len(observed)!=len(doc['observe_only']) or not all(map(valid,observed))):
        raise ValueError('Invalid search review')
    normal={}
    ids=set()
    for group in doc['services']:
        source=urlsplit(group['source'])
        key=group['id']
        direction=group['direction']
        if (key in ids or source.scheme!='https' or not source.hostname
                or source.hostname!=source.netloc or not group['hosts']
                or direction!=('proxy' if key=='bing-global' else 'direct')):
            raise ValueError('Invalid search-service group '+key)
        ids.add(key)
        for host in group['hosts']:
            if (not valid(host) or host in normal or host in BILI_ROLES or host in observed
                    or host=='hao.360.com' or host.count('.')<2):
                raise ValueError('Not a reviewed search endpoint: '+host)
            normal[host]=(key,direction)
    if ids!=REQUIRED:
        raise ValueError('Incomplete search matrix')
    return normal,observed


def evidence():
    normal,_=samples()
    for h,(key,direction) in normal.items():
        yield 'cn' if direction=='direct' else 'world',h,POLICY+'#'+key


def check(core,groups,matcher):
    from routing_rules.extensions.policy import render_program
    normal,observe=samples()
    result={}
    directions={'direct':'adg','proxy':'remote','reject':'reject'}
    for label,packages in (
        ('core',()),('balanced',('balanced-combined',)),
        ('separate',('global-pro','threat-mini','cn-app-lite')),
        ('strong',('global-pro-plus','threat-medium'))):
        program=render_program(core,groups,dict.fromkeys((*packages,'phishing-active'),'reject'),
                               slots={'ads-cn-extra':'reject'})
        cases={}
        for host in sorted(normal.keys() | observe | BILI_ROLES.keys()):
            winner,out=matcher.evaluate(program,host=host)
            dns_id,dns=matcher.evaluate(program,host=host,dns=True)
            if (winner!=dns_id or dns!=directions[out] or host in BILI_ROLES and out!='reject'
                    or host in normal and normal[host][1]!=out):
                raise ValueError(f'Search/media regression: {host} {label} {winner}/{out} {dns_id}/{dns}')
            cases[host]={'winner':winner,'outbound':out,'dns':dns}
        result[label]=cases
    return {'normal':len(normal),'ad_controls':len(BILI_ROLES),'observe_only':sorted(observe),
            'profiles':result}
