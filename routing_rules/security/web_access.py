"""Reviewed, anonymous homepage facts. No browsing, DNS or IP classification in CI."""
from datetime import date
from functools import cache
import json
import re
from urllib.parse import urlsplit

from routing_rules.core.sources import ROOT

HOST = re.compile(r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{1,62}')
# A positive application match beats a broad *advertising* suffix only for
# these five endpoints. Any expansion requires review in code and data.
PRE_AD = {s+'.40017.cn' for s in ('file','js','pic3','pic4','pic5')}
ROLES = {'entry','style','script','preload','image','icon','link'}


def parse(data):
    if data['schema'] != 1:
        raise ValueError('Unknown website evidence format')
    date.fromisoformat(data['observed_on'])
    by_host = {}
    for row in data['records']:
        h, mode, roles = row['host'],row['mode'],row['roles']
        src = urlsplit(row['source'])
        if (not HOST.fullmatch(h) or len(h)>253 or h.endswith('-') or h in by_host
                or mode not in ('protect','service','asset')
                or not row['purpose'].strip() or not src.hostname
                or not HOST.fullmatch(src.hostname) or row['source'] != f'https://{src.hostname}/'
                or not roles or roles.keys()-ROLES or ('entry' in roles and src.hostname!=h)
                or any(type(n)!=int or not 1<=n<=10000 for n in roles.values())
                or (mode=='asset' and (src.hostname!='www.ly.com' or
                    not roles.keys() & {'script','style','image'}))):
            raise ValueError('Invalid web evidence: '+h)
        by_host[h] = mode
    if {h for h,v in by_host.items() if v=='asset'} != PRE_AD:
        raise ValueError('Review changes to high priority web exceptions')
    return by_host


@cache
def records():
    return parse(json.loads((ROOT/'policies/cn-web.json').read_bytes()))


def services():
    return sorted(h for h,v in records().items() if v=='service')


@cache
def ad_hosts():
    return frozenset(h for h,v in records().items() if v!='asset')


def covers(suffix, hosts):
    return any(h==suffix or h.endswith('.'+suffix) for h in hosts)


def check_blockers(group, entries, hosts):
    """Prevent broader automatic exemptions when a blocker moves up one level."""
    ancestors = {'.'.join(h.split('.')[i:]) for h in hosts for i in range(h.count('.')+1)}
    for kind, value in entries:
        if (kind=='domain_suffix' and value in ancestors) or (kind=='domain' and value in hosts):
            raise ValueError(f'{group} conflicts with a reviewed web host at {value}. Review before release.')


def ad_candidates(rows):
    """Normalize candidate predicates. Never publish without checking the selected set."""
    from routing_rules.security.ad_guards import BILI_ROLES, regions, suffix_match
    hosts = ad_hosts().union(*regions().values())
    # An upstream suffix for a reviewed Bilibili host must not block its
    # children. A broader ancestor still requires a separate review.
    return {('domain' if k=='domain_suffix' and h in BILI_ROLES else k,h)
            for k,h in rows if (k!='domain' or h not in hosts)
            and not (k in ('domain','domain_suffix') and suffix_match(h))}


def filter_ads(rows, group):
    # Never drop a parent to resolve a conflict. Any selected suffix that
    # blocks a reviewed host still stops the release, even after admission.
    from routing_rules.security.ad_guards import BILI_ROLES, ad_suffixes, regions
    if group not in ('ads','ads-cn-extra'):
        raise ValueError('Unexpected advertising target '+group)
    hosts = ad_hosts().union(*regions().values())
    result = ad_candidates(rows)
    check_blockers(group,result,hosts | ad_suffixes())
    check_blockers(group,(row for row in result if row[0]=='domain_suffix'),BILI_ROLES)
    return result
