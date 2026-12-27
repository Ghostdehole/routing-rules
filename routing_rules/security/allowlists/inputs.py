"""Read public exception hints at one immutable revision per project.

Only SHA-256 comparisons go into the cross-check. A list is never passed
to the router, used as a rule provider or interpreted as a URL queue.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from hashlib import sha256
from http.client import HTTPException, IncompleteRead
from pathlib import Path
import re
import time
from urllib.parse import quote
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

from routing_rules.clients.feeds import read
from routing_rules.core.sources import (ROOT, pinned_github_contents, read_response,
                                        retry_seconds, sha, source_request, transport_failure)
from routing_rules.security.allowlists.syntax import parse, FORMATS, MAXIMUM

LOCK = ROOT/'sources/allowlists.json'
ARCHIVE = ROOT/'sources/allowlists-archive.json'
GITHUB = 'https://api.github.com/repos/'
RAW = 'https://raw.githubusercontent.com/'
GITLAB = 'https://gitlab.com/api/v4/projects/'
REVISION = re.compile('[a-f0-9]{40}')
HASH = re.compile('[a-f0-9]{64}')
SEGMENT = re.compile(r'[A-Za-z0-9_-][A-Za-z0-9_.-]{0,89}')
LICENSES={'GPL-3.0','MIT','MPL-2.0','LGPL-3.0','CC-BY-4.0','Apache-2.0'}


def safe_path(path):
    return isinstance(path,str) and 1<=len(path)<=200 and all(SEGMENT.fullmatch(s) for s in path.split('/'))


def sources():
    doc=read(LOCK)
    date.fromisoformat(doc['review_date'])
    if doc['schema']!=1 or doc['purpose']!='evidence-only':
        raise ValueError('Unsupported evidence source list')
    frozen=read(ARCHIVE)
    projects=set()
    keys=set()
    items=set()
    archives=set()
    for r in doc['sources']:
        repo=r['project']
        if (not safe_path(repo) or repo.count('/')!=1 or r['id']!=repo.lower().replace('/','-')
                or r['host'] not in ('github','gitlab') or r['mode'] not in ('archive','daily')
                or (r['host'],repo.lower()) in projects or r['id'] in keys
                or not re.fullmatch('[a-z0-9-]+',r['family']) or not REVISION.fullmatch(r['reviewed'])
                or not 1<=len(r['files'])<=32 or r['license'] not in LICENSES
                or r['license_path'] not in ('COPYING.txt','LICENSE')):
            raise ValueError('Invalid source '+r['id'])
        projects.add((r['host'],repo.lower()))
        keys.add(r['id'])
        digest=r['license_sha256']
        if (not HASH.fullmatch(digest) or
            r['notice']!='licenses/allowlists/'+r['license'].lower()+'-'+digest[:12]+'.txt' or
            sha((ROOT/r['notice']).read_bytes())!=digest):
            raise ValueError('Missing or altered license '+r['id'])
        for f in r['files']:
            key=r['id'],f['path'].lower()
            if (not safe_path(f['path']) or f['syntax'] not in FORMATS or key in items
                    or f['purpose'] not in ('observe','review') or not HASH.fullmatch(f['sha256'])
                    or not 0<f['bytes']<=MAXIMUM or not 1<=f['names']<=30000):
                raise ValueError('Invalid file '+str(key))
            items.add(key)
            if r['mode']=='archive':
                a=frozen[f['sha256']]
                if len(a)!=f['names'] or a!=sorted(set(a)) or not all(map(HASH.fullmatch,a)):
                    raise ValueError('Invalid archived host fingerprints')
                archives.add(f['sha256'])
    if archives!=set(frozen) or not 1<=len(projects)<=80 or len(items)>180:
        raise ValueError('Unexpected source inventory')
    return doc['sources']


def _download(url, *, contents=False):
    req=source_request(url)
    if contents:
        req.add_header('Accept','application/vnd.github.raw+json')
    try:
        with urlopen(req,timeout=12) as response:
            if response.geturl()!=url:
                raise ValueError('Unexpected source redirect')
            return read_response(response,MAXIMUM)
    except HTTPError as error:
        error.close()
        raise


def fetch(url):
    if not url.startswith((RAW,GITHUB,GITLAB)):
        raise ValueError('Unexpected evidence source URL')
    try:
        return _download(url)
    except (OSError,IncompleteRead) as error:
        if not url.startswith(RAW) or not transport_failure(error):
            raise
        delay=retry_seconds(error,0)
        if delay is None or delay>12:
            raise
        # One alternate read of a registered file. Never retry HEAD or archived hints.
        path=url[len(RAW):].split('/',3)[-1]
        repos={s['project'] for s in sources() if s['host']=='github' and s['mode']=='daily'
               and (s['license_path']==path or any(f['path']==path for f in s['files']))}
        alternate=pinned_github_contents(url,repos)
        if alternate is None:
            raise
    time.sleep(delay)
    return _download(alternate,contents=True)


def api(s):
    repo=s['project']
    return (GITLAB+quote(repo,safe='')+'/repository/' if s['host']=='gitlab' else GITHUB+repo+'/')


def revision(s,get):
    import json
    obj=json.loads(get(api(s)+'commits/HEAD'))
    key='id' if s['host']=='gitlab' else 'sha'
    rev=obj.get(key) if isinstance(obj,dict) else None
    if not isinstance(rev,str) or not REVISION.fullmatch(rev):
        raise ValueError('Unexpected source revision')
    return rev


def address(s,rev,path):
    if not REVISION.fullmatch(rev) or not safe_path(path):
        raise ValueError('Bad source path')
    if s['host']=='gitlab':
        return api(s)+'files/'+quote(path,safe='')+'/raw?ref='+rev
    return RAW+s['project']+'/'+rev+'/'+path


def fingerprints(data,form):
    hosts,stats=parse(data,form)
    return sorted(sha256(h.encode('ascii')).hexdigest() for h in hosts),stats


def collect_one(s,cache,*,live,offline,get=fetch):
    """Fail a whole source together. A broken update cannot increase trust."""
    base={'id':s['id'],'family':s['family']}
    if s['mode']=='archive':
        raw=read(ARCHIVE)
        return {**base,'status':'archive','revision':s['reviewed'],'files':[
            {'path':f['path'],'sha256':f['sha256'],'keys':raw[f['sha256']]} for f in s['files']]}
    def obtain(rev,path,pin):
        locked=rev==s['reviewed']
        if locked and (cache/pin).is_file():
            data=(cache/pin).read_bytes()
        else:
            if offline:
                raise FileNotFoundError('Evidence cache missing')
            data=get(address(s,rev,path))
        if locked and sha(data)!=pin:
            raise ValueError('Reviewed revision mismatch')
        if locked and not offline and not (cache/pin).exists():
            # Multiple forks can share a blob. Never read a partially written entry.
            tmp=cache/(pin+'.'+s['id'])
            tmp.write_bytes(data)
            tmp.replace(cache/pin)
        return data

    def read_at(rev,status):
        license_data=obtain(rev,s['license_path'],s['license_sha256'])
        if sha(license_data)!=s['license_sha256']:
            return {**base,'status':'license-review','revision':rev,'files':[]}
        files=[]
        for f in s['files']:
            raw=obtain(rev,f['path'],f['sha256'])
            if len(raw)>max(4096,f['bytes']*4):
                raise ValueError('File grew too quickly')
            keys,stats=fingerprints(raw,f['syntax'])
            if (not keys or len(keys)*2<f['names'] or len(keys)>max(30,3*f['names'])
                    or (rev==s['reviewed'] and (len(keys)!=f['names'] or len(raw)!=f['bytes']))):
                raise ValueError('Unusual shift in usable names')
            files.append({'path':f['path'],'sha256':sha(raw),'keys':keys,**stats})
        return {**base,'status':status,'revision':rev,'files':files}

    problems=(ValueError,URLError,OSError,HTTPException)
    if live and not offline:
        try:
            rev=revision(s,get)
            return read_at(rev,'current')
        except problems:
            pass
    try:
        return read_at(s['reviewed'],'fallback' if live and not offline else 'reviewed')
    except problems:
        if offline:
            raise
        return {**base,'status':'unavailable','revision':None,'files':[]}


def collect(cache,refresh,offline,get=fetch):
    cache=Path(cache)/'public-lists'
    cache.mkdir(exist_ok=True,parents=True)
    registry=sources()
    def run(s):
        return collect_one(s,cache,live=refresh,offline=offline,get=get)
    with ThreadPoolExecutor(max_workers=6) as pool:
        return list(pool.map(run,registry))
