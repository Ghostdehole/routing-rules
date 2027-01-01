"""One ordered policy drives transport, aliases and a fail-closed DNS projection."""
from pathlib import Path
from copy import deepcopy
from routing_rules.clients.feeds import compact, write
from routing_rules.clients.native import compile_file
from routing_rules.policy import public_web, regional
from routing_rules.policy.scenarios import NETWORK, public_dns_action
from routing_rules.policy.protected_services import PRECEDENCE
from routing_rules.delivery.toolchain import tool
from routing_rules.security.web_controls import is_control

SPECIAL = {
    'dns-public-cn','dns-public-world','firefox-canary','rtc-cn','rtc-world','rtc-world-reject',
    'ads-cn-extra','local-net','hong-kong','macao','taiwan','non-mainland',
    *regional.GROUPS,
}
PROMOTED = ('PfAppleIntelligence','PfSteamStore','PfSteamCommunity')
FRONT = ('PfLocalDirect','PfWechat','rtc-cn','PfEducationBistu','PfEducationChaoxing',
         'education-direct','gov-direct','gov-city-cn','gov-provinces-cn','gov-social-cn',
         'net-check-cn','payment-cn')
PLATFORM_FRONT = ('PfGoogleConnectivity','PfMicrosoftCopilot',*public_web.SLOTS,'PfSteamDownloadCn',
                  'PfSteamDownloadWorld', *PROMOTED)
LOCAL_SERVICE = ('microsoft-download-cn','tesla-cn','apple-cn','game-launch-cn','feishu-cn',
                 'game-mihoyo-cn','game-tencent-cn','game-netease-cn','anticheat-cn')
FINAL = ('PfDomainsCn', 'PfDomainsWorld', 'cn-supplement','cn-ip','non-mainland')
EARLY_IP = ('local-net','PfWechat','PfEducationBistu','education-direct')
REGIONS = ('hong-kong','macao','taiwan')
DEFAULTS = NETWORK['defaults']
STRICT_OPTIONS = {'block_foreign_quic': True, 'reject_foreign_stun': True}
LATE = tuple(PRECEDENCE['late_services'])


def ordered(groups, scenes, overrides=None):
    # Preserve user choices by stable ID. Optional child selectors are inserted
    # before their parent only if explicitly enabled by the consumer.
    overrides = overrides or {}
    by_id = {g['id']:g for g in groups}
    if len(by_id) != len(groups) or set(overrides) - by_id.keys():
        raise ValueError('Ambiguous group or stale override')
    # The ordered catalog is an array. JSON maps are canonicalized by name and
    # cannot carry precedence, including after a consumer reserializes them.
    scene_order = [g['id'] for g in groups if g['id'] in scenes]
    if len(scene_order) != len(scenes):
        raise ValueError('Scenario has no corresponding data')
    reviewed = by_id.keys() & regional.GROUPS.keys()
    if reviewed:
        if (not reviewed <= scenes.keys() or reviewed & overrides.keys()
                or 'shopping-cn' not in scenes or scenes['shopping-cn']['action'] != 'direct'):
            raise ValueError('Missing or overridden regional policy')
        for key in reviewed:
            group = by_id[key]
            action = regional.GROUPS[key][0]
            if (scenes[key]['action'] != action or group['outbound'] != ('default' if action == 'proxy' else action)
                    or not group.get('has_names') or group.get('has_ranges') or 'position' in group):
                raise ValueError('Unexpected regional policy shape: ' + key)
    order, seen = [], set()

    def add(key, action=None):
        if key in seen:
            return
        row = by_id[key]
        chosen = overrides.get(key, action or row['outbound'])
        if key in ('PfWechat','rtc-cn','local-net','PfLocalDirect','education-direct',
                   'PfEducationBistu','PfEducationChaoxing') and chosen != 'direct':
            raise ValueError('Cannot override protected service '+key)
        if chosen == 'inherit':
            return
        if chosen not in ('direct','hy2','default','reject'):
            raise ValueError('Unknown action '+chosen)
        if (is_control(key) or key=='PfAdsSafe') and chosen!='reject':
            raise ValueError('Control can only add a block: '+key)
        order.append({'id':key,'outbound':chosen})
        seen.add(key)

    add('local-net')
    for key in FRONT:
        add(key)
    # Ads must never override protected or domestic signalling.
    for g in groups:
        if is_control(g['id']):
            add(g['id'])
    add('PfAdsSafe')
    # Keep service exceptions ahead of their parents, but below the security
    # and ad insertion point shared by the client exports and the router.
    for key in PLATFORM_FRONT:
        add(key, 'default' if key in PROMOTED else None)
    for g in groups:
        if g.get('position') == 'before_world':
            add(g['id'])
    for key in LOCAL_SERVICE:
        add(key)
    # Preserve the old priority if the caller also made a regional choice.
    # A deliberate regional block must not turn into a direct brand route.
    for key in REGIONS:
        if key in overrides:
            add(key)
    # Match the full clients: a selected child can override a broad regional
    # suffix, but not the protected services above. Inactive children emit
    # nothing, and intentionally late parents keep their original priority.
    for g in groups:
        if g.get('outbound')=='inherit' and 'position' in g and g['id'] not in LATE:
            add(g['id'])
    # HK/MO/TW service suffixes must not inherit CN address-only rules.
    for key in REGIONS:
        add(key)
    for key in ('academic-ieee','academic-global','academic-license'):
        add(key)
    for key in scene_order:
        row = scenes[key]
        if key == 'shopping-cn':
            # Explicitly selected services still win. Resolve the nested
            # exceptions before their parent subtrees.
            for boundary in regional.EARLY:
                if boundary in reviewed:
                    add(boundary)
        if key not in SPECIAL and row['action'] in ('direct','optional'):
            add(key)
    add('PfDomesticRegion')
    for g in groups:
        if 'position' in g and g['id'] not in FINAL and g['id'] not in LATE:
            add(g['id'])
    for key in scene_order:
        row = scenes[key]
        if key not in SPECIAL and row['action']=='proxy':
            add(key)
    for key in LATE:
        if key in by_id:
            add(key)
    if regional.LATE in reviewed:
        add(regional.LATE)
    for key in FINAL:
        add(key)
    # A change in upstream set size must not put a broad parent before
    # a selected product, even if the catalogue was regenerated.
    for child,parent in [('PfYoutube','PfGoogle'),('PfYoutubeMusic','PfYoutube'),
                         ('PfGooglePlay','PfGoogle'),('PfGithubCopilot','PfGithub')]:
        ids=[r['id'] for r in order]
        if parent in ids and child in ids and ids.index(child)>ids.index(parent):
            order.insert(ids.index(parent),order.pop(ids.index(child)))
    return order


