"""Opt-in software and privacy controls. Never infer a company-wide block."""
from datetime import date
from pathlib import Path
import json
import re
from urllib.parse import urlsplit

from routing_rules.core.advertising import parents
from routing_rules.policy.protected_services import protected_hosts
from routing_rules.core.sources import ROOT
from routing_rules.security.web_access import HOST, records

PREFIX = 'PfOpt'
# Only these manually reviewed, single-purpose zones can include children.
# Refreshing a tag may add exact hosts, never a new suffix, regex or IP address.
ZONES = set("""
2345cdn.net onlinedown.net downza.cn pcsoft.com.cn 188soft.com duote.com pc6.com
downcc.com downxia.com cnzz.com google-analytics.com clarity.ms doubleclick.net
doubleclick.cn adnxs.com criteo.com criteo.net googlesyndication.com talkingdata.net
appsflyersdk.com openinstall.io ingest.sentry.io ingest.us.sentry.io ingest.de.sentry.io
""".split())
CORE = set("""
qq.com baidu.com sina.com.cn 163.com 360.cn 360.com 360safe.com 360scdn.com
tencent.com taobao.com microsoft.com apple.com google.com github.com xiaomi.com
aliyun.com aliyuncs.com cloudflare.com amazonaws.com cloudfront.net gitlab.com
github.io githubusercontent.com alicdn.com qpic.cn gstatic.com mi.com miui.com
windowsupdate.com dl.delivery.mp.microsoft.com huorong.cn www.huorong.cn
www.microsoft.com www.baidu.com www.qq.com www.google.com cdn.jsdelivr.net
www.12306.cn www.alipay.com login.live.com login.microsoftonline.com accounts.google.com
dns.google cloudflare-dns.com dns.quad9.net www.gstatic.com connectivitycheck.gstatic.com
mtalk.google.com steamcommunity.com api.steampowered.com login.steampowered.com
store.steampowered.com game.qq.com ace.qq.com game.163.com www.mihoyo.com
logupdate.avlyun.sec.miui.com update.crashlytics.com
""".split())
NEVER_CHILD = set("""
weixin.qq.com weixinbridge.com weixin.com wx.qq.com wechat.com servicewechat.com
tenpay.com windowsupdate.com huorong.cn 12306.cn edu.cn gov.cn bistu.edu.cn
""".split())


def protected():
    return CORE | set(records()) | protected_hosts() | set(
        (ROOT/'domains/direct.txt').read_text(encoding='utf-8').splitlines())


def safe(host, reserved):
    return (len(host)<=253 and HOST.fullmatch(host) and not host.endswith('-') and host not in reserved
            and NEVER_CHILD.isdisjoint(parents(host)) and not host.endswith(
                ('.test','.invalid','.internal','.arpa','.local','.localhost','.example')))


def controls(catalog, data=None):
    if data is None:
        data = json.loads((ROOT/'policies/optional-controls.json').read_bytes())
    if data['schema']!=1:
        raise ValueError('Unexpected control catalog')
    date.fromisoformat(data['reviewed'])
    refs = data['references']
    for spec in refs.values():
        u = urlsplit(spec)
        if u.scheme!='https' or not u.hostname or u.hostname!=u.netloc or not HOST.fullmatch(u.hostname):
            raise ValueError('Invalid reference URL')
    reserved = protected()
    seen, named, literal, zones, titles = set(), set(), set(), set(), set()
    plans = []
    for family in data['families']:
        label = family['title']
        code = family['key']
        if code in named or not re.fullmatch('[a-z]+',code):
            raise ValueError('Invalid family')
        named.add(code)
        for row in family['groups']:
            key = row['key']
            slug = 'opt-'+code+'-'+key
            title = label+' · '+row['title']
            if (slug in seen or not re.fullmatch('[a-z][a-z0-9]*',key)
                    or len(slug)>38 or not row['sources'] or set(row['sources'])-refs.keys()
                    or set(row)-{'key','title','sources','aliases','tags','full','suffix'}
                    or title in titles or re.search('[\\r\\n\\t]',title)):
                raise ValueError('Invalid or ambiguous control: '+slug)
            titles.add(title)
            seen.add(slug)
            terms = []
            for field, kind, claimed in [('full','full',literal),('suffix','domain',zones)]:
                for host in row.get(field,[]):
                    if not safe(host,reserved) or host in claimed or (kind=='domain' and
                            (host not in ZONES or any(r.endswith('.'+host) for r in reserved))):
                        raise ValueError('Conflicting or unsafe control: '+host)
                    terms.append(kind+':'+host)
                    claimed.add(host)
            plans.append((slug,title,terms,row))
    if len(plans)>200:
        raise ValueError('Review control priority range')
    # Explicit literals own the most specific choice. Attribute overlap belongs
    # to the first reviewed group, e.g. telemetry before more general ads.
    for slug,title,terms,row in plans:
        additions = set()
        for selector in row.get('tags',[]):
            if not re.fullmatch(r'[a-z0-9-]+@(ads|telemetry)',selector):
                raise ValueError('Unexpected attribute in '+slug)
            category,attr = selector.split('@')
            source = catalog.entries(category).get(attr)
            if not source or len(source)>200:
                raise ValueError('Review changed category '+selector)
            for kind,h in source:
                if kind not in (2,3):
                    raise ValueError('Review non-host matcher '+selector)
                if (not safe(h,reserved) or h in literal or not zones.isdisjoint(parents(h))
                        or any(p in h.split('.') for p in ('auth','passport','pay','login','update','updates'))):
                    continue
                additions.add(h)
        terms.extend('full:'+h for h in sorted(additions))
        literal.update(additions)
        if not terms or len(terms)>200:
            raise ValueError('Review empty or oversized control: '+slug)
        yield slug,title,terms,row.get('aliases',[])


