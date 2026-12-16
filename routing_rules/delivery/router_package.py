"""Content-addressed data-only router bundle. No executable hooks or credentials."""
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import tarfile

from routing_rules.clients.feeds import compact, digest, read, write, REPO
from routing_rules.policy.protected_services import PRECEDENCE

PASSWALL = ('geosite.dat','geoip.dat','cn-supplement.srs','education-direct.srs','ads.srs',
          'policy.json','catalog.json')
ARCHIVE = 'router.tar.gz'
LIMITS = PRECEDENCE['limits']


def check_sizes(compressed, layout, files, sizes):
    """Use the stricter receiver limits, including USTAR padding and end blocks."""
    sizes = list(sizes)
    padded = sum(512 + (n + 511) // 512 * 512 for n in [layout, *sizes]) + 1024
    tar_size = (padded + 10239) // 10240 * 10240
    if (not 0 < compressed <= LIMITS['router_compressed_bytes']
            or not 0 < layout <= LIMITS['router_layout_bytes']
            or not 0 < files <= LIMITS['router_max_files']
            or not sizes or not all(0 < n <= LIMITS['router_object_bytes'] for n in sizes)
            or sum(sizes) > LIMITS['router_content_bytes']
            or tar_size > LIMITS['router_tar_bytes']):
        raise ValueError('Router payload exceeds receiver limits')


def file_entry(path):
    return {'sha256':digest(path),'bytes':path.stat().st_size}


def base_entries(src, tag):
    return {name: {**file_entry(src/name), 'url':f'https://github.com/{REPO}/releases/download/{tag}/{name}'}
            for name in PASSWALL}


def logical_files(clients):
    # Cross-client projections and end-device identities have separate checks.
    # The router must always use the unabridged native matchers. A new SRS
    # anywhere else is still checked against the sealed receiver inventory.
    terminal={'security/terminal/miit-fraud-android.srs','security/terminal/hp-media-windows.srs'}
    files={}
    for path in clients.rglob('*.srs'):
        name=path.relative_to(clients).as_posix()
        if name.startswith('shared/') or name in terminal:
            continue
        files[name]=path
    for name in ('policy.json','dns.json','sing-box.json','options.json',
                 'strict.json','strict-policy.json','NOTICES.txt'):
        files[name]=clients/name
    return files


def build_archive(clients, bulk, tag, selectors=None):
    files=logical_files(clients)
    objects,links={},{}
    for key,path in sorted(files.items()):
        signature=digest(path)
        links[key]=signature
        objects.setdefault(signature,path)
    layout={'schema':2,'canonical_tag':tag,'links':links}
    if selectors is not None:
        from routing_rules.clients.cloud_geo import validate_bindings
        validate_bindings(selectors,links)
        layout['selectors']=selectors
    payload=compact(layout).encode()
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
    sizes=[x.stat().st_size for x in objects.values()]
    check_sizes(path.stat().st_size,len(payload),len(links),sizes)
    size=sum(sizes)
    return {'asset':ARCHIVE,'layout_sha256':sha256(payload).hexdigest(),**file_entry(path),
            'files':len(files),'objects':len(objects),'uncompressed_bytes':size}


def validate_archive(path, manifest):
    meta=manifest['router']
    if file_entry(path)!={k:meta[k] for k in ('sha256','bytes')} or path.stat().st_size>LIMITS['router_compressed_bytes']:
        raise ValueError('Router archive damaged')
    seen=set()
    remaining=LIMITS['router_content_bytes']
    sizes=[]
    with gzip.open(path,'rb') as stream:
        if len(stream.read(LIMITS['router_tar_bytes']+1))>LIMITS['router_tar_bytes']:
            raise ValueError('Oversized decompressed archive')
    with tarfile.open(path,'r|gz') as tar:
        first=tar.next()
        if not first or not first.isfile() or first.name!='layout.json' or not 1<=first.size<=LIMITS['router_layout_bytes']:
            raise ValueError('Unexpected router layout')
        raw=tar.extractfile(first).read()
        if sha256(raw).hexdigest()!=meta['layout_sha256']:
            raise ValueError('Router layout changed')
        doc=json.loads(raw)
        if doc['canonical_tag']!=manifest['canonical_tag'] or doc['schema']!=2:
            raise ValueError('Mixed release')
        links=doc['links']
        if 'native' in manifest or 'selectors' in doc:
            from routing_rules.clients.cloud_geo import validate_bindings
            table=doc.get('selectors')
            validate_bindings(table,links)
            companion=manifest.get('native',{})
            if (companion.get('selectors_sha256')!=sha256(compact(table).encode()).hexdigest()
                    or companion.get('selectors')!=len(table)):
                raise ValueError('Unbound PassWall2 native selector table')
        if len(links)!=meta['files'] or len(links)>LIMITS['router_max_files']:
            raise ValueError('Incomplete selection map')
        for key,signature in links.items():
            if (not re.fullmatch(r'(?:sing-box/[A-Za-z0-9-]+\.srs|(?:split|network)/[A-Za-z0-9.-]+\.srs|'
                                 r'(?:policy|strict-policy|options|dns|sing-box|strict)\.json|NOTICES\.txt)',key)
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
                    or signature in seen or not 0 < info.size <= LIMITS['router_object_bytes'] or remaining<0):
                raise ValueError('Unknown, duplicate or oversized object')
            sizes.append(info.size)
            if sha256(tar.extractfile(info).read()).hexdigest()!=signature:
                raise ValueError('Router object digest failed')
            seen.add(signature)
    check_sizes(meta['bytes'],len(raw),len(links),sizes)
    if (required!=seen or len(seen)!=meta['objects']
            or LIMITS['router_content_bytes']-remaining!=meta['uncompressed_bytes']):
        raise ValueError('Incomplete archive')
    return links


def verify_combined(src, clients, bulk):
    from routing_rules.clients.feeds import verified_release
    tag,_=verified_release(src)
    manifest=read(clients/'manifest.json')
    if (manifest['schema']!=2 or manifest['canonical_tag']!=tag
            or read(bulk/'router-manifest.json')!=manifest
            or manifest['passwall']!=base_entries(src,tag)):
        raise ValueError('Inconsistent canonical and extension versions')
    links=validate_archive(bulk/ARCHIVE,manifest)
    if 'native' in manifest:
        from routing_rules.clients.cloud_geo import required, validate_bindings
        table=read(clients/'native-selectors.json')
        validate_bindings(table,links,must=required(src))
        info=manifest['native']
        if (read(bulk/'native-coverage.json')!=info
                or info['selectors_sha256']!=sha256(compact(table).encode()).hexdigest()
                or info['dat_sha256']!={n:digest(src/n) for n in ('geosite.dat','geoip.dat')}):
            raise ValueError('PassWall2 native inputs do not match DAT')
        for family in ('srs','mrs'):
            path=bulk/('geodata-'+family+'.tar.gz')
            entry=info['archive'][family]
            if (entry['asset']!=path.name or entry['canonical_tag']!=tag
                    or file_entry(path)!={k:entry[k] for k in ('sha256','bytes')}):
                raise ValueError('Incomplete official binary archives')
    if (not 1100 <= manifest['groups'] <= 4000 or len(links)<1100
            or manifest['router']['objects']<1000 or manifest['router']['bytes']<512000
            or manifest['router']['uncompressed_bytes']<512000):
        raise ValueError('Router bundle shrank below the receiver floor')
    if links!={k:digest(v) for k,v in logical_files(clients).items()}:
        raise ValueError('Unverified router objects')
    if (manifest['router']['bytes'] + sum(v['bytes'] for v in manifest['passwall'].values())
            >LIMITS['max_router_bytes']):
        raise ValueError('Combined router transfer exceeds configured cap')
    return manifest
