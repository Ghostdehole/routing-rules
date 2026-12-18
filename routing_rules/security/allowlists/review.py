"""Count source families only. Do not emit third party allow rules or change routing."""
from collections import Counter, defaultdict
from hashlib import sha256

from routing_rules.clients.feeds import compact, read, write, digest
from .inputs import ARCHIVE, HASH, REVISION, collect, sources

REPLAY = 'allowlist-evidence.json'
REPORT = 'allowlists.json'


def checked(s, r, frozen):
    state = r['status']
    rev = r['revision']
    if (s['id'] != r['id'] or s['family'] != r['family']
            or state not in ('unavailable','archive','reviewed','current','fallback','license-review')
            or (s['mode']=='archive') != (state=='archive')
            or (rev is None) != (state=='unavailable')
            or (rev is not None and not REVISION.fullmatch(rev))
            or (state in ('reviewed','archive','fallback') and rev!=s['reviewed'])):
        raise ValueError('Invalid source receipt: '+s['id'])
    if state in ('unavailable','license-review'):
        if r['files']:
            raise ValueError('Unapproved source data')
        return
    for spec,f in zip(s['files'],r['files'],strict=True):
        keys=f['keys']
        if (spec['path']!=f['path'] or not HASH.fullmatch(f['sha256'])
                or not keys or keys!=sorted(set(keys)) or not all(map(HASH.fullmatch,keys))
                or len(keys)*2<spec['names'] or len(keys)>max(30,spec['names']*3)
                or (rev==s['reviewed'] and
                    (f['sha256']!=spec['sha256'] or len(keys)!=spec['names']))
                or (state=='archive' and frozen[spec['sha256']]!=keys)):
            raise ValueError('Invalid file receipt: '+s['id'])
        yield spec,f


def independent(votes):
    """Count connected mirror families for one host, independent of input order.

    A publishes list X. B republishes X and publishes Y. For a host in both,
    X and Y provide just one signal. Other hosts in Y need not link A and B.
    An observe-only list never supplies a review vote.
    """
    groups=[]
    reviewed=set()
    for families,eligible in votes:
        joined=set(families)
        reviewed.update(eligible)
        for group in groups[:]:
            if not joined.isdisjoint(group):
                joined.update(group)
                groups.remove(group)
        groups.append(joined)
    return (sorted(min(group & reviewed) for group in groups if group & reviewed),
            sorted(min(group) for group in groups if group.isdisjoint(reviewed)))


def compare(records, review, registry=None):
    registry = sources() if registry is None else registry
    frozen=read(ARCHIVE)
    known=review['evidence']
    pending={r['host']:r['threat_mini'] for r in review['unverified']}
    excluded=set(review['excluded_by_threat_mini'])
    risks=defaultdict(list)
    for profile,hosts in sorted(review.get('security_overlap',{}).items()):
        for host in hosts:
            risks[host].append(profile)
    # Only names which the local ad review already discloses can be shown.
    local={sha256(h.encode('ascii')).hexdigest():h for h in set(known) | set(pending)}
    all_keys=set()
    seen=defaultdict(set)
    reviews=defaultdict(set)
    observations=defaultdict(set)
    attribution=[]
    origins=[]
    files=0
    for s,r in zip(registry,records,strict=True):
        detail=[]
        for spec,f in checked(s,r,frozen):
            keys=f['keys']
            files+=1
            # Collapse both exact mirrors and reordered mirrors with different headers.
            normalized=sha256(''.join(keys).encode('ascii')).hexdigest()
            seen[normalized].add(s['family'])
            if spec['purpose']=='review':
                reviews[normalized].add(s['family'])
            all_keys.update(keys)
            hits=[local[k] for k in keys if k in local]
            for host in hits:
                observations[host].add(normalized)
            detail.append({'path':spec['path'],'purpose':spec['purpose'],'sha256':f['sha256'],
                           'exact_names':len(keys),'local_hits':len(hits),
                           **{k:f[k] for k in ('unsupported','duplicates','invalid') if k in f}})
            attribution.append((detail[-1],normalized))
        origins.append({'id':s['id'],'origin':'https://'+s['host']+'.com/'+s['project'],
                        'family':s['family'],'revision':r['revision'],'status':r['status'],
                        'license':s['license'],'license_sha256':s['license_sha256'],'files':detail})
    for detail,key in attribution:
        detail['family']=min(reviews[key] or seen[key])
    hits={}
    for h in sorted(observations):
        reason=('threat' if h in risks or h in excluded or pending.get(h) else
                'reviewed' if h in known else 'unverified')
        families,observe=independent((seen[k],reviews[k]) for k in observations[h])
        hits[h]={'status':reason,'review':families,'observe_only':observe}
    counts=Counter(r['status'] for r in records)
    tally={'projects':len(registry),'status':dict(counts),'files':files,
           'distinct_lists':len(seen),'families':len({f['family'] for f,_ in attribution}),
           'exact_names':len(all_keys),'matched':len(hits),
           'guarded_matches':sum(v['status']=='reviewed' for v in hits.values()),
           'pro_leads':sum(h in pending for h in hits),
           'multi_family_leads':sum(v['status']=='unverified' and len(v['review'])>=2 for v in hits.values()),
           'threat_overlaps':sum(v['status']=='threat' for v in hits.values()),
           'automatic_promotions':0}
    return {'schema':1,'scope':'Exact evidence only. Never overrides a route, DNS, TIF or phishing decision.',
            'security_overlap':{h:risks[h] for h in sorted(hits) if h in risks},
            'summary':tally,'sources':origins,'matches':hits}


def render(out,records):
    return compare(records,read(out/'direct/ad-review.json'))


def summary(data):
    fingerprint=sha256((compact(data)+'\n').encode()).hexdigest()
    return {**data['summary'],'report':REPORT,'sha256':fingerprint}


def export(out,cache,refresh,offline):
    records=collect(cache,refresh,offline)
    data=render(out,records)
    write(out/REPLAY,compact(records)+'\n')
    write(out/'direct'/REPORT,compact(data)+'\n')
    print('Public allowlist evidence',compact(data['summary']))
    return summary(data)


def verify(out,index):
    data=render(out,read(out/REPLAY))
    result=summary(data)
    if (result!=index['public_allowlists'] or digest(out/'direct'/REPORT)!=result['sha256']
            or read(out/'direct/coverage.json')['public_allowlists']!=result):
        raise ValueError('Public evidence report mismatch')
    print('Public allowlist evidence replayed',compact(data['summary']))
