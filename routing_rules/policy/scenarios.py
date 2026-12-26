"""Resolve declarative service groups against the *pinned* canonical release."""
import gzip
import hashlib
import ipaddress
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from routing_rules.core.advertising import HOST, parents, parse_light
from routing_rules.core.geo import cidrs, domains
from routing_rules.policy import regional
from routing_rules.policy.protected_services import PRECEDENCE, protected_hosts, terms, wechat
from routing_rules.core.sources import CACHE, ROOT
from routing_rules.core.supplement import intervals, intersection

NETWORK = json.loads((ROOT / 'policies/network.json').read_bytes())
SCENES = json.loads((ROOT / 'policies/scenarios.json').read_bytes())
KINDS = ('domain_keyword', 'domain_regex', 'domain_suffix', 'domain')
ADDRESS = ('ipv4', 'ipv6')
DNS_NAMES = ('domain', 'domain_suffix')


def public_dns_action(key, blocked):
    """The catalogue describes the stock profile. An adapter can opt out explicitly."""
    if key not in ('dns-public-cn', 'dns-public-world') or type(blocked) is not bool:
        raise ValueError('Unknown public DNS policy')
    if blocked:
        return 'reject'
    return 'direct' if key == 'dns-public-cn' else 'default'


def addresses(net):
    return ('ipv4' if net.version == 4 else 'ipv6', str(net))


def merge(entries):
    names = {(k, v) for k, v in entries if k not in ADDRESS}
    for version, kind in zip((4, 6), ADDRESS):
        nets = [ipaddress.ip_network(v) for k, v in entries if k == kind]
        if any(n.version != version for n in nets):
            raise ValueError('Wrong address family')
        names.update(map(addresses, ipaddress.collapse_addresses(nets)))
    return names


def verified_input(manifest, key):
    path = CACHE / key
    entry = manifest['sources'][key]
    raw = path.read_bytes()
    if len(raw) != entry['size'] or hashlib.sha256(raw).hexdigest() != entry['sha256']:
        raise ValueError('Input changed after canonical build: ' + key)
    return raw.decode('utf-8')


def geo_group(site, key, direct=False):
    name, _, attr = key.partition('@')
    rows = set(domains(site[name], attr or None))
    if direct:
        rows.difference_update(domains(site[name], '!cn'))
    if not rows:
        raise ValueError('Missing or empty selection ' + key)
    return {(KINDS[k], v) for k, v in rows}


def city_rows():
    rows = json.loads((ROOT / 'government/cities.json').read_bytes())['records']
    result = set()
    for item in rows:
        url = urlsplit(item['url'])
        if (url.scheme != 'https' or not url.hostname.endswith('.gov.cn') or url.username
                or not item['city'] or not item['sector']):
            raise ValueError('Unverified municipal portal')
        result.add(('domain', url.hostname))
    if len(result) != len(rows) or len(result) < 10:
        raise ValueError('Municipal portal coverage changed')
    return result


def mainland_sets():
    groups = {'#cities': city_rows()}
    for key, filename, section in (('#regions', 'windows', 'windows'), ('#services', 'services', 'services')):
        source = json.loads((ROOT / 'government' / (filename + '.json')).read_bytes())
        groups[key] = {('domain', r['host']) for r in source[section]
                       if key != '#regions' or r['kind'] == 'region'}
    return groups


def international_ranges(ips, curated):
    # Union of positive country allocations, not the inverse of CN.
    # Explicit exclusions include CN supplements and private/reserved address space.
    from routing_rules.core.platform_ips import subtract
    from itertools import chain
    countries = [k for k in sorted(ips) if len(k) == 2 and k != 'cn']
    if len(countries) < 200 or 'cn-without-bgp' in ips:
        raise ValueError('Invalid country inventory')
    ranges = intervals(chain.from_iterable(cidrs(ips[k]) for k in countries))
    denied = intervals(chain(cidrs(ips['cn']), cidrs(ips['private']),
                             (ipaddress.ip_network(v) for k, v in curated['cn-supplement'] if k in ADDRESS),
                             map(ipaddress.ip_network, ['100.64.0.0/10','224.0.0.0/3','ff00::/8'])))
    result = set()
    for ver, cls in ((4, ipaddress.IPv4Address), (6, ipaddress.IPv6Address)):
        for lo, hi in subtract(ranges[ver], denied[ver]):
            result.update(map(addresses, ipaddress.summarize_address_range(cls(lo), cls(hi))))
    final = intervals(ipaddress.ip_network(v) for _, v in result)
    if any(any(intersection(final[v], denied[v])) for v in (4, 6)):
        raise ValueError('A mainland or private allocation leaked into non-mainland')
    return result


