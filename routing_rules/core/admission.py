"""Keep unreviewed ad-list growth outside the default daily distribution."""
import hashlib
import json
import re
from datetime import date
from urllib.parse import urlsplit

from routing_rules.core.advertising import HOST, parents


def boundary(doc):
    if doc.get('version')!=3:
        raise ValueError('Unexpected advertising profile')
    domains,suffixes=set(),set()
    for row in doc['rules']:
        if len(row)!=1:
            raise ValueError('Do not widen compound filters')
        key,items=next(iter(row.items()))
        if key=='ip_cidr':
            continue  # Separate address reviews are handled by build_ads.
        if (key not in ('domain','domain_suffix') or not isinstance(items,list)
                or any(not re.fullmatch(HOST,h) for h in items)):
            raise ValueError('Unexpected advertising matcher')
        (domains if key=='domain' else suffixes).update(items)
    return domains,suffixes


def approved(approvals):
    """Human review records name the original families, not their mirrors."""
    terms=set()
    for item in approvals:
        rule=(item['kind'],item['value'])
        if (rule in terms or rule[0] not in ('domain','domain_suffix') or not re.fullmatch(HOST,rule[1])
                or not item.get('reason')):
            raise ValueError('Invalid ad exception review')
        date.fromisoformat(item['reviewed_on'])
        families=set()
        authorities=set()
        for record in item['evidence']:
            parsed=urlsplit(record['url'])
            family=record['original_family'].strip().lower()
            if (parsed.scheme!='https' or not parsed.hostname or not family
                    or not record.get('independence_reason') or parsed.username or parsed.password):
                raise ValueError('Missing independent evidence')
            families.add(family)
            authorities.add(parsed.hostname)
        if len(families)<2 or len(authorities)<2:
            raise ValueError('Same-family mirrors do not give another vote')
        terms.add(rule)
    return terms


def restrict(proposal,stats,old_bytes,record,approvals):
    """Intersect match languages, rather than mechanically comparing lines."""
    digest=hashlib.sha256(old_bytes).hexdigest()
    if record!={'size':len(old_bytes),'sha256':digest}:
        raise ValueError('Previous ad evidence failed verification')
    old_hosts,old_suffixes=boundary(json.loads(old_bytes))
    for kind,value in approved(approvals):
        (old_hosts if kind=='domain' else old_suffixes).add(value)
    hosts,suffixes=boundary(proposal)
    def covered(host,tree):
        return any(p in tree for p in parents(host))
    permitted={h for h in suffixes if covered(h,old_suffixes)}
    exact={h for h in hosts if h in old_hosts or covered(h,old_suffixes)}
    pending=sorted([('domain_suffix',s) for s in suffixes-permitted]+
                   [('domain',s) for s in hosts-exact])
    # A wider new suffix may include narrower historical blocks. Keep only
    # their previous matching scope when both fresh sources still corroborate it.
    permitted.update(h for h in old_suffixes if covered(h,suffixes))
    permitted={h for h in permitted if not covered(h.partition('.')[2],permitted)}
    exact.update(h for h in old_hosts if covered(h,suffixes))
    exact={h for h in exact if not covered(h,permitted)}
    selected=[{'domain_suffix':sorted(permitted)}]
    if exact:
        selected.append({'domain':sorted(exact)})
    selected.extend(r for r in proposal['rules'] if 'ip_cidr' in r)
    raw=json.dumps(pending,sort_keys=True,separators=(',',':')).encode('utf8')
    audit={'previous_sha256':digest,'inputs':'GeoSite and Multi LIGHT, common ancestry possible',
           'new_independent_votes_from_extensions':0,'pending':len(pending),
           'pending_sha256':hashlib.sha256(raw).hexdigest(),'approved_records':len(approvals)}
    counts={**stats,'confirmed_suffixes':len(permitted),'confirmed_exact_hosts':len(exact),
            'admission':audit}
    return {'version':3,'rules':selected},counts,raw
