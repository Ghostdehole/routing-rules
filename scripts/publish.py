"""Upload a whole, checksum-verified draft before making a release public."""
import hashlib
import json
import os
import subprocess
from sources import DIST
from education_assets import UNIVERSITY_REPORTS

def gh(*args):
    return subprocess.check_output(['gh',*args],text=True).strip()

checks=(DIST/'SHA256SUMS').read_bytes()
full_digest=hashlib.sha256(checks).hexdigest()
tag='rules-'+json.loads((DIST/'manifest.json').read_text(encoding='utf8'))['upstream_geosite']+'-'+full_digest[:12]
repo=os.environ['GITHUB_REPOSITORY']
files={line.split('  ')[1]:line.split('  ')[0] for line in checks.decode().splitlines()}
required={'ads.json','ads.srs','catalog.json','cn-supplement.json','cn-supplement.srs',
          'education-direct.json','education-direct.srs','geoip.dat','geosite.dat','manifest.json',
          'NOTICES.txt','platform-coverage.json','policy.json','tag-index.json'} | UNIVERSITY_REPORTS
if set(files)!=required or len(files)!=len(checks.splitlines()):
    raise ValueError('Checksum list is incomplete or contains unexpected files')
files['SHA256SUMS']=full_digest
for name,digest in files.items():
    if hashlib.sha256((DIST/name).read_bytes()).hexdigest()!=digest: raise ValueError('Staged checksum changed')
def find_release():
    releases=gh('api','--paginate','--slurp',f'repos/{repo}/releases?per_page=100')
    return next((r for page in json.loads(releases) for r in page if r['tag_name']==tag),None)

rel=find_release()
if rel is not None:
    existing={x['name']:x['digest'] for x in rel['assets']}
    if not rel['draft']:
        if rel['prerelease'] or existing!={k:'sha256:'+v for k,v in files.items()}: raise ValueError('Published tag conflict')
        if gh('api',f'repos/{repo}/releases/latest','--jq','.tag_name') != tag:
            gh('release','edit',tag,'--latest')
            if gh('api',f'repos/{repo}/releases/latest','--jq','.tag_name') != tag:
                raise ValueError('Canonical release was not promoted')
        print('Complete verified release is Latest:',tag)
        raise SystemExit(0)
else:
    gh('release','create',tag,'--draft','--target',os.environ['GITHUB_SHA'],'--title',tag,'--notes',
       'Rules, category coverage and source checksums are listed in manifest.json. IP Geolocation by [DB-IP](https://db-ip.com). See NOTICES.txt for all sources.')
gh('release','upload',tag,*[str(DIST/n) for n in files],'--clobber')
remote=find_release()
if not remote['draft'] or {a['name']:a['digest'] for a in remote['assets']}!={k:'sha256:'+v for k,v in files.items()}:
    raise ValueError('Remote draft content failed digest verification')
gh('release','edit',tag,'--draft=false','--latest')
if gh('api',f'repos/{repo}/releases/latest','--jq','.tag_name') != tag:
    raise ValueError('Published release is not Latest')
print('Published',tag)
