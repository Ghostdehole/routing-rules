"""Offline first-match witnesses, including negative DNS and transport cases."""
import ipaddress
from collections import Counter
import json
from routing_rules.clients.feeds import read, curated_rows
from routing_rules.core.address_space import AddressSpace
from routing_rules.mainland.policy import DomainSet, suffixes
from routing_rules.policy import regional
from routing_rules.policy.protected_services import WECHAT, terms
from routing_rules.policy.scenarios import ADDRESS, NETWORK
from routing_rules.policy.routing import policy, render, STRICT_OPTIONS
from routing_rules.policy.slots import SERVICES, activate, expected_for

CASES = {
    'connectivitycheck.gstatic.com':'proxy','connectivitycheck.android.com':'proxy',
    'captive.apple.com':'direct','connect.rom.miui.com':'direct',
    'stun.weixin.qq.com':'direct','stun.qq.com':'direct','stun.miwifi.com':'direct',
    'stun.cloudflare.com':'proxy','turn.cloudflare.com':'proxy','stun.l.google.com':'proxy',
    'stun.services.mozilla.com':'proxy','dns.google':'reject','doh.pub':'reject',
    'use-application-dns.net':'reject','www.gov.cn':'direct','www.taobao.com':'direct',
    'open.weixin.qq.com.example.invalid':'proxy','cn.example.invalid':'proxy',
    'unknown.routing-rules.invalid':'proxy','www.12306.cn':'direct',
    'www.bankofbeijing.com.cn':'direct','www.sse.com.cn':'direct','www.pumch.cn':'direct',
    'map.baidu.com':'direct','www.bistu.edu.cn':'direct','www.chaoxing.com':'direct',
    'www.cnki.net':'direct','ieeexplore.ieee.org':'proxy','mirrors.ustc.edu.cn':'direct',
    'zwdt.sh.gov.cn':'direct','jtgl.beijing.gov.cn':'direct','wsbs.sz.gov.cn':'direct',
    'www.nyu.edu':'proxy','shanghai.nyu.edu':'direct','doevt.top':'direct','mrkllm.top':'direct',
    'www.tiktok.com':'proxy','www.douyin.com':'direct','www.bilibili.com':'direct',
    'www.bilibili.tv':'proxy','wetv.qq.com':'proxy','video.qq.com':'direct',
    'www.iqiyi.com':'direct','www.iq.com':'proxy','www.miguvideo.com':'direct',
    'www.netflix.com':'proxy','www.disneyplus.com':'proxy','open.spotify.com':'proxy',
    'www.youtube.com':'proxy','chatgpt.com':'proxy','claude.ai':'proxy',
    'copilot.microsoft.com':'proxy','gemini.google.com':'proxy','github.com':'proxy',
    'avatars.githubusercontent.com':'proxy','chat.deepseek.com':'direct',
    'apple-relay.apple.com':'proxy','www.apple.com.cn':'direct',
    'download.microsoft.com':'direct','officecdn.microsoft.com':'direct','onedrive.live.com':'proxy',
    'www.feishu.cn':'direct','www.larksuite.com':'proxy','www.tesla.cn':'direct',
    'ys.mihoyo.com':'direct','genshin.hoyoverse.com':'proxy','game.163.com':'direct',
    'gamesafe.qq.com':'direct','www.epicgames.com':'proxy','cdn-ali.content.steamchina.com':'direct',
    'alibaba.cdn.steampipe.steamcontent.com':'direct','cache1-lax1.steamcontent.com':'proxy',
    'store.steampowered.com':'proxy','steamcommunity.com':'proxy','www.sony.com.hk':'proxy',
    'www.example.mo':'proxy','www.example.tw':'proxy','adnxs.com':'reject',
    'adnxs.com.example.invalid':'proxy','stun.qq.com.example.invalid':'proxy',
    'demo.oss-cn-beijing.aliyuncs.com':'direct','demo.cos.ap-shanghai.myqcloud.com':'direct',
    'pan.baidu.com':'direct','iot.mi.com':'direct','www.xiaopeng.com':'direct',
    'ntp.aliyun.com':'direct','www.alipay.com':'direct','www.paypal.com':'proxy'
}


