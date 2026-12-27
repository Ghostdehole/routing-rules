"""Freeze public data inputs for one atomic release."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from functools import partial
import io
import json
from pathlib import Path
import re
import shutil
import tarfile
from tempfile import TemporaryDirectory
from routing_rules.core.sources import ROOT, CACHE, dbip, geosite, get, revision, sha, sources, unpack

ASN = {'facebook':[32934,63293], 'netflix':[2906,40027], 'twitter':[13414,35995]}

def inventory(path):
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError('Duplicate source inventory key')
        return result
    return json.loads(path.read_bytes(), object_pairs_hook=unique)

def install(stage, names):
    # A locked manifest or another local write failure must not strand a
    # mixture of fresh data and old receipts. Leave unrelated caches alone.
    previous = stage/'previous'
    previous.mkdir()
    for name in names:
        target = CACHE/name
        if target.is_symlink() or (target.exists() and not target.is_file()):
            raise ValueError('Unexpected cache target: '+name)
        if target.is_file():
            shutil.copy2(target,previous/name)
    installed = []
    try:
        for name in names:
            (stage/name).replace(CACHE/name)
            installed.append(name)
    except OSError:
        for name in reversed(installed):
            if (previous/name).is_file():
                (previous/name).replace(CACHE/name)
            else:
                (CACHE/name).replace(stage/name)
        raise

def fetch(*,cached=False):
    # Preserve the last replayable snapshot if any source or license check fails.
    # Other tasks own files in CACHE, so replace only our inputs, manifest last.
    CACHE.mkdir(exist_ok=True)
    frozen = None
    if cached:
        frozen = inventory(CACHE/'sources.json')
        if not isinstance(frozen,dict) or not frozen:
            raise ValueError('Missing frozen source inventory')
    with TemporaryDirectory(dir=CACHE) as tmp:
        stage = Path(tmp)
        records = {}
        collect(stage, partial(get, dest=stage, records=records, frozen=frozen))
        if cached:
            if records != frozen:
                raise ValueError('Unexpected frozen source inventory')
            names = ['source-tags.json']
        else:
            (stage/'sources.json').write_text(json.dumps(records,indent=2,sort_keys=True)+'\n',encoding='utf8')
            names = [*sorted(records), 'source-tags.json', 'sources.json']
        install(stage,names)
        sources.clear()
        sources.update(records)
        return records

def collect(stage, download):
    registry=inventory(ROOT/'sources/registry.json')
    repos=registry['repositories']
    if (registry['schema'] != 1 or len({r['id'] for r in repos}) != len(repos)
            or not all(re.fullmatch(r'[\w-][\w.-]*/[\w-][\w.-]*', r['repo'])
                       and re.fullmatch(r'[\w-][\w.-]*',r['ref'])
                       and r['family'] and r['license'] for r in repos)):
        raise ValueError('Invalid upstream registry')
    with ThreadPoolExecutor(10) as pool:
        jobs=[pool.submit(dbip,download),pool.submit(geosite,download)]
        refs={r['id']:pool.submit(revision,r['repo'],r['ref'],download) for r in repos}
        urls=dict(registry['operators'])
        for spec in repos:
            files=dict(spec['files'])
            if spec['id']=='geoip':
                if spec['file_scope'].keys() != files.keys():
                    raise ValueError('Incomplete GeoIP file attribution')
                # The data-only release branch has different SHAs from the terms on master.
                api=f"https://api.github.com/repos/{spec['repo']}/commits/master"
                terms=json.loads(download('terms-geoip-ref.json',api))['sha']
                if not re.fullmatch('[a-f0-9]{40}',terms):
                    raise ValueError('Invalid GeoIP license revision')
                base=f"https://raw.githubusercontent.com/{spec['repo']}/{terms}/"
                for key,local in [('LICENSE','Loyalsoldier-CC-BY-SA-4.0.txt'),
                                  ('LICENSE-GPL','Loyalsoldier-GPL-3.0.txt')]:
                    if download('terms-geoip-'+key,base+key)!=(ROOT/'licenses'/local).read_bytes():
                        raise ValueError('GeoIP license changed. Review before updating.')
                notice=download('terms-geoip-readme.md',base+'README.md')
                if b'CC-BY-SA-4.0' not in notice or b'GPL-3.0' not in notice:
                    raise ValueError('GeoIP distribution terms changed')
            if spec['id']=='asn':
                for n in {36459} | {asn for ids in ASN.values() for asn in ids}:
                    files[f'as{n}.json']=f'as/{n}/aggregated.json'
            rev=refs[spec['id']].result()
            for name,path in files.items():
                if name in urls or not all(re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*',part)
                                           for part in path.split('/')):
                    raise ValueError('Unsafe or duplicate source path')
                urls[name]=f"https://raw.githubusercontent.com/{spec['repo']}/{rev}/{path}"
        jobs.extend(pool.submit(download,k,v) for k,v in urls.items())
        for job in jobs: job.result()
    # The builder and feed exporter check these again before use. Fail here
    # too, before replacing a previously usable source snapshot.
    checksum = (stage/'geoip-only-cn-private.dat.sha256sum').read_text('ascii').split()
    if not checksum or checksum[0] != sha((stage/'geoip-only-cn-private.dat').read_bytes()):
        raise ValueError('CN/private SHA-256 mismatch')
    if (stage/'anti-ad-license.txt').read_bytes().strip() != (ROOT/'licenses/anti-AD-MIT.txt').read_bytes().strip():
        raise ValueError('anti-AD license changed')
    released=json.loads((stage/'geosite-release.json').read_bytes())['published_at']
    datetime.strptime(released,'%Y-%m-%dT%H:%M:%SZ')
    url=f'https://api.github.com/repos/v2fly/domain-list-community/commits?until={released}&per_page=1'
    commit=json.loads(download('domain-source-ref.json',url))[0]['sha']
    if not re.fullmatch('[a-f0-9]{40}',commit):
        raise ValueError('Invalid domain source revision')
    archive=download('domain-source.tar.gz',f'https://codeload.github.com/v2fly/domain-list-community/tar.gz/{commit}')
    derive_labels(archive,commit,dest=stage)

def derive_labels(archive,commit,*,dest=None):
    if not re.fullmatch('[a-f0-9]{40}',commit):
        raise ValueError('Invalid domain source revision')
    root = 'domain-list-community-'+commit
    files = {}
    license_data = None
    with tarfile.open(fileobj=io.BytesIO(unpack(archive, 32 << 20)),mode='r:') as tar:
        for member in tar:
            parts = member.name.split('/')
            if parts[0] != root or member.issparse():
                raise ValueError('Domain source archive does not match revision')
            if parts[1:] == ['LICENSE']:
                if license_data is not None or not member.isfile():
                    raise ValueError('Invalid domain source license')
                license_data = tar.extractfile(member).read()
            elif len(parts)==3 and parts[1]=='data':
                if not member.isfile() or parts[2] in files:
                    raise ValueError('Invalid or duplicate domain source label')
                files[parts[2]] = tar.extractfile(member).read().decode()
    if license_data != (ROOT/'licenses/V2Fly.txt').read_bytes():
        raise ValueError('Domain source license changed. Review before updating.')
    if len(files)<1000: raise ValueError('Domain source labels missing')
    target = CACHE if dest is None else dest
    (target/'source-tags.json').write_text(json.dumps({'commit':commit,'files':files},ensure_ascii=False),encoding='utf8')

if __name__=='__main__':
    fetch()
