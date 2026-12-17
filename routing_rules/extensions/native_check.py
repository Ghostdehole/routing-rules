"""Read back every binary. Use real kernels, plus a PAC run with no external lookups."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import tempfile

from routing_rules.extensions.policy import refs
from routing_rules.extensions.testing import profiles
from routing_rules.checks.dns_lab import probe
from routing_rules.clients.feeds import compact, curated_rows, digest, read, write
from routing_rules.clients.native import run, WORKERS
from routing_rules.clients.portable import index_pac
from routing_rules.policy.routing import render, fixture
from routing_rules.checks.route_dns_consistency import CHECKS
from routing_rules.delivery.toolchain import tool, VERSIONS
from routing_rules.checks.validate import process
from routing_rules.security.ad_guards import AD_PROFILES, parts as all_parts

ENGINES=('sing-box','sing-box-compat')


def decode(root,shard,engine,stage):
    """Read SRS with the actual target reader and compare every atom."""
    srs=shard['files']['srs']
    src=shard['files']['sing-box']
    file=stage/(shard['id']+'.json')
    if any(digest(root/art['path'])!=art['sha256'] for art in (srs,src)):
        raise ValueError('SRS/JSON digest mismatch '+shard['id'])
    run(tool(engine),'rule-set','decompile','--output',file,root/srs['path'])
    raw=curated_rows(read(root/src['path']))
    # The native writer serializes singleton lists as a scalar.
    expanded=read(file)
    for row in expanded['rules']:
        for field,value in row.items():
            if isinstance(value,str):
                row[field]=[value]
    binary=curated_rows(expanded)
    if raw!=binary or len(raw)!=shard['count']:
        raise ValueError('Decoded membership changed '+shard['id'])
    return len(binary)


def verify_srs(core,root,groups,tmp):
    report={}
    parts=all_parts(groups)
    for engine in ENGINES:
        if 'sing-box version '+VERSIONS[engine]+'\n' not in run(tool(engine),'version').replace('\r',''):
            raise ValueError('Unexpected engine '+engine)
        stage=tmp/engine
        stage.mkdir()
        with ThreadPoolExecutor(WORKERS) as pool:
            atoms=sum(pool.map(lambda p:decode(root,p,engine,stage),parts))
        total=0
        results={}
        for label,p in profiles(core,groups):
            absolute=deepcopy(p)
            for row in absolute['order']:
                if 'exclude_ad_hosts' in row:
                    row['exclude_ad_hosts']={k:str((root/v.removeprefix('extensions/')).resolve())
                                              for k,v in row['exclude_ad_hosts'].items()}
                if row.get('file','').startswith('extensions/'):
                    row['file']=str((root/row['file'].removeprefix('extensions/')).resolve())
            cases=list(CHECKS)
            if label in ('balanced','balanced-cn','balanced-strict','heavy-strict'):
                cases.append({'direction':'proxy','hosts':['iproyal.com','www.iproyal.com',
                              'cms.iproyal.com','cdn-apid.iproyal.com','api.iproyal.com','images.test.iproyal.com']})
            if label=='balanced-cn':
                cases.append({'direction':'direct','hosts':['api.bilibili.com','live.bilibili.com',
                    'passport.bilibili.com','pay.bilibili.com','video.cm.bilibili.com',
                    'images.pinduoduo.com','file.elecfans.com']})
                cases.append({'direction':'proxy','hosts':['docs.bugsnag.com','app.bugsnag.com']})
            lab=probe(core.clients,absolute,engine,cases)
            results[label]={'queries':len(lab['checks']),'adg_unexpected':lab['adg_unexpected'],
                            'remote_failure_cases':sum(s['query'].startswith(('retry.','both-down.'))
                                                       for s in lab['checks'])}
            if label in ('baseline','strict'):
                continue
            cfg=fixture(render(p))
            linked=cfg['route']['rule_set']
            for link in linked:
                path=link['path']
                resolved=(root/path[len('extensions/'):] if path.startswith('extensions/')
                          else core.clients/path).resolve()
                if not resolved.is_file():
                    raise ValueError('Missing compiled reference')
                link['path']=str(resolved)
            if label=='balanced':
                paths={x['path'] for x in linked}
                for part in parts:
                    path=str((root/part['files']['srs']['path']).resolve())
                    if path not in paths:
                        linked.append({'tag':'idle-'+part['id'],'type':'local','format':'binary','path':path})
            answer=process([tool(engine),'--disable-color','check','-c','stdin'],compact(cfg).encode(),tmp)
            if 'deprecated' in answer.lower():
                raise ValueError('Deprecated option in profile '+label)
            total+=1
        report[VERSIONS[engine]]={'native_profiles':total,'decoded_srs':len(parts),'atoms':atoms,
                                  'loopback':results}
        print('SRS',engine,report[VERSIONS[engine]],flush=True)
    return report


def check_mihomo(out,groups,tmp):
    providers=read(out/'portable/mrs-providers.yaml')['rule-providers']
    expected={p['id']:'./'+p['files']['mrs']['path'] for p in all_parts(groups)}
    if {k:v['path'] for k,v in providers.items()}!=expected:
        raise ValueError('Missing MRS reference')
    for meta in providers.values():
        if meta['type']!='file' or not (out/'direct'/meta['path']).is_file():
            raise ValueError('Unsafe provider')
    combined=[rule for k in sorted(AD_PROFILES) for rule in
              read(out/'portable/examples'/(k+'.mihomo.yaml'))['rules']]
    cfg={'mode':'rule','rule-providers':providers,'rules':combined+['RULE-SET,'+key+',DIRECT'
         for key in providers if not key.startswith('ad-guard-')]+['MATCH,DIRECT']}
    conf=tmp/'mihomo.yaml'
    write(conf,compact(cfg))
    response=run(tool('mihomo'),'-t','-d',(out/'direct').resolve(),'-f',conf,cwd=tmp,timeout=180)
    if 'successful' not in response.lower() or 'level=error' in response.lower():
        raise ValueError('Invalid providers: '+response[-320:])
    return {'providers':len(providers),'version':VERSIONS['mihomo']}


def make_pac(core,out,groups,tmp):
    lookup={g['id']:out/'direct'/g['files']['sing-box'] for g in refs(groups)}
    def rows(key):
        if key in lookup:
            return curated_rows(read(lookup[key]))
        return curated_rows(read(core.clients/core.by_id[key]['files']['sing-box']))
    program=next(p for label,p in profiles(core,groups) if label=='balanced')
    pac,details=index_pac(program,rows)
    process(['node','--check'],pac.encode(),tmp)
    checks={host:('DIRECT' if row['direction']=='direct' else 'PROXY 127.0.0.1:7890')
            for row in CHECKS for host in row['hosts']}
    checks.update({'unclassified.invalid':'PROXY 127.0.0.1:7890','pay.weixin.qq.com':'DIRECT',
                   'iproyal.com':'PROXY 127.0.0.1:7890','www.iproyal.com':'PROXY 127.0.0.1:7890',
                   'cms.iproyal.com':'PROXY 127.0.0.1:7890','images.test.iproyal.com':'PROXY 127.0.0.1:7890',
                   'cdn-apid.iproyal.com':'PROXY 127.0.0.1:7890',
                   'app.bugsnag.com':'PROXY 127.0.0.1:7890','images.pinduoduo.com':'DIRECT',
                   'file.elecfans.com':'DIRECT',
                   'stun.weixin.qq.com':'DIRECT','mini.servicewechat.com':'DIRECT',
                   'adnxs.com':'PROXY 127.0.0.1:9'})
    js=pac+'\nconst tests = '+compact(checks)+';\n'+"""
for(const [name,route] of Object.entries(tests)){
    if(FindProxyForURL("https://"+name+"/",name)!==route) throw new Error("PAC "+name);
}
"""
    process(['node'],js.encode(),tmp)
    write(out/'portable/examples/balanced.pac',pac)
    return {'domains':details['terms'],'not_expressible':details['unsupported'],'cases':len(checks),
            'note':'Full example with reviewed selectors and balanced filters. No IP/port support. PAC reject is advisory.'}


def native_checks(core,out,groups):
    with tempfile.TemporaryDirectory() as work:
        tmp=Path(work).resolve()
        return {'sing-box':verify_srs(core,out/'direct',groups,tmp),
                'mihomo':check_mihomo(out,groups,tmp),'pac':make_pac(core,out,groups,tmp)}