def wechat_cases():
    for group in WECHAT['groups']:
        for kind, value in sorted(terms(group)):
            if kind in ADDRESS:
                yield group['id'], str(ipaddress.ip_network(value).network_address), 'ip'
            else:
                yield group['id'], value, 'domain'
                if kind == 'domain_suffix':
                    yield group['id'], 'test.'+value, 'domain'


class Matcher:
    def __init__(self, clients, groups):
        self.root = clients
        self.groups = {g['id']:g for g in groups}
        self.cache = {}

    def dataset(self, key, part):
        if (key,part) not in self.cache:
            matchers = curated_rows(read(self.root/self.groups[key]['files']['sing-box']))
            if part == 'names':
                value = DomainSet((k,v) for k,v in matchers if k not in ADDRESS)
            else:
                value = AddressSpace(ipaddress.ip_network(v) for k,v in matchers if k in ADDRESS)
            self.cache[(key,part)] = value
        return self.cache[(key,part)]

    def evaluate(self, program, host='', ip='', port=443, udp=False, protocol='', dns=False):
        host = host.lower().rstrip('.').encode('idna').decode()
        addr = ipaddress.ip_address(ip) if ip else None
        labels = suffixes(host)
        for rule in program['order']:
            key, part = rule['id'],rule['part']
            if dns and part != 'names':
                continue
            if part == 'names':
                hit = host and self.dataset(key, part).matches(host,labels)
                if hit and any(self.dataset(name,part).matches(host,labels)
                               for name in rule.get('exclude_ad_hosts',{})):
                    continue
            elif part == 'ranges':
                hit = addr and self.dataset(key,part).covers(addr)
            elif part == 'protocol':
                hit = protocol == rule['protocol']
            elif part == 'transport':
                hit = port in NETWORK['ports']['dot_doq' if key == 'dot-doq' else 'stun_turn']
            else:
                raise ValueError(part)
            if hit:
                if dns:
                    return key, rule['dns']
                if udp and port == 443 and rule.get('reject_udp443'):
                    return key,'reject'
                return key, {'default':'proxy','hy2':'proxy'}.get(rule['outbound'],rule['outbound'])
        return 'Final','remote' if dns else 'proxy'


def replay_programs(clients, groups, scenes, transports):
    """Replay both delivered profiles verbatim. Keep optional combinations separate."""
    programs = {}
    for name, source, target, options in (
            ('default', 'policy', 'sing-box', {}),
            ('strict', 'strict-policy', 'strict', STRICT_OPTIONS)):
        stored = read(clients / (source + '.json'))
        expected = policy(groups, scenes, transports, options)
        if (stored != expected_for(stored, expected, groups)
                or render(stored) != read(clients / (target + '.json'))):
            raise ValueError('Replay profile differs from delivered configuration: ' + name)
        programs[name] = stored
    for name, options in (('extra-ads', {'extra_ads': True}),
                          ('strict-extra-ads', {**STRICT_OPTIONS, 'extra_ads': True}),
                          ('allow-doh', {'block_encrypted_dns': False, 'firefox_canary': False})):
        programs[name] = policy(groups, scenes, transports, options)
    return programs


def check_regional_selections(matcher, groups, scenes, base, selections):
    """A default proxy hit cannot prove that an explicit platform exit still works."""
    for key, hosts in selections.items():
        choice = {key:'hy2'}
        programs = [policy(groups, scenes, base['transports'], overrides=choice)]
        if key in SERVICES:
            programs.append(activate(base, choice))
        for program in programs:
            actions = [r['outbound'] for r in program['order'] if (r['id'],r['part']) == (key,'names')]
            if actions != ['hy2']:
                raise ValueError('Regional override lost its outbound: ' + key)
            for host in sorted(hosts):
                if (matcher.evaluate(program, host=host) != (key,'proxy')
                        or matcher.evaluate(program, host=host, dns=True) != (key,'remote')):
                    raise ValueError(f'Regional policy obscures selected {key} at {host}')


