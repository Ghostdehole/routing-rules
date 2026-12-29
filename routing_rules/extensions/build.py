"""Compile a sidecar tree in a fresh staging directory, never inside a core feed."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
from pathlib import Path
import shutil
import tarfile

from routing_rules.clients.feeds import client_group, compact, digest, read, write
from routing_rules.clients.native import compile_file, split_matchers, WORKERS
from routing_rules.delivery.toolchain import tool, VERSIONS
from routing_rules.extensions.catalog import COMBINED, COMBO, EXCLUSIVE, PRESETS, SERVICES, service_sets
from routing_rules.extensions.inputs import ROOT, LOCK, SOURCES, acquire
from routing_rules.extensions.protection import block_sets, Protect
from routing_rules.policy.slots import indexed
from routing_rules.security.ad_guards import AD_PROFILES, TAG_PREFIX, eligible, pack_guards, regions

MIB = 1<<20
LIMIT = 3*MIB
SHARD_ROWS = 40000
ARCHIVE_MAX = 256*MIB
ARCHIVES = ('source.tar.gz','clients.tar.gz')
FORMATS = {'sing-box','srs','mrs','classical','classical-yaml','quantumult-x','v2ray-routing','egern'}


def chunks(data):
    # Bound the longest textual representation as well as the number of rules.
    rows,weight = [],0
    for entry in sorted(data):
        cost = len(entry[1].encode())+48
        if rows and (weight+cost>LIMIT-4096 or len(rows)>=SHARD_ROWS):
            yield rows
            rows,weight=[],0
        rows.append(entry)
        weight+=cost
    if rows:
        yield rows


def file_info(root,name):
    path = root/name
    size = path.stat().st_size
    if not (0<size<=LIMIT):
        raise ValueError(f'File outside shard budget: {name} {size}')
    return {'path':name,'sha256':digest(path),'bytes':size}


def compile_part(args):
    root,portable,key,entries,action = args
    outputs = client_group(portable,key,set(entries),action)
    rel = outputs.pop('sing-box')
    proto = root/rel
    proto.parent.mkdir(exist_ok=True,parents=True)
    if portable!=root:
        (portable/rel).replace(proto)
    raw = proto.read_bytes()
    native = split_matchers(read(proto))
    modes = [k for k in ('domain','ipcidr') if native[k]]
    if len(modes)!=1 or native['residual']:
        raise ValueError('Mixed or lossy projection '+key)
    mode = modes[0]
    srs,mrs = 'sing-box/'+key+'.srs','mrs/'+key+'.'+mode+'.mrs'
    compile_file(tool('sing-box'),'srs',raw,root/srs)
    text = ('\n'.join(sorted(native[mode]))+'\n').encode()
    compile_file(tool('mihomo'),mode,text,root/mrs)
    links = {k:file_info(root,n) for k,n in [('sing-box',rel),('srs',srs),('mrs',mrs)]}
    extra = {k:file_info(portable,n) for k,n in outputs.items()}
    if not FORMATS <= (links.keys() | extra.keys()):
        raise ValueError('Incomplete portable projection '+key)
    return {'id':key,'part':'names' if mode=='domain' else 'ranges','count':len(entries),
            'files':links,'archive':extra}


def directions(key,info):
    if info['policy']=='reject':
        return ['reject']
    if info['policy']=='direct':
        if info.get('segment')=='download-cn':
            return ['direct','default','hy2']
        return ['direct']
    if key=='games-steam-download' or info['family']=='academic':
        return ['default','hy2','direct']
    return ['default','hy2']


def attribution(key):
    """Link each pack to the actual review and to the terms shipped with that edition."""
    if key in SERVICES:
        spec=SERVICES[key]
        origins=['dlc/data/'+n for n in sorted(set(spec.get('dlc',[])+spec.get('evidence',[])))]
        refs=spec.get('core',[])+spec.get('core_ip',[])
        if key == 'dev-github':
            refs.append('PfGithub')
    else:
        ids=COMBO if key==COMBINED else (key,)
        origins=[s['origin']+'/'+s['file'] for s in LOCK['blocklists'] if s['id'] in ids]
        origins.extend(s['origin']+'/'+s['exceptions']['file'] for s in LOCK['blocklists']
                       if s['id'] in ids and 'exceptions' in s)
        refs=[]
    licenses={name.split('/')[0] for name in origins}
    return {'notice':'NOTICES.txt','inputs':origins,'core_groups':refs,
            'terms':{k:{'license':SOURCES[k]['license'],'file':SOURCES[k]['file']}
                     for k in sorted(licenses)},
            'original_terms_apply':True,'extra_independent_votes':0}


def make_packs(core,inputs,root,portable):
    services = service_sets(core,inputs)
    guard = Protect(core,services,inputs)
    groups = {}
    def rows():
        for name,(keys,info) in services.items():
            yield name,keys,info
        yield from block_sets(inputs,guard)
    safe=None
    with ThreadPoolExecutor(WORKERS) as pool:
        for name,data,info in rows():
            if name=='threat-mini':
                safe=eligible(data,pack_guards(regions()))
            args = [(root,portable,f'{name}-{i:03d}',part,info['policy'])
                    for i,part in enumerate(chunks(data),1)]
            parts = list(pool.map(compile_part,args))
            if not parts or len(parts)>64 or name in groups or any(
                    p['part']!=parts[0]['part'] for p in parts):
                raise ValueError('Bad pack '+name)
            groups[name] = {**info,'enabled':False,'choices':directions(name,info),
                            'attribution':attribution(name),
                            'part':parts[0]['part'],'count':len(data),'shards':parts,
                            'srs_bytes':sum(p['files']['srs']['bytes'] for p in parts)}
            print(name,len(data),'matches',len(parts),'shards',flush=True)
    groups[COMBINED]['ad_guards']=compile_guards(root,safe)
    groups[COMBINED]['ad_guard_for']=sorted(AD_PROFILES)
    return groups


def compile_guards(root,safe):
    if not safe or any(not hosts for hosts in safe.values()):
        raise ValueError('Unable to separate threats from advertising')
    # Side predicates have no outbound. Deliberately omit action-bearing client
    # templates: these are AND NOT conditions on ads, never a DIRECT rule.
    exceptions=[]
    for region,hosts in safe.items():
        key=TAG_PREFIX+region
        src='sing-box/'+key+'.json'
        srs='sing-box/'+key+'.srs'
        mrs='mrs/'+key+'.domain.mrs'
        source=compact({'version':3,'rules':[{'domain':sorted(hosts)}]})+'\n'
        write(root/src,source)
        compile_file(tool('sing-box'),'srs',source.encode(),root/srs)
        compile_file(tool('mihomo'),'domain',('\n'.join(sorted(hosts))+'\n').encode(),root/mrs)
        exceptions.append({'id':key,'part':'names','count':len(hosts),
            'files':{n:file_info(root,path) for n,path in
                     [('sing-box',src),('srs',srs),('mrs',mrs)]}})
    return exceptions


def files(root):
    return sorted(x for x in root.rglob('*') if x.is_file())


def seal(root):
    if (root/'SHA256SUMS').exists():
        raise ValueError('Refusing to reseal an existing snapshot')
    write(root/'SHA256SUMS',''.join(f'{digest(x)}  {x.relative_to(root).as_posix()}\n'
                                      for x in files(root)))
    return digest(root/'SHA256SUMS')


def archive(src,dst):
    seal(src)
    with dst.open('wb') as raw,gzip.GzipFile(fileobj=raw,filename='',mode='wb',mtime=0,compresslevel=5) as gz:
        with tarfile.open(fileobj=gz,mode='w|') as tf:
            for x in files(src):
                if x.is_symlink() or x.stat().st_size>64*MIB:
                    raise ValueError('Unsafe archive input')
                info=tarfile.TarInfo(x.relative_to(src).as_posix())
                info.size=x.stat().st_size
                with x.open('rb') as stream:
                    tf.addfile(info,stream)
    if dst.stat().st_size>ARCHIVE_MAX:
        raise ValueError('Extension archive too large')


def notices(dest,core,revision):
    shutil.copytree(ROOT/'licenses',dest/'licenses')
    notice=(ROOT/'NOTICES.txt').read_text(encoding='utf-8')
    write(dest/'NOTICES.txt',notice+'\n\nOptional extension source revision '+revision+
          '\nModified by Ghostdehole/routing-rules: reviewed subset, normalization, safety exclusions, '
          'deduplication, sharding and client translation. No additional independent vote. '
          'The corresponding source, headers, build code and input licenses are distributed in '
          'source.tar.gz of the same extensions tag. The reviewed selector mapping is in '
          'index.json. Core-derived records retain the original credits.\n'
          'Core data version: '+read(core.clients/'index.json')['feed_tag']+'\n')


def disclosure_files():
    """Local build inputs, including the exact public records used by guard_evidence."""
    for rel in ('government/services.json','government/industry.json','government/cities.json',
                'universities/evidence.json','universities/public-directories.json',
                'universities/campus-references.json','universities/roster.json',
                'universities/roster-source.json','README.md','NOTICES.txt',
                'docs/extensions.md','docs/extension-protection.md','docs/allowlist-sources.md',
                'docs/github-actions-storage.md','docs/application-evidence.md',
                'docs/security.md','docs/sources.md','docs/search-ads.md'):
        path = ROOT/rel
        if path.is_symlink() or not path.is_file() or not path.stat().st_size:
            raise ValueError('Missing or invalid source disclosure: '+rel)
        yield rel,path
    for name in ('routing_rules','policies','sources','templates','licenses'):
        for path in files(ROOT/name):
            if name!='licenses' and path.suffix not in ('.py','.json','.js','.cjs','.md','.txt','.sh','.in'):
                continue
            if path.is_symlink():
                raise ValueError('Unexpected source link: '+str(path))
            yield path.relative_to(ROOT).as_posix(),path


def disclosed_core(core,inputs):
    # Only include exact selected core inputs, not the 1,200+ group core or an installable router bundle.
    from routing_rules.extensions.catalog import DECLARATIONS,game_keys
    from routing_rules.extensions.protection import IMPORTANT
    keys = set(IMPORTANT)|set(game_keys(core,inputs))|{'PfGithub'}
    keys.update(x for s in DECLARATIONS for x in s.get('core',[])+s.get('core_ip',[]))
    for key in sorted(keys):
        path = core.by_id[key]['files']['sing-box']
        yield path,core.clients/path


def source_disclosure(root,core,revision):
    notices(root,core,revision)
    for prefix,entries in (('build',disclosure_files()),('core',disclosed_core(core,root/'inputs'))):
        for rel,path in entries:
            dest=root/prefix/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(path,dest)
    shutil.copyfile(core.dist/'NOTICES.txt',root/'CORE-NOTICES.txt')
    shutil.copyfile(core.clients/'index.json',root/'CORE-INDEX.json')


def stage(core,out,cache,revision,offline=False,refresh=False):
    from routing_rules.extensions.policy import slot_map, client_templates, ALIASES, REGIONS
    if out.exists() and any(out.iterdir()):
        raise ValueError('Use a fresh output directory')
    root,bulk,portable,src = [out/x for x in ('direct','data','portable','source')]
    for x in (root,bulk,portable,src):
        x.mkdir(exist_ok=True,parents=True)
    receipt = acquire(cache,src,offline=offline,refresh=refresh)
    source_disclosure(src,core,revision)
    for d in (root,portable):
        notices(d,core,revision)
    shutil.copyfile(src/'sources.json',root/'upstream.json')
    groups = make_packs(core,src/'inputs',root,portable)
    from routing_rules.extensions.validity import windows
    for key,window in windows(receipt).items():
        groups[key]['validity']=window
    write(portable/'validity.json',compact(windows(receipt))+'\n')
    core_index=read(core.clients/'index.json')
    base = {k:core_index[k] for k in ('canonical_tag','feed_tag','client_checksums_sha256',
                                       'data_checksums_sha256')}
    base['policy_sha256'] = digest(core.clients/'policy.json')
    index={'schema':1,'scope':'sidecar','enabled':False,'adg_filter_bytes':0,
           'core':base,'source_commit':revision,'upstream':receipt['commits'],
           'tools':{k:VERSIONS[k] for k in ('sing-box','sing-box-compat','mihomo')},
           'shard_limit_bytes':LIMIT,'groups':groups,'presets':PRESETS,'exclusive':EXCLUSIVE,
           'aliases':ALIASES,'platform_before_region':REGIONS,
           'policy':'policy.json','checksums':'SHA256SUMS','archive':'clients.tar.gz',
           'licenses':'NOTICES.txt','source':'source.tar.gz','subscriptions':'subscriptions.json'}
    program = indexed(core.base,core.groups)
    write(root/'policy.json',compact({**program,'extension_slots':slot_map(groups)})+'\n')
    write(root/'strict-policy.json',compact({**indexed(core.strict,core.groups),
                                               'extension_slots':slot_map(groups)})+'\n')
    from routing_rules.security.ad_review import export
    index['ad_review']=export(core,root,groups)
    from routing_rules.security.allowlists import review
    index['public_allowlists']=review.export(out,cache,refresh,offline)
    write(root/'packs.json',compact(index)+'\n')
    client_templates(portable,groups)
    shutil.copyfile(ROOT/'docs/extension-protection.md',portable/'examples/README.md')
    return index
