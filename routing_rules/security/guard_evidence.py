"""Reviewed, local, positive evidence. No URL is fetched while building this inventory."""
from collections import defaultdict
from datetime import date
from functools import cache
import json
import re
from urllib.parse import urlsplit

from routing_rules.core.sources import ROOT
from routing_rules.education.supplements import TRAINING, campus_facts
from routing_rules.security.ad_guards import BILI_ROLES, GUARD_LIMIT, REGIONS, valid, validate

UNSUITABLE = re.compile(r'(^|\.)(?:ad[sx]?|adserver|analytics|tracking|tracker|telemetry|'
                        r'copilot-telemetry|metrics|beacon|stats|ingest|log-upload(?:-os)?)(?:[.-]|$)')
NON_BUSINESS={'mesh-ddns','bulk-tracker-public','bulk-tracker-private',
              'bulk-pcdn-cn','im-telegram-dc'}
GUIDES={'docs.github.com':'world','docs.gitlab.com':'world','docs.docker.com':'world',
        'help.openai.com':'world','support.apple.com':'world','learn.microsoft.com':'world',
        'meeting.tencent.com':'cn','opendoc.jd.com':'cn','cloud.tencent.com':'cn',
        'www.epicgames.com':'world','code.claude.com':'world','code.visualstudio.com':'world',
        'support.signal.org':'world',
        'www.meiqia.com':'cn',
        'help.dropbox.com':'world','doc.rust-lang.org':'world','support.mozilla.org':'world'}
