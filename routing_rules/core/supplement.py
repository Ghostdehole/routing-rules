"""Deduplicate country additions with the full baselines, retaining audit counts."""
import ipaddress
import json
import re
from datetime import date
from fractions import Fraction
from urllib.parse import urlsplit
from routing_rules.core.address_space import intervals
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

def extra_prefixes(baseline, metrics=None):
    apnic=[]
    records={4:set(), 6:set()}
    for line in (CACHE/'apnic.txt').read_text().splitlines():
        p=line.split('|')
        if len(p)<7 or p[1]!='CN' or p[2] not in ('ipv4','ipv6') or p[6] not in ('allocated','assigned'):continue
        addr=ipaddress.ip_address(p[3])
        size=int(p[4])
        if p[0]!='apnic' or p[2]!=f'ipv{addr.version}' or size<=0:
            raise ValueError('Invalid APNIC address family or size')
        records[addr.version].add((addr,size))
        if p[2]=='ipv4':
            apnic.extend(ipaddress.summarize_address_range(addr,ipaddress.IPv4Address(int(addr)+size-1)))
        else: apnic.append(ipaddress.ip_network(p[3]+'/'+p[4]))
    ia,ic=map(intervals,(apnic,baseline))
    report={}
    def measure(key, count, ranges):
        # Preserve exact IPv6 cardinalities in clients that use JS numbers.
        report[key]={'rows':count, 'addresses':str(sum(hi-lo+1 for lo,hi in ranges))}
    agreed={}
    for ver,filename in ((4,'china.txt'),(6,'china6.txt')):
        lines=(CACHE/filename).read_text().splitlines()
        bgp={ipaddress.ip_network(s.strip()) for s in lines if s.strip() and not s.lstrip().startswith('#')}
        if any(n.version != ver or not n.prefixlen for n in bgp):
            raise ValueError('Unexpected prefix or address family in '+filename)
        ib=intervals(bgp)[ver]
        agreed[ver]=list(intersection(ia[ver],ib))
        measure(f'apnic.txt:ipv{ver}',len(records[ver]),ia[ver])
        measure(f'{filename}:ipv{ver}',len(bgp),ib)
        measure(f'intersection:ipv{ver}',len(agreed[ver]),agreed[ver])
    check_regional_metrics(report)
    if metrics is not None:
        metrics.update(report)
    result=[]
    for ver in (4,6):
        addr=ipaddress.IPv4Address if ver==4 else ipaddress.IPv6Address
        limit=(1<<(32 if ver==4 else 128))-1
        unclaimed=[]
        pos=0
        for start,end in ic[ver]:
            if start>pos: unclaimed.append((pos,start-1))
            pos=end+1
        if pos<=limit: unclaimed.append((pos,limit))
        for start,end in intersection(agreed[ver],unclaimed):
            result.extend(str(x) for x in ipaddress.summarize_address_range(addr(start),addr(end)))
    return result

def supplement(site,cn_prefixes):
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
    extra=extra_prefixes(cn_prefixes,regional)
    rules=[{'domain_suffix':sorted(names)}, {'domain':service_hosts()}]
    if extra: rules.append({'ip_cidr':extra})
    report={'domain_inputs': {n:len(v) for n,v in pools.items()},'unconfirmed_or_redundant_candidates':sorted(candidates-set(evidence)), 'confirmed_extra_domains': sorted(names),'extra_ipv4':sum(':' not in x for x in extra),'extra_ipv6':sum(':' in x for x in extra)}
    report['ip_inputs']=regional
    return {'version':3,'rules':rules},report
