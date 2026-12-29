"""Opt-in selectors. Never import optional lists into the canonical data."""
import collections
import ipaddress
import re
from functools import lru_cache

from routing_rules.core.advertising import parents
from routing_rules.policy import github_actions
from routing_rules.clients.feeds import curated_rows, read
from routing_rules.extensions.inputs import ROOT, LOCK

DECLARATIONS = [item for name in ('games','network','services')
                for item in read(ROOT/f'policies/extension-{name}.json')['services']]
SERVICES = {g['id']:g for g in DECLARATIONS}
COMBO = ('global-pro','threat-mini','cn-app-lite')
COMBINED = 'balanced-combined'
EXCLUSIVE = (
    ('global-pro','global-pro-plus'),
    ('threat-mini','threat-medium'),
    ('native-tiktok','native-tiktok-extended'),
    ('doh-names','bypass-strict'),
    *( (COMBINED,x) for x in (*COMBO,'global-pro-plus','threat-medium') ),
)
PRESETS = {
    'balanced':[COMBINED],
    'native-android':['native-huawei','native-oppo-realme','native-samsung','native-vivo','native-xiaomi'],
    'encrypted-dns':['doh-names','doh-ip'],
    'messaging':[k for k in SERVICES if k.startswith('im-')],
    'games':[k for k in SERVICES if k.startswith('games-')],
    'downloads-cn':[k for k,v in SERVICES.items() if v.get('segment')=='download-cn'],
    'mesh':['mesh-zerotier','mesh-quickconnect','mesh-tailscale'],
    'cn-lite':['cn-video','cn-ecommerce','cn-iot-auto','cn-ai','cn-learning','cn-storage-mirrors'],
    'global-lite':['ai-openai','ai-claude','ai-gemini','dev-github','stream-youtube','stream-netflix'],
    'starter-cn':['cn-video','cn-ecommerce','cn-learning','cn-storage-mirrors','cn-ai',
                  'cn-iot-auto','cn-apple-cdn','brand-feishu-cn','brand-tesla-cn',
                  'games-mihoyo-cn','games-tencent-cn','games-netease-cn','games-ace-cn',
                  'games-steam-download-cn','games-xbox-download-cn','time-ntp-cn','bulk-storage-cn'],
    'starter-global':['ai-openai','ai-claude','ai-gemini','ai-copilot','dev-github','dev-gitlab',
                      'dev-docker','stream-youtube','stream-netflix','stream-spotify','stream-tiktok',
                      'im-telegram','im-telegram-dc','im-discord-voice','im-discord','im-whatsapp',
                      'im-signal','im-line','brand-google-fcm','payments-paypal'],
}
if len(DECLARATIONS)!=len(SERVICES):
    raise ValueError('Duplicate extension selector')


def stable(name, got, approved):
    if not approved or not got or got*4 < approved*3 or got*5 > approved*8:
        raise ValueError(f'Review upstream size: {name} ({got} versus {approved})')


def valid_domain(name):
    if not (3<=len(name)<=253 and '.' in name):
        return False
    # Reject IP-like strings, metacharacters and empty labels.
    return (not name.rsplit('.',1)[-1].isdigit() and
            all(re.fullmatch('[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?',v)
                for v in name.split('.')))


def minimized(rows):
    """An exact host does not imply its children. Suppress only true subsets."""
    suff = {v for k,v in rows if k=='domain_suffix'}
    return {(k,v) for k,v in rows if k not in ('domain','domain_suffix') or not any(
        p in suff and (p!=v or k=='domain') for p in parents(v))}


class Core:
    def __init__(self, pub):
        self.pub = pub
        self.clients = pub/'export/clients'
        self.dist = pub/'dist'
        self.groups = read(self.clients/'catalog.json')['groups']
        self.by_id = {g['id']:g for g in self.groups}
        self.base = read(self.clients/'policy.json')
        self.strict = read(self.clients/'strict-policy.json')
        if len(self.groups)!=len(self.by_id):
            raise ValueError('Ambiguous baseline')

    @lru_cache(maxsize=200)
    def rows(self, key):
        return curated_rows(read(self.clients/self.by_id[key]['files']['sing-box']))


def dlc_lines(inputs,key):
    data = (inputs/'dlc/data'/key).read_text(encoding='utf-8-sig')
    rows = [s.split('#', 1)[0].split() for s in data.splitlines()]
    rows = [r for r in rows if r]
    if key == 'github':
        # Case-folding a regexp first could turn a non-digit into a digit.
        rows = github_actions.normalize(rows)
    rows = [[term.lower() for term in row] for row in rows]
    stable(key,len(rows),LOCK['community'][key]['count'])
    return rows


