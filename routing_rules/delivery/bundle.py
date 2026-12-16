"""Finalize feeds in staging; switch no pointers until coverage and native checks pass."""
from pathlib import Path
import re
from routing_rules.clients.feeds import read, write, compact, digest
from routing_rules.clients.portable import generate
from routing_rules.policy.protected_services import PRECEDENCE
from routing_rules.policy.replay import check_samples
from routing_rules.delivery.reports import coverage, compare, text_reports
from routing_rules.delivery.router_package import base_entries, build_archive, verify_combined, file_entry
from routing_rules.policy.routing import policy, render, transport_files, NETWORK, PROMOTED
from routing_rules.delivery.toolchain import VERSIONS
from routing_rules.policy.slots import indexed


def budget(folder, *, reserve=0):
    files=list(folder.iterdir())
    lim=PRECEDENCE['limits']
    if len(files)+reserve>lim['max_release_files'] or any(
            p.is_symlink() or not p.is_file() or p.stat().st_size>=lim['max_file_bytes'] for p in files):
        raise ValueError('Release count, path type or individual file exceeds budget')
    return len(files)+reserve


def finish(src,clients,bulk,tag,catalog,scenes,providers,previous):
    groups=catalog['groups']
    transports=transport_files(clients)
    base=indexed(policy(groups,scenes,transports),groups)
    strict=indexed(policy(groups,scenes,transports,{'block_foreign_quic':True,'reject_foreign_stun':True}),groups)
    for obj,key in ((base,'policy'),(strict,'strict-policy'),(render(base),'sing-box'),
                    (render(base)['dns'],'dns'),(render(strict),'strict'),(NETWORK,'options')):
        write(clients/(key+'.json'),compact(obj)+'\n')
    print('Replaying precedence, DNS, RTC and QUIC cases',flush=True)
    replay=check_samples(clients,groups,scenes,transports)
    write(clients/'regression.json',compact(replay)+'\n')
    conflicts=generate(clients,groups,base,providers)
    report=coverage(src,clients,bulk,tag,groups,scenes,replay,conflicts)
    prior=None
    baseline=Path('previous-coverage.json')
    if baseline.is_file():
        prior=read(baseline)
        if prior.get('schema')!=2 or not prior.get('group_sizes'):
            raise ValueError('Invalid extended baseline')
    diff=compare(src,previous,tag,report,replay,prior)
    text_reports(clients,bulk,report,diff)
    from routing_rules.clients.cloud_geo import generate as native_geodata
    selectors,summary=native_geodata(src,clients,bulk,tag)
    stats=build_archive(clients,bulk,tag,selectors)
    manifest={'schema':2,'canonical_tag':tag,'compilers':VERSIONS,
              'passwall':base_entries(src,tag),'router':stats,'groups':len(groups),'native':summary,
              'published_catalog':file_entry(clients/'catalog.json'),
              'policy':'policy.json','dns':'dns.json','coverage':'coverage.json',
              'diff':'diff.json','overlays':'options.json','profile':'sing-box.json',
              'strict':'strict.json','report_scope':'offline','inherits_by':'stable selector ID',
              'profile_promotions':list(PROMOTED),'router_asset_base':'index.json#data',
              'budget':{'canonical_assets':budget(src),'feed_assets':budget(bulk,reserve=2),
                        'max_assets':PRECEDENCE['limits']['max_release_files']}}
    for path in (clients/'manifest.json',bulk/'router-manifest.json'):
        write(path,compact(manifest)+'\n')
    verify_combined(src,clients,bulk)
    print(f'Validated {len(groups)} groups and {stats["objects"]} distinct router objects',flush=True)
