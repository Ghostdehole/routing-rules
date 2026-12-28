"""Exact and explicitly approved suffix exceptions, scoped to advertising only."""
from datetime import date
from functools import cache
import json
import re
from urllib.parse import urlsplit

from routing_rules.core.sources import ROOT

REGIONS = ('cn','world')
# Count accepted by the installed router updater for each action-free shard.
GUARD_LIMIT = 2048
AD_PROFILES = frozenset(('balanced-combined','global-pro','global-pro-plus','cn-app-lite'))
TAG_PREFIX = 'ad-guard-'
LABEL = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?')
RESERVED = {'com.cn','org.cn','edu.cn','gov.cn','github.io','pages.dev','cloudfront.net',
            'amazonaws.com','cloudflare.com','use-application-dns.net','dns.google',
            'cloudflare-dns.com','dns.alidns.com','dns.quad9.net','one.one.one.one'}
BILI_ROLES = {'cm.bilibili.com':'promotion-click','dataflow.biliapi.com':'telemetry',
              'apm-misaka.biliapi.net':'network-telemetry'}

# Pin each approval to its vendor's published scope. A wildcard is documentation
# evidence only. Only the bare suffix (with DNS label boundaries) is compiled.
MEETING = 'https://meeting.tencent.com/support/topic/1929/'
APPLE = 'https://support.apple.com/en-us/101555'
DELIVERY = 'https://learn.microsoft.com/en-us/windows/deployment/update/waas-delivery-optimization-setup'
APPROVED_SUFFIXES = {
    'iproyal.com': ('world','https://iproyal.com/blog/curl-download-file/','cms.iproyal.com'),
    **{name:('cn',MEETING,'*.'+name) for name in
       ('sso.meeting.qq.com','id.meeting.qq.com','sso.tencentmeeting.cn','id.tencentmeeting.cn')},
    'sso.voovmeeting.com': ('world',MEETING,'*.sso.voovmeeting.com'),
    'push.apple.com': ('world',APPLE,'*.push.apple.com'),
    'appattest.apple.com': ('world',APPLE,'*.appattest.apple.com'),
    'dl.delivery.mp.microsoft.com': ('world',DELIVERY,'*.dl.delivery.mp.microsoft.com'),
}


def valid(h):
    return (isinstance(h,str) and 3<=len(h)<=253 and '.' in h and h not in RESERVED
            and h.rsplit('.',1)[1].isalpha() and len(h.rsplit('.',1)[1])>1
            and all(LABEL.fullmatch(s) for s in h.split('.')))


def validate_suffixes(doc):
    """A separate approval boundary; an ordinary exact host is never promoted."""
    if (set(doc)!={'schema','scope','reviewed_on','domain_suffix'} or doc['schema']!=1
            or doc['scope']!='advertising-only-before-threat-union'):
        raise ValueError('Invalid suffix scope')
    date.fromisoformat(doc['reviewed_on'])
    seen=set()
    for entry in doc['domain_suffix']:
        name=entry.get('name')
        if (set(entry)!={'name','region','source','witness','purpose'} or not valid(name)
                or name in seen or (entry['region'],entry['source'],entry['witness'])!=APPROVED_SUFFIXES.get(name)
                or not isinstance(entry['purpose'],str) or not entry['purpose'].strip()
                or any(name.endswith('.'+s) or s.endswith('.'+name) for s in seen)):
            raise ValueError('Unapproved advertising suffix')
        seen.add(name)
    if seen!=set(APPROVED_SUFFIXES):
        raise ValueError('Missing reviewed advertising suffix')
    return frozenset(seen)


@cache
def ad_suffixes():
    return validate_suffixes(json.loads((ROOT/'policies/ad-suffixes.json').read_bytes()))


def suffix_match(host):
    """Same label boundary as sing-box domain_suffix, including the apex."""
    name=host.lower().removesuffix('.')
    return name in ad_suffixes() or name.endswith(suffix_tails())


@cache
def suffix_tails():
    return tuple('.'+name for name in sorted(ad_suffixes()))


def ad_source(group):
    # Only raw advertising inputs. The combined pack already contains TIF.
    return group in ('global-pro','global-pro-plus','cn-app-lite','popup') or group.startswith('native-')


def validate(doc):
    if (set(doc)!={'schema','scope','reviewed_on',*REGIONS} or doc['schema']!=1
            or doc['scope']!='exact-ad-exceptions-only'):
        raise ValueError('Invalid ad guard scope')
    date.fromisoformat(doc['reviewed_on'])
    groups,seen={},set()
    for region in REGIONS:
        groups[region]=set()
        for topic,hosts in doc[region].items():
            if not LABEL.fullmatch(topic) or not isinstance(hosts,list) or not 1<=len(hosts)<=128:
                raise ValueError('Invalid ad guard topic')
            for name in hosts:
                if not valid(name) or name in seen or name in BILI_ROLES:
                    raise ValueError('Unsafe or duplicate ad guard host: '+str(name))
                seen.add(name)
                groups[region].add(name)
        if not 100<=len(groups[region])<=GUARD_LIMIT:
            raise ValueError('Review ad guard size')
    if not {'www.bilibili.com','pay.weixin.qq.com'}<=groups['cn'] or not {
            'iproyal.com','www.iproyal.com','github.com'}<=groups['world']:
        raise ValueError('Missing critical guard')
    return {k:frozenset(v) for k,v in groups.items()}


