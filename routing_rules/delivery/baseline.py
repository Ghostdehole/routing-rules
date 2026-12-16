"""Pin the previous GitHub release and its stable feed before comparing a candidate."""
import json
from pathlib import Path
import re
import shutil

from routing_rules.clients.feeds import REPO, CANONICAL, verified_release, digest
from routing_rules.mainland.sources import fetch, validate_index, checksums, MIB
from routing_rules.core.sources import sha


def previous(canonical, expected):
    tag,manifest=verified_release(canonical)
    if tag!=expected or {p.name for p in canonical.iterdir()}!=CANONICAL:
        raise ValueError('Unexpected previous download')
    metadata=json.loads(fetch('https://api.github.com/repos/'+REPO+'/releases/tags/'+tag,4*MIB))
    if (metadata['tag_name']!=tag or metadata['draft'] or metadata['prerelease']
            or {a['name']:a['digest'] for a in metadata['assets'] if a['name'] in CANONICAL}!={
                name:'sha256:'+digest(canonical/name) for name in CANONICAL}):
        raise ValueError('Release assets do not match GitHub digests')
    for name in ('manifest.json','universities-coverage.json'):
        if name!='manifest.json' and digest(canonical/name)!=manifest['assets'][name]['sha256']:
            raise ValueError('Unexpected university baseline')
        shutil.copyfile(canonical/name,'previous-'+name.replace('universities-coverage','universities'))

    head=json.loads(fetch('https://api.github.com/repos/'+REPO+'/git/ref/heads/feeds',MIB))['object']['sha']
    if not re.fullmatch('[0-9a-f]{40}',head):
        raise ValueError('Unknown feed commit')
    base=f'https://raw.githubusercontent.com/{REPO}/{head}/'
    raw=fetch(base+'index.json',MIB)
    index=json.loads(raw)
    if index['canonical_tag']!=tag:
        raise ValueError('Mixed publication baseline')
    # Only this exact independently verified pre-migration snapshot is eligible.
    archived=sha(raw)=='e130e32b72b4131e0a301ec02bddff08bd0adaa337e773f04891e569c707c7bc'
    if not archived:
        validate_index(index)
        if index['manifest']!='manifest.json':
            raise ValueError('Invalid client manifest reference')
    sums=checksums(fetch(base+'SHA256SUMS',4*MIB),index['client_checksums_sha256'])
    name='coverage.json'
    if archived:
        name,=[n for n,h in sums.items() if h=='acdb6e3eb2a554d15034c347ac2b22deab210398b3c411e6b29d27ec859ee62d']
    payload=fetch(base+name,4*MIB)
    report=json.loads(payload)
    if (sha(payload)!=sums[name] or report.get('canonical_tag')!=tag or report.get('schema')!=2
            or len(report.get('group_sizes',{}))!=index['counts']['client_groups']):
        raise ValueError('Unverified coverage baseline')
    Path('previous-coverage.json').write_bytes(payload)
    from routing_rules.security.miit import ENTITY
    if ENTITY in sums:
        records=fetch(base+ENTITY,8*MIB)
        if sha(records)!=sums[ENTITY]:
            raise ValueError('Unverified Ministry notice history')
        Path('previous-miit.json').write_bytes(records)
    elif index.get('miit') or not archived:
        raise ValueError('Missing Ministry history on the previous feed')
    print('Pinned stable feed',index['feed_tag'])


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