# Narrow exceptions are tied to the individual document, including its path
# and query. Another page on the same vendor or hosting site is not evidence.
SERVICE_SCOPES={
    'lufax-public-site': ('cn',
        'https://www.lufax.com/about/aboutus.html',
        frozenset({'www.lufax.com'})),
    'aliyun-httpdns-management': ('cn',
        'https://help.aliyun.com/zh/document_detail/435292.html',
        frozenset({'httpdns-api.aliyuncs.com'})),
    'hhu-business-school': ('cn',
        'https://gs.hhu.edu.cn/2026/0227/c3624a323181/page.htm',
        frozenset({'hhbs.hhu.edu.cn'})),
    'bucea-news': ('cn',
        'https://chxy.bucea.edu.cn/xwgg/xyxw/e5de4a55e50845dc93924ac7e07d5edc.htm',
        frozenset({'xww.bucea.edu.cn'})),
    'suzhou-talent': ('cn',
        'https://www.suzhou.gov.cn/szsrmzf/zwgg/202512/c357e36dc6b446df947c384292513a5c.shtml',
        frozenset({'sst.suzhou.gov.cn'})),
    'qwen-code-download': ('cn',
        'https://qwenlm.github.io/qwen-code-docs/zh/users/overview/',
        frozenset({'qwen-code-assets.oss-cn-hangzhou.aliyuncs.com'})),
    'mi-app-releases': ('cn',
        'https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1134',
        frozenset({'api.developer.xiaomi.com'})),
    'mi-notifications': ('cn',
        'https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1559',
        frozenset({'api.xmpush.xiaomi.com'})),
    'mi-privacy': ('cn',
        'https://ir.mi.com/static-files/8ca09a6f-2cbc-45fd-a359-3b0f8fdc869a',
        frozenset({'privacy.miui.com'})),
    'wps-updates': ('cn',
        'https://open.wps.cn/documents/app-integration-dev/guide/isv-app/debug',
        frozenset({'update.wps.cn'})),
    'huawei-gaming': ('cn',
        'https://developer.huawei.com/consumer/cn/doc/games-guides/games-gamemme-faq-0000002304632344',
        frozenset({'grs.dbankcloud.cn', 'grs.dbankcloud.com', 'dnkeeper.platform.dbankcloud.cn'})),
    'appgallery-token': ('cn',
        'https://developer.huawei.com/consumer/cn/doc/APPGallery-connect-References/clouddb-obtaintoken-rest-0000001446607602/',
        frozenset({'connect-drcn.dbankcloud.cn'})),
    'appgallery-regional': ('world',
        'https://developer.huawei.com/consumer/en/doc/appgallery-connect-Guides/agc-common-faq-0000001063210244/',
        frozenset({'connect-dra.dbankcloud.cn', 'connect-dre.dbankcloud.cn', 'connect-drru.dbankcloud.cn', 'connect-dre.hispace.hicloud.com'})),
    'tencent-push-cn': ('cn',
        'https://cloud.tencent.com/document/product/548/107695',
        frozenset({'tpns.tencent.com'})),
    'tencent-push-sgp': ('world',
        'https://cloud.tencent.com/document/product/548/36652',
        frozenset({'tpns.sgp.tencent.com'})),
    'bt-download': ('cn',
        'https://docs.bt.cn/user-guide/config/panel-settings',
        frozenset({'download.bt.cn'})),
    'rongcloud-navigation': ('cn',
        'https://docs.rongcloud.cn/miniprogram-imlib/request-domain',
        frozenset({'nav.cn.ronghub.com'})),
    'yandex-competition': ('world',
        'https://admin.contest.yandex.ru/docs/en/contest/restrict-access',
        frozenset({'yandex.st'})),
    'amplitude-reference': ('world',
        'https://amplitude.com/docs/sdks',
        frozenset({'amplitude.com'})),
    'mi-push-global': ('world',
        'https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1696',
        frozenset({'fr-api.xmpush.global.xiaomi.com',
                   'idmb-api.xmpush.global.xiaomi.com',
                   'ru-api.xmpush.global.xiaomi.com',
                   'sgp-api.xmpush.global.xiaomi.com'})),
    'mi-cloud-login': ('cn',
        'https://www.mi.com/c/experience/3.html',
        frozenset({'i.xiaomi.com'})),
    'bugsnag-settings': ('world',
        'https://github.com/bugsnag',
        frozenset({'bugsnag.com'})),
    'bugsnag-dashboard': ('world',
        'https://docs.bugsnag.com/security/responsible-disclosure/',
        frozenset({'docs.bugsnag.com', 'www.bugsnag.com', 'app.bugsnag.com', 'api.bugsnag.com'})),
    'adobe-cloud-assets': ('world',
        'https://helpx.adobe.com/business/enterprise/manage-services/configure-services/network-endpoints.html',
        frozenset({'assets.adobe.com'})),
    'adobe-sign-na2': ('world',
        'https://helpx.adobe.com/si/sign/web/system-level-resources/system-requirements.html',
        frozenset({'secure.na2.adobesign.com'})),
    'acrobat-ai-access': ('world',
        'https://www.adobe.com/devnet-docs/acrobatetk/tools/AdminGuide/endpoints.html',
        frozenset({'dc-genai-access-provisioning-api.adobe.io'})),
    'marketo-salesforce': ('world',
        'https://experienceleague.adobe.com/en/docs/marketo/using/product-docs/crm-sync/salesforce-sync/log-in-using-oauth-2-0',
        frozenset({'app.marketo.com'})),
    'twilio-video-signaling': ('world',
        'https://www.twilio.com/docs/video/ip-addresses',
        frozenset({'sdkgw.us1.twilio.com'})),
    'amplitude-help': ('world',
        'https://amplitude.com/msa',
        frozenset({'amplitude.zendesk.com', 'gethelp.amplitude.com'})),
    'zoho-analytics-workspaces': ('world',
        'https://www.zoho.com/analytics/help/zohoanalytics-ip-address.html',
        frozenset({'analytics.zoho.com', 'analytics.zoho.eu', 'analytics.zoho.in'})),
    'ibm-planning-workspace': ('world',
        'https://www.ibm.com/docs/en/planning-analytics/2.1.0?topic=cloud-planning-analytics-workspace',
        frozenset({'www.planning-analytics.cloud.ibm.com'})),
    'toutiao-auth': ('cn',
        'https://open.douyin.com/platform/resource/docs/develop/permission/toutiao-or-xigua/OAuth2.0/',
        frozenset({'open.snssdk.com'})),
    'sogou-input': ('cn',
        'https://apps.apple.com/cn/app/id917670924',
        frozenset({'shouji.sogou.com'})),
    'honor-content': ('cn',
        'https://developer.honor.com/doc/guides/101382',
        frozenset({'honorsearch-drcn.hiboard.hihonorcloud.com'})),
    'momo-live-guide': ('cn',
        'https://www.immomo.com/help?action=detail&column_id=111510918902&id=111842447514',
        frozenset({'live-api.immomo.com'})),
    'mailchimp-us14-admin': ('world',
        'https://mailchimp.com/developer/marketing/api/lists/get',
        frozenset({'us14.admin.mailchimp.com'})),
    'honeybadger-site': ('world',
        'https://github.com/honeybadger-io',
        frozenset({'honeybadger.io', 'www.honeybadger.io'})),
    'honeybadger-console': ('world',
        'https://docs.honeybadger.io/resources/data-residency/',
        frozenset({'docs.honeybadger.io', 'status.honeybadger.io', 'app.honeybadger.io', 'eu-app.honeybadger.io'})),
    'crownpeak-developer': ('world',
        'https://developer.crownpeak.com/',
        frozenset({'developer.crownpeak.com', 'www.crownpeak.com'})),
    'crownpeak-support': ('world',
        'https://support.crownpeak.com/',
        frozenset({'support.crownpeak.com'})),
}
# Co-occurrence on a vendor page is not a reason to exempt SDKs, collection,
# experiments or entire cloud storage services. Check every import path.
NEVER_GUARD=frozenset("""
    www.googletagmanager.com static.cloudflareinsights.com hm.baidu.com www.google-analytics.com
    pagead2.googlesyndication.com kunyu.csdn.net static-ssl.mediav.com static.mediav.com
    vstlog.17usoft.com sdk.51.la browser.sentry-cdn.com js.monitor.azure.com
    galileotelemetry.tencent.com report.calendar.tencent.com report.meeting.tencent.com
    rum.meeting.tencent.com rum.hlx.page default.exp-tas.com rink.hockeyapp.net
    datarouter.ol.epicgames.com
    storage.googleapis.com s3.amazonaws.com doh.dns.apple.com
""".split())


