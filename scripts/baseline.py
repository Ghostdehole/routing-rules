"""Pin the previous GitHub release and its stable feed before comparing a candidate."""
import json
from pathlib import Path
import re
import shutil

from feeds import REPO, CANONICAL, verified_release, digest
from mainland_sources import fetch, validate_index, checksums, MIB
from sources import sha


def previous(canonical, expected):
    tag,manifest=verified_release(canonical)
    if tag!=expected or {p.name for p in canonical.iterdir()}!=CANONICAL:
        raise ValueError('Unexpected previous download')
    metadata=json.loads(fetch('https://api.github.com/repos/'+REPO+'/releases/tags/'+tag,4*MIB))
    if (metadata['tag_name']!=tag or metadata['draft'] or metadata['prerelease']
            or {a['name']:a['digest'] for a in metadata['assets']}!={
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
    index=json.loads(fetch(base+'index.json',MIB))
    validate_index(index)
    if 'v2' not in index:
        print('Pre-v2 baseline, comparing all canonical assets and stable selectors.')
        return
    if index['v2']!='v2/manifest.json':
        raise ValueError('Invalid client manifest reference')
    sums=checksums(fetch(base+'SHA256SUMS',4*MIB),index['client_checksums_sha256'])
    name='v2/coverage-v2.json'
    payload=fetch(base+name,4*MIB)
    if sha(payload)!=sums[name] or json.loads(payload)['canonical_tag']!=index['canonical_tag']:
        raise ValueError('Unverified coverage baseline')
    Path('previous-coverage-v2.json').write_bytes(payload)
    print('Pinned stable feed',index['feed_tag'])


if __name__=='__main__':
    import sys
    previous(Path('previous-release'),sys.argv[1])
