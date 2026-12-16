"""Immutable extension releases. Failure never selects a half-published branch."""
import hashlib
import json
import os
import re
import shutil
import tarfile
from pathlib import Path

from extensions.build import ARCHIVES, LIMIT, archive as pack, file_info, seal, directions, attribution
from extensions.catalog import EXCLUSIVE, PRESETS, SERVICES
from extensions.inputs import LOCK, sha, fetch
from extensions.policy import validate_bound, slot_map, ALIASES, REGIONS
from extensions import validity
from feeds import REPO, compact, digest, read, verified_release, write
from feeds_publish import verify, latest, remote_ref, run, publish_tree, archive
from router_package import LEGACY, verify_combined
from slots import SLOTS
from web_controls import selector_ids
from ad_guards import TAG_PREFIX, REGIONS as AREAS, guards, regions, eligible

# Full provenance stays available in the pinned tree and source archive.
DIRECT_REPORTS=('coverage.md','coverage.json','diff.json','NOTICES.txt')
ASSETS=set(DIRECT_REPORTS)|set(ARCHIVES)|{'SHA256SUMS','index.json'}
GITHUB='https://github.com/'+REPO
RAW='https://raw.githubusercontent.com/'+REPO+'/'


def check_core(core):
    bulk=core.pub/'export/data'
    tag,_=verified_release(core.dist)
    index=read(core.clients/'index.json')
    if len(verify(core.dist))!=17 or index['canonical_tag']!=tag:
        raise ValueError('Inconsistent 17-file core')
    a=verify(core.clients,('index.json',))['SHA256SUMS']
    b=verify(bulk)['SHA256SUMS']
    version=sha((a+b).encode())[:16]
    if (index['client_checksums_sha256']!=a or index['data_checksums_sha256']!=b
            or index['feed_tag']!='feeds-v1-'+tag[6:]+'-'+version):
        raise ValueError('Core checksum chain is inconsistent')
    mf=verify_combined(core.dist,core.clients,bulk)
    if set(mf['legacy'])!=set(LEGACY) or len(LEGACY)!=7:
        raise ValueError('Invalid legacy links')
    return {'router':mf['router'],'legacy':mf['legacy'],'base_groups':len(core.groups)}


def identity(data):
    prefix=data['core']['canonical_tag']
    if not re.fullmatch('rules-[0-9]{12}-[0-9a-f]{12}',prefix):
        raise ValueError('Unexpected base tag')
    body={k:v for k,v in data.items() if k not in ('tag','pinned','download')}
    key=sha(compact(body).encode())[:16]
    tag='extensions-v1-'+prefix[6:]+'-'+key
    return {'tag':tag,'pinned':RAW+tag+'/','download':GITHUB+'/releases/download/'+tag+'/'}


