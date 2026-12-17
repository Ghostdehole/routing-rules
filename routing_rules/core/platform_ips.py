"""Only assign provider networks to services whose ownership/scope is documented."""
import ipaddress
import json
from routing_rules.core.geo import cidrs
from routing_rules.core.sources import CACHE, ROOT
from routing_rules.core.supplement import intervals, intersection

def subtract(left,right):
    j=0
    for start,end in left:
        while j<len(right) and right[j][1]<start: j+=1
        k=j
        while k<len(right) and right[k][0]<=end:
            cut,through=right[k]
            if start<cut: yield start,cut-1
            start=max(start,through+1)
            if start>end: break
            k+=1
        if start<=end: yield start,end

def service_ranges(included,removed,also_owned=None):
    allow,exclude=intervals(included),intervals(removed)
    owned=intervals(also_owned) if also_owned is not None else None
    result=[]
    for family,cls in ((4,ipaddress.IPv4Address),(6,ipaddress.IPv6Address)):
        candidates=allow[family] if owned is None else intersection(allow[family],owned[family])
        for start,end in subtract(candidates,exclude[family]):
            result.extend(ipaddress.summarize_address_range(cls(start),cls(end)))
    return result

def data(name):
    return json.loads((CACHE/name).read_text(encoding='utf8'))

def provider_services():
    def google(file):
        return [ipaddress.ip_network(next(x[k] for k in ('ipv4Prefix','ipv6Prefix') if k in x)) for x in data(file)['prefixes']]
    gh=data('github-meta.json')
    service=set(gh['web']) & set(gh['api']) & set(gh['git'])
    shared=set().union(*(gh.get(k,[]) for k in ('pages','actions','actions_macos','codespaces')))
    owner=data('as36459.json')
    if owner['asn']!=36459: raise ValueError('GitHub ASN mismatch')
    owner_ranges=owner['prefixes']['ipv4']+owner['prefixes']['ipv6']
    return {
        'google-service':service_ranges(google('google.json'),google('google-cloud.json')),
        'github-family':service_ranges(map(ipaddress.ip_network,service),map(ipaddress.ip_network,shared),map(ipaddress.ip_network,owner_ranges))
    }

def coverage(policy,choices,db,ad_stats):
    # Availability records apply to the named selector, never all clients of a shared CDN.
    status={
        'PfGithub':('provider-aggregate',['github-meta.json','as36459.json']),
        'PfWechat':('published-service-subset',['policies/wechat.json']),
        'PfTelegram':('published-service-subset',['telegram.txt']),
        'PfGoogle':('provider-aggregate',['google.json','google-cloud.json']),
        'PfMeta':('provider-aggregate',['as32934.json','as63293.json']),
        'PfNetflix':('provider-aggregate',['as2906.json','as40027.json']),
        'PfTwitter':('provider-aggregate',['as13414.json','as35995.json']),
        'PfEducationBistu':('published-service-subset',['policies/education.json']),
        'PfEducationChaoxing':('no-verified-exclusive-prefix',['policies/education.json']),
        'PfAdsSafe':('no-verified-exclusive-prefix',['policies/ads.json']),
        'PfDomainsCn':('regional-domain-set',['geosite.dat']),
        'PfDomesticRegion':('published-service-subset',['geosite.dat','universities-coverage.json',
                                                         'policies/mainland-services.json','policies/cn-web.json']),
        'PfOverseasRegion':('regional-domain-set',['geosite.dat','policies/precedence.json']),
        'PfDomainsWorld':('regional-domain-set',['geosite.dat']),
    }
    shared={'PfCloudflare':['cloudflare'],'PfFastly':['fastly'],'PfAws':['cloudfront'],
            'PfFacebook':['facebook'],'PfInstagram':['facebook'],'PfWhatsapp':['facebook'],
            'PfThreads':['facebook'],'PfMessenger':['facebook'],'PfYoutube':['google-service'],
            'PfGoogleGemini':['google-service'],'PfGooglePlay':['google-service'],
            'PfSteamDownloadCn':[], 'PfSteamDownloadWorld':[], 'PfGithubCopilot':['github-family']}
    subservices=json.loads((ROOT/'policies/subservices.json').read_text(encoding='utf8'))
    for key, item in subservices.items():
        rule_id = 'Pf' + ''.join(part.capitalize() for part in key.split('-'))
        shared[rule_id] = [] if rule_id == 'PfMicrosoft365' else ['google-service']
        status[rule_id] = ('shared-infrastructure-domain-routed', item['sources'])
    shared['PfGithubTelemetry'] = ['github-family']
    status['PfGithubTelemetry'] = ('shared-infrastructure-domain-routed', ['geosite.dat', 'https://github.com/v2fly/domain-list-community/blob/master/data/github'])
    report=[]
    for r in policy+choices:
        classification,sources=status.get(r['id'],('no-verified-exclusive-prefix',[]))
        family_counts={4:0,6:0}
        for e in r['ips']:
            if e.startswith('geoip:'):
                for net in cidrs(db.ip[e[6:]]): family_counts[net.version]+=1
            else: family_counts[ipaddress.ip_network(e.removeprefix('cidr:')).version]+=1
        if r['id'] in shared: classification='shared-infrastructure-domain-routed'
        domain_refs=sum(expr.startswith('geosite:') for expr in r['domains'])
        literal=set()
        types=['keyword','regexp','domain','full']
        for term in r['domains']:
            if term.startswith('geosite:'):
                tag,_,attr=term[8:].partition('@')
                literal.update((types[k],v) for k,v in db.entries(tag)[attr])
            elif not term.startswith('rule-set:'):
                literal.add(tuple(term.split(':',1)))
        domain_count=len(literal)
        if r['id']=='PfAdsSafe':
            family_counts={4:ad_stats['provider_ipv4_hosts'],6:ad_stats['provider_ipv6_hosts']}
            domain_count=ad_stats['confirmed_suffixes']+ad_stats['confirmed_exact_hosts']
        report.append({'id':r['id'],'label':r['label'],'domain_rules':len(r['domains']),
                       'expanded_domain_entries':domain_count,'geosite_references':domain_refs,'ip_status':classification,'route_ip_rules':r['ips'],
                       'ipv4_prefixes':family_counts[4],'ipv6_prefixes':family_counts[6],
                       'shared_reference_only':shared.get(r['id'],[]),'evidence':sources})
    return {'schema':1,'scope':'snapshots of known prefixes, not a complete address inventory',
            'statuses':{'published-service-subset':'operator-published service subset','provider-aggregate':'provider or platform family; address alone cannot distinguish subservices',
                        'shared-infrastructure-domain-routed':'shared infrastructure; IP references are for information only',
                        'no-verified-exclusive-prefix':'no independently verified service-specific ranges selected',
                        'regional-domain-set':'known regional domain names; address-only traffic is classified separately'},
            'fallback':{'known_mainland':'corroborated CN supplement then geoip:cn','otherwise':'configured default outbound'},
            'platforms':report}
