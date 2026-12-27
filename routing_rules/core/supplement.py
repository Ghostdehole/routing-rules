"""Deduplicate country additions with the full baselines, retaining audit counts."""
import ipaddress
import json
import re
from datetime import date
from fractions import Fraction
from urllib.parse import urlsplit
from routing_rules.core.address_space import intervals, subtract
from routing_rules.core.sources import CACHE, ROOT
from routing_rules.core.geo import domains
from routing_rules.mainland.registry import service_hosts
from routing_rules.policy.protected_services import PRECEDENCE

# First migration from manifests without per-family data. Distinct source
# records (merged intervals for the intersection) and union cardinality in
# the 2026-12-02 snapshot. Never let a series of small drops erase a family.
REGIONAL_REFERENCE = {
    'apnic.txt:ipv4': (8797, 342940928),
    'apnic.txt:ipv6': (2046, 5430298345770336710914802934874112),
    'china.txt:ipv4': (4133, 285230845),
    'china6.txt:ipv6': (1269, 2029523309085510146457727909494784),
    'intersection:ipv4': (2714, 282460925),
    'intersection:ipv6': (798, 2028810129894596527497951844499456),
}
PUBLIC_DOMAIN = re.compile(r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}')


def independent_domains(records):
    """Admit only scoped first-party references, independently of the candidate list."""
    if not isinstance(records, dict) or not records:
        raise ValueError('Missing independent domain evidence')
    fields = {'subject','scope','institution','source','recorded_on','basis'}
    for host, row in records.items():
        if (not PUBLIC_DOMAIN.fullmatch(host) or not isinstance(row, dict) or set(row) != fields
                or any(not isinstance(v, str) or not v.strip() or v != v.strip() for v in row.values())):
            raise ValueError(f'Invalid independent domain evidence: {host}')
        authority = row['institution']
        page = urlsplit(row['source'])
        if (row['subject'] != host or row['scope'] != 'domain_suffix'
                or not PUBLIC_DOMAIN.fullmatch(authority)
                or not re.fullmatch(r'[a-z0-9-]+\.(?:edu|ac|gov)\.cn', authority)
                or page.scheme != 'https' or not page.hostname or page.netloc != page.hostname
                or not PUBLIC_DOMAIN.fullmatch(page.hostname)
                or not (page.hostname == authority or page.hostname.endswith('.'+authority))
                or host == authority or host.endswith('.'+authority) or authority.endswith('.'+host)
                or not page.path.strip('/') or page.query or page.fragment
                or re.search(r'[\s\\]', row['source'])
                or date.fromisoformat(row['recorded_on']).isoformat() != row['recorded_on']):
            raise ValueError(f'Unbound or non-independent domain evidence: {host}')
    return set(records)


def check_regional_metrics(current, previous=None):
    limits = PRECEDENCE['limits']
    low = Fraction(str(limits['minimum_source_ratio']))
    high = Fraction(str(limits['max_growth_ratio']))

    def parse(report):
        if not isinstance(report, dict) or report.keys() != REGIONAL_REFERENCE.keys():
            raise ValueError('Missing regional address-family metrics')
        for key, row in report.items():
            if (not isinstance(row, dict) or type(row.get('rows')) is not int or row['rows'] <= 0
                    or not isinstance(row.get('addresses'), str)
                    or not re.fullmatch(r'[1-9][0-9]{0,38}', row['addresses'])):
                raise ValueError('Invalid regional metrics: '+key)
        return {k:(r['rows'], int(r['addresses'])) for k,r in report.items()}

    before = REGIONAL_REFERENCE if previous is None else parse(previous)
    for key, values in parse(current).items():
        for name, value, base, floor in zip(('rows','addresses'), values, before[key], REGIONAL_REFERENCE[key]):
            if value < max(base, floor)*low or value > base*high:
                raise ValueError(f'Regional {name} changed abruptly: {key} ({base} -> {value})')

def intersection(a,b):
    i=j=0
    while i<len(a) and j<len(b):
        low,high=max(a[i][0],b[j][0]),min(a[i][1],b[j][1])
        if low<=high: yield low,high
        if a[i][1]<b[j][1]: i+=1
        else: j+=1

def check_exclusion_metrics(report, previous=None):
    """Validate exact address accounting, including a fully excluded family."""
    fields = {'source_addresses', 'candidate_addresses', 'removed_addresses', 'retained_addresses'}
    proof = report.get('without_bgp')
    if not isinstance(proof, dict) or proof.keys() != {'ipv4', 'ipv6'}:
        raise ValueError('Missing CN-WITHOUT-BGP accounting')
    if previous is not None and 'without_bgp' in previous:
        check_exclusion_metrics(previous)
    for family, bits in (('ipv4', 32), ('ipv6', 128)):
        row = proof[family]
        if (not isinstance(row, dict) or row.keys() != fields
                or any(not isinstance(v, str) or not re.fullmatch(r'0|[1-9][0-9]{0,38}', v)
                       for v in row.values())):
            raise ValueError('Invalid CN-WITHOUT-BGP accounting for ' + family)
        source = int(row['source_addresses'])
        candidates = int(row['candidate_addresses'])
        removed = int(row['removed_addresses'])
        retained = int(row['retained_addresses'])
        count = report.get('extra_' + family)
        agreed = int(report['ip_inputs']['intersection:' + family]['addresses'])
        if (not 0 < source < (1 << bits) or candidates > agreed or removed > source
                or candidates != removed + retained or type(count) is not int
                or not 0 <= count <= retained or bool(count) != bool(retained)):
            raise ValueError('Inconsistent CN-WITHOUT-BGP accounting for ' + family)
        if previous is not None and 'without_bgp' in previous:
            prior = int(previous['without_bgp'][family]['source_addresses'])
            minimum = Fraction(str(PRECEDENCE['limits']['minimum_source_ratio']))
            if source < prior * minimum:
                raise ValueError('CN-WITHOUT-BGP coverage dropped for ' + family)


