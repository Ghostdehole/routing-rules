"""Compile only host-level blocks corroborated by GeoSite and HaGeZi Multi LIGHT."""
import ipaddress
import json
import re
from datetime import date
from urllib.parse import urlsplit
from routing_rules.core.geo import domains
from routing_rules.core.sources import CACHE, ROOT
from routing_rules.security.ad_guards import BILI_ROLES
from routing_rules.security.web_access import ad_candidates, filter_ads

# HOST is used both alone and inside ABP filters. Bound just the DNS name,
# and keep case folding ASCII-only even when the caller uses re.I.
HOST=(r'(?a:(?=[a-z0-9.-]{3,253}(?![a-z0-9.-]))'
      r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,61}[a-z0-9])')
BLOCK=re.compile(r'\|\|('+HOST+r')\^', re.I)
ALLOW=re.compile(r'@@\|\|('+HOST+r')\^(?:\$.*)?', re.I)
def parents(name):
    parts=name.split('.')
    return ('.'.join(parts[i:]) for i in range(len(parts)))

def parse_light(lines):
    blocked, allowed=set(),set()
    for line in lines:
        line=line.strip()
        if line.startswith('@@'):
            match=ALLOW.fullmatch(line)
            if not match: raise ValueError('Unsupported allowlist expression; review before publishing')
            allowed.add(match[1].lower())
        elif '$' in line and 'badfilter' in line.rsplit('$',1)[-1].split(',') and not line.startswith(('!','#')):
            disabled=BLOCK.fullmatch(line.split('$',1)[0])
            if not disabled: raise ValueError('Unsupported disabled filter; review before publishing')
            allowed.add(disabled[1].lower())
        elif match:=BLOCK.fullmatch(line):
            blocked.add(match[1].lower())
        # URL/path rules, modifiers and other browser/filter syntax are not widened.
    return blocked, allowed

def _proposal(site,education):
    entries={(k,v.lower()) for k,v in domains(site['category-ads-all']) if re.fullmatch(HOST,v,re.I)}
    geo={v for k,v in entries if k==2}
    exact={v for k,v in entries if k==3}
    total_geo=len(geo)+len(exact)
    light,allowed=parse_light((CACHE/'ads-light.txt').read_text(encoding='utf8').splitlines())
    if len(light)<20000 or len(geo)<50000: raise ValueError('Advertising inputs shrank')
    # Intersect the languages of the two suffix lists. For a parent/child pair
    # the intersection is exactly the child. Preserve upstream exact match types.
    suffixes={d for d in light if any(p in geo for p in parents(d))}
    suffixes.update(d for d in geo if any(p in light for p in parents(d)))
    settings=json.loads((ROOT/'policies/ads.json').read_text(encoding='utf8'))
    protected=set(settings['protected_suffixes'])|allowed
    protected.update((ROOT/'domains/direct.txt').read_text().splitlines())
    for erule in education:
        protected.update(erule.get('domain',[]))
        protected.update(erule.get('domain_suffix',[]))
    # Conservatively remove an ancestor block whenever it could swallow an
    # allowlisted child. Independently matched siblings may still qualify.
    from routing_rules.policy.protected_services import protected_hosts
    protected.update(protected_hosts())
    ancestor_exemptions={p for h in protected for p in parents(h)}
    suffixes={h for h in suffixes if h not in ancestor_exemptions and not any(p in protected for p in parents(h))}
    # A reviewed exact host cannot absorb separately corroborated children.
    exact.update(suffixes.intersection(BILI_ROLES))
    suffixes.difference_update(BILI_ROLES)
    suffixes={h for h in suffixes if not any(p in suffixes for p in list(parents(h))[1:])}
    excluded_exact=suffixes|protected
    exact -= ancestor_exemptions
    exact={h for h in exact if any(p in light for p in parents(h)) and not any(p in excluded_exact for p in parents(h))}
    reviewed = ad_candidates({('domain_suffix',v) for v in suffixes} |
                             {('domain',v) for v in exact})
    exact = {v for k,v in reviewed if k=='domain'}
    suffixes = {v for k,v in reviewed if k=='domain_suffix'}
    rules=[{'domain_suffix':sorted(suffixes)}]
    if exact: rules.append({'domain':sorted(exact)})
    dedicated=[]
    for entry in settings['dedicated_ips']:
        net=ipaddress.ip_network(entry['cidr'],strict=True)
        date.fromisoformat(entry['reviewed_on'])
        evidence={urlsplit(s).hostname for s in entry['sources'] if s.startswith('https://')}
        if (not net.is_global or net.prefixlen!=net.max_prefixlen or len(evidence)<2
                or not entry.get('operator') or not entry.get('reviewed_on')):
            raise ValueError('Advertising override needs a public host, provider, review date and two source authorities')
        dedicated.append(str(net))
    if dedicated: rules.append({'ip_cidr':sorted(set(dedicated))})
    stats={'geosite_domains':total_geo,'light_suffixes':len(light),'confirmed_suffixes':len(suffixes),
           'confirmed_exact_hosts':len(exact),'provider_ipv4_hosts':sum(':' not in x for x in dedicated),
           'provider_ipv6_hosts':sum(':' in x for x in dedicated),'protected_suffixes':len(protected)}
    return {'version':3,'rules':rules},stats


def check_admission(selected):
    """Validate exactly the predicates that will be compiled, including restored children."""
    from routing_rules.core.admission import boundary
    hosts,suffixes=boundary(selected)
    rows={('domain',h) for h in hosts} | {('domain_suffix',s) for s in suffixes}
    if filter_ads(rows,'ads')!=rows:
        raise ValueError('Ad admission restored a protected predicate')


def build_ads(site,education):
    selected,stats=_proposal(site,education)
    check_admission(selected)
    return selected,stats


def build_reviewed_ads(site,education,old_bytes,record,approvals):
    # New candidates are already quarantined by restrict(). They must not
    # prevent fixes from reaching users, or bypass checks on a future approval.
    from routing_rules.core.admission import restrict
    proposal,stats=_proposal(site,education)
    selected,stats,pending=restrict(proposal,stats,old_bytes,record,approvals)
    check_admission(selected)
    return selected,stats,pending