def load(rel):
    return json.loads((ROOT/rel).read_bytes())


@cache
def reserved_telemetry():
    # Keep these subjects in the review queue. A self-link cannot convert
    # a telemetry endpoint into a service exception or a blanket denial.
    return frozenset({'eventgw.twilio.com', *load('policies/regional-protection.json')['balanced_telemetry']})


def reserved(host):
    labels=host.split('.')
    return any('.'.join(labels[i:]) in reserved_telemetry() for i in range(len(labels)-1))


def endpoint_region(entry):
    ref=urlsplit(entry['url'])
    targets=entry['hosts']
    if (ref.scheme!='https' or not ref.hostname or ref.netloc!=ref.hostname or ref.fragment
            or not isinstance(targets,list) or not 1<=len(targets)<=100
            or not all(isinstance(h,str) and _eligible_host(h,entry['group']) and not reserved(h) for h in targets)
            or len(set(targets))!=len(targets)):
        raise ValueError('Invalid service evidence')
    scope=SERVICE_SCOPES.get(entry['group'])
    if scope:
        region,source,hosts=scope
        if entry['url']!=source or set(targets)!=hosts:
            raise ValueError('Service evidence outside its reviewed scope')
        return region
    if ref.query or (ref.hostname not in GUIDES and targets!=[ref.hostname]):
        raise ValueError('Unreviewed source of exceptions')
    return GUIDES.get(ref.hostname,'world')


@cache
def collectors():
    blocked=set()
    for parent,entry in load('policies/collection-services.json').items():
        names=entry['suffixes']
        if (not valid(parent) or not isinstance(names,list) or not names
                or len(set(names))!=len(names) or not entry['reference'].startswith('https://')
                or any(not valid(h) or not h.endswith('.'+parent) for h in names)):
            raise ValueError('Invalid collector evidence')
        blocked.update(names)
    return frozenset(blocked)


def exact_host(host):
    return _eligible_host(host, None)


def _eligible_host(host,service_group):
    # Analytics is a product name here. Only endpoint_region can approve
    # the pinned group, its complete host set and its single vendor document.
    product=(service_group=='zoho-analytics-workspaces' and host in SERVICE_SCOPES[service_group][2])
    return (valid(host) and (product or not UNSUITABLE.search(host))
            and host not in BILI_ROLES and host not in NEVER_GUARD
            and not any('.'.join(host.split('.')[i:]) in collectors() for i in range(host.count('.')))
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

    def add(region,h,ref,*,service_group=None):
        if not _eligible_host(h,service_group) or reserved(h) or region not in REGIONS:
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
        if not re.fullmatch('[a-z0-9-]+',e['group']) or e['group'] in identifiers:
            raise ValueError('Unreviewed source of exceptions')
        identifiers.add(e['group'])
        region=endpoint_region(e)
        for h in e['hosts']:
            add(region,h,'policies/essential-endpoints.json#'+e['group'],service_group=e['group'])
    if SERVICE_SCOPES.keys()-identifiers:
        raise ValueError('Missing reviewed service evidence')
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
    if len(locations) > len(REGIONS) * GUARD_LIMIT:
        raise ValueError('Ad guard capacity exceeded')
    for region in REGIONS:
        if list(locations.values()).count(region) < 100:
            raise ValueError(f'Unexpected protected endpoint loss for {region}')
    return {h:{'region':locations[h],'evidence':sorted(sources[h])} for h in sorted(locations)}