def extra_prefixes(baseline, metrics=None, *, exclusions=None, accounting=None):
    apnic=[]
    records={4:set(), 6:set()}
    for line in (CACHE/'apnic.txt').read_text().splitlines():
        p=line.split('|')
        if len(p)<3 or p[1]!='CN' or p[2] not in ('ipv4','ipv6'):continue
        if len(p)<7 or p[0]!='apnic':
            raise ValueError('Invalid APNIC allocation record')
        if p[6] not in ('allocated','assigned'):continue
        if '%' in p[3] or not re.fullmatch(r'[1-9][0-9]*', p[4]):
            raise ValueError('Invalid APNIC address or size')
        addr=ipaddress.ip_address(p[3])
        size=int(p[4])
        if p[2]!=f'ipv{addr.version}':
            raise ValueError('Invalid APNIC address family or size')
        records[addr.version].add((addr,size))
        if p[2]=='ipv4':
            apnic.extend(ipaddress.summarize_address_range(addr,ipaddress.IPv4Address(int(addr)+size-1)))
        else: apnic.append(ipaddress.ip_network(p[3]+'/'+p[4]))
    ia,ic=map(intervals,(apnic,baseline))
    report={}
    def size(ranges):
        # Preserve exact IPv6 cardinalities in clients that use JS numbers.
        return str(sum(hi-lo+1 for lo,hi in ranges))
    def measure(key, count, ranges):
        report[key]={'rows':count, 'addresses':size(ranges)}
    agreed={}
    for ver,filename in ((4,'china.txt'),(6,'china6.txt')):
        lines=(CACHE/filename).read_text().splitlines()
        bgp=set()
        for line in lines:
            value=line.strip()
            if not value or value.startswith('#'):continue
            # ip_network also accepts bare hosts, scoped addresses and dotted
            # host masks. These files must contain explicit BGP CIDR prefixes.
            if '%' in value or not re.fullmatch(r'[1-9][0-9]{0,2}', value.partition('/')[2]):
                raise ValueError('Unexpected prefix in '+filename)
            network=ipaddress.ip_network(value)
            if network.version != ver:
                raise ValueError('Unexpected address family in '+filename)
            bgp.add(network)
        ib=intervals(bgp)[ver]
        agreed[ver]=list(intersection(ia[ver],ib))
        measure(f'apnic.txt:ipv{ver}',len(records[ver]),ia[ver])
        measure(f'{filename}:ipv{ver}',len(bgp),ib)
        measure(f'intersection:ipv{ver}',len(agreed[ver]),agreed[ver])
    check_regional_metrics(report)
    if metrics is not None:
        metrics.update(report)
    denied = intervals(exclusions) if exclusions is not None else {4: [], 6: []}
    result=[]
    for ver in (4,6):
        addr=ipaddress.IPv4Address if ver==4 else ipaddress.IPv6Address
        if exclusions is not None and not denied[ver]:
            raise ValueError(f'Missing CN-WITHOUT-BGP IPv{ver} source')
        if next(intersection(ic[ver], denied[ver]), None) is not None:
            raise ValueError(f'Canonical CN conflicts with CN-WITHOUT-BGP IPv{ver}')
        candidates = list(subtract(agreed[ver], ic[ver]))
        retained = list(subtract(candidates, denied[ver]))
        if accounting is not None:
            accounting[f'ipv{ver}'] = {
                'source_addresses': size(denied[ver]),
                'candidate_addresses': size(candidates),
                'removed_addresses': size(intersection(candidates, denied[ver])),
                'retained_addresses': size(retained),
            }
        for start,end in retained:
            result.extend(str(x) for x in ipaddress.summarize_address_range(addr(start),addr(end)))
    return result

def supplement(site,cn_prefixes,exclusions):
    files=('accelerated-domains.china.conf','apple.china.conf','google.china.conf')
    pools={n:set(re.findall(r'^server=/([A-Za-z0-9._-]+)/',(CACHE/n).read_text('utf8'),re.M)) for n in files}
    if min(map(len,pools.values()))<25 or len(pools[files[0]])<80000:
        raise ValueError('Domestic domain inputs shrank')
    existing={x for tag in ('cn','geolocation-!cn') for k,x in domains(site[tag]) if k==2}
    def covered(name):
        labels=name.split('.')
        return any('.'.join(labels[i:]) in existing for i in range(len(labels)))
    candidates={name for name in pools[files[0]] if '.' in name and not covered(name)}
    evidence=independent_domains(json.loads((ROOT/'domains/independent-evidence.json').read_bytes()))
    names={n for n in candidates if n in evidence}
    direct=(ROOT/'domains/direct.txt').read_text('utf8').splitlines()
    for name in direct:
        if not PUBLIC_DOMAIN.fullmatch(name):
            raise ValueError('Invalid public direct suffix')
    names.update(direct)
    regional={}
    accounting={}
    extra=extra_prefixes(cn_prefixes,regional,exclusions=exclusions,accounting=accounting)
    rules=[{'domain_suffix':sorted(names)}, {'domain':service_hosts()}]
    if extra: rules.append({'ip_cidr':extra})
    report={'domain_inputs': {n:len(v) for n,v in pools.items()},'unconfirmed_or_redundant_candidates':sorted(candidates-set(evidence)), 'confirmed_extra_domains': sorted(names),'extra_ipv4':sum(':' not in x for x in extra),'extra_ipv6':sum(':' in x for x in extra)}
    report['ip_inputs']=regional
    report['without_bgp']=accounting
    check_exclusion_metrics(report)
    return {'version':3,'rules':rules},report
