"""Read-only candidate checks with pinned engines and synthetic loopback traffic."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

from routing_rules.delivery.bundle import budget
from routing_rules.checks.dns_lab import probe
from routing_rules.checks.provider_files import check_native_files, check_active_files
from routing_rules.clients.feeds import compact, read, write, digest
from routing_rules.delivery.feeds_publish import verify
from routing_rules.clients.native import ENV, run
from routing_rules.policy import regional
from routing_rules.policy.protected_services import PRECEDENCE
from routing_rules.delivery.router_package import verify_combined
from routing_rules.clients.render_profile import profile as verified_profile
from routing_rules.clients.render_templates import render_templates
from routing_rules.policy.routing import policy, render, fixture, STRICT_OPTIONS
from routing_rules.policy.replay import check_samples, replay_programs
from routing_rules.policy.scenarios import ROOT
from routing_rules.delivery.toolchain import tool, VERSIONS
from routing_rules.policy.slots import expected_for


def process(cmd, raw, cwd, env=None):
    result=subprocess.run(cmd,input=raw,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                          env=env or ENV,timeout=180)
    text=result.stdout.decode('utf-8','replace')
    if result.returncode or 'FATAL[' in text:
        raise ValueError(Path(cmd[0]).name+' check failed: '+text[-600:])
    return text


def check_policy(clients, groups, scenes):
    from routing_rules.security.web_controls import replay
    from routing_rules.policy.replay import Matcher
    base = read(clients/'policy.json')
    replay(clients, groups, base, Matcher(clients, groups))
    for name,doc,opts in (('policy','sing-box',{}),
            ('strict-policy','strict',STRICT_OPTIONS)):
        stored=read(clients/(name+'.json'))
        expected=expected_for(stored,policy(groups,scenes,base['transports'],opts),groups)
        if (stored!=expected or read(clients/f'{doc}.json')!=render(expected)
                or verified_profile(clients,opts)!=render(expected)):
            raise ValueError('Activation policy differs from the published selections')
    contents=render(base)
    if check_samples(clients,groups,scenes,base['transports'])!=read(clients/'regression.json'):
        raise ValueError('Regression results do not describe the candidate profiles')
    if (contents['dns']!=read(clients/'dns.json') or contents['dns']['final']!='remote'
            or contents['route']['final']!='proxy' or contents['route']['default_domain_resolver']!='remote'
            or any(x.get('part')!='names' and x.get('dns') for x in base['order'])):
        raise ValueError('Unsafe DNS handling')
    for rule in contents['dns']['rules']:
        if rule.get('server')=='adg' and (not rule.get('rule_set') or not all(
                k.endswith('-names') for k in rule['rule_set'])):
            raise ValueError('Direct DNS requires an explicit domain whitelist')
    for item in contents['route']['rule_set']:
        if not (clients/item['path']).is_file():
            raise ValueError('Broken native ruleset link')
    if base['router']['ipv6']!='preserve' or base['router']['local_proxy'] or base['router']['adg_filters']!='untouched':
        raise ValueError('This release cannot change device toggles')
    return base


def check_boxes(clients, base, groups, scenes):
    audited=[]
    programs=replay_programs(clients,groups,scenes,base['transports'])
    profiles=list(programs.values())
    profiles.append(policy(groups,scenes,base['transports'],{'block_encrypted_dns':False,
                    'firefox_canary':False,'extra_ads':True}))
    sentinels=[]
    if scenes.keys() & regional.GROUPS.keys():
        targets=regional.witnesses(regional.load_policy())
        sentinels=[{'direction':d,'hosts':[h for h,target in targets.items() if target==d]}
                   for d in ('direct','proxy')]
    for name in ('sing-box','sing-box-compat'):
        for index,profile in enumerate(profiles):
            config=fixture(render(profile))
            if index==0:
                # Check *every* compiled set, including inactive choices. Their
                # registration must not create a routing rule by itself.
                linked={r['path'] for r in config['route']['rule_set']}
                for i,path in enumerate(sorted(clients.rglob('*.srs'))):
                    relative=path.relative_to(clients).as_posix()
                    if relative not in linked:
                        config['route']['rule_set'].append({'tag':f'registered-{i}','type':'local',
                                              'format':'binary','path':relative})
            result=process([tool(name),'--disable-color','check','-c','stdin'],compact(config).encode(),clients)
            if 'deprecated' in result.lower():
                raise ValueError('Deprecated options in new profile: '+result[-450:])
        # Exercise the actual binary matchers and DNS retry paths on loopback.
        labs=[probe(clients,base,name,sentinels)]
        if sentinels:
            labs.append(probe(clients,programs['strict'],name,sentinels))
        audited.append({'name':name,'version':VERSIONS[name],'profiles':len(profiles),
                        'local_cases':sum(len(lab['checks']) for lab in labs),
                        'adg_unexpected':sum(lab['adg_unexpected'] for lab in labs)})
    return audited


def check_providers(clients, groups, scratch):
    providers=read(clients/'mrs/rule-providers.yaml')['rule-providers']
    catalog={g['id']:g for g in groups}
    check_native_files(clients,[g['id'] for g in groups],providers,scratch,catalog)
    check_active_files(clients,groups,providers)
    config={'mode':'rule','rule-providers':providers,
            'rules':['RULE-SET,'+k+',DIRECT' for k in providers]+['MATCH,DIRECT']}
    path=scratch/'mihomo.yaml'
    write(path,compact(config))
    msg=run(tool('mihomo'),'-t','-d',clients,'-f',path,cwd=clients,timeout=120)
    if 'successful' not in msg.lower() or 'level=error' in msg.lower():
        raise ValueError('Mihomo rejected providers')
    # Check the portable YAML fragments with the same local counterparts,
    # without performing 1,000 HTTP provider updates during validation.
    for client in ('mihomo','clash','stash'):
        profile=read(clients/client/'rules.yaml')
        profile['proxy-groups']=[{'type':'select','name':'PROXY','proxies':['DIRECT']}]
        for item in profile['rule-providers'].values():
            prefix='https://raw.githubusercontent.com/Ghostdehole/routing-rules/feeds/'
            target=item.pop('url')
            if not target.startswith(prefix) or not (clients/target[len(prefix):]).is_file():
                raise ValueError('Broken provider URL')
            item.pop('interval')
            item.update(path='./'+target[len(prefix):],type='file')
        write(path,compact(profile))
        log=run(tool('mihomo'),'-t','-d',clients,'-f',path,cwd=clients,timeout=120)
        if 'successful' not in log.lower() or 'level=error' in log.lower():
            raise ValueError('Mihomo rejected portable profile: '+client)
    return len(providers)


def check_xray(src,scratch):
    # Routing both expressions in a single rule would change OR to AND.
    config={'outbounds':[{'protocol':'freedom','tag':'direct'}],'routing':{'rules':[
        {'type':'field','domain':['geosite:'+s for s in ('cn','google','apple','tencent','github','bilibili')],
         'outboundTag':'direct'},
        {'type':'field','ip':['geoip:'+s for s in ('cn','us','hk','mo','tw','private','telegram')],
         'outboundTag':'direct'}]}}
    file=scratch/'xray.json'
    write(file,compact(config))
    msg=process([tool('xray'),'run','-test','-c',file],None,scratch,
                env={**ENV,'XRAY_LOCATION_ASSET':str(src)})
    if 'Configuration OK' not in msg or VERSIONS['xray'] not in msg:
        raise ValueError('Xray rejected geodata or unexpected version')
    return 'passed'


def validate(src,out):
    src,out=src.resolve(),out.resolve()
    clients,bulk=out/'clients',out/'data'
    index=read(clients/'index.json')
    manifest=verify_combined(src,clients,bulk)
    if manifest['budget']['canonical_assets']!=budget(src) or manifest['budget']['feed_assets']!=budget(bulk):
        raise ValueError('Unexpected publication size')
    if (index['manifest']!='manifest.json' or index['canonical_tag']!=manifest['canonical_tag']
            or digest(clients/'catalog.json')!=manifest['published_catalog']['sha256']):
        raise ValueError('Feed pointer mismatch')
    groups=read(clients/'catalog.json')['groups']
    sources=read(bulk/'scenario-sources.json')
    scenes=sources['groups']
    if (regional.SOURCE in sources['evidence'] or any(g['id'] in regional.GROUPS for g in groups)):
        if (sources['evidence'].get(regional.SOURCE) != regional.load_policy()
                or not scenes.keys() & regional.GROUPS.keys()):
            raise ValueError('Missing or stale regional evidence')
    base=check_policy(clients,groups,scenes)
    from routing_rules.security.web_controls import verify_delivery
    controls=verify_delivery(clients,bulk,groups)
    if len(groups)<PRECEDENCE['limits']['minimum_srs_groups']:
        raise ValueError('SRS group floor violated')
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        native=check_boxes(clients,base,groups,scenes)
        provider_count=check_providers(clients,groups,tmp)
        pinned=render_templates(clients,tmp/'pinned')
        rolling=render_templates(clients,tmp/'rolling','rolling')
        if (pinned['verified_sources']!=rolling['verified_sources'] or any(
                value!=rolling['verified_sources'][key] for key,value in rolling['outputs'].items())):
            raise ValueError('Portable template edition mismatch')
        core=check_xray(src,tmp)
        # .pac is not a Node module suffix. Parse identical bytes on stdin.
        process(['node','--check'],(clients/'pac/proxy.pac').read_bytes(),tmp)
        pac=json.loads(run('node',ROOT/'routing_rules/checks/pac_check.cjs',clients))
    for path,field,extra in ((clients,'client_checksums_sha256',('index.json',)),(bulk,'data_checksums_sha256',())):
        if verify(path,extra)['SHA256SUMS']!=index[field]:
            raise ValueError('Feed hashes changed after native checks')
    print(compact({'sing_box':native,'controls':controls,'mihomo_providers':provider_count,'xray':core,'pac':pac,
                   'pinned_template_files':len(pinned['verified_sources']),
                   'release_files':manifest['budget'],'router_bytes':manifest['router']['bytes']}),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('canonical',type=Path)
    cli.add_argument('out',type=Path)
    args=cli.parse_args()
    validate(args.canonical,args.out)
