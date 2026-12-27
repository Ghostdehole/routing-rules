"""Subtract protected *matches*, including a blocker on an ancestor or subdomain."""
import collections
import ipaddress
import json
import re

from routing_rules.core.advertising import parents
from routing_rules.core.address_space import AddressSpace as PrefixGuard
from routing_rules.extensions.catalog import COMBINED, COMBO, game_keys, minimized, stable, valid_domain
from routing_rules.extensions.inputs import LOCK
from routing_rules.core.geo import tags, cidrs
from routing_rules.policy.protected_services import wechat, protected_hosts
from routing_rules.policy.scenarios import NETWORK
from routing_rules.security.web_access import ad_hosts, check_blockers, PRE_AD
from routing_rules.security.ad_guards import BILI_ROLES, ad_source, ad_suffixes, suffix_match

IMPORTANT = ('payment-cn','net-check-cn','PfGoogleConnectivity','PfMicrosoftCopilot','PfGooglefcm',
             'rtc-cn','rtc-world','education-direct','gov-direct','ai-cn','mirrors-cn',
             'rail-cn','sport-cn','home-cn','auto-cn','apple-cn','PfAppleUpdate',
             'PfAppleIntelligence','microsoft-download-cn','feishu-cn','tesla-cn',
             'PfLarkGlobal','PfOnedrive','storage-cn','pcdn-cn','PfWechat')
# These are telemetry, explicitly annotated by the source, not login or matchmaking.
TELEMETRY = {'log-upload.mihoyo.com','log-upload-os.hoyoverse.com','log-upload-os.hoyolab.com'}
INFRA = {'one.one.one.one','cloudflare-dns.com','dns.google','dns.quad9.net',
         'github.com','raw.githubusercontent.com','api.github.com','objects.githubusercontent.com',
         'githubusercontent.com','release-assets.githubusercontent.com','captive.apple.com',
         'connectivitycheck.gstatic.com','mtalk.google.com','www.12306.cn','chatgpt.com',
         'www.google.com','www.microsoft.com','www.bilibili.com','www.miguvideo.com',
         'www.iqiyi.com','v.qq.com','www.bankofbeijing.com.cn','www.unionpay.com',
         'www.icbc.com.cn','www.alipay.com','pay.weixin.qq.com','www.95516.com',
         'epicgames.com','epicgames.dev','api.steampowered.com','cm.steampowered.com',
         'xboxlive.com','xboxlive.cn','playstation.net','nintendo.net','riotgames.com',
         'account.battle.net','matchmaking.steampowered.com','wegame.com.cn',
         'game.qq.com','ace.qq.com','steamserver.net','steamcontent.com'}
SHARED = ('private','telegram','cloudflare','cloudfront','fastly','google','google-service',
          'github-family','facebook','netflix','twitter')
ADDRESS = ('ipv4','ipv6')

# Reviewed against the 2026-12-21 service inputs. A new provider, an unrelated
# service using the same suffix, or a new threat source needs its own review.
# See docs/extension-protection.md. A tenant is never inferred from a URL.
TENANT_ZONES = {
    'mesh-ddns': frozenset(('camdvr.org','ddns.net','dpdns.org','duckdns.org','giize.com',
                            'hopto.org','mysynology.net','ooguy.com','serveirc.com','sytes.net')),
    'dev-github': frozenset(('github.io',)),
    'dev-gitlab': frozenset(('gitlab.io',)),
}
TENANT_SOURCES = {
    ('threat-mini','hagezi','adblock/tif.mini.txt','abp'),
    ('threat-medium','hagezi','adblock/tif.medium.txt','abp'),
    ('phishing-active','pd','dns/content_active.txt','exact'),
}

# Source-specific conflicts are reviewed in docs/security.md. Hold just
# the named source matcher *before* minimisation, never emit an ALLOW and
# never exempt a child, another pack or a new, more specific indicator.
HELD = {
    ('phishing-active','pd','dns/content_active.txt','domain'):{
        'store.steamchina.queniuam.com'},
    ('badware-hoster','hagezi','adblock/hoster.txt','domain_suffix'):{'126.com'},
    ('bypass-strict','hagezi','adblock/doh-vpn-proxy-bypass.txt','domain_suffix'):{'iproyal.com'},
}


def held(spec,kind):
    return HELD.get((spec['id'],spec.get('origin'),spec.get('file'),kind),set())