@cache
def regions():
    from routing_rules.security.guard_evidence import inventory
    hosts=inventory()
    return {k:frozenset(h for h,e in hosts.items() if e['region']==k) for k in REGIONS}


def pack_guards(groups):
    """Keep the two installed, action-free exclusion files within their individual limits.

    Prefer original locations. When one fills, move only its excess to free space in
    the other, before subtracting TIF. Never use the resulting slot as a route or DNS hint.
    """
    if set(groups) != set(REGIONS):
        raise ValueError('Missing ad guard region')
    slots = {k:set(groups[k]) for k in REGIONS}
    if slots['cn'] & slots['world']:
        raise ValueError('Duplicate ad guard host')
    if sum(map(len, slots.values())) > GUARD_LIMIT * len(REGIONS):
        raise ValueError('Ad guard capacity exceeded')
    for key,other in (('cn','world'), ('world','cn')):
        if len(slots[key]) > GUARD_LIMIT:
            overflow = sorted(slots[key])[GUARD_LIMIT:]
            slots[key].difference_update(overflow)
            slots[other].update(overflow)
    return slots


def bili_rows(doc=None):
    if doc is None:
        doc=json.loads((ROOT/'policies/bilibili-ads.json').read_bytes())
    date.fromisoformat(doc['reviewed_on'])
    if (doc['schema']!=1 or len(doc['hosts'])!=len(BILI_ROLES)
            or {g['host']:g['role'] for g in doc['hosts']}!=BILI_ROLES
            or not set(doc['mixed_use'])<=regions()['cn']):
        raise ValueError('Bilibili domain scopes must be reviewed')
    for row in doc['hosts']:
        refs=row['references']
        authorities=set()
        for label,url in refs:
            u=urlsplit(url)
            if (not LABEL.fullmatch(label) or u.scheme!='https' or not valid(u.hostname)
                    or u.username or u.password or u.query or u.fragment):
                raise ValueError('Invalid Bilibili reference')
            authorities.add(u.hostname)
        if len(authorities)<2 or len({k for k,_ in refs})!=len(refs):
            raise ValueError('Insufficient Bilibili attribution')
    return {('domain',h) for h in BILI_ROLES}


def eligible(threat_rows,existing):
    """Never override even an ancestor TIF match inside the combined profile."""
    suffixes,exact=set(),set()
    for k,v in threat_rows:
        if k=='domain_suffix':
            suffixes.add(v)
        elif k=='domain':
            exact.add(v)
        else:
            raise ValueError('Unexpected threat type')
    def safe(h):
        return h not in exact and all('.'.join(h.split('.')[i:]) not in suffixes for i in range(h.count('.')+1))
    return {k:{h for h in names if safe(h)} for k,names in existing.items()}


def guards(groups):
    return groups.get('balanced-combined',{}).get('ad_guards',[])


def require_guards(groups):
    """Validate the two ordered, action-free side predicates before consumption."""
    exceptions=guards(groups)
    if (groups.get('balanced-combined',{}).get('ad_guard_for')!=sorted(AD_PROFILES)
            or any(k!='balanced-combined' and ('ad_guards' in g or 'ad_guard_for' in g)
                   for k,g in groups.items())):
        raise ValueError('Unexpected ad guard scope')
    if (not isinstance(exceptions,list) or len(exceptions)!=len(REGIONS)
            or any(not isinstance(a,dict) for a in exceptions)
            or [a.get('id') for a in exceptions]!=[TAG_PREFIX+r for r in REGIONS]):
        raise ValueError('Missing or unordered exact advertising exceptions')
    seen=set()
    for a in exceptions:
        key=a['id']
        paths={'sing-box':'sing-box/'+key+'.json','srs':'sing-box/'+key+'.srs',
               'mrs':'mrs/'+key+'.domain.mrs'}
        if (set(a)!={'id','part','count','files'} or a['part']!='names'
                or type(a['count']) is not int or not 1<=a['count']<=GUARD_LIMIT
                or not isinstance(a['files'],dict) or a['files'].keys()!=paths.keys()):
            raise ValueError('Invalid ad guard metadata')
        for fmt,path in paths.items():
            ref=a['files'][fmt]
            if (not isinstance(ref,dict) or ref.get('path')!=path
                    or type(ref.get('bytes')) is not int or not 0<ref['bytes']<=3*1024*1024
                    or not isinstance(ref.get('sha256'),str)
                    or not re.fullmatch('[a-f0-9]{64}',ref['sha256'])
                    or (fmt,ref['sha256']) in seen):
                raise ValueError('Invalid ad guard file '+key)
            seen.add((fmt,ref['sha256']))
    return exceptions


def parts(groups):
    return [p for g in groups.values() for p in g['shards']]+guards(groups)
