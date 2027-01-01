"""Verify category integrity, platform precedence and the compiled sing-box rules."""
from functools import cache
import ipaddress
import json
import subprocess
import sys
from routing_rules.policy.adapter import ReleaseCatalog
from routing_rules.policy import app_endpoints, github_actions, public_web
from routing_rules.core.geo import cidrs
from routing_rules.core.regex_compat import python_regex
from routing_rules.core.sources import DIST, ROOT
from routing_rules.mainland.registry import service_hosts
from routing_rules.policy.protected_services import late_entries, overseas_terms
from routing_rules.security.web_access import PRE_AD
from routing_rules.security.web_controls import check_catalog

db=ReleaseCatalog()
def load(name):
    return json.loads((DIST/name).read_text(encoding='utf8'))

rows=load('policy.json')
choices=load('catalog.json')
check_catalog(db, rows, choices)
direct_terms=(ROOT/'domains/direct.txt').read_text().splitlines()
if len({r['id'] for r in rows+choices})!=len(rows+choices):
    raise ValueError('Duplicate rule ID')
for r in rows+choices:
    for item in r['domains']+r['ips']:
        if item.startswith('geosite:'):
            n,_,a=item[8:].partition('@')
            if not db.entries(n).get(a): raise ValueError('Missing GeoSite '+item)
        elif item.startswith('geoip:') and item[6:] not in db.ip: raise ValueError('Missing GeoIP '+item)

@cache
def tag_index(spec):
    n,_,a=spec.partition('@')
    vals=db.entries(n)[a]
    return vals,[v for k,v in vals if k==0],[python_regex(v) for k,v in vals if k==1]

@cache
def match_tag(spec,host):
    vals,keywords,patterns=tag_index(spec)
    parts=host.split('.')
    if (3,host) in vals or any((2,'.'.join(parts[i:])) in vals for i in range(len(parts))):
        return True
    return any(v in host for v in keywords) or any(p.search(host) for p in patterns)

ad_source=load('ads.json')['rules']
ad_suffixes={h for rule in ad_source for h in rule.get('domain_suffix',[])}
ad_exact={h for rule in ad_source for h in rule.get('domain',[])}

def hit(expr,h):
    k,v=expr.split(':',1)
    if k=='geosite': return match_tag(v,h)
    if k=='domain': return h==v or h.endswith('.'+v)
    if k=='full': return h==v
    if k=='regexp': return python_regex(v).search(h) is not None
    if k=='keyword': raise ValueError('PassWall2 treats keyword: as literal text; emit an escaped regexp')
    if k=='rule-set' and v=='local:/usr/share/routing-rules/current/ads.srs':
        parts=h.split('.')
        return h in ad_exact or any('.'.join(parts[i:]) in ad_suffixes for i in range(len(parts)))
    raise ValueError('Unknown domain expression in precedence check: '+expr)

def choose(host, enabled=None):
    for r in (rows if enabled is None else enabled):
        if any(hit(e,host) for e in r['domains']): return r['id']
    return 'Default'

for host in PRE_AD:
    if choose(host)!='PfLocalDirect' or choose('child.'+host)=='PfLocalDirect':
        raise ValueError('Priority exception was lost or widened: '+host)

for kind, name in overseas_terms():
    for host in [name] + (['conn.' + name] if kind == 'domain_suffix' else []):
        selected = choose(host)
        if not any(r['id'] == selected and r['outbound'] in ('default', 'hy2') for r in rows):
            raise ValueError(f'Overseas service fell through to {selected}: {host}')

# The alternative of matching only an IP or final proxy can silently send a
# known overseas service over the other line. An explicit user choice still wins.
late = late_entries()
late_choices = {r['id']: r for r in choices if r['id'] in late.values()}
activated = sorted(rows + list(late_choices.values()), key=lambda r: r['rank'])
for host, selector in late.items():
    selected = sorted(rows + [late_choices[selector]], key=lambda r: r['rank'])
    if (choose(host) != 'PfDomainsWorld' or choose(host, selected) != selector
            or choose(host, activated) != selector):
        raise ValueError('Check the world fallback and selected platform for ' + host)