def transport_files(clients):
    # These are conjunctive port matchers. Never flatten into a domain/IP list.
    ports = NETWORK['ports']
    definitions = {
        'dot-doq':{'network':['tcp','udp'],'port':ports['dot_doq']},
        'stun-turn-ports':{'network':['tcp','udp'],'port':ports['stun_turn']},
        'udp-443':{'network':['udp'],'port':ports['quic']},
    }
    out = {}
    for name, rule in definitions.items():
        base = 'network/'+name
        raw = compact({'version':3,'rules':[rule]})+'\n'
        write(clients/(base+'.json'),raw)
        compile_file(tool('sing-box'),'srs',raw.encode(),clients/(base+'.srs'))
        out[name] = base+'.srs'
    return out


def policy(groups, scenes, transports, options=None, overrides=None):
    toggles = dict(DEFAULTS)
    for key, value in (options or {}).items():
        if key not in toggles or type(value) is not bool:
            raise ValueError('Unrecognized network switch')
        toggles[key] = value
    order = ordered(groups,scenes,overrides)
    by_id = {g['id']:g for g in groups}
    items = []

    def emit(key, branch, action, **conditions):
        spec = by_id[key]
        if branch == 'names' and not spec.get('has_names'):
            return
        if branch == 'ranges' and not spec.get('has_ranges'):
            return
        path = spec['files'].get('srs-'+branch, spec['files']['srs'])
        items.append({'id':key, 'part':branch, 'file':path, 'outbound':action, **conditions})

    # Keep the private network first. Both kinds of WeChat match precede
    # every campus address. Local web hosts still obey the protocol guards
    # for encrypted DNS and unknown STUN, even on an explicitly allowed site.
    for key in EARLY_IP[:2]:
        emit(key, 'ranges', 'direct')
    for key in ('PfWechat','rtc-cn'):
        emit(key, 'names','direct')
    for key in EARLY_IP[2:]:
        emit(key,'ranges','direct')
    if toggles['firefox_canary']:
        emit('firefox-canary','names','reject',dns_rcode='NXDOMAIN')
    encrypted = 'reject' if toggles['block_encrypted_dns'] else 'default'
    # This profile is for forwarded LAN clients. Bootstrap and resolver sockets
    # belong to the router itself and never use this inbound policy.
    for key in ('dns-public-world','dns-public-cn'):
        for part in ('names','ranges'):
            emit(key,part,public_dns_action(key, toggles['block_encrypted_dns']))
    items.append({'id':'dot-doq','part':'transport','file':transports['dot-doq'],
                  'outbound':encrypted})
    rtc_action = 'reject' if toggles['reject_foreign_stun'] else 'default'
    emit('rtc-world-reject' if rtc_action=='reject' else 'rtc-world','names',rtc_action)
    # A public IP alone may fall in a domestic aggregate. The explicit RTC
    # exceptions above take precedence over detection of unidentified STUN.
    items.append({'id':'stun-protocol','part':'protocol','protocol':'stun','outbound':rtc_action})
    items.append({'id':'stun-turn-ports','part':'transport','file':transports['stun-turn-ports'],
                  'outbound':rtc_action})
    for row in order:
        key = row['id']
        if key in ('PfWechat','rtc-cn'):
            continue
        if key == 'PfAdsSafe':
            if toggles['extra_ads']:
                emit('ads-cn-extra','names','reject')
        emit(key, 'names',row['outbound'])
    for row in order:
        if row['id'] not in EARLY_IP and row['id'] not in FINAL and row['id'] not in REGIONS:
            emit(row['id'],'ranges',row['outbound'])
    for key in ('cn-supplement','cn-ip', *REGIONS, 'non-mainland'):
        emit(key, 'ranges', 'default' if key in (*REGIONS, 'non-mainland') else 'direct')
    for i, item in enumerate(items):
        item['priority'] = i+1
        if item['part']=='names':
            item['dns'] = {'direct':'adg','reject':'reject'}.get(item['outbound'],'remote')
        # Apply optional QUIC reject only at a winning overseas decision.
        # An unknown destination still takes the proxy; no wildcard UDP/443 block.
        if (toggles['block_foreign_quic'] and item['outbound'] in ('default','hy2')
                and item['part'] in ('names','ranges') and item['id'] not in
                ('local-net', 'dns-public-cn', 'PfSteamDownloadCn')):
            item['reject_udp443'] = True
    return {'schema':2, 'scope':'forwarded-clients', 'options':toggles,'order':items,
            'final':'default','dns_final':'remote','transports':transports,
            'router':{'local_proxy':False,'ipv6':'preserve','adg_filters':'untouched',
                      'late_services':[k for k in LATE if k in by_id],
                      'download_dir':'/tmp','node_bootstrap':'exact-operator-hosts-only',
                      'on_error':'retain-current','on_proxy_failure':'reject'}}