def validate_index(data):
    if (data['schema']!=1 or data['enabled'] is not False or data['adg_filter_bytes']!=0
            or data['scope']!='sidecar' or data['shard_limit_bytes']!=LIMIT
            or not re.fullmatch('[a-f0-9]{40}',data['source_commit'])
            or any(data.get(k)!=v for k,v in identity(data).items())):
        raise ValueError('Invalid extension edition')
    if (data['presets']!=PRESETS or data['exclusive']!=[list(v) for v in EXCLUSIVE]
            or data['aliases']!=ALIASES or data['platform_before_region']!=REGIONS):
        raise ValueError('Unreviewed preset')
    slot_map(data['groups'])
    validity.validate(data['groups'])
    exceptions=guards(data['groups'])
    if not isinstance(exceptions,list) or (exceptions and [a['id'] for a in exceptions]!=[TAG_PREFIX+r for r in AREAS]):
        raise ValueError('Missing exact advertising exceptions')
    for a in exceptions:
        k=a['id']
        expected={'sing-box':'sing-box/'+k+'.json','srs':'sing-box/'+k+'.srs','mrs':'mrs/'+k+'.domain.mrs'}
        if (a['part']!='names' or not 1<=a['count']<=2048 or any(
                not 0<f['bytes']<=LIMIT or not re.fullmatch('[a-f0-9]{64}',f['sha256'])
                for f in a['files'].values())
                or {v:p['path'] for v,p in a['files'].items()}!=expected):
            raise ValueError('Invalid ad guard metadata')
    identifiers=set()
    for k,g in data['groups'].items():
        spec=SERVICES.get(k,{'family':'filter','policy':'reject'})
        policy=spec.get('policy','direct' if spec['family']=='mainland' else 'proxy')
        part='ranges' if k in ('im-telegram-dc','gateway-threat-ipv4','doh-ip') else 'names'
        if (g['family']!=spec['family'] or g.get('segment')!=spec.get('segment')
                or g['policy']!=policy or g['part']!=part or g['choices']!=directions(k,g)
                or g['attribution']!=attribution(k)):
            raise ValueError('Unexpected selector or license '+k)
        if (g['enabled'] is not False or not 1<=len(g['shards'])<=64
                or not re.fullmatch('[a-z][a-z0-9-]{1,68}',k)):
            raise ValueError('Bad pack metadata '+k)
        for i,part in enumerate(g['shards'],1):
            pid=part['id']
            if pid!=f'{k}-{i:03d}' or pid in identifiers or part['part']!=g['part']:
                raise ValueError('Invalid shard '+pid)
            identifiers.add(pid)
            expected={'sing-box':f'sing-box/{pid}.json','srs':f'sing-box/{pid}.srs',
                      'mrs':f'mrs/{pid}.'+('domain' if part['part']=='names' else 'ipcidr')+'.mrs'}
            if {t:f['path'] for t,f in part['files'].items()}!=expected:
                raise ValueError('Unsupported shard layout '+pid)
            for file in part['files'].values():
                if (not 0<file['bytes']<=LIMIT or not re.fullmatch('[a-f0-9]{64}',file['sha256'])):
                    raise ValueError('Limits or digest failure')
        if (sum(q['count'] for q in g['shards'])!=g['count']
                or sum(q['files']['srs']['bytes'] for q in g['shards'])!=g['srs_bytes']):
            raise ValueError('Count mismatch')


def verify_package(out):
    root,bulk=out/'direct',out/'data'
    index=read(root/'index.json')
    validate_index(index)
    if not guards(index['groups']):
        raise ValueError('Cannot publish a new edition without guards')
    if any(x.is_symlink() for d in (root,bulk) for x in d.rglob('*')):
        raise ValueError('No symbolic links')
    root_sums=verify(root,('index.json',))
    sums=verify(bulk)
    if (set(sums)!=ASSETS or digest(root/'index.json')!=sums['index.json']
            or index['checksums_sha256']!=root_sums['SHA256SUMS']
            or {name:sums[name] for name in ARCHIVES}!=index['archives_sha256']
            or any(sums[name]!=root_sums[name] for name in DIRECT_REPORTS)):
        raise ValueError('Broken release snapshot')
    for key,value in read(root/'packs.json').items():
        if value!=index[key]:
            raise ValueError('Inconsistent handoff '+key)
    receipts=read(root/'upstream.json')
    if receipts['commits']!=index['upstream']:
        raise ValueError('Mismatched source commits')
    for k,window in validity.windows(receipts).items():
        if index['groups'][k]['validity']!=window:
            raise ValueError('Threat timestamp differs from source '+k)
    for g in index['groups'].values():
        refs=g['attribution']
        for source in refs['inputs']:
            term=refs['terms'][source.split('/')[0]]
            if (receipts['files'][source]['license']!=term['license'] or
                    root_sums[term['file']]!=LOCK['origins'][source.split('/')[0]]['license_sha256']):
                raise ValueError('Missing or changed pack attribution '+source)
        for part in g['shards']:
            for name,ref in part['files'].items():
                if ref!=file_info(root,ref['path']):
                    raise ValueError('Corrupt extension shard '+name)
    from feeds import curated_rows
    threat=set()
    for p in index['groups']['threat-mini']['shards']:
        threat.update(curated_rows(read(root/p['files']['sing-box']['path'])))
    qualified=eligible(threat,regions())
    for a in guards(index['groups']):
        if any(ref!=file_info(root,ref['path']) for ref in a['files'].values()):
            raise ValueError('Corrupt ad guard')
        names=qualified[a['id'].removeprefix(TAG_PREFIX)]
        if (a['count']!=len(names) or read(root/a['files']['sing-box']['path'])!=
                {'version':3,'rules':[{'domain':sorted(names)}]}):
            raise ValueError('Ad guard content mismatch')
    base_ids = [s['id'] for s in SLOTS]
    more = read(root/'coverage.json').get('controls',{})
    if more and set(more)!=set(selector_ids()):
        raise ValueError('Incomplete protection report')
    for name in ('policy','strict-policy'):
        edition=read(root/f'v2/{name}.json')
        if (edition['extension_slots']!=slot_map(index['groups']) or
                [s['id'] for s in edition['optional_slots']]!=base_ids+(selector_ids() if more else []) or
                any(s['enabled'] is not False or s['choices']!=['reject']
                    for s in edition['optional_slots'][len(base_ids):])):
            raise ValueError('Incomplete slot metadata')
    return index,sums