# Check the canonical parent, individual overrides and the full set of selected
# children. A remote DNS response alone would not prove the correct exit won.
app_choices = {r['id']:r for r in choices if r['id'] in app_endpoints.BASE}
all_selected = sorted(rows+list(app_choices.values()), key=lambda r:r['rank'])
for host, definition in app_endpoints.witnesses():
    parent = definition['default']
    child = definition.get('selector', parent)
    enabled = rows if child == parent else sorted(rows+[app_choices[child]], key=lambda r:r['rank'])
    normal, one, all_on = rows, enabled, all_selected
    if host in public_web.MOBILE:
        if any(choose(host, items) != 'PfHkMobileWeb' for items in (normal, one, all_on)):
            raise ValueError('Carrier website lost priority over shared platform: ' + host)
        normal, one, all_on = ([r for r in items if r['id'] != 'PfHkMobileWeb']
                               for items in (normal, one, all_on))
    if choose(host,normal) != parent or choose(host,one) != child or choose(host,all_on) != child:
        raise ValueError('Check app owner in the active policy or catalog: '+host)
    if choose(host+'.example.invalid', all_selected) != 'Default':
        raise ValueError('App domain boundary changed: '+host)

for host, (owner, _) in public_web.OWNERS.items():
    if (choose(host) != owner or choose(host, all_selected) != owner
            or choose(host + '.example.invalid') == owner
            or (owner != 'PfCiticsHk' and choose('probe.' + host) == owner)):
        raise ValueError('Incorrect public web host boundary or priority: ' + host)

from routing_rules.policy import oss_regions
for host in oss_regions.witnesses():
    if (choose(host) != oss_regions.PARENT or choose(host, all_selected) != oss_regions.CHILD
            or choose(host + '.example.invalid', all_selected) != 'Default'):
        raise ValueError('Check regional public OSS order or hostname boundary for ' + host)

for host in service_hosts():
    if choose(host) != 'PfDomesticRegion':
        raise ValueError(f'Mainland service lost its direct route: {host}')
    if choose(host + '.example.invalid') != 'Default':
        raise ValueError(f'Mainland hostname matched outside its DNS boundary: {host}')

# Installing a catalog release must preserve the active parent until a child is
# selected. With every child enabled, each office, media or API hostname must
# still reach the intended rule and leave shared and China endpoints alone.
child_cases = {
    'PfGoogleGmail': ('PfGoogle', ['mail.google.com', 'smtp.gmail.com', 'gmail.googleapis.com']),
    'PfGoogleDrive': ('PfGoogle', ['drive.google.com', 'drive.usercontent.google.com', 'driveactivity.googleapis.com']),
    'PfGoogleMaps': ('PfGoogle', ['maps.google.com', 'maps.gstatic.com', 'places.googleapis.com']),
    'PfYoutubeMusic': ('PfYoutube', ['music.youtube.com']),
    'PfMicrosoft365': ('PfMicrosoft', ['www.office.com', 'm365.cloud.microsoft', 'excel.officeapps.live.com']),
    'PfAdobeActivation': ('PfAdobe', ['activate.adobe.com', '3dns-1.adobe.com']),
}
subrules = {r['id']: r for r in choices if r['id'] in {*child_cases, 'PfGithubTelemetry'}}
assert set(subrules) == {*child_cases, 'PfGithubTelemetry'}
enabled = sorted(rows+list(subrules.values()), key=lambda r:r['rank'])
for child, (parent, hosts) in child_cases.items():
    for host in hosts:
        assert choose(host)==parent, (host, 'expected parent', parent, choose(host))
        assert choose(host,enabled)==child, (host, 'expected selected child', child, choose(host,enabled))
        assert choose(host+'.example.invalid',enabled)=='Default'
protected = ['accounts.google.com','www.googleapis.com','lh3.googleusercontent.com','fonts.gstatic.com',
             'rr2---sn-a5mekn7e.googlevideo.com','i.ytimg.com','login.microsoftonline.com','login.partner.microsoftonline.cn',
             'outlook.office365.com','onedrive.live.com','github.com','avatars.githubusercontent.com',
             'fonts.googleapis.com','bistu.edu.cn','www.chaoxing.com','www.taobao.com']
for host in protected:
    assert choose(host,enabled)==choose(host), (host, 'existing policy shadowed by subservice')
game_rows = [r for r in choices if r['id'] in ('PfPeppy','PfOsu')]
game_enabled = sorted(rows + game_rows, key=lambda r:r['rank'])
if choose('osu.ppy.sh',game_enabled) != 'PfOsu' or choose('ppy.sh',game_enabled) != 'PfPeppy':
    raise ValueError('Game subservice shadowed by a provider suffix')
