"""Use upstream time for expiring threat data. Rebuilding a revision never renews it."""
from datetime import datetime, timedelta, timezone
import re

from routing_rules.extensions.catalog import COMBINED
from routing_rules.extensions.inputs import LOCK

LIMITS={'threat-mini':72,'threat-medium':72,'gateway-threat-ipv4':48,'phishing-active':48}
IP_PACK='gateway-threat-ipv4'


def utc(text):
    return datetime.strptime(text,'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)


def iso(t):
    return t.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def header(source):
    # English month names in source files must also work under non-English locales.
    months='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    found=re.findall(r'^! Last modified: (\d{1,2}) ([A-Z][a-z]{2}) (\d{4}) (\d{2}):(\d{2}) UTC\s*$',
                     source,re.M)
    if len(found)!=1 or len(re.findall(r'^! Expires: 8 hours\s*$',source,re.M))!=1:
        raise ValueError('Review changed threat timestamps')
    d,m,y,h,minute=found[0]
    return iso(datetime(int(y),months.index(m)+1,int(d),int(h),int(minute),tzinfo=timezone.utc))


def lifetime(key,stamp):
    origin='threat-mini' if key==COMBINED else key
    start=utc(stamp)
    return {'source_utc':iso(start),'refresh_utc':iso(start+timedelta(hours=8)),
            'expires_utc':iso(start+timedelta(hours=LIMITS[origin])),
            'timestamp_basis':'last_file_commit' if key in (IP_PACK,'phishing-active') else 'upstream_last_modified',
            'on_expiry':['global-pro','cn-app-lite'] if key==COMBINED else []}


def windows(receipt):
    policy={}
    for s in LOCK['blocklists']:
        k=s['id']
        if k in LIMITS:
            policy[k]=lifetime(k,receipt['files'][s['origin']+'/'+s['file']]['modified_utc'])
    policy[COMBINED]=lifetime(COMBINED,policy['threat-mini']['source_utc'])
    return policy


def validate(groups):
    for k,g in groups.items():
        if k in LIMITS or k==COMBINED:
            meta=g['validity']
            if meta!=lifetime(k,meta['source_utc']):
                raise ValueError('Unexpected expiry policy '+k)
        elif 'validity' in g:
            raise ValueError('Unknown expiry policy '+k)
    if groups[COMBINED]['validity']!=lifetime(COMBINED,groups['threat-mini']['validity']['source_utc']):
        raise ValueError('Combined pack cannot outlive its threat data')


def active(groups,selection,now=None):
    """Only the affected pack is skipped. A combined list can be split back out."""
    instant=now if now is not None else datetime.now(timezone.utc)
    result=dict(selection)
    warnings={}
    for k in selection:
        if 'validity' not in groups[k]:
            continue
        spec=groups[k]['validity']
        if instant>=utc(spec['expires_utc']) or instant<utc(spec['source_utc'])-timedelta(minutes=10):
            warnings[k]='expired' if instant>=utc(spec['expires_utc']) else 'clock_before_source'
            result.pop(k)
            for fallback in spec['on_expiry']:
                result[fallback]='reject'
        elif instant>=utc(spec['refresh_utc']):
            warnings[k]='refresh_due'
    return result,warnings
