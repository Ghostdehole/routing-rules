"""Compare sanitized alerts with a pinned, offline extension snapshot."""
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
import json
import re
import stat

from routing_rules.core.advertising import parents
from routing_rules.security.ad_guards import AD_PROFILES, REGIONS, TAG_PREFIX, guards, valid
from routing_rules.security.web_access import records

GUARD_PATHS = frozenset('sing-box/'+TAG_PREFIX+r+'.json' for r in REGIONS)


def local_bytes(path, limit):
    """Refuse UNC paths, directory links, and leaf links before reading."""
    if str(path).startswith(('\\\\','//')):
        raise ValueError('Expected local files')
    full = path.absolute()
    if '..' in full.parts:
        raise ValueError('Use an unambiguous local path')
    for obj in (*reversed(full.parents),full):
        st = obj.lstat()
        if stat.S_ISLNK(st.st_mode) or getattr(st,'st_file_attributes',0)&0x400:
            raise ValueError('Linked folders are not supported')
    if not stat.S_ISREG(st.st_mode) or st.st_size > limit:
        raise ValueError('Expected a bounded local file')
    with full.open('rb') as stream:
        data = stream.read(limit+1)
    if len(data)!=st.st_size:
        raise ValueError('File changed while reading')
    return data


def verified_data(location, ref):
    path = ref['path']
    if (not isinstance(path,str) or
            (path not in GUARD_PATHS and
             (path.startswith('sing-box/'+TAG_PREFIX) or
              not re.fullmatch(r'sing-box/[a-z][a-z0-9-]{1,68}-[0-9]{3}\.json',path)))
            or type(ref['bytes']) is not int or not 0 < ref['bytes'] <= 3*1024*1024):
        raise ValueError('Unexpected filter file')
    raw = local_bytes(location/path,ref['bytes'])
    if len(raw)!=ref['bytes'] or sha256(raw).hexdigest()!=ref['sha256']:
        raise ValueError('Invalid filter digest')
    data = json.loads(raw)
    if (not isinstance(data,dict) or set(data)!={'rules','version'} or data['version']!=3 or
            not isinstance(data['rules'],list) or not data['rules']):
        raise ValueError('Unexpected filter document')
    if path in GUARD_PATHS:
        rule=data['rules'][0]
        if (len(data['rules'])!=1 or not isinstance(rule,dict) or set(rule)!={'domain'}
                or not isinstance(rule['domain'],list) or not rule['domain']
                or not all(map(valid,rule['domain']))
                or rule['domain']!=sorted(set(rule['domain']))):
            raise ValueError('Expected exact advertising exceptions')
    return data['rules']


def find_hits(folder, group, names, suffixes):
    """Index only the supplied alerts. A literal must never match its children."""
    hits = set()
    for part in group['shards']:
        n = 0
        for rule in verified_data(folder,part['files']['sing-box']):
            if not isinstance(rule,dict) or len(rule)!=1:
                raise ValueError('Compound conditions cannot be matched offline')
            (kind,values), = rule.items()
            if (kind not in {'domain','domain_suffix'} or not isinstance(values,list)
                    or not all(isinstance(v,str) for v in values)):
                raise ValueError('Unsupported matching scope')
            n += len(values)
            if kind=='domain':
                hits.update(names.intersection(values))
            else:
                for v in values:
                    if v in suffixes:
                        hits.update(suffixes[v])
        if n!=part['count']:
            raise ValueError('Filter count mismatch')
    return hits


def compare(report, folder, expected_digest, now=None):
    # No client software, RPC or network access. Only the static index and
    # referenced domain JSON shards are needed. Never download during a review.
    from routing_rules.extensions import validity
    from routing_rules.extensions.release import validate_index
    if not re.fullmatch('[a-f0-9]{64}',expected_digest):
        raise ValueError('Provide the trusted SHA-256 of the pinned index')
    raw = local_bytes(folder/'index.json',2*1024*1024)
    if sha256(raw).hexdigest()!=expected_digest:
        raise ValueError('Unexpected index digest')
    index=json.loads(raw)
    validate_index(index)
    groups = index['groups']
    instant = now or datetime.now(timezone.utc)
    selected = {k:'reject' for k,g in groups.items() if g['family']=='filter' and g['part']=='names'}
    live, warnings = validity.active(groups,selected,instant)
    names = {row['host'] for row in report['hosts']}
    suffixes = defaultdict(set)
    for name in names:
        for p in parents(name):
            suffixes[p].add(name)
    overlaps = defaultdict(list)
    exceptions=find_hits(folder,{'shards':guards(groups)},names,suffixes)
    for key in sorted(selected):
        for name in find_hits(folder,groups[key],names,suffixes):
            if key in AD_PROFILES and name in exceptions:
                continue
            overlaps[name].append(key)
    results = []
    for row in report['hosts']:
        h=row['host']
        results.append({**row, 'candidate_filters':[k for k in overlaps[h] if k in live],
                        'stale_filters':[k for k in overlaps[h] if k not in live],
                        'reviewed_web_host':records().get(h)})
    return {**report,'hosts':results,'offline':{'edition':index['tag'],
        'index_sha256':expected_digest, 'checked_utc':validity.iso(instant),
        'domain_filters':len(selected),'skipped_ip_filters':sorted(
            k for k,g in groups.items() if g['family']=='filter' and g['part']=='ranges'),
        'time_warnings':warnings,'represents_router_state':False}}