for host in ('certs.apple.com','crl.apple.com','ocsp.apple.com','ocsp2.apple.com','valid.apple.com'):
    if choose(host,enabled) != 'PfDomesticRegion':
        raise ValueError('Apple certificate service left its regional route: ' + host)
for host in ('wx.qq.com','weixin.qq.com','open.weixin.qq.com','wechat.com','stun.weixin.qq.com',
             'servicewechat.com','api.mch.weixin.qq.com','dns.weixin.qq.com'):
    assert choose(host,enabled)=='PfWechat', (host, 'WeChat exemption')
for host in ('www.deepseek.com',
             'game.bilibili.com','www.4399.com','map.baidu.com'):
    assert choose(host,enabled)=='PfDomesticRegion', (host, 'mainland service')
for host in ('x.com','api.x.com'):
    assert choose(host,enabled)=='PfTwitter', (host, 'X / Twitter')
without_ads=[r for r in enabled if r['id']!='PfAdsSafe']
for host in ('collector.github.com', 'cafe.github.com'):
    assert choose(host,without_ads)=='PfGithubTelemetry'
    assert choose(host,enabled) in ('PfGithubTelemetry','PfAdsSafe')

@cache
def base_winner(host,ads_enabled=True):
    for r in rows:
        if not ads_enabled and r['id']=='PfAdsSafe': continue
        if any(hit(e,host) for e in r['domains']): return r
    return {'id':'Default','rank':float('inf')}

ad_conditional=[]
for option in choices:
    examples=set()
    for expr in option['domains']:
        kind,value=expr.split(':',1)
        if kind=='geosite':
            name,_,attr=value.partition('@')
            examples.update(('www.'+v if k==2 else v) for k,v in db.entries(name)[attr] if k in (2,3))
        elif kind in ('full','domain'):
            examples.add(value)
    witnesses=sorted(examples,key=lambda s:(len(s),s))
    if any(base_winner(h)['rank']>=option['rank'] for h in witnesses): continue
    if any(base_winner(h)['id']=='PfAdsSafe' and base_winner(h,False)['rank']>=option['rank'] for h in witnesses):
        ad_conditional.append(option['id'])
    else:
        raise ValueError('Unreachable platform selector: '+option['id'])
print('Optional selectors with a tested reachable host:',len(choices)-len(ad_conditional),
      'with ad blocking enabled;',len(ad_conditional),'require the ad group disabled:', ', '.join(ad_conditional))

for label,targets in {
        'PfYoutube':['youtube.com','i.ytimg.com','rr2---sn-a5mekn7e.googlevideo.com'],
        'PfTiktok':['tik-tokapi.com','www.tiktok.com'],
        'PfGithub':['avatars.githubusercontent.com'],
        'PfSteamDownloadCn':['cdn-ali.content.steamchina.com','alibaba.cdn.steampipe.steamcontent.com','st.dl.bscstorage.net'],
        'PfSteamDownloadWorld':['cache1-lax1.steamcontent.com','steampipe.akamaized.net'],
        'PfSteam':['store.steampowered.com','steamcommunity.com','login.steampowered.com'],
        'PfDomesticRegion':['login.partner.microsoftonline.cn','officecdn.microsoft.com','dl.google.com',
                            'www.google.cn','www.apple.com.cn','steamchina.com','www.csgo.com.cn',
                            'www.dota2.com.cn','www.nintendoswitch.com.cn','lpl.com.cn','www.dungeonkeeper.com.cn',
                            'cdn.jetbrains.com','www.adobedc.cn','captive.apple.com','www.apple.com','support.apple.com'],
        'PfOpenai':['chatgpt.com'],'PfLocalDirect':direct_terms+['www.'+x for x in direct_terms],
        'PfAdsSafe':['analytics.tiktok.com','hm.baidu.com','adnxs.com','abc.adnxs.com'],
        'Default':['fake'+x for x in direct_terms]+[x+'.example.invalid' for x in direct_terms],
    }.items():
    for host in targets:
        actual=choose(host)
        if actual!=label: raise ValueError(f'{host}: expected {label}, got {actual}')
for label,value in [('telegram','149.154.167.51'),('telegram','2001:67c:4e8:f004::a'),('private','10.0.0.1'),('cn','223.5.5.5'),('cn','2400:3200::1')]:
    if not any(ipaddress.ip_address(value) in net for net in cidrs(db.ip[label])):
        raise ValueError('GeoIP regression for '+label)