class Protect:
    def __init__(self,core,services,inputs):
        self.exact = set()
        self.suffix = set()
        self.tenant_zones = {}
        self.locked_suffix = set()
        self.tenant_anchors = set()
        self.ancestors = set()
        self.nets = []
        self.add(wechat())
        self.add(('domain',v) for v in INFRA|protected_hosts())
        for p in NETWORK['policies'].values():
            self.add(('domain',v) for v in p.get('host',[]))
            self.nets.extend(ipaddress.ip_network(v) for v in p.get('ip',[]))
        for k in IMPORTANT:
            self.add(core.rows(k))
        for k in game_keys(core,inputs):
            self.add(core.rows(k),protect_children=True)
        for name,(data,info) in services.items():
            self.add(data,protect_children=info['family'] in ('games','messaging'),service=name)
            # A probe in another pack may be covered by a minimized suffix.
            if info.get('probe'):
                self.tenant_anchors.update(parents(info['probe']))
        geo = tags((core.dist/'geoip.dat').read_bytes())
        for key in SHARED:
            self.nets.extend(cidrs(geo[key]))
        self.ip = PrefixGuard(self.nets)
        # Combine only after collecting all entries. Never list an exception as an ALLOW route.
        for host in self.exact|self.suffix:
            self.ancestors.update(parents(host))

    def add(self,rows,protect_children=False,service=None):
        for k,v in rows:
            if k in ADDRESS:
                self.nets.append(ipaddress.ip_network(v))
            elif (k=='domain_suffix' or (protect_children and k=='domain')) and '.' in v:
                self.suffix.add(v)
                if k=='domain_suffix' and v in TENANT_ZONES.get(service,()):
                    self.tenant_zones[v] = 'ddns' if service=='mesh-ddns' else 'pages'
                else:
                    # A second use by a protected service always takes precedence.
                    self.locked_suffix.add(v)
            elif k=='domain':
                self.exact.add(v)

    def overlaps(self,host):
        # Preserve the existing scope for ordinary advertisements and controls.
        return host in self.ancestors or any(p in self.suffix for p in parents(host))

    def threat_conflict(self,host):
        """Classify an existing overlap. Only a strict tenant subdomain can be kept."""
        if host in self.suffix:
            return 'held_root'
        if host in self.ancestors or host in self.tenant_anchors:
            return 'held_anchor'
        labels = tuple(parents(host))
        if not self.locked_suffix.isdisjoint(labels):
            return 'held_service'
        for parent in labels[1:]:
            if parent in self.tenant_zones:
                return 'kept_'+self.tenant_zones[parent]
        return 'held_service'


def protected_indicator(spec,host,guard,stats):
    if not guard.overlaps(host):
        return False
    source = (spec['id'],spec.get('origin'),spec.get('file'),spec.get('format'))
    if source in TENANT_SOURCES:
        reason = guard.threat_conflict(host)
        stats[reason] += 1
        if reason in ('kept_ddns','kept_pages'):
            return False
    stats['protected_domain'] += 1
    return True


