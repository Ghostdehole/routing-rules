"""Daily offline PRO conflict review. A clash is a lead, never evidence by itself."""
from collections import defaultdict
from hashlib import sha256

from routing_rules.clients.feeds import read, write, compact, digest, curated_rows
from routing_rules.core.advertising import parents
from routing_rules.security.guard_evidence import inventory, exact_host
from routing_rules.security.ad_guards import guards, AD_PROFILES, ad_suffixes


def predicates(rows):
    exact,suffix=set(),set()
    for k,v in rows:
        if k=='domain': exact.add(v.lower())
        elif k=='domain_suffix': suffix.add(v.lower())
        else: raise ValueError('Only hostname matchers in PRO review')
    def matches(host):
        host=host.lower()
        if host in exact:
            return ('domain',host)
        for candidate in parents(host):
            if candidate in suffix:
                return ('domain_suffix',candidate)
        return None
    return matches


def entries(root,group):
    for p in group['shards']:
        yield from curated_rows(read(root/p['files']['sing-box']['path']))


def compare(core,root,groups):
    deployed={h for a in guards(groups) for _,h in curated_rows(read(root/a['files']['sing-box']['path']))}
    known=inventory()
    threat=predicates(entries(root,groups['threat-mini']))
    if deployed!={h for h in known if not threat(h)}:
        raise ValueError('Guard inventory and threat separation disagree')
    collisions={}
    pro=None
    for key in sorted(AD_PROFILES):
        match=predicates(entries(root,groups[key]))
        if key=='global-pro': pro=match
        collisions[key]={h:m for h in sorted(deployed) if (m:=match(h))}
    # Cross-check each actual service group. Personal opt-in denies, GEO
    # suffixes and broad third-party catalogues are never auto-approved.
    hits=defaultdict(set)
    checked=0
    for g in core.groups:
        if g['program']!='routing' or g['outbound']=='reject' or g['id'].startswith('PfOpt'):
            continue
        data=read(core.clients/g['files']['sing-box'])
        for row in data['rules']:
            for field in ('domain','domain_suffix'):
                for h in row.get(field,[]):
                    checked+=1
                    h=h.lower()
                    if h not in known and exact_host(h) and pro(h):
                        hits[h].add(g['id'])
    if checked<100000:
        raise ValueError('Insufficient service data for PRO review')
    review=[{'host':h,'pro':pro(h),'groups':sorted(hits[h]),'threat_mini':bool(threat(h))}
            for h in sorted(hits)]
    if len(review)>50000:
        raise ValueError('Sudden PRO collision growth, manual review required')
    # A lead can be covered by a stronger, independently selectable package.
    # Expose that fact without changing the semantics of the Mini-only preset.
    security={}
    for profile in ('threat-mini','threat-medium','phishing-active'):
        check=threat if profile=='threat-mini' else predicates(entries(root,groups[profile]))
        security[profile]=sorted(h for h in known.keys() | hits.keys() if check(h))
    if set(security['threat-mini']) & deployed:
        raise ValueError('TIF Mini exception leaked into advertising guards')
    data={'schema':1,'checked_service_terms':checked,'evidence':known,
          'security_overlap':security,
          'ad_only_domain_suffix':sorted(ad_suffixes()),
          'excluded_before_threat_union':{k:g['stats']['ad_suffix_excluded']
              for k,g in groups.items() if g.get('stats',{}).get('ad_suffix_excluded')},
          'guarded':len(deployed),'excluded_by_threat_mini':sorted(set(known)-deployed),
          'corrected':collisions,'unverified':review,
          'scope':'Host overlaps are leads. Never automatically allow a site from the review queue.'}
    return data


def summary(data):
    return {'hosts':data['guarded'],'checked_service_terms':data['checked_service_terms'],
            'corrected':{k:sorted(v) for k,v in data['corrected'].items()},
            'unverified':len(data['unverified']),'report':'ad-review.json',
            'sha256':sha256((compact(data)+'\n').encode()).hexdigest()}


def export(core,root,groups):
    data=compare(core,root,groups)
    write(root/'ad-review.json',compact(data)+'\n')
    return summary(data)


def verify(core,root,index):
    result=summary(compare(core,root,index['groups']))
    if result!=index['ad_review'] or digest(root/result['report'])!=result['sha256']:
        raise ValueError('PRO review is not reproducible')
    print('PRO review',result['checked_service_terms'],'terms,',result['hosts'],'qualified,',
          result['unverified'],'unverified. No automatic promotions.')


def delta(result,prior):
    before=(prior or {}).get('ad_review')
    if before and result['hosts']*10<before['hosts']*9:
        raise ValueError('Protected endpoint inventory fell by more than 10%')
    def change(k,terms):
        base=set(before['corrected'][k])
        return {'added':sorted(set(terms)-base),'gone':sorted(base-set(terms))}
    return {k:(change(k,v) if before else None) for k,v in result['corrected'].items()}