def is_control(key):
    return key.startswith(PREFIX) and re.fullmatch(r'PfOpt[A-Z][a-z]+[A-Z][a-z0-9]*',key) is not None


def selector_ids():
    data = json.loads((ROOT/'policies/optional-controls.json').read_bytes())
    return [PREFIX+f['key'].capitalize()+g['key'].capitalize()
            for f in data['families'] for g in f['groups']]


def check_catalog(catalog, policy, choices):
    """Require the complete current set at build time, even if all entries vanished."""
    expected = list(controls(catalog))
    order = selector_ids()
    optional = [r for r in choices if r['id'].startswith(PREFIX)]
    if (not expected or len(order)!=len(set(order)) or len(expected)!=len(order)
            or [r['id'] for r in optional]!=order
            or any(r['id'].startswith(PREFIX) for r in policy)):
        raise ValueError('Incomplete, reordered or active security controls')
    for item,(_,label,terms,aliases) in zip(optional,expected):
        if (not is_control(item['id']) or item['outbound']!='inherit' or item['ips']
                or item['label']!=label or item['domains']!=terms or item['aliases']!=aliases):
            raise ValueError('Unexpected control scope or default: '+item['id'])


def verify_delivery(clients, bulk, groups):
    """Prove that every opt-in entry has a recoverable native router object."""
    import hashlib
    import tarfile
    import tempfile
    from concurrent.futures import ThreadPoolExecutor
    from routing_rules.clients.feeds import curated_rows, read, digest
    from routing_rules.clients.native import run, WORKERS
    from routing_rules.delivery.toolchain import tool
    controls = [g for g in groups if is_control(g['id'])]
    if not controls:
        return {}
    security = read(clients/'security/controls.json')
    if (security['groups']!=controls or security['enabled'] is not False
            or security['choices']!=['reject'] or
            (clients/'browser/download-buttons.ubo.txt').read_text(encoding='utf-8')!=
            (ROOT/'templates/download-buttons.ubo.txt').read_text(encoding='utf-8')
            or read(clients/'security/reviewed-web.json')!=read(ROOT/'policies/cn-web.json')):
        raise ValueError('Control delivery metadata does not match sources')
    with tarfile.open(bulk/'router.tar.gz','r:gz') as archive:
        layout = json.load(archive.extractfile('layout.json'))
        if security['canonical_tag']!=layout['canonical_tag']:
            raise ValueError('Unbound security profile')
        required = set()
        for group in controls:
            path = group['files']['srs']
            code = layout['links'][path]
            if digest(clients/path)!=code:
                raise ValueError('Wrong router SRS binding '+path)
            required.add('objects/'+code)
        for entry in archive:
            if entry.name in required:
                if hashlib.sha256(archive.extractfile(entry).read()).hexdigest()!=entry.name[8:]:
                    raise ValueError('Wrong SRS bytes in archive')
                required.remove(entry.name)
        if required:
            raise ValueError('Missing native objects for optional controls')
    with tempfile.TemporaryDirectory() as tmp:
        def check(group):
            expected = curated_rows(read(clients/group['files']['sing-box']))
            out = Path(tmp)/(group['id']+'.json')
            for engine in ('sing-box','sing-box-compat'):
                run(tool(engine),'rule-set','decompile','--output',out,clients/group['files']['srs'])
                doc = read(out)
                for rule in doc['rules']:
                    for kind, value in rule.items():
                        if isinstance(value,str):
                            rule[kind] = [value]
                if curated_rows(doc)!=expected:
                    raise ValueError('Changed binary control '+group['id']+' '+engine)
                out.unlink()
            return len(expected)
        with ThreadPoolExecutor(WORKERS) as pool:
            count=sum(pool.map(check,controls))
    return {'selectors':len(controls),'verified_conditions_per_reader':count,'srs_readers':2}


def replay(clients, groups, program, matcher):
    """Verify every condition in the effective order, including all choices together."""
    from routing_rules.clients.feeds import curated_rows, read
    from routing_rules.policy.slots import activate, indexed
    from routing_rules.security.web_access import PRE_AD
    controls = {g['id']:g for g in groups if is_control(g['id'])}
    if not controls:  # Allow the audited, immutable pre-control baseline.
        return {}
    if set(controls) != set(selector_ids()):
        raise ValueError('Missing control or unknown selector')
    base = indexed(program, groups)
    enabled = activate(base, dict.fromkeys(controls, 'reject'))
    result = {}
    for key, group in controls.items():
        rows = curated_rows(read(clients/group['files']['sing-box']))
        if not rows or not (clients/group['files']['srs']).is_file():
            raise ValueError('Missing control file '+key)
        probes = []
        for kind, host in sorted(rows):
            if kind not in ('domain','domain_suffix'):
                raise ValueError('Unexpected scope '+key)
            probes.append(host)
            if kind=='domain_suffix':
                probes.append('rr-probe.'+host)
        for host in probes:
            for dns in (False, True):
                hit = matcher.evaluate(enabled, host=host, dns=dns)
                if hit != (key, 'reject'):
                    raise ValueError(f'Unreachable control {key} {host} dns={dns} winner={hit}')
        result[key] = {'conditions':len(rows),'route_dns_pairs':len(probes),'enabled':False}
    for host in protected() | PRE_AD:
        if not HOST.fullmatch(host):
            continue
        for dns in (False, True):
            prev = matcher.evaluate(base, host=host, dns=dns)
            if matcher.evaluate(enabled, host=host, dns=dns) != prev:
                raise ValueError('Protected service changed '+host)
            if host in PRE_AD and prev != ('PfLocalDirect', 'adg' if dns else 'direct'):
                raise ValueError('Missing precise asset exception '+host)
    return result