def game_keys(core,inputs):
    includes = {line[0][8:].replace('-','') for tag in ('category-games-cn','category-games-!cn')
                for line in dlc_lines(inputs,tag) if line[0].startswith('include:')}
    extra = {'PfHoyoverse','PfRazer','PfNeteaseIntl','PfRiot','PfActivision','PfBlizzard',
             'PfRockstar','PfIllgames','Pf2kgames','anticheat-cn'}
    return sorted(k for k in core.by_id if k in extra
                  or k.lower().removeprefix('pf').replace('-','') in includes
                  or re.search(r'game|steam|playstation|xbox|nintendo|mihoyo|hoyoverse',k,re.I))


def parse_community(entries, policy, omitted):
    for line,*flags in entries:
        if any(t in flags for t in ('@ads','@telemetry','@ad','@tracking')):
            omitted['advertising_or_telemetry']+=1
            continue
        if line.startswith(('include:', 'regexp:', 'keyword:')):
            omitted[line.split(':',1)[0]]+=1
            continue
        kind = 'domain' if line.startswith('full:') else 'domain_suffix'
        host = line.removeprefix('full:').removeprefix('domain:')
        if not valid_domain(host):
            omitted['unsupported']+=1
            continue
        if ((policy=='proxy' and ('@cn' in flags or host.endswith(('.cn','.xn--fiqs8s'))))
                or (policy=='direct' and '@!cn' in flags)):
            omitted['region']+=1
            continue
        yield kind,host


def service_terms(core,inputs,s):
    data = set()
    counts = collections.Counter()
    policy = s.get('policy','direct' if s['family']=='mainland' else 'proxy')
    if not (s['source'].startswith('https://') or (ROOT/s['source']).is_file()):
        raise ValueError('Missing service attribution '+s['id'])
    for key in s.get('core',[]):
        for kind,v in core.rows(key):
            if kind in ('domain','domain_suffix') and valid_domain(v):
                data.add((kind,v))
            else:
                counts['unsupported_core']+=1
    for key in s.get('core_ip',[]):
        if key!='PfTelegram' or policy!='proxy':
            raise ValueError('Only dedicated Telegram addresses may enter messaging selectors')
        data.update((kind,v) for kind,v in core.rows(key) if kind in ('ipv4','ipv6'))
    for key in s.get('dlc',[]):
        data.update(parse_community(dlc_lines(inputs,key),policy,counts))
    if s['id'] == 'dev-github':
        github_actions.validate_projection(core.rows('PfGithub'))
        data.update(('domain', host) for host in github_actions.HOSTS - github_actions.LEGACY)
    for kind,source in [('domain','exact'),('domain_suffix','suffix')]:
        for host in s.get(source,[]):
            if not valid_domain(host):
                raise ValueError('Invalid reviewed host '+host)
            data.add((kind,host))
    if s.get('segment')=='download-cn':
        # No country-by-latency, broad Microsoft aliases, CDN IP or opportunistic discovery.
        reviewed = {r[0].removeprefix('full:').removeprefix('domain:') for key in s['evidence']
                    for r in dlc_lines(inputs,key) if '@cn' in r}
        for kind,value in data:
            if (kind,value) in core.rows('PfSteamDownloadCn') and s['id']=='games-steam-download-cn':
                continue
            if kind!='domain' or value not in reviewed:
                raise ValueError('Review unlabelled domestic game download '+value)
    inputs_used = sorted(set(s.get('dlc',[])+s.get('evidence',[])))
    if policy=='proxy' and any(v.endswith('.cn') for k,v in data):
        raise ValueError('Unreviewed .cn in international selector '+s['id'])
    result = minimized(data)
    if s['id'] == 'dev-github':
        github_actions.validate_projection(result)
    if not result or (policy=='direct' and any(k.startswith('ipv') for k,_ in result)):
        raise ValueError('Empty service or unverified direct CIDR')
    info = {'family':s['family'],'policy':policy,'probe':s['probe'],'source':s['source'],
            'core':s.get('core',[])+s.get('core_ip',[]),'community':inputs_used,
            'omitted':dict(counts),'duplicates':len(data)-len(result)}
    if 'segment' in s:
        info['segment'] = s['segment']
    return result,info


def service_sets(core,inputs):
    return {s['id']:service_terms(core,inputs,s) for s in DECLARATIONS}


def address_entries(networks):
    for n in networks:
        v = ipaddress.ip_network(n)
        yield 'ipv'+str(v.version), str(v)
