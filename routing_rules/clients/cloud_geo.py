"""Cloud-only native projections of the exact two canonical DATs.

The PassWall2 adapter keeps its UCI labels. A content-addressed table binds them
to SRS objects without interpreting any domain or subnet on the device.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import shutil
import tarfile
import tempfile

from routing_rules.clients.feeds import KINDS, compact, digest, domain_tag, read, write
from routing_rules.core.geo import cidrs, fields, tags
from routing_rules.clients.native import WORKERS, compile_file, minimal_domains, run, split_matchers
from routing_rules.delivery.toolchain import VERSIONS, tool

# Official PW2 CN-group anchors and native selectors not necessarily in catalog.json.
ANCHORS = frozenset({
    'geoip-cn', 'geoip-private', 'geoip-google', 'geoip-telegram',
    'geosite-cn', 'geosite-geolocation-!cn', 'geosite-category-ai-!cn',
    'geosite-category-games', 'geosite-category-games@cn', 'geosite-x',
    # Preserve explicit custom references even when PfGithub renders literals.
    # This file remains a faithful translation of DAT, not an enabled rule.
    'geosite-github',
})
KEY = re.compile(r'geo(?:site|ip)-[a-z0-9!_-]+(?:@[a-z0-9!_-]+)?')
LIMIT = 4 * 1024 * 1024


def required(src):
    labels = set(ANCHORS)
    for name in ('policy.json', 'catalog.json'):
        for row in read(src / name):
            for item in row['domains'] + row['ips']:
                if item.startswith(('geosite:', 'geoip:')):
                    key = item.lower().replace(':', '-', 1)
                    if not KEY.fullmatch(key):
                        raise ValueError('Unexpected PassWall2 reference ' + item)
                    labels.add(key)
    return labels


def source_rows(src):
    for name, body in sorted(tags((src/'geosite.dat').read_bytes()).items()):
        entries = domain_tag(body)
        subsets = defaultdict(set)
        for row, flags in entries.items():
            for flag in flags:
                subsets[json.loads(flag)['key'].lower()].add(row)
        yield 'geosite-' + name, entries
        for attr, subset in sorted(subsets.items()):
            yield 'geosite-' + name + '@' + attr, subset
    for name, body in sorted(tags((src/'geoip.dat').read_bytes()).items()):
        if name == 'cn-without-bgp' or any(k == 3 and v for k, v in fields(body)):
            raise ValueError('Forbidden or inverted IP label ' + name)
        yield 'geoip-' + name, {('ip_cidr', str(n)) for n in cidrs(body)}


def as_source(entries):
    fields_by_kind = defaultdict(list)
    for kind, val in sorted(entries):
        if kind not in (*KINDS, 'ip_cidr') or not val:
            raise ValueError('Unexpected GeoData matcher')
        fields_by_kind[kind].append(val)
    # The official source format uses OR across rule objects, not fields.
    return {'rules': [{k:v} for k,v in fields_by_kind.items()], 'version':3}


def build_one(folder, key, entries):
    if not KEY.fullmatch(key) or len(key)>122 or not entries:
        raise ValueError('Invalid or empty binary label ' + key)
    doc = as_source(entries)
    raw = (compact(doc)+'\n').encode()
    srs = folder/'srs'/(key+'.srs')
    compile_file(tool('sing-box'), 'srs', raw, srs)
    if not 8 <= srs.stat().st_size <= LIMIT or srs.read_bytes()[:3] != b'SRS':
        raise ValueError('Oversize or invalid selector ' + key)
    record = {'members': len(entries), 'source_sha256': sha256(raw).hexdigest(),
              'srs': digest(srs), 'providers': {}}
    for mode, terms in split_matchers(doc).items():
        if not terms:
            continue
        if mode == 'domain':
            terms = set(minimal_domains(terms))
        payload = '\n'.join(sorted(terms))+'\n'
        name = key + '.' + mode + ('.list' if mode=='residual' else '.mrs')
        target = folder/'mrs'/name
        if mode == 'residual':
            write(target,payload)
        else:
            compile_file(tool('mihomo'),mode,payload.encode(),target)
        record['providers'][mode] = {'file':name, 'sha256':digest(target)}
    if not record['providers']:
        raise ValueError('Missing native provider ' + key)
    return key, record


def compile_all(src, folder):
    # Bound memory even with two million network rows. Do not materialize the
    # world's CIDRs once per worker or queue an unbounded list of term sets.
    results = {}
    pending = []
    def collect(job):
        k,r = job.result()
        if k in results:
            raise ValueError('Duplicate selector ' + k)
        results[k] = r
        if len(results) % 500 == 0:
            print(f'Native geodata {len(results)}', flush=True)
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for key, entries in source_rows(src):
            if len(entries)>45000:
                while pending:
                    collect(pending.pop(0))
            pending.append(pool.submit(build_one, folder, key, entries))
            if len(pending)>=2*WORKERS or len(entries)>45000:
                collect(pending.pop(0))
        for job in pending:
            collect(job)
    missing = required(src) - results.keys()
    if missing or len(results)<1600:
        raise ValueError('Native compilation incomplete: ' + str(sorted(missing)[:6]))
    return results


def validate_bindings(index, links, *, must=()):
    if (not isinstance(index,dict) or not set(must)<=index.keys() or
            not 1100 <= len(index) <= 4000 or 'geoip-cn-without-bgp' in index):
        raise ValueError('Incomplete or forbidden native label table')
    objects = {v for k,v in links.items() if k.endswith('.srs')}
    for k,v in index.items():
        if (not KEY.fullmatch(k) or len(k)>122 or not isinstance(v,str)
                or not re.fullmatch('[0-9a-f]{64}',v) or v not in objects):
            raise ValueError('Invalid or orphaned native selector ' + k)


def bind(src,clients,folder,records):
    """Reuse identical compiled SRS. No DAT, SQL or new route in the router map."""
    from routing_rules.delivery.router_package import logical_files
    included = {digest(path) for name,path in logical_files(clients).items() if name.endswith('.srs')}
    needed = required(src)
    table = {}
    for key in sorted(needed):
        record = records[key]
        signature = record['srs']
        if signature not in included:
            # Use the old receiver's allowed split namespace. No raw Geo name
            # becomes a path and no entry here becomes an enabled selector.
            dest = clients / ('split/geo-'+signature+'.srs')
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(folder/'srs'/(key+'.srs'),dest)
            included.add(signature)
        table[key] = signature
    links = {k:digest(p) for k,p in logical_files(clients).items()}
    validate_bindings(table,links,must=needed)
    return table


def providers_for(records):
    providers = {}
    for key,record in records.items():
        for mode,info in record['providers'].items():
            text = mode=='residual'
            providers[key+'.'+mode]={
                'type':'file','path':'./'+info['file'],
                'format':'text' if text else 'mrs','behavior':'classical' if text else mode,
            }
    return {'rule-providers':providers}


def archive(path,folder,tag,notice):
    # These are downloadable libraries, not router payloads. Neither package
    # permits symlinks, generated config from the engine, or path traversal.
    files = {p.name:p for p in folder.iterdir() if p.is_file()}
    files['NOTICES.txt'] = notice
    for name,p in files.items():
        if p.is_symlink() or not re.fullmatch(r'[a-zA-Z0-9@!_.-]+',name) or '..' in name:
            raise ValueError('Unsafe native filename')
    checks = ''.join(digest(p)+'  '+k+'\n' for k,p in sorted(files.items()))
    def add(tar,name,data):
        item=tarfile.TarInfo(name)
        item.size=len(data)
        item.mode=0o644
        tar.addfile(item,io.BytesIO(data))
    with path.open('wb') as f, gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0,compresslevel=4) as z, \
            tarfile.open(fileobj=z,mode='w|',format=tarfile.PAX_FORMAT) as tar:
        add(tar,'SHA256SUMS',checks.encode())
        for name,p in sorted(files.items()):
            add(tar,name,p.read_bytes())
    return {'asset':path.name,'bytes':path.stat().st_size,'sha256':digest(path),
            'files':len(files)+1,'canonical_tag':tag}


def validate_engines(folder,records):
    # Load binary providers with strictly local paths. No remote geo update.
    with tempfile.TemporaryDirectory() as tmp:
        scratch=Path(tmp)
        cfg=scratch/'native.json'
        srs=folder/'srs'
        sets=[{'type':'local','tag':k,'format':'binary','path':k+'.srs'} for k in records]
        write(cfg,compact({'route':{'rule_set':sets},'outbounds':[{'type':'direct','tag':'direct'}]}))
        for name in ['sing-box','sing-box-compat']:
            if 'sing-box version '+VERSIONS[name]+'\n' not in run(tool(name),'version').replace('\r',''):
                raise ValueError('Unexpected sing-box build')
            run(tool(name),'check','-c',cfg,cwd=srs,timeout=240)
        providers=providers_for(records)
        write(cfg,compact({**providers,'mode':'rule','rules':[
            'RULE-SET,'+k+',DIRECT' for k in providers['rule-providers']]+['MATCH,DIRECT']}))
        mrs=(folder/'mrs').resolve()
        msg=run(tool('mihomo'),'-t','-d',mrs,'-f',cfg,cwd=scratch,timeout=240)
        if 'successful' not in msg.lower() or 'level=error' in msg.lower():
            raise ValueError('Mihomo refused a native provider: '+msg[-500:])


def finalize(src,clients,bulk,tag,folder,records):
    table=bind(src,clients,folder,records)
    providers=providers_for(records)
    hashes={name:digest(src/name) for name in ('geosite.dat','geoip.dat')}
    index={'schema':1,'canonical_tag':tag,'sources':hashes,'compilers':VERSIONS,
           'labels':records,'passwall2':sorted(table),'enabled':False,
           'scope':'raw DAT projections; no default routing decisions'}
    # Seal before Mihomo opens its runtime directory (it may write cache.db).
    for mode in ('srs','mrs'):
        write(folder/mode/'index.json',compact(index)+'\n')
    write(folder/'mrs/rule-providers.yaml',compact(providers)+'\n')
    archives={k:archive(bulk/('geodata-'+k+'.tar.gz'),folder/k,tag,clients/'NOTICES.txt')
              for k in ('srs','mrs')}
    validate_engines(folder,records)
    report={'geosite':sum(k.startswith('geosite-') and '@' not in k for k in records),
            'attributes':sum('@' in k for k in records),
            'geoip':sum(k.startswith('geoip-') for k in records),
            'srs':len(records),'mrs':sum(i['format']=='mrs' for i in providers['rule-providers'].values()),
            'classical':sum(i['format']=='text' for i in providers['rule-providers'].values()),
            'only_classical':[k for k,r in records.items() if set(r['providers'])=={'residual'}],
            'archive':archives,'dat_sha256':hashes,
            'selectors':len(table),'distinct_selectors':len(set(table.values())),
            'selectors_sha256':sha256(compact(table).encode()).hexdigest(),
            'router_conversion':False,'router_default':'srs','xray_download':'on-demand'}
    write(clients/'native-selectors.json',compact(table)+'\n')
    write(bulk/'native-coverage.json',compact(report)+'\n')
    print('Checked native geodata',compact(report),flush=True)
    return table,report


def generate(src,clients,bulk,tag):
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        records=compile_all(src,folder)
        return finalize(src,clients,bulk,tag,folder,records)