def parse_list(spec, lines, guard):
    address = spec['format'] in ('ip','abp-ip')
    advertising = ad_source(spec['id'])
    pending = held(spec,'domain_suffix')
    stats = collections.Counter()
    values = set()
    for lineno, raw in enumerate(lines, 1):
        text = raw.strip()
        if not text or text.startswith(('!','#')) or text=='[Adblock Plus]':
            continue
        # HaGeZi's DoH IP export can start with an empty ABP entry. A blank
        # target is never an address or a wildcard. Do not count it as input.
        if (lineno == 1 and text == '||^' and spec['format'] == 'abp-ip'
                and spec['id'] == 'doh-ip' and spec.get('origin') == 'hagezi'
                and spec.get('file') == 'adblock/doh-ips.txt'):
            stats['empty_doh_ip_header'] += 1
            continue
        stats['source_rows']+=1
        if spec['format']!='ip':
            m = re.fullmatch(r'\|\|([A-Za-z0-9_.:\-]+)\^',text)
            if not m:
                # An allow exception cannot safely be dropped, even at low incidence.
                if spec['origin']=='awa' and re.fullmatch(r'\*-[A-Za-z0-9_.-]+\*',text):
                    stats['unsupported_wildcards']+=1
                    continue
                raise ValueError('Review filter syntax in '+spec['id'])
            text = m[1].lower()
        if address:
            ip = ipaddress.ip_address(text)
            if ip.version!=4 or not ip.is_global or ip.is_multicast or ip.is_reserved:
                stats['not_public_v4']+=1
                continue
            if guard.ip.covers(ip):
                stats['protected_ip']+=1
                continue
            value = str(ip)+'/32'
        else:
            if not valid_domain(text):
                stats['unrepresentable']+=1
                continue
            # Resolve suffix exceptions before collapsing children or mixing in
            # threat feeds. Positive-only clients then get the same decision.
            if advertising and suffix_match(text):
                stats['ad_suffix_excluded']+=1
                continue
            if text in pending:
                stats['review_held']+=1
                continue
            if protected_indicator(spec,text,guard,stats):
                continue
            value = text
        if value in values:
            stats['duplicates']+=1
        values.add(value)
    stable(spec['id'],stats['source_rows'],spec['count'])
    if not values or stats['unrepresentable']+stats['unsupported_wildcards']>max(5,spec['count']//100):
        raise ValueError('Unusable input '+spec['id'])
    if address:
        rows = {('ipv4',str(n)) for n in ipaddress.collapse_addresses(map(ipaddress.ip_network,values))}
        # Never allow even a single unlisted address to enter a collapsed block.
        if (sum(ipaddress.ip_network(b).num_addresses for _,b in rows)!=len(values) or
                {str(ip)+'/32' for _,block in rows for ip in ipaddress.ip_network(block)}!=values):
            raise ValueError('IP union changed '+spec['id'])
    else:
        # Split exact advertising hosts before minimization, so a separately
        # listed child survives. Threat sources retain their original scope.
        exact = values.intersection(BILI_ROLES) if advertising else set()
        rows = {('domain_suffix',v) for v in minimal_hosts(values-exact if exact else values)}
        if advertising:
            check_blockers(spec['id'],rows,ad_suffixes().union(BILI_ROLES))
            rows.update(('domain',v) for v in exact)
    stats['redundant_or_collapsed'] = len(values)-len(rows)
    return rows,dict(stats)


def minimal_hosts(names):
    for v in names:
        labels = parents(v)
        next(labels)
        if not any(p in names for p in labels):
            yield v


def active_phishing(spec, lines, exceptions, guard):
    """Exact hosts only. Do not visit URLs or reuse these exceptions for other feeds."""
    if not isinstance(exceptions, list) or any(
            not isinstance(x, str) or not (valid_domain(x.removeprefix('.')) or
                re.fullmatch(r'\.[a-z][a-z0-9-]{1,62}', x)) for x in exceptions):
        raise ValueError('Invalid phishing exceptions')
    allowed = {x.removeprefix('.') for x in exceptions}
    stable(spec['id']+' exceptions', len(allowed), spec['exceptions']['count'])
    stats = collections.Counter(exception_entries=len(allowed))
    pending = held(spec,'domain')
    rows = set()
    for raw in lines:
        h = raw.strip()
        if not h:
            continue
        if not valid_domain(h) or h.endswith(('.local','.internal','.invalid','.arpa','.localhost','.test')):
            raise ValueError('Review phishing list host syntax')
        stats['source_rows'] += 1
        if not allowed.isdisjoint(parents(h)):
            stats['source_exceptions'] += 1
        elif h in pending:
            stats['review_held'] += 1
        elif protected_indicator(spec,h,guard,stats):
            continue
        elif ('domain',h) in rows:
            stats['duplicates'] += 1
        else:
            rows.add(('domain',h))
    stable(spec['id'],stats['source_rows'],spec['count'])
    stable(spec['id']+' accepted',len(rows),spec['count'])
    return rows,dict(stats)


def block_sets(inputs,guard):
    union = set()
    before = 0
    for r in LOCK['blocklists']:
        name = r['id']
        with (inputs/r['origin']/r['file']).open('r',encoding='utf-8-sig') as f:
            if name=='phishing-active':
                rules = json.loads((inputs/r['origin']/r['exceptions']['file']).read_bytes())
                data,stat = active_phishing(r,f,rules,guard)
            else:
                data,stat = parse_list(r,f,guard)
        # A named business endpoint may take precedence over ads but should
        # never silently bypass an upstream threat finding on a future build.
        if name in ('threat-mini','threat-medium','fraud','badware-hoster','phishing-active'):
            check_blockers(name,data,PRE_AD)
        if name=='popup' or name.startswith('native-'):
            check_blockers(name,data,ad_hosts())
        if name in COMBO:
            before+=len(data)
            union.update(data)
        yield name,data,{'family':'filter','policy':'reject','source':r['origin']+'/'+r['file'],
                         'stats':stat,'probe':min(v for _,v in data).split('/')[0]}
    # Preserve exact ad matches unless TIF independently covers the subtree.
    result = minimized(union)
    yield COMBINED,result,{'family':'filter','policy':'reject','source':list(COMBO),
                           'probe':min(v for _,v in result),
                           'stats':{'input_matches':before,'duplicates':before-len(union),
                                    'redundant_or_collapsed':len(union)-len(result)}}