def srs_match(host, name='cn-supplement.srs'):
    result=subprocess.run([sys.argv[1],'--disable-color','rule-set','match','-f','binary',str(DIST/name),host],text=True,capture_output=True)
    msg=(result.stdout+result.stderr).lower()
    if 'not match' in msg or 'no rule matched' in msg: return False
    if result.returncode==0 and 'match rules.' in msg: return True
    if result.returncode==0 and not msg.strip(): return False
    raise ValueError(f'Unexpected sing-box match response: {msg}')
for name in direct_terms:
    if not srs_match(name) or not srs_match('www.'+name) or srs_match('fake'+name) or srs_match(name+'.example.invalid'):
        raise ValueError('SRS suffix semantics changed')
for name in ('airasia.com','galaxymacau.com','nikke-global.com'):
    if srs_match(name): raise ValueError('Unverified domestic candidate activated')
for host in ['bistu.edu.cn','vpn.bistu.edu.cn','chaoxing.com','www.cldisk.com','211.82.96.101']:
    if not srs_match(host,'education-direct.srs') or not srs_match(host): raise ValueError('Education rules missing')
for host in ['fakebistu.edu.cn','xuexitong.com.example.invalid']:
    if srs_match(host,'education-direct.srs'): raise ValueError('Education suffix boundary regression')
for host in ('shanghai.nyu.edu','www.nyu.edu','shanghai.nyu.edu.example.invalid'):
    expected = host == 'shanghai.nyu.edu'
    if srs_match(host,'education-direct.srs') != expected or srs_match(host) != expected:
        raise ValueError('University hostname boundary regression: '+host)
    if expected and choose(host) != 'PfDomesticRegion':
        raise ValueError('University hostname missing from active direct policy: '+host)
for host in ('googleads.g.doubleclick.net','pagead2.googlesyndication.com','adnxs.com','abc.adnxs.com','analytics.tiktok.com','hm.baidu.com'):
    if not srs_match(host,'ads.srs'): raise ValueError('Advertising coverage missing: '+host)
for host in ('adnxs.com.example.invalid','www.chaoxing.com','vpn.bistu.edu.cn','www.youtube.com','i.ytimg.com',
             'avatars.githubusercontent.com','captive.apple.com','github.com','store.steampowered.com','www.tiktok.com',
             '1.1.1.1','8.8.8.8','104.16.1.1','2606:4700:4700::1111','2001:4860:4860::8888',*direct_terms):
    if srs_match(host,'ads.srs'): raise ValueError('Advertising false positive: '+host)
from routing_rules.core.advertising import parse_light
fixture=['||track.example^','@@||login.example^','||disabled.example^$badfilter','||conditional.example^$third-party','||asset.example/path','/track/']
assert parse_light(fixture)==({'track.example'},{'login.example','disabled.example'})
try: parse_light(['@@/exception/'])
except ValueError: pass
else: raise ValueError('Unhandled allowlist would be ignored')

from routing_rules.core.platform_ips import data
def assert_disjoint(group, nets):
    from routing_rules.core.supplement import intervals,intersection
    a,b=intervals(cidrs(db.ip[group])),intervals(nets)
    if any(next(intersection(a[v],b[v]),None) is not None for v in (4,6)): raise ValueError('Unexpected shared IP in '+group)
assert_disjoint('google-service',[ipaddress.ip_network(v) for p in data('google-cloud.json')['prefixes'] for k,v in p.items() if k in ('ipv4Prefix','ipv6Prefix')])
gh=data('github-meta.json')
for host in github_actions.check_meta(gh):
    if choose(host) != 'PfGithub':
        raise ValueError('GitHub Actions storage missed its selector: '+host)
assert_disjoint('github-family',[ipaddress.ip_network(s) for k in ('actions','actions_macos','codespaces','pages') for s in gh[k]])
cv=load('platform-coverage.json')['platforms']
assert len(cv)==len(rows+choices) and {c['id'] for c in cv}=={r['id'] for r in rows+choices}
for c in cv:
    if c['id'] in ('PfYoutube','PfSteamDownloadCn','PfSteamDownloadWorld','PfGithubCopilot','PfCloudflare'):
        if c['route_ip_rules']: raise ValueError('Shared IP assigned to '+c['id'])
    if c['id'] in ('PfGoogle','PfGithub','PfMeta','PfTelegram','PfNetflix','PfTwitter'):
        if min(c['ipv4_prefixes'],c['ipv6_prefixes'])<1: raise ValueError('Missing IP family for '+c['id'])
print('Verified GeoIP, GeoSite, all platform references, Steam boundaries and compiled SRS')
