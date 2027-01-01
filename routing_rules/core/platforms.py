"""Generate a compact active LuCI policy plus searchable per-platform choices."""
from collections import defaultdict
from functools import cache
import json
import re

from routing_rules.policy.adapter import HERE, ReleaseCatalog
from routing_rules.policy import app_endpoints, github_actions, oss_regions
from routing_rules.core.category_order import collection, mainland_only, order_children, sort_platforms
from routing_rules.core.sources import ROOT, DIST
from routing_rules.mainland.registry import service_hosts
from routing_rules.security.web_access import PRE_AD
from routing_rules.security.web_controls import controls

catalog = ReleaseCatalog()
source = json.loads((HERE / 'source-tags.json').read_text(encoding='utf8'))['files']
DIRECT_TAGS = ['geosite:google@cn', 'geosite:microsoft@cn', 'geosite:apple@cn', 'geosite:steam@cn', 'geosite:nintendo@cn', 'geosite:riot@cn', 'geosite:jetbrains@cn', 'geosite:adobe@cn', 'geosite:category-ai-cn', 'geosite:douyin', 'geosite:bilibili', 'geosite:tencent', 'geosite:chaoxing', 'geosite:4399']
preferred = {
    key: name for line in '''
youtube|YouTube
google|Google
google-gemini|Google Gemini
google-play|Google Play
google-scholar|Google Scholar
android|Android
googlefcm|Google FCM
openai|OpenAI · ChatGPT
anthropic|Anthropic · Claude
xai|xAI · Grok
perplexity|Perplexity
huggingface|Hugging Face
cursor|Cursor
github|GitHub
github-copilot|GitHub Copilot
github1s|GitHub1s
gitlab|GitLab
docker|Docker
jetbrains|JetBrains
steam|Steam 全球
epicgames|Epic Games
playstation|PlayStation
xbox|Xbox
nintendo|Nintendo
riot|Riot Games
blizzard|Blizzard
ea|Electronic Arts
ubisoft|Ubisoft
gog|GOG
disney|Disney+
netflix|Netflix
primevideo|Amazon Prime Video
spotify|Spotify
apple-music|Apple Music
apple-tvplus|Apple TV+
apple|Apple
icloud|iCloud
apple-dev|Apple Developer
telegram|Telegram
discord|Discord
twitter|X · Twitter
reddit|Reddit
meta|Meta
facebook|Facebook
instagram|Instagram
whatsapp|WhatsApp
threads|Threads
messenger|Messenger
twitch|Twitch
slack|Slack
notion|Notion
zoom|Zoom
microsoft|Microsoft
onedrive|OneDrive
bing|Bing
linkedin|LinkedIn
amazon|Amazon
aws|Amazon Web Services
azure|Azure
cloudflare|Cloudflare
wikimedia|Wikimedia · Wikipedia
atlassian|Atlassian
figma|Figma
dropbox|Dropbox
adobe|Adobe
'''.strip().splitlines() for key, name in [line.split('|')]
}
missing = set(preferred) - set(catalog.site)
if missing:
    raise ValueError(missing)