def check_app_selections(matcher, groups, scenes, base):
    """Replay each independent choice and all choices together, including promoted services."""
    from routing_rules.checks.public_services import check_chatbox, first_hit
    from routing_rules.checks.route_dns_consistency import directions
    from routing_rules.policy import app_endpoints, public_web

    selectors = {host: row.get('selector', row['default']) for host, row in app_endpoints.witnesses()}

    def selected(keys):
        program = policy(groups, scenes, base['transports'], overrides=dict.fromkeys(keys, 'hy2'))
        # Matcher normalizes both default and hy2 to proxy. Check the selected
        # binding and its actual rendered route and DNS projection separately.
        for key in keys:
            bindings = [(r['outbound'], r['dns']) for r in program['order']
                        if (r['id'], r['part']) == (key, 'names')]
            if bindings != [('hy2', 'remote')]:
                raise ValueError('App override lost its hy2 route or remote DNS: ' + key)
        directions(render(program), program)
        check_chatbox(matcher, program, 'hy2/' + ','.join(keys))
        return program

    keys = sorted(set(selectors.values()))
    individual = {key: selected([key]) for key in keys}
    together = selected(keys)

    # The desktop and a manually selected core both prefer the child over its parent.
    def verdict(host):
        key = selectors[host]
        return first_hit(matcher, individual[key], 'hy2/' + key, host)

    app_endpoints.check_owners(verdict, desktop=True, overrides=public_web.OWNERS)
    app_endpoints.check_owners(lambda host: first_hit(matcher, together, 'hy2/all', host),
                               desktop=True, overrides=public_web.OWNERS)
    # Disabling the narrow website rule must expose the selected carrier,
    # not the aggregate region. The remaining international APIs stay separate.
    for program in (individual['PfChinamobileIntl'], together):
        fallback = {**program, 'order': [r for r in program['order'] if r['id'] != 'PfHkMobileWeb']}
        for host in public_web.MOBILE:
            if first_hit(matcher, fallback, 'carrier fallback', host) != ('PfChinamobileIntl', 'proxy'):
                raise ValueError('Incorrect international mobile fallback: ' + host)


