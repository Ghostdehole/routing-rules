"""Reviewed, local, positive evidence. No URL is fetched while building this inventory."""
from collections import defaultdict
from datetime import date
from functools import cache
import json
import re
from urllib.parse import urlsplit

from routing_rules.core.sources import ROOT
from routing_rules.education.supplements import TRAINING, campus_facts
from routing_rules.security.ad_guards import BILI_ROLES, REGIONS, valid, validate

UNSUITABLE = re.compile(r'(^|\.)(?:ad[sx]?|adserver|analytics|tracking|tracker|telemetry|'
                        r'copilot-telemetry|metrics|beacon|stats|ingest|log-upload(?:-os)?)(?:[.-]|$)')
NON_BUSINESS={'mesh-ddns','bulk-tracker-public','bulk-tracker-private',
              'bulk-pcdn-cn','im-telegram-dc'}
GUIDES={'docs.github.com':'world','docs.gitlab.com':'world','docs.docker.com':'world',
        'help.openai.com':'world','support.apple.com':'world','learn.microsoft.com':'world',
        'meeting.tencent.com':'cn','opendoc.jd.com':'cn','cloud.tencent.com':'cn',
        'www.epicgames.com':'world','code.claude.com':'world','code.visualstudio.com':'world',
        'docs.bugsnag.com':'world','support.signal.org':'world',
        'www.meiqia.com':'cn',
        'help.dropbox.com':'world','doc.rust-lang.org':'world','support.mozilla.org':'world'}
# Co-occurrence on a vendor page is not a reason to exempt SDKs, collection,
# experiments or entire cloud storage services. Check every import path.
NEVER_GUARD=frozenset("""
    www.googletagmanager.com static.cloudflareinsights.com hm.baidu.com www.google-analytics.com
    pagead2.googlesyndication.com kunyu.csdn.net static-ssl.mediav.com static.mediav.com
    vstlog.17usoft.com sdk.51.la browser.sentry-cdn.com js.monitor.azure.com
    galileotelemetry.tencent.com report.calendar.tencent.com report.meeting.tencent.com
    rum.meeting.tencent.com rum.hlx.page default.exp-tas.com rink.hockeyapp.net
    datarouter.ol.epicgames.com notify.bugsnag.com sessions.bugsnag.com build.bugsnag.com
    api.amplitude.com api2.amplitude.com api.eu.amplitude.com
    storage.googleapis.com s3.amazonaws.com doh.dns.apple.com
""".split())


def load(rel):
    return json.loads((ROOT/rel).read_bytes())


def exact_host(host):
    return (valid(host) and not UNSUITABLE.search(host) and host not in BILI_ROLES and host not in NEVER_GUARD
            and not host.endswith(('.example','.test','.local','.invalid','.localhost','.localdomain')))


def reviewed_assets(doc):
    """HTML is evidence for manual review only. CI never learns from live pages."""
    if doc['schema']!=1 or doc['scope']!='reviewed-exact-assets-only':
        raise ValueError('Unexpected asset evidence scope')
    date.fromisoformat(doc['observed_on'])
    sources=set()
    for page in doc['pages']:
        url=page['source']
        origin=urlsplit(url).hostname
        if (not exact_host(origin) or url!=f'https://{origin}/' or origin in sources
                or page['region'] not in REGIONS or not 1<=len(page['assets'])<=16):
            raise ValueError('Unverified asset reference')
        sources.add(origin)
        for host,tags in page['assets'].items():
            if (not exact_host(host) or host==origin or not tags or not isinstance(tags,list)
                    or len(set(tags))!=len(tags)
                    or set(tags)-{'img','link','source','script','video','picture'}):
                raise ValueError('Unapproved static host')
            yield page['region'],host,'policies/asset-evidence.json#'+origin


def campus_hosts(snapshot, roster):
    """Reuse the dated, hashed campus navigation. Never expand a school zone.

    Only public exact links are read. The optional ownership information used
    for suffixes and covered_by records cannot grant an advertising exception.
    """
    accepted,_=campus_facts(snapshot,roster,{})
    for code,sections in accepted.items():
        for category,records in sections.items():
            if category!='official' and category not in TRAINING:
                continue
            for row in records:
                h=row.get('domain')
                if h and h.endswith('.edu.cn'):
                    yield 'cn',h,'universities/campus-references.json#'+code+'/'+category


