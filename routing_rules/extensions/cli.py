"""Build, validate, or render opt-in editions. No device operations."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from routing_rules.extensions import build, release, reports, safety, testing, validity
from routing_rules.extensions.catalog import Core
from routing_rules.extensions.inputs import ROOT, sha, fetch
from routing_rules.extensions.policy import choices_for, render_program, validate_bound
from routing_rules.clients.feeds import compact, digest, read, write
from routing_rules.checks.route_dns_consistency import check as dns_check, directions
from routing_rules.policy.routing import render


def build_command(args):
    from routing_rules.extensions.native_check import native_checks
    core,out=Core(args.core),args.out
    revision=args.revision or subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    compat=release.check_core(core)
    previous=None
    if args.previous:
        previous=read(args.previous)
        if (not release.matches_prior(previous)
                or previous['core']['canonical_tag']!=read(core.pub/'export/data/diff.json')['from']):
            raise ValueError('Malformed baseline')
    index=build.stage(core,out,args.cache,revision,offline=args.offline,refresh=args.refresh)
    data=out/'direct'
    groups=index['groups']
    report={'before':testing.baseline(core,out/'source/inputs'),'compat':compat,
            'native':native_checks(core,out,groups),'safety':safety.audit(core,out)}
    report.update(testing.coverage(core,data,groups))
    reports.export(core,data,index,report,previous)
    sealed=release.finish(core,out)
    print('Verified',sealed['tag'],compact(report['summary']))


def verify_command(args):
    core=Core(args.core)
    release.check_core(core)
    index,_=release.verify_package(args.out)
    validate_bound(core,index)
    if args.check=='safety':
        from routing_rules.checks.check_wechat import check
        from routing_rules.extensions.overlap import read_sets, summarize
        check(core.pub/'export')
        root=args.out/'direct'
        from routing_rules.security.ad_review import verify
        verify(core,root,index)
        from routing_rules.security.allowlists import review
        review.verify(args.out,index)
        # Exercise the offline incident matcher on the full, verified edition,
        # including the two unnumbered predicates and every numbered shard.
        from routing_rules.security.security_match import compare
        from routing_rules.security.ad_guards import AD_PROFILES
        corrected=set().union(*index['ad_review']['corrected'].values())
        report=compare({'hosts':[{'host':h} for h in sorted(corrected or {'example.org'})]},
                       root.resolve(),digest(root/'index.json'))
        for row in report['hosts']:
            if row['host'] in corrected and AD_PROFILES.intersection(
                    row['candidate_filters']+row['stale_filters']):
                raise ValueError('Offline matcher lost an advertising exception')
        coverage=read(root/'coverage.json')
        if summarize(read_sets(root,index['groups']))!=coverage['filter_coverage']:
            raise ValueError('Non-reproducible filter coverage')
        # Historical editions predate the split between retained and held indicators.
        if ('service_conflicts' in coverage and
                reports.service_conflicts(index['groups'])!=coverage['service_conflicts']):
            raise ValueError('Non-reproducible service conflict report')
        print(compact(safety.audit(core,args.out)))
    elif args.check=='dns':
        groups=index['groups']
        report=read(args.out/'direct/coverage.json')
        matcher=testing.matcher_for(core,args.out/'direct',groups)
        from routing_rules.security.search_services import check as search_check
        if report['search_services']!=search_check(core,groups,matcher):
            raise ValueError('Non-reproducible search and media checks')
        for label,p in testing.profiles(core,groups):
            results=dns_check(p,render(p),matcher)
            if report['profiles'][label]['route_dns']!=results:
                raise ValueError('Non-reproducible DNS report')
            print('route_dns_consistency',label,len(results))
    else:
        print(index['tag'])


def pairs(raw):
    values={}
    for token in raw:
        if token.count('=')!=1:
            raise ValueError('Expected GROUP=ACTION')
        k,a=token.split('=')
        if k in values:
            raise ValueError('Duplicate choice '+k)
        values[k]=a
    return values


def export_selection(core,edition,target,selected,presets,slots,strict,download=False):
    """Prepare one new version beside any existing installation. Only selected SRS files are fetched."""
    if target.exists():
        raise ValueError('Refusing to replace a current directory')
    if download:
        index=json.loads(fetch(release.RAW+'extensions/index.json'))
    else:
        index=read(edition/'index.json')
    release.validate_index(index)
    release.check_core(core)
    validate_bound(core,index)
    groups=index['groups']
    requested=choices_for(groups,selected,presets)
    picked,warnings=validity.active(groups,requested)
    for k,reason in warnings.items():
        print('Threat feed',k,reason,'expires',groups[k]['validity']['expires_utc'],
              'retained' if k in picked else 'omitted')
    p=render_program(core,groups,picked,slots=slots,strict=strict)
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as scratch:
        result=Path(scratch)/'selection'
        result.mkdir()
        def get(relative):
            return fetch(index['pinned']+relative) if download else (edition/relative).read_bytes()
        sums=get('SHA256SUMS')
        if sha(sums)!=index['checksums_sha256']:
            raise ValueError('Wrong extension snapshot')
        names={name:sig for sig,name in [x.split('  ') for x in sums.decode().splitlines()]}
        def copy(relative,ref=None):
            raw=get(relative)
            if (sha(raw)!=names.get(relative) or (ref is not None and
                    (len(raw)!=ref['bytes'] or ref['sha256']!=names[relative]))):
                raise ValueError('Invalid digest for '+relative)
            output=result/'extensions'/relative
            output.parent.mkdir(parents=True,exist_ok=True)
            output.write_bytes(raw)
        for name in ('NOTICES.txt','upstream.json',*(n for n in names if re.fullmatch(
                r'licenses/[a-zA-Z0-9_.-]+\.txt',n))):
            copy(name)
        for k in picked:
            for item in groups[k]['shards']:
                ref=item['files']['srs']
                copy(ref['path'],ref)
        from routing_rules.security.ad_guards import AD_PROFILES, require_guards
        if AD_PROFILES.intersection(picked):
            for item in require_guards(groups):
                ref=item['files']['srs']
                copy(ref['path'],ref)
        config=render(p)
        directions(config,p)
        for ref in config['route']['rule_set']:
            name=ref['path']
            if name.startswith('extensions/'):
                if not (result/name).is_file():
                    raise ValueError('Unbound extension '+name)
            else:
                src=core.clients/name
                dest=result/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(src,dest)
        write(result/'profile.json',compact(config)+'\n')
        write(result/'selection.json',compact({'tag':index['tag'],'core':index['core'],
                'requested':requested,'warnings':warnings,
                'validity':{k:groups[k]['validity'] for k in requested if 'validity' in groups[k]},
                'strict':strict,'selected':picked,'slots':slots,'sources':index['download']+'source.tar.gz'})+'\n')
        shutil.copyfile(core.clients/'NOTICES.txt',result/'NOTICES.txt')
        build.seal(result)
        result.rename(target)
    print(index['tag'],len(picked),'selected. Bind existing proxy outbound tags before use.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    cmds=parser.add_subparsers(dest='operation',required=True)
    for command in ('build','verify','render','prior'):
        p=cmds.add_parser(command)
        p.add_argument('--out',required=True,type=Path)
        if command=='prior':
            p.add_argument('--tag',help='Canonical release used in the feed comparison')
        if command in ('build','verify','render'):
            p.add_argument('--core',required=True,type=Path,help='Directory containing dist and export')
        if command=='build':
            p.add_argument('--revision')
            p.add_argument('--cache',type=Path,default=ROOT/'.cache/extension-inputs')
            p.add_argument('--previous',type=Path)
            mode=p.add_mutually_exclusive_group()
            mode.add_argument('--offline',action='store_true')
            mode.add_argument('--refresh',action='store_true')
        if command=='verify':
            p.add_argument('--check',choices=['safety','dns','manifest'],default='manifest')
        if command=='render':
            source=p.add_mutually_exclusive_group(required=True)
            source.add_argument('--direct',type=Path)
            source.add_argument('--download',action='store_true')
            p.add_argument('--choose',action='append',default=[])
            p.add_argument('--slot',action='append',default=[])
            p.add_argument('--preset',action='append',default=[])
            p.add_argument('--strict',action='store_true')
    args=parser.parse_args()
    if args.operation=='build':
        build_command(args)
    elif args.operation=='verify':
        verify_command(args)
    elif args.operation=='render':
        export_selection(Core(args.core),args.direct,args.out,pairs(args.choose),args.preset,
                         pairs(args.slot),args.strict,args.download)
    elif args.operation=='prior':
        release.prior(args.out,args.tag)


if __name__=='__main__':
    main()
