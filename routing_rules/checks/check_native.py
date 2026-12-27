"""Read the published projections with a second official decoder, with no network."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import re
import tarfile
import tempfile

from routing_rules.clients.cloud_geo import as_source, providers_for, required, source_rows
from routing_rules.clients.feeds import compact, digest, read
from routing_rules.clients.native import WORKERS, run, split_matchers
from routing_rules.checks.provider_files import read_binary
from routing_rules.checks.srs_membership import verify_tree
from routing_rules.delivery.router_package import verify_combined
from routing_rules.delivery.toolchain import tool, VERSIONS


def unpack(path,dest):
    dest.mkdir()
    # No extraction of ownership, links, paths from a nested dir or metadata.
    names=set()
    total=0
    with tarfile.open(path,'r:gz') as archive:
        for obj in archive:
            name=obj.name
            total+=obj.size
            if (name in names or '..' in name or not re.fullmatch('[a-zA-Z0-9@!._-]+',name)
                    or not obj.isfile() or not 0 < obj.size <= 8<<20 or total>96<<20):
                raise ValueError('Unexpected archive member')
            names.add(name)
            with (dest/name).open('xb') as writer:
                writer.write(archive.extractfile(obj).read())
    expected={'SHA256SUMS'}
    for line in (dest/'SHA256SUMS').read_text(encoding='ascii').splitlines():
        h,name=line.split('  ')
        if name not in names or name in expected or digest(dest/name)!=h:
            raise ValueError('Bad native member checksum')
        expected.add(name)
    if names!=expected:
        raise ValueError('Native file list mismatch')
    return names


def expand(doc):
    seen=set()
    for row in doc['rules']:
        if len(row)!=1:
            raise ValueError('Combined matcher fields')
        (k,values),=row.items()
        if isinstance(values,str):
            values=[values]
        if not isinstance(values,list) or not values:
            raise ValueError('Missing values')
        seen.update((k,value) for value in values)
    return seen


def member_hash(rows):
    return sha256((compact(as_source(rows))+'\n').encode()).hexdigest()


def check_geo_providers(folder, scratch, key, rows, providers):
    """A matching index alone does not prove that a provider has the expected members."""
    expected = {mode: values for mode, values in split_matchers(as_source(rows)).items() if values}
    if providers.keys() != expected.keys():
        raise ValueError('Missing or unexpected provider type: ' + key)
    for mode, values in expected.items():
        path = folder / providers[mode]['file']
        if mode == 'residual':
            if path.read_text('utf-8').splitlines() != sorted(values):
                raise ValueError('Changed Geo residual rules: ' + key)
        else:
            read_binary(path, mode, values, scratch)


def unpack_and_replay(src,out,tmp):
    src,out=src.resolve(),out.resolve()
    clients,bulk=out/'clients',out/'data'
    manifest=verify_combined(src,clients,bulk)
    native=manifest['native']
    table=read(clients/'native-selectors.json')
    sources={k:digest(src/k) for k in ('geosite.dat','geoip.dat')}
    data=None
    for flavor in ('srs','mrs'):
        names=unpack(bulk/('geodata-'+flavor+'.tar.gz'),tmp/flavor)
        index=read(tmp/flavor/'index.json')
        if (index['canonical_tag']!=manifest['canonical_tag'] or index['sources']!=sources
                or data is not None and data!=index or index['enabled'] is not False
                or index['compilers']!=VERSIONS or index['passwall2']!=sorted(required(src))):
            raise ValueError('Split geodata source, tools or activation')
        data=index
        expect={'SHA256SUMS','NOTICES.txt','index.json'}
        if flavor=='mrs':
            expect.add('rule-providers.yaml')
            if read(tmp/flavor/'rule-providers.yaml')!=providers_for(index['labels']):
                raise ValueError('Incomplete MRS providers')
        for key,r in index['labels'].items():
            files={key+'.srs':r['srs']} if flavor=='srs' else {
                v['file']:v['sha256'] for v in r['providers'].values()}
            for filename,h in files.items():
                if filename not in names or filename in expect or digest(tmp/flavor/filename)!=h:
                    raise ValueError('Unverified provider '+filename)
                expect.add(filename)
        if names!=expect or digest(clients/'NOTICES.txt')!=digest(tmp/flavor/'NOTICES.txt'):
            raise ValueError('Unexpected native files or licensing')
    labels=data['labels']
    if (table!={k:labels[k]['srs'] for k in data['passwall2']}
            or len(labels)!=native['srs'] or len(table)!=len(data['passwall2'])):
        raise ValueError('Router mappings do not match canonical labels')
    observed=set()
    for key,rows in source_rows(src):
        spec=labels[key]
        if key in observed or spec['source_sha256']!=member_hash(rows) or spec['members']!=len(rows):
            raise ValueError('Data projection differs from the original DAT: '+key)
        observed.add(key)
    if observed!=set(labels):
        raise ValueError('Missing source label')
    print('Replayed all canonical GeoSite attributes and GeoIP networks',len(observed),flush=True)
    def decode(key):
        dest=tmp/(key+'.json')
        run(tool('sing-box-compat'),'rule-set','decompile','--output',dest,tmp/'srs'/(key+'.srs'))
        rows=expand(read(dest))
        if labels[key]['source_sha256']!=member_hash(rows) or len(rows)!=labels[key]['members']:
            raise ValueError('SRS membership changed: '+key)
        check_geo_providers(tmp/'mrs', tmp, key, rows, labels[key]['providers'])
        return len(rows)
    with ThreadPoolExecutor(min(4,WORKERS)) as pool:
        atoms=sum(pool.map(decode, sorted(labels,key=lambda k:labels[k]['members'])))
    print('Verified client binary membership', compact(verify_tree(clients, native_hashes=table.values())), flush=True)
    return {'decoded_with':VERSIONS['sing-box-compat'],'srs':len(labels),'members':atoms,
            'mrs':native['mrs'],'classical':native['classical'],'selectors':len(table),
            'default_download':'srs','adg_added':0}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('src',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        print(compact(unpack_and_replay(args.src,args.out,Path(tmp))))