def check_archive(path):
    records={}
    checks=None
    with tarfile.open(path,'r:gz') as tar:
        for item in tar:
            if (not item.isfile() or item.name in records or item.name.startswith('/')
                    or any(s in ('','.','..') for s in item.name.split('/'))
                    or not re.fullmatch(r'[A-Za-z0-9_!@./-]+',item.name)
                    or item.size>64*(1<<20)):
                raise ValueError('Unexpected source member '+item.name)
            blob=tar.extractfile(item).read()
            records[item.name]=sha(blob)
            if item.name=='SHA256SUMS':
                checks=blob.decode()
    records.pop('SHA256SUMS',None)
    if checks!=''.join(n+'  '+k+'\n' for k,n in records.items()):
        raise ValueError('Archive membership or digest mismatch')
    return records


def finish(core,out):
    root,bulk=out/'direct',out/'data'
    index=read(root/'packs.json')
    validate_bound(core,index)
    for name in DIRECT_REPORTS:
        shutil.copyfile(root/name,bulk/name)
    pack(out/'source',bulk/'source.tar.gz')
    pack(out/'portable',bulk/'clients.tar.gz')
    source=check_archive(bulk/'source.tar.gz')
    portable=check_archive(bulk/'clients.tar.gz')
    if not all('inputs/'+x+'/LICENSE' in source for x in LOCK['origins']):
        raise ValueError('Missing licenses')
    for g in index['groups'].values():
        for p in g['shards']:
            if any(portable.get(v['path'])!=v['sha256'] for v in p['archive'].values()):
                raise ValueError('Missing archive text')
    index.update({'checksums_sha256':seal(root),'archives_sha256':{n:digest(bulk/n) for n in ARCHIVES}})
    index.update(identity(index))
    write(root/'index.json',compact(index)+'\n')
    shutil.copyfile(root/'index.json',bulk/'index.json')
    seal(bulk)
    return verify_package(out)[0]


def current(data,revision):
    if revision!=data['source_commit'] or not revision or remote_ref('refs/heads/main')!=revision:
        return False
    if latest()!=data['core']['canonical_tag']:
        return False
    head=remote_ref('refs/heads/feeds')
    if not re.fullmatch('[0-9a-f]{40}',head):
        return False
    feed=json.loads(fetch(RAW+head+'/index.json'))
    return all(feed[k]==data['core'][k] for k in ('canonical_tag','feed_tag',
                   'client_checksums_sha256','data_checksums_sha256'))


def publish(out,revision,guard=current,send=archive):
    index,hashes=verify_package(out)
    if not guard(index,revision):
        raise ValueError('A newer source or core exists. Keeping the current extension snapshot.')
    publish_tree('extensions',index['tag'],(out/'direct').resolve(),(out/'data').resolve(),
                 hashes,send,lambda:guard(index,revision))
    print(GITHUB+'/releases/tag/'+index['tag'])


def prior(target):
    # Only absence of the branch on first publication means "no baseline".
    sha1=remote_ref('refs/heads/extensions')
    if sha1:
        if not re.fullmatch('[0-9a-f]{40}',sha1):
            raise ValueError('Invalid previous extension commit')
        data=json.loads(fetch(RAW+sha1+'/index.json'))
        old={k:v for k,v in data.items() if k not in ('tag','pinned','download')}
        if identity(old)['tag']!=data['tag']:
            raise ValueError('Previous extension index does not match its tag')
        write(target,compact(data)+'\n')
