"""Content-addressed data-only router bundle. No executable hooks or credentials."""
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import tarfile

from feeds import compact, digest, read, write, REPO
from protected_services import PRECEDENCE

LEGACY = ('geosite.dat','geoip.dat','cn-supplement.srs','education-direct.srs','ads.srs',
          'policy.json','catalog.json')
ARCHIVE = 'router-v2.tar.gz'
LIMITS = PRECEDENCE['limits']


def file_entry(path):
    return {'sha256':digest(path),'bytes':path.stat().st_size}


def base_entries(src, tag):
    return {name: {**file_entry(src/name), 'url':f'https://github.com/{REPO}/releases/download/{tag}/{name}'}
            for name in LEGACY}


def logical_files(clients):
    files={path.relative_to(clients).as_posix():path for path in clients.rglob('*.srs')}
    for name in ('v2/policy.json','v2/dns.json','v2/sing-box.json','v2/options.json',
                 'v2/strict.json','v2/strict-policy.json','NOTICES.txt'):
        files[name]=clients/name
    return files


def build_archive(clients, bulk, tag):
    files=logical_files(clients)
    objects,links={},{}
    for key,path in sorted(files.items()):
        signature=digest(path)
        links[key]=signature
        objects.setdefault(signature,path)
    payload=compact({'schema':2,'canonical_tag':tag,'links':links}).encode()
    def insert(tar, name, data):
        info=tarfile.TarInfo(name)
        info.size=len(data)
        info.mode=0o644
        info.mtime=0
        tar.addfile(info,io.BytesIO(data))
    path=bulk/ARCHIVE
    with path.open('wb') as file, gzip.GzipFile(filename='',fileobj=file,mode='wb',mtime=0,compresslevel=5) as gz, \
            tarfile.open(mode='w|',fileobj=gz,format=tarfile.USTAR_FORMAT) as archive:
        insert(archive,'layout.json',payload)
        for signature,file in sorted(objects.items()):
            insert(archive,'objects/'+signature,file.read_bytes())
    size=sum(x.stat().st_size for x in objects.values())
    if size>LIMITS['max_router_bytes']:
        raise ValueError('Router payload budget exceeded')
    return {'asset':ARCHIVE,'layout_sha256':sha256(payload).hexdigest(),**file_entry(path),
            'files':len(files),'objects':len(objects),'uncompressed_bytes':size}


def validate_archive(path, manifest):
    meta=manifest['router']
    if file_entry(path)!={k:meta[k] for k in ('sha256','bytes')} or path.stat().st_size>LIMITS['max_router_bytes']:
        raise ValueError('Router archive damaged')
    seen=set()
    remaining=LIMITS['max_router_bytes']
    with tarfile.open(path,'r|gz') as tar:
        first=tar.next()
        if not first or not first.isfile() or first.name!='layout.json' or not 1<=first.size<=2000000:
            raise ValueError('Unexpected router layout')
        raw=tar.extractfile(first).read()
        if sha256(raw).hexdigest()!=meta['layout_sha256']:
            raise ValueError('Router layout changed')
        doc=json.loads(raw)
        if doc['canonical_tag']!=manifest['canonical_tag'] or doc['schema']!=2:
            raise ValueError('Mixed release')
        links=doc['links']
        if len(links)!=meta['files'] or len(links)>10000:
            raise ValueError('Incomplete selection map')
        for key,signature in links.items():
            if (not re.fullmatch(r'(?:sing-box/[A-Za-z0-9-]+\.srs|v2/(?:split|network)/[A-Za-z0-9.-]+\.srs|'
                                 r'v2/(?:policy|strict-policy|options|dns|sing-box|strict)\.json|NOTICES\.txt)',key)
                    or '..' in key or not re.fullmatch('[a-f0-9]{64}',signature)):
                raise ValueError('Unsafe router entry')
        required=set(links.values())
        while True:
            info=tar.next()
            if info is None:
                break
            remaining-=info.size
            signature=info.name.removeprefix('objects/')
            if (not info.isfile() or not info.name.startswith('objects/') or signature not in required
                    or signature in seen or info.size<=0 or remaining<0):
                raise ValueError('Unknown, duplicate or oversized object')
            if sha256(tar.extractfile(info).read()).hexdigest()!=signature:
                raise ValueError('Router object digest failed')
            seen.add(signature)
    if (required!=seen or len(seen)!=meta['objects']
            or LIMITS['max_router_bytes']-remaining!=meta['uncompressed_bytes']):
        raise ValueError('Incomplete archive')
    return links


def verify_combined(src, clients, bulk):
    from feeds import verified_release
    tag,_=verified_release(src)
    manifest=read(clients/'v2/manifest.json')
    if (manifest['schema']!=2 or manifest['canonical_tag']!=tag
            or read(bulk/'manifest-v2.json')!=manifest
            or manifest['legacy']!=base_entries(src,tag)):
        raise ValueError('Inconsistent canonical and extension versions')
    links=validate_archive(bulk/ARCHIVE,manifest)
    if links!={k:digest(v) for k,v in logical_files(clients).items()}:
        raise ValueError('Unverified router objects')
    if (manifest['router']['bytes'] + sum(v['bytes'] for v in manifest['legacy'].values())
            >LIMITS['max_router_bytes']):
        raise ValueError('Combined router transfer exceeds configured cap')
    return manifest