def qualify_ads(anti, geo, allowed, domestic, already):
    # Intersect the suffix languages at their narrower boundary. Refuse a block
    # on either side of any protected name, including a payment subdomain.
    ancestors = {p for h in allowed for p in parents(h)}
    suffixes = {v for k, v in geo if k == 'domain_suffix'}
    bases = {v for k, v in already if k == 'domain_suffix'}
    result = set()
    for k, v in geo | {('domain_suffix', h) for h in anti}:
        if k not in DNS_NAMES or not re.fullmatch(HOST, v) or v in ancestors or (k, v) in already:
            continue
        enclosing = set(parents(v))
        if (not enclosing.isdisjoint(allowed) or not enclosing.isdisjoint(bases)
                or enclosing.isdisjoint(domestic) or enclosing.isdisjoint(anti)):
            continue
        if k == 'domain_suffix' and enclosing.isdisjoint(suffixes):
            continue
        result.add((k, v))
    blocks = {v for k, v in result if k == 'domain_suffix'}
    return {(k, v) for k, v in result if not any(p in blocks for p in list(parents(v))[int(k == 'domain_suffix'):])}


def ad_extension(manifest, site, curated, protected):
    if verified_input(manifest, 'anti-ad-license.txt').strip() != (ROOT / 'licenses/anti-AD-MIT.txt').read_text().strip():
        raise ValueError('anti-AD license changed')
    raw = verified_input(manifest, 'ads-cn.txt')
    anti = {s.strip().lower() for s in raw.splitlines() if s.strip() and not s.startswith('#')}
    if len(anti) < 70000 or sum(not re.fullmatch(HOST, h) for h in anti) > len(anti) * .02:
        raise ValueError('Unexpected anti-AD format or drop')
    legal = {v for v in anti if re.fullmatch(HOST, v)}
    _, allow = parse_light(verified_input(manifest, 'ads-light.txt').splitlines())
    allow |= protected | protected_hosts()
    allow.update(json.loads((ROOT / 'policies/ads.json').read_bytes())['protected_suffixes'])
    allow.update((ROOT / 'domains/direct.txt').read_text().splitlines())
    for name in ('education-direct', 'gov-direct'):
        allow.update(v for k, v in curated[name] if k in DNS_NAMES)
    cn = {'cn'} | {v for k, v in geo_group(site, 'geolocation-cn') if k in DNS_NAMES}
    cn.update(re.findall(r'^server=/([^/]+)/', verified_input(manifest, 'accelerated-domains.china.conf'), re.M))
    from routing_rules.security.web_access import filter_ads
    from routing_rules.security.ad_guards import bili_rows
    # Separately reviewed application endpoints, never an entire video suffix.
    proposed=qualify_ads(legal, geo_group(site, 'category-ads-all'), allow, cn, curated['ads'])
    specific=bili_rows()
    if any(kind=='domain_suffix' and any(h==s or h.endswith('.'+s) for _,h in specific)
           for kind,s in proposed):
        raise ValueError('Unexpected expansion of a reviewed Bilibili host')
    return filter_ads(proposed | specific, 'ads-cn-extra')