def dump(name, obj):
    (DIST / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf8')

def includes(tag):
    for raw in source.get(tag, '').splitlines():
        line = raw.partition('#')[0].strip()
        if line.startswith('include:'):
            target, *attrs = line[8:].split()
            yield target, attrs

def mainland_branches(tag, out):
    for child, attributes in includes(tag):
        if child in out or any(a in ('@cn', '@!cn','@-cn') for a in attributes):
            continue
        out.add(child)
        mainland_branches(child, out)

mainland = set()
mainland_branches('geolocation-cn', mainland)
for tag in catalog.site:
    if tag.startswith('category-') and tag.endswith('-cn'):
        mainland_branches(tag, mainland)
mainland.update(('mihoyo-cn', 'apple-cn', 'google-cn', 'cloudflare-cn', 'aws-cn', 'hsbc-cn', 'feishu'))

@cache
def fingerprint(tag, attr=''):
    return frozenset(catalog.entries(tag).get(attr, ()))

def id_for(name):
    return 'Pf' + ''.join(s.capitalize() for s in re.findall(r'[a-z0-9]+', name))

rows = []
def row(name, label, domains, pos, action='default', ips=(), rank=0, aliases=()):
    r = {'id': id_for(name), 'label': label, 'domains': domains, 'ips': list(ips),
         'outbound': action, 'position': pos, 'rank': rank, 'aliases':list(aliases)}
    rows.append(r)
    return r

def render(entries):
    # PassWall2 accepts "regexp:" but treats "keyword:foo" as a literal string
    # including the prefix. An unanchored, escaped regex preserves substring rules.
    names = ('regexp','regexp','domain','full')
    return sorted(f'{names[k]}:{re.escape(v) if k==0 else v}' for k,v in entries)

def early(key, label, domains, rank=0):
    return row(key,label,domains,'before_world',rank=rank)

local_names = (ROOT / 'domains/direct.txt').read_text(encoding='utf8').splitlines()
row('local-direct','自定义直连',['domain:'+s for s in local_names]+['full:'+s for s in sorted(PRE_AD)],
    'before_world','direct',rank=-100000)['locked'] = True
education=json.loads((ROOT/'policies/education.json').read_text(encoding='utf8'))['groups']
for key,group in education.items():
    domain_list=['domain:'+host for host in group['domain_suffix']]+['full:'+host for host in group['domain']]
    domain_list+=['geosite:'+v for v in group['geosite']]
    row('education-'+key,{'bistu':'BISTU','chaoxing':'超星学习通'}[key],
        domain_list,'before_world','direct',group['ip_cidr'],rank=-99990)['locked']=True
from routing_rules.policy import public_web
from routing_rules.policy.protected_services import (
    PRECEDENCE, as_passwall, bind_late_entries, overseas_terms, wechat, terms as protected_terms,
)
wx_domains, wx_ips = as_passwall(wechat())
row('wechat', '微信 · 消息、支付与通话', wx_domains, 'before_world',
    'direct', wx_ips, rank=-99995)['locked'] = True
for offset, service in enumerate(PRECEDENCE['passwall']):
    names, addresses = as_passwall(protected_terms(service))
    row(service['key'], service['label'], names, 'before_world',
        service['outbound'], addresses, rank=-500 + offset)
# Website routes follow the filter boundary. Do not register them as protected services.
for offset, service in enumerate(public_web.SERVICES):
    names, _ = as_passwall(protected_terms(service))
    row(service['key'], service['label'], names, 'before_world',
        service['outbound'], rank=-450 + offset)
row('ads-safe','广告与跟踪', ['rule-set:local:/usr/share/routing-rules/current/ads.srs'],
    'before_world','reject',rank=-99000)

for offset, (key, label, domains_, aliases_) in enumerate(controls(catalog)):
    row(key, label, domains_, 'before_world', 'inherit', rank=-99300+offset,aliases=aliases_)

# Depot CDN hosts only. Shared Akamai, Steam web, community and login endpoints
# continue to use their own group. CN service aliases must precede steamcontent.com.
row('steam-download-cn','Steam 大陆下载',[
    'domain:content.steamchina.com','full:alibaba.cdn.steampipe.steamcontent.com',
    'domain:dl.steam.clngaa.com','domain:st.dl.bscstorage.net','domain:st.dl.eccdnx.com',
    'domain:st.dl.pinyuncloud.com','full:lv.queniujq.cn','full:xz.pphimalayanrt.com',
    'domain:client-update.queniuqe.com','domain:steampipe.steamcontent.tnkjmec.com'],
    'before_world','direct',rank=-101)
row('steam-download-world','Steam 全球下载',[
    'domain:steamcontent.com','full:steampipe.akamaized.net','full:steampipe-kr.akamaized.net',
    'full:steampipe-partner.akamaized.net','domain:steam.cdn.on.net','domain:steam.cdn.orcon.net.nz',
    'domain:steam.cdn.slingshot.co.nz','domain:steam.cdn.webra.ru'],
    'before_world','default',rank=-100)

early('capcut','CapCut',['domain:capcut.com','domain:capcutcdn-us.com'])
early('wetv','WeTV',['full:wetv.qq.com','domain:wetv.vip'])
early('gstatic','Google 静态资源',['domain:www.gstatic.com','domain:ssl.gstatic.com','domain:fonts.gstatic.com'])
early('hoyoverse','HoYoverse',['geosite:hoyoverse'])
early('iqiyi-intl','iQIYI 国际版',['geosite:iqiyi@!cn','domain:international.iqiyi.com'])
early('tiktok','TikTok',['geosite:tiktok'])
early('bilibili-intl','Bilibili 国际版',['geosite:bilibili@!cn'])
row('steam-store','Steam 商店',['full:store.steampowered.com'],'before_proxyfront','inherit',rank=-2)
row('steam-community','Steam 社区',['domain:steamcommunity.com'],'before_proxyfront','inherit',rank=-2)
subservices = json.loads((ROOT / 'policies/subservices.json').read_text(encoding='utf8'))
for name, service in subservices.items():
    terms = [kind + ':' + host for kind in ('full', 'domain') for host in service.get(kind, [])]
    row(name, service['label'], terms, 'before_proxyfront', 'inherit', rank=-3)
row('github-telemetry','GitHub · 遥测',['geosite:github@telemetry'],'before_proxyfront','inherit',rank=-3)
early('tencent-games-intl','腾讯游戏国际',['geosite:tencent-games@!cn'])
early('lark-global','Lark 全球',['geosite:lark-global'])
early('webnovel','Webnovel',['geosite:webnovel'])
early('youku-intl','Youku 国际版',['geosite:youku@!cn'])

# Keep the same selectors available for international divisions of mainland brands.
foreign_departments = defaultdict(list)
claimed = {r['domains'][0][8:] for r in rows if r['domains'][0].startswith('geosite:')}
for name in sorted(catalog.site):
    if collection(name) or name in ('alphabet', 'google'):
        continue
    part = fingerprint(name,'!cn')
    if part:
        foreign_departments[part].append(name)
domestic_foreign_rules = set()
department_rows = []
for keys, brands in sorted(foreign_departments.items(), key=lambda pair:len(pair[0])):
    domestic_foreign_rules.update(keys)
    if any(t + '@!cn' in claimed or t in claimed for t in brands):
        continue
    names = sorted(brands,key=lambda t:(t not in mainland,len(t),t))
    name = names[0]
    pure = keys == fingerprint(name)
    action = 'default' if name in ('alibaba','tencent','bytedance','netease','sina','qcloud') else 'inherit'
    choice = row(name if pure else name+'-intl',name+' 国际业务',['geosite:'+name+'@!cn'],'before_world',
                 action,rank=-1 if name=='bilibili-cdn' else 100+len(keys),aliases=names[1:])
    department_rows.append(choice)

# Service- or provider-specific regional exceptions must precede global brands.
# A single list of typed, deduplicated entries keeps geoview startup costs low.
extra_world = domestic_foreign_rules.copy()
for r in rows:
    if r['outbound'] == 'inherit':
        continue
    for expression in r['domains']:
        if expression.startswith('geosite:'):
            tag, _, attr = expression[8:].partition('@')
            extra_world -= fingerprint(tag, attr)
# Keep the stable ID and all earlier selectable service routes. These public
# endpoints otherwise fall through to the broad geosite:cn domain set.
reviewed_world, _ = as_passwall(overseas_terms())
world_terms = sorted(set(render(extra_world)).union(reviewed_world))
if world_terms:
    row('overseas-region','其他已标注海外业务',world_terms,'before_world',rank=99999)

domestic_exceptions = set()
for tag in catalog.site:
    if not collection(tag):
        domestic_exceptions.update(fingerprint(tag,'cn'))
for expr in DIRECT_TAGS:
    if expr.startswith('geosite:'):
        tag, _, attr = expr[8:].partition('@')
        domestic_exceptions -= fingerprint(tag, attr)
mainland_service_exceptions=['domain:battlenet.com.cn','domain:dungeonkeeper.cn','domain:dungeonkeeper.com.cn',
                             'full:captive.apple.com']
mainland_service_exceptions.extend('full:' + host for host in service_hosts())
# The existing BISTU and Chaoxing selectors keep their independent identities.
# Mirror the remaining education entries in the portable direct policy for
# consumers that do not attach the router's first-priority education SRS.
education_source = json.loads((DIST/'education-direct.json').read_bytes())
prior_terms = set()
prior_networks = set()
for group in education.values():
    prior_terms.update((2, h) for h in group['domain_suffix'])
    prior_terms.update((3, h) for h in group['domain'])
    for tag in group['geosite']:
        prior_terms.update(fingerprint(tag))
    prior_networks.update(group['ip_cidr'])
national_terms, national_networks = set(), set()
domain_kinds = ('domain_keyword', 'domain_regex', 'domain_suffix', 'domain')
for matcher in education_source['rules']:
    [(kind, values)] = matcher.items()
    if kind == 'ip_cidr':
        national_networks.update(values)
    else:
        national_terms.update((domain_kinds.index(kind), value) for value in values)
regional_domains = ['geosite:geolocation-cn'] + DIRECT_TAGS + mainland_service_exceptions + render(domestic_exceptions)
regional_domains.extend(render(national_terms - prior_terms))
row('domestic-region','已标注中国服务',list(dict.fromkeys(regional_domains)),
    'before_directfront','direct',sorted(national_networks - prior_networks))

# For very broad affiliate collections, narrower services must precede parents. The
# count of upstream filters also orders independent children with no include edge.
early_names = {x['id'] for x in rows}
def excluded_tag(tag):
    if tag == 'mihoyo':
        return 'split: mainland / HoYoverse'
    if collection(tag):
        return 'category'
    if id_for(tag) in early_names:
        return 'early'
    if tag in mainland:
        return 'mainland'
    if tag.endswith('-cn'):
        return 'mainland'
    if mainland_only(fingerprint(tag), fingerprint(tag, 'cn'), fingerprint('geolocation-cn'),
                     fingerprint('cn'), fingerprint('geolocation-!cn')):
        return 'mainland'
    return None

groups = defaultdict(list)
index = {}
for tag in sorted(catalog.site):
    reason = excluded_tag(tag)
    if tag in preferred:
        reason = None
    if reason:
        index[tag] = reason
        continue
    groups[fingerprint(tag)].append(tag)
for entries, names in sorted(groups.items(), key=lambda t: (len(t[0]),t[1][0])):
    tag = min(names, key=lambda n: (n not in preferred, len(n), n))
    rank = github_actions.source_weight(entries) if tag == 'github' else len(entries)
    if tag in ('cloudflare','akamai','fastly','aws','azure'):
        # Shared infrastructure is frequently present in consumer-service lists.
        rank = 11000 + rank
    if tag in ('amazon','microsoft','alphabet'):
        rank = 20000 + rank
    label = preferred.get(tag,tag)
    ip_groups={'telegram':'telegram','twitter':'twitter','netflix':'netflix',
               'google':'google-service','github':'github-family','meta':'facebook'}
    ips = ['geoip:'+ip_groups[tag]] if tag in ip_groups else []
    action = 'hy2' if tag == 'youtube' else 'default' if tag in preferred else 'inherit'
    r = row(tag,label,['geosite:'+tag], 'before_proxyfront',action,ips,rank,sorted(set(names)-{tag}))
    if tag == 'twitter':
        r['aliases'].append('X / Twitter (Grok → xAI)')
    for n in names:
        index[n] = r['id']

row('domains-cn','国内域名兜底',['geosite:cn'],'before_cn','direct',rank=1000)
row('domains-world','海外域名兜底',['geosite:geolocation-!cn'],'before_cn','default',rank=2000)
order = {key:i for i,key in enumerate(['before_world','before_directfront','before_proxyfront','before_cn'])}
# A registry, group company or shared CDN can subsume multiple independently
# selected products. Keep these optional selectors behind the products.
late = PRECEDENCE['late_services']
for r in rows:
    if r['id'] in late:
        if r['position']!='before_proxyfront' or r['outbound']!='inherit':
            raise ValueError('Review broad service scope '+r['id'])
        r['rank']=100000000+late.index(r['id'])
sort_platforms(rows, order)
rows = order_children(rows, index, includes, late)
seen = set()
for i,r in enumerate(rows):
    if r['id'] in seen:
        raise ValueError('Duplicate id ' + r['id'])
    seen.add(r['id'])
    r['rank'] = i + 1
    if not r['domains'] or any('\n' in entry for entry in r['domains']):
        raise ValueError(r)
app_endpoints.bind(rows)
oss_regions.bind(rows)
bind_late_entries(rows)
# Expand the explicit account inventory only after computing platform order.
github_actions.check_meta(json.loads((HERE / 'github-meta.json').read_bytes()))
github, = [r for r in rows if r['id'] == 'PfGithub']
if github['domains'] != ['geosite:github'] or github['outbound'] != 'default':
    raise ValueError('Missing active GitHub platform')
github['domains'] = github_actions.project(fingerprint('github'), render)
active = [r for r in rows if r['outbound'] != 'inherit']
choices = [r for r in rows if r['outbound'] == 'inherit']
dump('policy.json',active)
dump('catalog.json',choices)
dump('tag-index.json',index)
print(f'{len(catalog.site)} GeoSite tags, {len(catalog.ip)} GeoIP groups; {len(active)} active, {len(choices)} available separately')