def render(program):
    # Imported fragments refer to consumer-owned outbound and DNS server tags.
    # Bind the SOCKS endpoints to real nodes in the adapter, never in the feeds.
    registry = {}
    rules = [{'action':'sniff','timeout':'300ms'},
             {'protocol':'dns','action':'hijack-dns'}]
    dns = []
    for item in program['order']:
        mode = item['outbound']
        if item['part']=='protocol':
            rules.append({'protocol':item['protocol'], **dispatch(mode)})
            continue
        tag = item['id']+'-'+item['part']
        registry[tag] = item['file']
        if item.get('reject_udp443'):
            rules.append({'network':'udp','port':443,'rule_set':[tag],'action':'reject'})
        match={'rule_set':[tag]}
        if 'exclude_ad_hosts' in item:
            protect=item['exclude_ad_hosts']
            if (item['part']!='names' or mode!='reject' or item.get('dns')!='reject'
                    or set(protect)!={'ad-guard-cn','ad-guard-world'}):
                raise ValueError('Unsafe ad exemption')
            for name,path in protect.items():
                if registry.setdefault(name,path)!=path:
                    raise ValueError('Guard references changed within one profile')
            match={'type':'logical','mode':'and','rules':[match,{'rule_set':sorted(protect),'invert':True}]}
        rules.append({**match, **dispatch(mode)})
        if 'dns' in item:
            action = ({'action':'predefined','rcode':item.get('dns_rcode','NXDOMAIN')}
                      if item['dns']=='reject' else {'action':'route','server':item['dns']})
            if 'rule_set' in match and dns and {k:v for k,v in dns[-1].items() if k!='rule_set'} == action:
                dns[-1]['rule_set'].append(tag)
            else:
                dns.append({**deepcopy(match), **action})
    route = {'final':'proxy','default_domain_resolver':'remote','rules':rules,
             'rule_set':[{'type':'local','tag':tag,'format':'binary','path':path}
                         for tag,path in registry.items()]}
    # Every remote is addressed by IP, with explicit TLS SNI, through the proxy.
    # Both alternatives are remote. Refused responses never invoke a local resolver.
    # Coalesce adjacent equal choices, keeping the specific exceptions ahead
    # of broad country groups. Use both remote servers for *every* proxy path.
    remote = [{'action':'evaluate','server':'remote-alt','timeout':'3s'},
              {'action':'respond','match_response':True,'response_rcode':'NOERROR'},
              {'action':'respond','match_response':True,'response_rcode':'NXDOMAIN'}]
    projected = []
    for r in dns:
        if r.get('server') == 'remote':
            projected.extend(dict(v, rule_set=r['rule_set']) for v in remote)
        projected.append(r)
    dns = projected + remote
    return {'route':route, 'dns':{'servers':[
        {'tag':'adg','type':'udp','server':'127.0.0.1','server_port':3053},
        {'tag':'remote','type':'https','server':'1.1.1.1','server_port':443,
         'tls':{'enabled':True,'server_name':'cloudflare-dns.com'},'detour':'proxy'},
        {'tag':'remote-alt','type':'https','server':'8.8.8.8','server_port':443,
         'tls':{'enabled':True,'server_name':'dns.google'},'detour':'proxy'}],
        'final':'remote','rules':dns,'reverse_mapping':True}}


def dispatch(action):
    if action == 'reject':
        return {'action':'reject'}
    return {'action':'route','outbound':{'default':'proxy','hy2':'hy2','direct':'direct'}[action]}


def fixture(config):
    return {**config, 'outbounds':[{'tag':'direct','type':'direct'},
            *[{'tag':name,'type':'socks','server':'127.0.0.1','server_port':port,'version':'5'}
              for name, port in (('proxy',1080),('hy2',1081))]]}
