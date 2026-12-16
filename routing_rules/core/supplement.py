"""Deduplicate country additions with the full baselines, retaining audit counts."""
import ipaddress
import json
import re
from routing_rules.core.sources import CACHE, ROOT
from routing_rules.core.geo import domains
from routing_rules.mainland.registry import service_hosts

def intervals(nets):
    result={4:[],6:[]}
    for net in nets:
        result[net.version].append((int(net.network_address),int(net.broadcast_address)))
    for version,rows in result.items():
        merged=[]
        for low,high in sorted(rows):
            if merged and low<=merged[-1][1]+1:
                merged[-1]=(merged[-1][0],max(high,merged[-1][1]))
            else:
                merged.append((low,high))
        result[version]=merged
    return result

def intersection(a,b):
    i=j=0
    while i<len(a) and j<len(b):
        low,high=max(a[i][0],b[j][0]),min(a[i][1],b[j][1])
        if low<=high: yield low,high
        if a[i][1]<b[j][1]: i+=1
        else: j+=1

def extra_prefixes(baseline):
    apnic=[]
    for line in (CACHE/'apnic.txt').read_text().splitlines():
        p=line.split('|')
        if len(p)<7 or p[1]!='CN' or p[2] not in ('ipv4','ipv6') or p[6] not in ('allocated','assigned'):continue
        addr=ipaddress.ip_address(p[3])
        if p[2]=='ipv4':
            apnic.extend(ipaddress.summarize_address_range(addr,ipaddress.IPv4Address(int(addr)+int(p[4])-1)))
        else: apnic.append(ipaddress.ip_network(p[3]+'/'+p[4]))
    bgp=[ipaddress.ip_network(s) for f in ('china.txt','china6.txt') for s in (CACHE/f).read_text().splitlines() if s and not s.startswith('#')]
    if len(apnic)<8000 or len(bgp)<3500: raise ValueError('Regional prefix inputs shrank')
    ia,ib,ic=map(intervals,(apnic,bgp,baseline))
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
        for start,end in intersection(list(intersection(ia[ver],ib[ver])),unclaimed):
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
    evidence=json.loads((ROOT/'domains/independent-evidence.json').read_text())
    names={n for n in candidates if n in evidence}
    direct=(ROOT/'domains/direct.txt').read_text('utf8').splitlines()
    for name in direct:
        if not re.fullmatch(r'(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,63}',name):
            raise ValueError('Invalid public direct suffix')
    names.update(direct)
    extra=extra_prefixes(cn_prefixes)
    rules=[{'domain_suffix':sorted(names)}, {'domain':service_hosts()}]
    if extra: rules.append({'ip_cidr':extra})
    report={'domain_inputs': {n:len(v) for n,v in pools.items()},'unconfirmed_or_redundant_candidates':sorted(candidates-set(evidence)), 'confirmed_extra_domains': sorted(names),'extra_ipv4':sum(':' not in x for x in extra),'extra_ipv6':sum(':' in x for x in extra)}
    return {'version':3,'rules':rules},report
