"""A single offline directory for both subscription trees. No external script, font or API."""
from base64 import b64encode
import hashlib
import re

from routing_rules.clients.feeds import REPO, compact, read
from routing_rules.clients.subscriptions import ACTIONS, CLIENTS, SAFE
from routing_rules.core.sources import ROOT
from routing_rules.delivery.navigation import SECTIONS
from routing_rules.checks.subscriptions import verify_catalog

TEMPLATES=ROOT/'templates'
FAMILIES={**SECTIONS,'advertising':'基础广告拦截','routing':'基础分流'}
LINK='https://raw.githubusercontent.com/'+REPO+'/'
LABELS={
    'balanced-combined':'均衡拦截 · PRO + TIF Mini + 秋风',
    'global-pro':'HaGeZi PRO','global-pro-plus':'HaGeZi PRO++',
    'cn-app-lite':'秋风 · 国内应用广告','phishing-active':'活跃仿冒网站防护',
    'threat-mini':'威胁情报 · TIF Mini','threat-medium':'威胁情报 · TIF Medium',
    'gateway-threat-ipv4':'网关威胁 IPv4','doh-names':'加密 DNS 域名','doh-ip':'加密 DNS 地址',
    'ads-cn-extra':'国内广告增强 · 含 B 站广告与遥测',
    'cn-supplement':'中国大陆 IP 补集','education-direct':'国内高校','gov-direct':'国内政务',
}


def build(core,ext,refs):
    tag=refs['canonical']
    if not re.fullmatch(r'rules-\d{12}-[a-f0-9]{12}',tag):
        raise ValueError('Bad edition')
    out={'tag':tag,'base':LINK,'clients':{k:n for k,(n,_) in CLIENTS.items()},
         'order':list(CLIENTS),'actions':ACTIONS,'branches':{},'rows':[],'paths':[]}
    # Intern recurring paths. The same rule can serve several clients.
    table={}
    for branch,folder,ref in (('feeds',core,refs['feed']),('extensions',ext,refs['extensions'])):
        meta=verify_catalog(folder)
        if (meta['branch']!=branch or meta['raw']!=LINK+branch+'/' or meta['canonical_tag']!=tag
                or not re.fullmatch(branch+'-'+tag[6:]+'-[0-9a-f]{16}',ref)):
            raise ValueError('Cross-edition subscription link')
        out['branches'][branch]=ref
        files={k:read(folder/v['index'])['groups'] for k,v in meta['clients'].items()}
        for i,row in enumerate(files['sing-box']):
            links={}
            for key in CLIENTS:
                target=files[key][i]
                if (target.get('validity')!=row.get('validity') or
                        target.get('ad_exceptions')!=row.get('ad_exceptions')):
                    raise ValueError('Client protection mismatch')
                pair=[]
                for mode in ('files','common'):
                    indexes=[]
                    for path in target[mode]:
                        if not SAFE.fullmatch(path) or '..' in path or path in ('.','/') or '/./' in '/'+path+'/':
                            raise ValueError('Unsafe subscription path')
                        indexes.append(table.setdefault(path,len(table)))
                    pair.append(indexes)
                if pair[0]==pair[1]:
                    pair[1]=None
                links[key]=pair+[target['omitted'],target['common_omitted']]
            key=row['id']
            out['rows'].append({'id':key,'name':LABELS.get(key,row['label']),'branch':branch,
                'family':FAMILIES.get(row['family'],row['family']),'action':row['action'],
                'links':links,'expires':row.get('validity',{}).get('expires_utc',''),
                'guarded':bool(row.get('ad_exceptions'))})
    out['paths']=list(table)
    return out


def html(data):
    template=(TEMPLATES/'subscriptions.html.in').read_text(encoding='utf8')
    script=(TEMPLATES/'subscriptions.js').read_text(encoding='utf8')
    if '</script' in script.lower():
        raise ValueError('Invalid subscription template')
    blob='const catalog='+compact(data).replace('<',r'\u003c').replace('>',r'\u003e').replace('&',r'\u0026')+';\n'+script
    token=b64encode(hashlib.sha256(blob.encode()).digest()).decode()
    result=template.replace('__SCRIPT_HASH__',token).replace('__CATALOG_SCRIPT__',blob)
    if (len(result.encode())>4*1024**2 or result.count('<script>')!=1
            or result.count('</script>')!=1 or 'sha256-'+token not in result):
        raise ValueError('Unsafe or oversized subscription directory')
    return result
