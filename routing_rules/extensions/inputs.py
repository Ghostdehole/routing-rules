"""Review exact files first. Resolve one immutable commit per upstream per run."""
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from http.client import IncompleteRead
from pathlib import Path
import re
import time
from urllib.parse import quote
from urllib.request import urlopen

from routing_rules.clients.feeds import read, write, compact
from routing_rules.core.sources import retry_seconds, source_request

ROOT = Path(__file__).resolve().parents[2]
LOCK = read(ROOT / 'sources/extensions.json')
LIMIT = 32 << 20
ORIGINS = {'hagezi':'hagezi/dns-blocklists', 'awa':'TG-Twilight/AWAvenue-Ads-Rule',
           'dlc':'v2fly/domain-list-community','pd':'phishdestroy/destroylist'}
SOURCES = {k:LOCK['origins'][k] for k in ORIGINS}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def gitsha(data):
    return hashlib.sha1(b'blob %d\0' % len(data)+data).hexdigest()


def pinned_contents(url):
    """Only reviewed repositories and immutable, regular input paths qualify."""
    for repo in ORIGINS.values():
        root = f'https://raw.githubusercontent.com/{repo}/'
        if url.startswith(root):
            rev, _, name = url[len(root):].partition('/')
            if (re.fullmatch('[a-f0-9]{40}', rev)
                    and re.fullmatch(r'[a-zA-Z0-9._@!/-]+', name)
                    and '..' not in name and not {'', '.'}.intersection(name.split('/'))):
                return f'https://api.github.com/repos/{repo}/contents/{quote(name, safe="/")}?ref={rev}'
    return None


def fetch(url):
    alternate = pinned_contents(url)
    for attempt in range(4):
        # One alternate transport within the existing retry budget. The receipt,
        # Git blob, license and SHA-256 checks below remain transport-independent.
        use_api = alternate is not None and attempt == 1
        req = source_request(alternate if use_api else url)
        if use_api:
            req.add_header('Accept', 'application/vnd.github.raw+json')
            print('Retrying pinned extension via GitHub Contents:', url, flush=True)
        try:
            with urlopen(req, timeout=65) as res:
                raw = res.read(LIMIT+1)
                length = res.headers.get('Content-Length')
                if length is not None:
                    if not length.isdecimal() or int(length) > LIMIT:
                        raise ValueError('Input size outside transport limits')
                    if len(raw) < int(length):
                        raise IncompleteRead(raw)
                    if len(raw) != int(length):
                        raise ValueError('Inconsistent extension input length')
            if not raw or len(raw)>LIMIT:
                raise ValueError('Input size outside transport limits')
            return raw
        except (OSError, IncompleteRead) as error:
            delay = retry_seconds(error, attempt)
            if attempt == 3 or delay is None or delay > 180:
                if alternate:
                    error.add_note('Pinned extension input: '+url)
                raise
            time.sleep(delay)


def check_files():
    audit = read(ROOT/'sources/extension-review.json')
    reviewed = {i['repo']:i for i in audit['reviews']}
    for k,repo in ORIGINS.items():
        src = SOURCES[k]
        if (src['repo']!=repo or reviewed[repo]['commit']!=src['reviewed_commit']
                or sha((ROOT/src['file']).read_bytes())!=src['license_sha256']):
            raise ValueError('Local license or review mismatch for '+repo)
    if len({s['id'] for s in LOCK['blocklists']})!=len(LOCK['blocklists']):
        raise ValueError('Duplicated pack')
    return {**{('dlc','data/'+name):data for name,data in LOCK['community'].items()},
            **{(s['origin'],s['file']):s for s in LOCK['blocklists']},
            **{(s['origin'],s['exceptions']['file']):s['exceptions']
               for s in LOCK['blocklists'] if 'exceptions' in s}}


def terms(origin, name, data):
    text = data.decode('utf-8-sig')
    if '\0' in text or not text.strip():
        raise ValueError('Corrupt input '+name)
    if name=='README.md' and origin=='hagezi':
        if 'The Lists are published under the [GNU General Public License v3.0' not in text:
            raise ValueError('Review changed list redistribution notice')
        return
    if name=='README.md':
        if origin=='pd' and ('badge/license-MIT' not in text or
                'dns/content_active.txt' not in text or 'allow/allowlist.json' not in text or
                re.search(r'(?i)no redistribution|redistribution (?:is )?prohibited|all rights reserved',text)):
            raise ValueError('Review DestroyList distribution terms')
        return
    expected = 'https://github.com/'+ORIGINS[origin]+'/blob/main/LICENSE'
    if origin not in ('dlc','pd') and name not in ('ips/tif.txt','adblock/doh-ips.txt'):
        if re.findall(r'(?im)^!\s*license:\s*(.*)$', text)!=[expected]:
            raise ValueError('Review source terms for '+name)
    elif re.search(r'(?im)^[#!].*(?:licen[cs]e|copyright|redistribut|禁止转载)',text):
        raise ValueError('Additional terms require review for '+name)


