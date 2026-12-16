"""Freeze public data inputs for one atomic release."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import io
import json
import tarfile
from routing_rules.core.sources import ROOT, CACHE, dbip, geosite, get, revision, sources

ASN = {'facebook':[32934,63293], 'netflix':[2906,40027], 'twitter':[13414,35995]}

def fetch():
    with ThreadPoolExecutor(10) as pool:
        jobs=[pool.submit(dbip),pool.submit(geosite)]
        registry=json.loads((ROOT/'sources/registry.json').read_bytes())
        repos=registry['repositories']
        import re
        if (registry['schema'] != 1 or len({r['id'] for r in repos}) != len(repos)
                or not all(re.fullmatch(r'[\w.-]+/[\w.-]+', r['repo']) and r['family'] and r['license'] for r in repos)):
            raise ValueError('Invalid upstream registry')
        refs={r['id']:pool.submit(revision,r['repo'],r['ref']) for r in repos}
        urls=dict(registry['operators'])
        for spec in repos:
            files=dict(spec['files'])
            if spec['id']=='geoip':
                # The data-only release branch has different SHAs from the terms on master.
                api=f"https://api.github.com/repos/{spec['repo']}/commits/master"
                terms=json.loads(get('terms-geoip-ref.json',api))['sha']
                if not re.fullmatch('[a-f0-9]{40}',terms):
                    raise ValueError('Invalid GeoIP license revision')
                base=f"https://raw.githubusercontent.com/{spec['repo']}/{terms}/"
                for key,local in [('LICENSE','Loyalsoldier-CC-BY-SA-4.0.txt'),
                                  ('LICENSE-GPL','Loyalsoldier-GPL-3.0.txt')]:
                    if get('terms-geoip-'+key,base+key)!=(ROOT/'licenses'/local).read_bytes():
                        raise ValueError('GeoIP license changed. Review before updating.')
                notice=get('terms-geoip-readme.md',base+'README.md')
                if b'CC-BY-SA-4.0' not in notice or b'GPL-3.0' not in notice:
                    raise ValueError('GeoIP distribution terms changed')
            if spec['id']=='asn':
                for n in {36459} | {asn for ids in ASN.values() for asn in ids}:
                    files[f'as{n}.json']=f'as/{n}/aggregated.json'
            rev=refs[spec['id']].result()
            for name,path in files.items():
                if name in urls or '..' in path or path.startswith('/'):
                    raise ValueError('Unsafe or duplicate source path')
                urls[name]=f"https://raw.githubusercontent.com/{spec['repo']}/{rev}/{path}"
        if not all(re.fullmatch(r'[A-Za-z0-9_.-]+', k) and k not in ('.','..') and url.startswith('https://')
                   for k,url in urls.items()):
            raise ValueError('Invalid source filename or protocol')
        jobs.extend(pool.submit(get,k,v) for k,v in urls.items())
        for job in jobs: job.result()
    released=json.loads((CACHE/'geosite-release.json').read_text())['published_at']
    url=f'https://api.github.com/repos/v2fly/domain-list-community/commits?until={released}&per_page=1'
    commit=json.loads(get('domain-source-ref.json',url))[0]['sha']
    archive=get('domain-source.tar.gz',f'https://codeload.github.com/v2fly/domain-list-community/tar.gz/{commit}')
    derive_labels(archive,commit)
    (CACHE/'sources.json').write_text(json.dumps(sources,indent=2,sort_keys=True)+'\n',encoding='utf8')

def derive_labels(archive,commit):
    with tarfile.open(fileobj=io.BytesIO(archive),mode='r:gz') as tar:
        files={m.name.split('/')[-1]:tar.extractfile(m).read().decode()
               for m in tar if m.isfile() and len(m.name.split('/'))==3 and m.name.split('/')[1]=='data'}
    if len(files)<1000: raise ValueError('Domain source labels missing')
    (CACHE/'source-tags.json').write_text(json.dumps({'commit':commit,'files':files},ensure_ascii=False),encoding='utf8')

if __name__=='__main__':
    fetch()