def resolve(manifest, site, ips, curated):
    mapping, evidence = {}, {}
    gov = mainland_sets()
    for row in SCENES['groups']:
        key, action = row['id'], row['action']
        if key in mapping or action not in {'direct', 'proxy', 'optional'}:
            raise ValueError('Duplicate group or unknown action: ' + key)
        values = set()
        for ref in row['from']:
            if ref in gov:
                values.update(gov[ref])
            elif ref == '%world':
                values.update(international_ranges(ips, curated))
            elif ref.startswith('%'):
                if ref not in ('%hk', '%tw', '%mo'):
                    raise ValueError('Unexpected regional IP reference')
                values.update(map(addresses, cidrs(ips[ref[1:]])))
            else:
                values.update(geo_group(site, ref, action == 'direct'))
        for field, kind in (('host', 'domain'), ('suffix', 'domain_suffix')):
            for host in row.get(field, []):
                if not (re.fullmatch(HOST, host) or (host in ('hk', 'mo', 'tw') and kind == 'domain_suffix')):
                    raise ValueError('Invalid local host ' + host)
                values.add((kind, host))
        for address in row.get('ip', []):
            net = ipaddress.ip_network(address)
            if key != 'local-net' or net.is_global:
                raise ValueError('Unaudited public network')
            values.add(addresses(net))
        mapping[key] = merge(values)
        evidence[key] = row
    for key, spec in NETWORK['policies'].items():
        if key in mapping or not spec['sources'] or any(s not in NETWORK['evidence'] and
                s != 'policies/wechat.json' for s in spec['sources']):
            raise ValueError('Unverified transport reference ' + key)
        mapping[key] = terms(spec)
    # Do not infer ownership from arbitrary hostnames containing "stun".
    # Public directory entries without domestic confirmation fail toward proxy.
    rtc_upstream = geo_group(site, 'category-stun')
    if not {('domain', 'stun.qq.com'), ('domain', 'stun.miwifi.com')} <= rtc_upstream:
        raise ValueError('Domestic STUN attribution changed')
    mapping['rtc-world'] |= rtc_upstream - mapping['rtc-cn']
    mapping['rtc-world-reject'] = mapping['rtc-world'].copy()
    allow = {v for key in ('rtc-cn','rtc-world','bank-cn','securities-cn','payment-cn','gov-city-cn',
                           'game-launch-cn','net-check-cn','hospitals-cn','dns-public-cn','dns-public-world',
                           'gov-social-cn','httpdns-cn','mirrors-cn','anticheat-cn')
             for k,v in mapping[key] if k in DNS_NAMES}
    mapping['ads-cn-extra'] = ad_extension(manifest, site, curated, allow)
    for key in ('rtc-cn', 'rtc-world', 'rtc-world-reject', 'dns-public-cn', 'dns-public-world',
                'firefox-canary', 'ads-cn-extra'):
        if key in ('dns-public-cn', 'dns-public-world'):
            default = public_dns_action(key, NETWORK['defaults']['block_encrypted_dns'])
        else:
            default = {'rtc-cn': 'direct', 'rtc-world': 'proxy', 'rtc-world-reject':'reject',
                       'firefox-canary':'reject','ads-cn-extra':'reject'}[key]
        evidence[key] = {'id': key, 'label': key, 'action': default,
                         'from': ['category-ads-all','ads-cn.txt','accelerated-domains.china.conf',
                                  'policies/bilibili-ads.json','policies/ad-guards.json']
                         if key == 'ads-cn-extra' else ['policies/network.json']}
    if not mapping['ads-cn-extra'] or mapping['rtc-world'] & mapping['rtc-cn']:
        raise ValueError('Invalid ad extension or RTC split')
    # These are service directions. Never use the regional ledger to expand
    # the ad eligibility, protected host or allowlist inputs above.
    if mapping.keys() & regional.GROUPS.keys():
        raise ValueError('Reserved regional scenario ID')
    reviewed = regional.project(regional.load_policy())
    mapping.update(reviewed)
    evidence.update(regional.definitions(reviewed))
    if not all(mapping.values()):
        raise ValueError('Empty scenario')
    return mapping, evidence


def export_scenarios(bulk, clients, groups, manifest, site, ips, curated):
    from routing_rules.clients.feeds import client_group, compact, write
    mapping, definitions = resolve(manifest, site, ips, curated)
    with (bulk / 'scenario-records.jsonl.gz').open('wb') as stream, gzip.GzipFile(
            filename='', mode='wb', fileobj=stream, mtime=0, compresslevel=4) as output:
        for key, entries in mapping.items():
            row = definitions[key]
            action = {'optional':'inherit','proxy':'default'}.get(row['action'], row['action'])
            groups.append({'id':key, 'program':'advertising' if key=='ads-cn-extra' else 'routing',
                           'outbound':action,'label':row['label'],'matchers':len(entries),
                           'files':client_group(clients, key, entries, action)})
            for kind, value in sorted(entries):
                output.write((compact({'group':key,'kind':kind,'value':value})+'\n').encode())
    write(bulk/'scenario-sources.json', compact({'schema':2, 'groups':definitions,
          'evidence':{name:json.loads((ROOT/name).read_bytes()) for name in (
              'policies/network.json','policies/precedence.json','policies/wechat.json','government/cities.json',
              'government/windows.json','government/services.json','government/industry.json',
              'domains/independent-evidence.json','sources/registry.json',
              'policies/bilibili-ads.json','policies/ad-guards.json',regional.SOURCE)},
          'pinned_sources':manifest['sources']})+'\n')
    return definitions