@cache
def inventory():
    locations={}
    sources=defaultdict(set)

    def add(region,h,ref):
        if not exact_host(h) or region not in REGIONS:
            raise ValueError('Invalid service witness '+str(h))
        # CN/world group labels are for review, never used to select an exit.
        locations.setdefault(h,region)
        sources[h].add(ref)

    manual=load('policies/ad-guards.json')
    validate(manual)
    for region in REGIONS:
        for topic,values in manual[region].items():
            for host in values:
                add(region,host,'policies/ad-guards.json#'+topic)
    for record in reviewed_assets(load('policies/asset-evidence.json')):
        add(*record)
    from routing_rules.security.search_services import evidence
    for record in evidence():
        add(*record)
    endpoint=load('policies/essential-endpoints.json')
    date.fromisoformat(endpoint['reviewed_on'])
    if endpoint['schema']!=1 or endpoint['scope']!='exact-service-endpoints-only':
        raise ValueError('Unknown evidence scope')
    identifiers=set()
    for e in endpoint['evidence']:
        ref=urlsplit(e['url'])
        if (not re.fullmatch('[a-z0-9-]+',e['group']) or e['group'] in identifiers
                or not isinstance(e['hosts'],list) or not 1<=len(e['hosts'])<=100
                or len(set(e['hosts']))!=len(e['hosts'])
                or ref.scheme!='https' or not ref.hostname or ref.netloc!=ref.hostname or ref.query or ref.fragment
                or (ref.hostname not in GUIDES and e['hosts']!=[ref.hostname])):
            raise ValueError('Unreviewed source of exceptions')
        identifiers.add(e['group'])
        for h in e['hosts']:
            add(GUIDES.get(ref.hostname,'world'),h,'policies/essential-endpoints.json#'+e['group'])
    for path in ('government/services.json','government/industry.json'):
        for row in load(path)['services']:
            if len(set(row['sources']))>=2:
                add('cn',row['host'],path+'#'+row['id'])
    for row in load('government/cities.json')['records']:
        host=urlsplit(row['url']).hostname
        if host.endswith('.gov.cn'):
            add('cn',host,'government/cities.json')
    # Confirmed hosts only. A service marked covered_by, a campus suffix, an
    # IP allocation, a candidate URL, ROR or a guessed login label is not proof.
    for school,items in load('universities/evidence.json')['schools'].items():
        for service,entries in items.items():
            if service not in ('official','library','authentication','vpn','teaching','learning'):
                continue
            for row in entries:
                h=row.get('domain')
                if h and row.get('checked') and urlsplit(row['source']).hostname and h.endswith('.edu.cn'):
                    add('cn',h,'universities/evidence.json#'+school+'/'+service)
    for kind,rows in load('universities/public-directories.json').items():
        if rows['checked'] and rows['source'].startswith('https://'):
            for h in rows['entries'].values():
                if h.endswith('.edu.cn'):
                    add('cn',h,'universities/public-directories.json#'+kind)
    for record in campus_hosts(load('universities/campus-references.json'),load('universities/roster.json')):
        add(*record)
    from routing_rules.security.web_access import ad_hosts
    for h in sorted(ad_hosts()):
        add('cn',h,'policies/cn-web.json')
    for row in load('policies/route-dns-cases.json')['cases']:
        for h in row['hosts']:
            add('cn' if row['direction']=='direct' else 'world',h,
                'policies/route-dns-cases.json#'+row['group'])
    for row in load('policies/scenarios.json')['groups']:
        if row['id'].endswith('-cn') and row.get('refs'):
            for h in row.get('host',[]):
                add('cn',h,'policies/scenarios.json#'+row['id'])
    for path in ('policies/extension-services.json','policies/extension-network.json','policies/extension-games.json'):
        for row in load(path)['services']:
            if row['id'] in NON_BUSINESS or not row.get('source','').startswith('https://'):
                continue
            region='cn' if row.get('policy')=='direct' or row['family']=='mainland' else 'world'
            add(region,row['probe'],path+'#'+row['id'])
    if any(not 100<=list(locations.values()).count(k)<=2048 for k in REGIONS):
        raise ValueError('Unexpected protected endpoint count')
    return {h:{'region':locations[h],'evidence':sorted(sources[h])} for h in sorted(locations)}