def check_samples(clients, groups, scenes, transports):
    from routing_rules.checks.public_services import check_app_profile

    matcher = Matcher(clients, groups)
    programs = replay_programs(clients, groups, scenes, transports)
    check_app_selections(matcher, groups, scenes, programs['default'])
    from routing_rules.policy import oss_regions
    from routing_rules.checks.public_services import first_hit
    for selected in (False, True):
        overrides = {oss_regions.PARENT: 'hy2'}
        if selected:
            overrides[oss_regions.CHILD] = 'default'
        program = policy(groups, scenes, transports, overrides=overrides)
        oss_regions.check_owner(lambda host: first_hit(matcher, program, 'oss', host), selected)
        for owner, via in overrides.items():
            actual = [(r['outbound'], r['dns']) for r in program['order']
                      if (r['id'], r['part']) == (owner, 'names')]
            if actual != [(via, 'remote')]:
                raise ValueError('Wrong OSS outbound or DNS for ' + owner)
    report, failures = [], []
    def probe(mode, expected, category='platform', **query):
        winner, result = matcher.evaluate(programs[mode],**query)
        report.append(dict(profile=mode, test=category,query=query,expected=expected,winner=winner,actual=result))
        if result != expected:
            failures.append((mode,query,expected,winner,result))

    if matcher.groups.keys() & regional.GROUPS.keys():
        reviewed = regional.load_policy()
        selections = regional.check_catalog(matcher, scenes, reviewed)
        check_regional_selections(matcher, groups, scenes, programs['default'], selections)
        for host, target in regional.witnesses(reviewed).items():
            probe('default',target,'regional',host=host)
            probe('default','adg' if target=='direct' else 'remote','regional-dns',host=host,dns=True)
            probe('strict','direct' if target=='direct' else 'reject','regional-quic',host=host,udp=True)

    for host, out in CASES.items():
        probe('default',out,host=host)
        probe('default',{'proxy':'remote','direct':'adg','reject':'reject'}[out],'dns',host=host,dns=True)
    for name, program in programs.items():
        from routing_rules.security.ad_guards import BILI_ROLES
        check_app_profile(matcher, program, name, {})
        options = program['options']
        for h in BILI_ROLES:
            # Disabling the extra layer must preserve any independent base rejection.
            blocked = options['extra_ads'] or matcher.dataset('PfAdsSafe','names').matches(h,suffixes(h))
            probe(name,'reject' if blocked else 'direct','bili-ad',host=h)
            probe(name,'reject' if blocked else 'adg','bili-ad',host=h,dns=True)
        for h in ('www.bilibili.com','passport.bilibili.com','live.bilibili.com',
                  'api.bilibili.com','pay.bilibili.com','s1.hdslb.com','video.cm.bilibili.com'):
            probe(name,'direct','bili-service',host=h)
            probe(name,'adg','bili-service',host=h,dns=True)
        for chain, value, kind in wechat_cases():
            query = {'host':value} if kind=='domain' else {'ip':value}
            probe(name, 'direct','wechat-'+chain,udp=True,port=3478,protocol='stun',**query)
            if kind == 'domain':
                probe(name, 'adg','wechat-'+chain,dns=True,**query)
        for h in ('stun.qq.com','stun.miwifi.com','stun.weixin.qq.com'):
            probe(name,'direct','rtc-cn',host=h,port=3478,udp=True,protocol='stun')
        for h,port in [('stun.cloudflare.com',3478),('turn.cloudflare.com',443),
                       ('stun1.l.google.com',19302),('stun.services.mozilla.com',3478)]:
            probe(name,'reject' if options['reject_foreign_stun'] else 'proxy','rtc-world',host=h,port=port,udp=True)
        for ip,port,protocol in [('8.8.4.123',3478,''),('8.8.4.123',19302,''),('8.8.4.123',443,'stun'),
                                ('114.114.114.114',5349,'')]:
            probe(name,'reject' if options['reject_foreign_stun'] else 'proxy','rtc-ip',ip=ip,port=port,udp=True,protocol=protocol)
        for ip in ('100.64.0.1','100.127.255.254','192.168.8.1','10.144.0.3','fc00::1'):
            probe(name, 'direct', 'local',ip=ip,udp=True)
        for addr in ('8.8.8.8','1.1.1.1','2606:4700:4700::1111'):
            probe(name,'proxy' if name=='allow-doh' else 'reject','doh',ip=addr)
        for udp in (False,True):
            probe(name,'proxy' if name=='allow-doh' else 'reject','dot-doq',
                  host='unknown.example.invalid',udp=udp,port=853)
        for h in ('www.taobao.com','www.bilibili.com','www.12306.cn','pay.weixin.qq.com'):
            probe(name,'direct','domestic-quic',host=h,udp=True)
        probe(name,'reject' if options['block_foreign_quic'] else 'proxy','foreign-quic',host='www.youtube.com',udp=True)
        probe(name,'proxy','unknown-udp',host='unclassified.invalid',udp=True)
        probe(name,'proxy','foreign-tcp',host='www.youtube.com')
        probe(name,'proxy','domain-over-ip',host='www.youtube.com',ip='114.114.114.114')
        probe(name,'direct','domain-over-ip',host='www.taobao.com',ip='8.8.4.123')
        probe(name,'remote','unknown-dns',host='bogus.wechat.com.invalid',dns=True)
    probe('allow-doh','proxy','doh',host='dns.google')
    probe('allow-doh','direct','doh',host='doh.pub')
    if failures:
        raise ValueError(f'{len(failures)} routing regressions: {failures[:12]}')
    return {'schema':2,'tested':len(report),'by_profile':dict(Counter(r['profile'] for r in report)),
            'wechat':sum(r['test'].startswith('wechat-') for r in report),'cases':report}
