"""Compile and validate release assets. The publisher exposes only successful runs."""
import argparse
import ipaddress
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from routing_rules.core.geo import build_ip, cidrs, domain_records, domains, fields, tags
from routing_rules.core.regex_compat import python_regex
from routing_rules.core.inputs import ASN, fetch
from routing_rules.core.sources import CACHE, DIST, ROOT, sha
from routing_rules.core.supplement import supplement
from routing_rules.core.advertising import build_ads
from routing_rules.core.platform_ips import provider_services, coverage
from routing_rules.checks.country_check import verify_countries, verify_supplement
from routing_rules.education.education_assets import UNIVERSITY_REPORTS, merge_direct_rules
from routing_rules.education.rules import build_universities
from routing_rules.core.telegram_proof import dc_proof

def dump(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf8')

def load(path):
    return json.loads(path.read_text(encoding='utf8'))

def validate_geosite(site, binary):
    """Check every original matcher before any grouping or deduplication."""
    kinds = ('domain_keyword', 'domain_regex', 'domain_suffix', 'domain')
    counts = dict.fromkeys((*kinds, 'attributes'), 0)
    patterns = []
    for name, record in site.items():
        rows = 0
        try:
            for kind, text, attrs in domain_records(record):
                if kind == 1:
                    # The offline replay and the actual core must both parse it.
                    python_regex(text)
                    patterns.append(text)
                counts[kinds[kind]] += 1
                counts['attributes'] += len(attrs)
                rows += 1
        except (ValueError, re.error, OverflowError, RecursionError) as exc:
            raise ValueError(f'Invalid GeoSite group {name}, row {rows + 1}') from exc
        if not rows:
            raise ValueError('Empty GeoSite group ' + name)
    if patterns:
        # Loading the complete set compiles all expressions in the native
        # engine, including those found only in optional or unused categories.
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'expressions.json'
            dump(source, {'version': 3, 'rules': [{'domain_regex': patterns}]})
            subprocess.run([binary, '--disable-color', 'rule-set', 'match', '-f', 'source',
                            str(source), 'geosite-validation.invalid'],
                           check=True, stdout=subprocess.DEVNULL, timeout=60)
    return counts

def country_baselines(raw, *, exclusions=None):
    """Keep the deny-only input separate from every exported GeoIP group."""
    records = tags(raw)
    selected = {}
    for name in ('cn', 'private'):
        if name not in records:
            raise ValueError(f'Missing required GeoIP group: {name}')
        record = records[name]
        # GeoIP.reverse_match would invert every CIDR in this group.
        if any(value != 0 for key, value in fields(record) if key == 3):
            raise ValueError(f'Inverted GeoIP group cannot be used as a baseline: {name}')
        networks = list(cidrs(record))
        if not networks:
            raise ValueError(f'Empty required GeoIP group: {name}')
        selected[name] = networks
    extra = records.keys() - selected.keys()
    if exclusions is not None:
        name = 'cn-without-bgp'
        if name not in records:
            raise ValueError('Missing required GeoIP exclusion: ' + name)
        denied = list(cidrs(records[name]))
        if {net.version for net in denied} != {4, 6}:
            raise ValueError('Missing address family in GeoIP exclusion: ' + name)
        exclusions.extend(denied)
        extra.discard(name)
    if extra:
        print(f'GeoIP input groups outside the CN/private policy: {", ".join(sorted(extra))}')
    return selected

def public_prefixes():
    ip=ipaddress.ip_network
    raw=(CACHE/'geoip-only-cn-private.dat').read_bytes()
    if sha(raw)!=(CACHE/'geoip-only-cn-private.dat.sha256sum').read_text().split()[0]:
        raise ValueError('CN/private SHA-256 mismatch')
    exclusions=[]
    pool=country_baselines(raw, exclusions=exclusions)
    for n,members in ASN.items():
        nets=set()
        for asn in members:
            data=load(CACHE/f'as{asn}.json')
            if data['asn']!=asn: raise ValueError('Incorrect ASN')
            nets.update(ip(x) for x in data['prefixes']['ipv4']+data['prefixes']['ipv6'])
        pool[n]=nets
    for name,files in {'tor':['tor.txt'],'telegram':['telegram.txt'],'cloudflare':['cloudflare-v4.txt','cloudflare-v6.txt']}.items():
        pool[name]={ip(s) for f in files for s in (CACHE/f).read_text().splitlines() if s and not s.startswith('#')}
    data=load(CACHE/'fastly.json')
    pool['fastly']={ip(s) for s in data['addresses']+data['ipv6_addresses']}
    pool['google']={ip(next(s[k] for k in ('ipv4Prefix','ipv6Prefix') if k in s)) for f in ('google.json','google-cloud.json') for s in load(CACHE/f)['prefixes']}
    data=load(CACHE/'cloudfront.json')
    pool['cloudfront']={ip(s.get('ip_prefix') or s['ipv6_prefix']) for s in data['prefixes']+data['ipv6_prefixes'] if s['service'] in ('CLOUDFRONT','CLOUDFRONT_ORIGIN_FACING')}
    if any(not nets for nets in pool.values()): raise ValueError('Provider input empty')
    return pool, exclusions

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cached',action='store_true',help='use and rehash frozen source files')
    parser.add_argument('--geoip',type=Path,help='Pinned V2Fly geoip CLI')
    parser.add_argument('--sing-box',default='sing-box')
    parser.add_argument('--previous',type=Path)
    parser.add_argument('--previous-ads',type=Path,help='Verified previous default advertising rules')
    args=parser.parse_args()
    sources=fetch(cached=args.cached)
    for name,metadata in sources.items():
        if not re.fullmatch(r'[a-zA-Z0-9_.-]+',name) or sha((CACHE/name).read_bytes())!=metadata['sha256']:
            raise ValueError('Source checksum mismatch: '+name)
    DIST.mkdir(exist_ok=True)
    geo=(CACHE/'geosite.dat').read_bytes()
    if sha(geo)!=(CACHE/'geosite.sha256').read_text().split()[0]: raise ValueError('GeoSite digest changed')
    site=tags(geo)
    if not 1300<=len(site)<=10000: raise ValueError('Unexpected domain category count')
    required = {'cn','google','youtube','tiktok','steam','github','openai','chaoxing','telegram','geolocation-!cn'}
    if missing := required - site.keys():
        raise ValueError('Missing GeoSite categories: ' + ', '.join(sorted(missing)))
    print('Validated GeoSite source rows:', validate_geosite(site, args.sing_box))
    (DIST/'geosite.dat').write_bytes(geo)
    prefix, exclusions=public_prefixes()
    prefix.update(provider_services())
    raw,counts,rows,conflicts=build_ip((CACHE/'country.csv.gz').read_bytes(),prefix,args.geoip.resolve() if args.geoip else None)
    verified_countries=verify_countries(CACHE/'country.csv.gz', tags(raw), prefix['cn'], conflicts)
    if not 600000<=rows<=1300000 or len(counts)<259 or min(counts.values())<1:
        raise ValueError('Unexpected GeoIP size or coverage')
    (DIST/'geoip.dat').write_bytes(raw)
    rule,report=supplement(site,prefix['cn'],exclusions)
    education=[]
    for group in load(ROOT/'policies/education.json')['groups'].values():
        kinds=('domain_keyword','domain_regex','domain_suffix','domain')
        terms={k:set(group.get(k,[])) for k in kinds}
        for name in group['geosite']:
            for kind,val in domains(site[name]): terms[kinds[kind]].add(val)
        education.extend({key:sorted(vals)} for key,vals in terms.items() if vals)
        if group['ip_cidr']: education.append({'ip_cidr':sorted(set(group['ip_cidr']))})
    university_rules, university_stats = build_universities(ROOT, DIST)
    education = merge_direct_rules(education + university_rules)
    rule['rules'] = merge_direct_rules(rule['rules'] + education)
    ads,ad_stats=build_ads(site,education)
    if args.previous_ads:
        from routing_rules.core.admission import restrict
        if not args.previous:
            raise ValueError('Missing previous ad manifest')
        ads,ad_stats,pending=restrict(ads,ad_stats,args.previous_ads.read_bytes(),
                load(args.previous)['assets']['ads.json'],load(ROOT/'policies/ads.json')['reviewed_additions'])
        (CACHE/'ad-review.json').write_bytes(pending)
        print('Ad candidates held for independent review:',ad_stats['admission']['pending'])
    if not 10000<=ad_stats['confirmed_suffixes']<=180000: raise ValueError('Ad intersection unexpectedly sized')
    dump(DIST/'ads.json',ads)
    dump(DIST/'education-direct.json',{'version':3,'rules':education})
    dump(DIST/'cn-supplement.json',rule)
    for kind in ('cn-supplement','education-direct','ads'):
        subprocess.run([args.sing_box,'rule-set','compile','--output',str(DIST/(kind+'.srs')),str(DIST/(kind+'.json'))],check=True)
    verify_supplement(rule, DIST/'cn-supplement.srs', args.sing_box, exclusions)
    subprocess.run([sys.executable,str(ROOT/'policies/test_education.py')],check=True)
    subprocess.run([sys.executable,'-m','routing_rules.core.platforms'],check=True)
    index=load(DIST/'tag-index.json')
    if set(index)!=set(site): raise ValueError('Incomplete platform index')
    from routing_rules.policy.adapter import ReleaseCatalog
    dump(DIST/'platform-coverage.json',coverage(load(DIST/'policy.json'),load(DIST/'catalog.json'),ReleaseCatalog(),ad_stats))
    assets=['geosite.dat','geoip.dat','cn-supplement.srs','cn-supplement.json','education-direct.srs','education-direct.json','ads.json','ads.srs','platform-coverage.json','policy.json','catalog.json','tag-index.json','NOTICES.txt']
    assets.extend(sorted(UNIVERSITY_REPORTS))
    notices=(ROOT/'NOTICES.txt').read_text(encoding='utf8')
    for license in sorted((ROOT/'licenses').glob('*.txt')):
        notices+='\n\n'+license.name+'\n\n'+license.read_text(encoding='utf8')
    (DIST/'NOTICES.txt').write_text(notices,encoding='utf8')
    from routing_rules.delivery.toolchain import GEOIP
    manifest={'schema':1,'geoip_compiler': 'github.com/v2fly/geoip@'+GEOIP,'upstream_geosite':load(CACHE/'geosite-release.json')['tag_name'],'sources':sources,
        'country_routing':{'overlap_policy':'The canonical CN routes take precedence over every DB-IP country/territory. Provider groups are independent.',
                           'verified_country_and_territory_groups':verified_countries,
                           'removed_from_dbip_by_country':conflicts},
        'universities':university_stats,
        'telegram_dc':dc_proof((CACHE/'telegram.txt').read_bytes(),cidrs(tags(raw)['telegram'])),
        'counts':{'geosite_tags':len(site),'geoip_tags':len(counts),'dbip_located_country_ranges':rows,'active_policy_groups':len(load(DIST/'policy.json')),'catalog_groups':len(load(DIST/'catalog.json'))},
        'geoip_tags':sorted(x.lower() for x in counts),'geosite_tags':sorted(site),'cn_supplement':report,'advertising':ad_stats,
        'provider_prefix_counts':{k:counts[k.upper()] for k in sorted(prefix)},'geosite_changes':{'added':[],'removed':[]},
        'assets':{name:{'sha256':sha((DIST/name).read_bytes()),'size':(DIST/name).stat().st_size} for name in assets}}
    if args.previous:
        old=load(args.previous)
        if 'universities' in old:
            for key in ('schools','official','authentication','teaching','library','vpn','ipv4','ipv6'):
                if university_stats[key] < old['universities'][key] * 0.85:
                    raise ValueError('University evidence coverage dropped; keeping previous release: '+key)
            def routed_homepages(counts):
                return counts['official'] + counts.get('corroborated_only', 0)
            if routed_homepages(university_stats) < 0.85 * routed_homepages(old['universities']):
                raise ValueError('Unexpected drop in schools with sourced homepage routes')
        for k,n in manifest['counts'].items():
            prior=old['counts'][k]
            if not prior*0.85<=n<=prior*1.25: raise ValueError('Unexpected size change: '+k)
        for n in ('geosite.dat','geoip.dat'):
            oldsz=old['assets'][n]['size']
            if not oldsz*0.7<=manifest['assets'][n]['size']<=oldsz*1.4: raise ValueError('Large byte size change')
        if not set(old['geoip_tags'])<=set(manifest['geoip_tags']): raise ValueError('GeoIP label disappeared')
        for name,previous in old.get('provider_prefix_counts',{}).items():
            count=manifest['provider_prefix_counts'][name]
            if not previous*0.55<=count<=previous*2: raise ValueError('Unexpected provider range change: '+name)
        if 'advertising' in old and not old['advertising']['confirmed_suffixes']*0.65 <= ad_stats['confirmed_suffixes'] <= old['advertising']['confirmed_suffixes']*1.5:
            raise ValueError('Unexpected change to corroborated advertising suffixes')
        prior_tags=set(old.get('geosite_tags',site))
        manifest['geosite_changes']={'added':sorted(set(site)-prior_tags),'removed':sorted(prior_tags-set(site))}
    import os
    if os.getenv('GITHUB_RUN_ID'):
        manifest['build']={'commit':os.environ['GITHUB_SHA'],'run':os.environ['GITHUB_RUN_ID'],
                           'attempt':os.environ['GITHUB_RUN_ATTEMPT']}
    dump(DIST/'manifest.json',manifest)
    assets+=['manifest.json']
    (DIST/'SHA256SUMS').write_text(''.join(f'{sha((DIST/n).read_bytes())}  {n}\n' for n in sorted(assets)),encoding='utf8')
    subprocess.run([sys.executable,'-m','routing_rules.checks.check',args.sing_box],check=True)
    print(json.dumps(manifest['counts']))

if __name__=='__main__': main()