def data_blobs(tree, repo):
    """Accept regular Git blobs as inert bytes. Never follow links or execute them."""
    if tree.get('truncated'):
        raise ValueError('Partial source tree '+repo)
    files = {}
    for entry in tree['tree']:
        name = entry['path']
        if (entry['type'] == 'blob' and entry['mode'] in ('100644','100755')
                and re.fullmatch('[a-f0-9]{40}',entry['sha'])):
            if name in files:
                raise ValueError('Duplicate source path '+name)
            files[name] = entry['sha']
    return files


def acquire(cache, dest, *, offline=False, refresh=False):
    """Copy the approved source material alongside output for source disclosure."""
    if offline and refresh:
        raise ValueError('Choose pinned offline or reviewed refresh')
    spec = check_files()
    versions, receipts, trees = {}, {}, {}
    for origin,src in SOURCES.items():
        repo = src['repo']
        api = 'https://api.github.com/repos/'+repo
        rev = src['reviewed_commit']
        if refresh:
            rev = json.loads(fetch(api+'/commits/'+src['ref']))['sha']
        if not re.fullmatch('[a-f0-9]{40}',rev):
            raise ValueError('Invalid revision')
        if rev!=src['reviewed_commit']:
            tree = json.loads(fetch(api+'/git/trees/'+rev+'?recursive=1'))
            trees[origin] = data_blobs(tree,repo)
            paths = {e['path'] for e in tree['tree']}
            if trees[origin].get('LICENSE')!=src['license_git']:
                raise ValueError('Changed root license '+repo)
            for k,name in spec:
                if k==origin:
                    if name not in trees[k]:
                        raise ValueError('Missing reviewed input '+name)
                    if '/' in name and any(t.startswith(name.split('/')[0]+'/')
                            and re.search(r'/(?:license|copying|notice)(?:\.|$)', t,re.I)
                            for t in paths):
                        raise ValueError('Review scoped license '+name)
        versions[origin] = rev

    def one(task):
        k,name = task
        src = SOURCES[k]
        if not re.fullmatch(r'[a-zA-Z0-9._@!/-]+',name) or '..' in name or name.startswith('/'):
            raise ValueError('Unsafe input path')
        rev = versions[k]
        url = f"https://raw.githubusercontent.com/{src['repo']}/{rev}/{name}"
        cache_file = cache/k/rev/name
        if cache_file.is_file():
            data = cache_file.read_bytes()
        elif offline:
            raise ValueError('Missing local source '+name)
        else:
            data = fetch(url)
        sig = sha(data)
        if k in trees and gitsha(data)!=trees[k].get(name):
            raise ValueError('Git source mismatch '+name)
        if name=='LICENSE':
            if sig!=src['license_sha256'] or gitsha(data)!=src['license_git']:
                raise ValueError('License review required '+k)
        else:
            if k not in trees and sig!=spec[task]['sha256']:
                raise ValueError('File changed at immutable commit '+name)
            terms(k,name,data)
        for path in (cache_file,dest/'inputs'/k/name):
            if path!=cache_file or not path.exists():
                path.parent.mkdir(exist_ok=True,parents=True)
                path.write_bytes(data)
                path.chmod(0o644)
        record={'origin':k,'file':name,'url':url,'sha256':sig,'bytes':len(data),
                'license':src['license'],'family':k,'independent_votes':0}
        if k=='hagezi' and name in ('adblock/tif.mini.txt','adblock/tif.medium.txt'):
            from routing_rules.extensions.validity import header
            record['modified_utc']=header(data[:2048].decode('utf-8-sig',errors='replace'))
        if task in (('hagezi','ips/tif.txt'),('pd','dns/content_active.txt')):
            # There is no timestamp header in the plain address file. A commit
            # affecting other files in the repository must not renew this list.
            if sig==spec[task]['sha256']:
                commit=spec[task]['file_commit']
                stamp=spec[task]['file_commit_utc']
            else:
                changes=json.loads(fetch('https://api.github.com/repos/'+src['repo']+
                                          '/commits?sha='+rev+'&path='+name+'&per_page=1'))
                if not changes or not re.fullmatch('[a-f0-9]{40}',changes[0]['sha']):
                    raise ValueError('Missing threat data modification time for '+name)
                commit=changes[0]['sha']
                stamp=changes[0]['commit']['committer']['date']
            record.update(file_commit=commit,modified_utc=stamp)
        return record

    # Resolve the license and distribution notice before fetching any list.
    spec.update({(k,'README.md'):{'sha256':s['readme_sha256']} for k,s in SOURCES.items()})
    for k in SOURCES:
        for f in ('LICENSE','README.md'):
            receipts[k+'/'+f] = one((k,f))
    with ThreadPoolExecutor(5) as pool:
        for rec in pool.map(one,[x for x in sorted(spec) if x[1]!='README.md']):
            receipts[rec['origin']+'/'+rec['file']] = rec
    receipt = {'schema':1,'commits':versions,'files':receipts}
    write(dest/'sources.json',compact(receipt)+'\n')
    return receipt
