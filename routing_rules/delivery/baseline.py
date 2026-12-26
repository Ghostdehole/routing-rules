"""Compare to the exact published edition even if a stable branch update was interrupted."""
import json
from pathlib import Path
import re
import shutil

from routing_rules.clients.feeds import CANONICAL, verified_release, digest
from routing_rules.delivery.receipt import pinned_index, published
from routing_rules.delivery.reports import previous_sizes
from routing_rules.delivery.replay_diff import decisions
from routing_rules.mainland.sources import fetch, checksums, MIB
from routing_rules.core.sources import sha


def previous(canonical, expected):
    tag,manifest=verified_release(canonical)
    if tag!=expected or {p.name for p in canonical.iterdir()}!=CANONICAL:
        raise ValueError('Unexpected previous download')
    receipt=published(tag)
    if (receipt['refs']['commit']!=manifest['build']['commit'] or
            any(receipt['sha256'][name]!=digest(canonical/name) for name in CANONICAL)):
        raise ValueError('Release assets do not match GitHub digests')
    # Pin the extension comparison while the canonical receipt is still available.
    pinned_index(receipt,'extensions',snapshot=Path('previous-extensions.json'))
    for name in ('manifest.json','universities-coverage.json'):
        if name!='manifest.json' and digest(canonical/name)!=manifest['assets'][name]['sha256']:
            raise ValueError('Unexpected university baseline')
        shutil.copyfile(canonical/name,'previous-'+name.replace('universities-coverage','universities'))

    base,index=pinned_index(receipt,'feed')
    if index['manifest']!='manifest.json':
        raise ValueError('Invalid client manifest reference')
    sums=checksums(fetch(base+'SHA256SUMS',4*MIB),index['client_checksums_sha256'])
    name='coverage.json'
    payload=fetch(base+name,4*MIB)
    report=json.loads(payload)
    if (sha(payload)!=sums[name] or sums[name]!=receipt['sha256'][name]
            or len(previous_sizes(report,tag))!=index['counts']['client_groups']):
        raise ValueError('Unverified coverage baseline')
    Path('previous-coverage.json').write_bytes(payload)
    # The prior effective policy cannot be inferred from the core's first match.
    replay=fetch(base+'regression.json',4*MIB)
    if sha(replay)!=sums['regression.json']:
        raise ValueError('Unverified replay baseline')
    decisions(json.loads(replay),report)
    Path('previous-regression.json').write_bytes(replay)
    from routing_rules.security.miit import ENTITY
    if ENTITY in sums:
        records=fetch(base+ENTITY,8*MIB)
        if sha(records)!=sums[ENTITY]:
            raise ValueError('Unverified Ministry notice history')
        Path('previous-miit.json').write_bytes(records)
    else:
        raise ValueError('Missing Ministry history on the previous feed')
    print('Pinned comparison feed',index['feed_tag'])


if __name__=='__main__':
    import sys
    import subprocess
    tag=sys.argv[1]
    if not re.fullmatch(r'rules-\d{12}-[0-9a-f]{12}',tag):
        raise ValueError('Invalid baseline')
    if '--download' in sys.argv[2:]:
        files=[a for n in sorted(CANONICAL) for a in ('--pattern',n)]
        subprocess.run(['gh','release','download',tag,'--dir','previous-release',*files],check=True)
    previous(Path('previous-release'),tag)
