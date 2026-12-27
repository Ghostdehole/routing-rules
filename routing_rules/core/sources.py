"""Pinned input discovery and byte-level provenance."""
import hashlib
import gzip
import io
import json
import os
import re
import time
from http.client import IncompleteRead
from functools import cache
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / '.cache'
DIST = ROOT / 'dist'
MAX_SOURCE = 64 << 20
sources = {}
offline = False

def sha(data):
    return hashlib.sha256(data).hexdigest()

def source_request(url):
    req = Request(url, headers={'User-Agent':'Mozilla/5.0 (compatible; routing-rules data builder)'})
    origin = urlsplit(url)
    if origin.scheme == 'https' and origin.netloc == 'api.github.com':
        token = os.environ.get('GITHUB_API_READ_TOKEN')
        if token:
            # urllib sends this on the original request only. Redirects, including
            # redirects to an asset CDN, are intentionally followed anonymously.
            req.add_unredirected_header('Authorization', 'Bearer ' + token)
    return req

def retry_seconds(error, attempt):
    backoff = 2 ** attempt
    if not isinstance(error, HTTPError): return backoff
    limited = (error.code == 429 or error.code == 403 and
               ('Retry-After' in error.headers or error.headers.get('X-RateLimit-Remaining') == '0'))
    if not limited and error.code not in (408, 500, 502, 503, 504): return None
    delay = error.headers.get('Retry-After', '')
    if delay.isdecimal(): return max(backoff, int(delay))
    reset = error.headers.get('X-RateLimit-Reset', '')
    if limited and error.headers.get('X-RateLimit-Remaining') == '0' and reset.isdecimal():
        return max(backoff, int(reset) - int(time.time()) + 1)
    return max(60, backoff) if limited else backoff

def pinned_github_contents(url, repos):
    """Translate a reviewed raw URL to GitHub Contents, preserving the exact commit."""
    match = re.fullmatch(
        r'https://raw\.githubusercontent\.com/'
        r'([A-Za-z0-9_-][A-Za-z0-9_.-]*/[A-Za-z0-9_-][A-Za-z0-9_.-]*)/'
        r'([0-9a-f]{40})/([a-zA-Z0-9._@!/-]+)', url)
    if not match:
        return None
    repo, revision, path = match.groups()
    if repo not in repos or '..' in url or {'', '.'}.intersection(path.split('/')):
        return None
    return f'https://api.github.com/repos/{repo}/contents/{quote(path, safe="/")}?ref={revision}'


@cache
def core_repositories():
    registry = json.loads((ROOT / 'sources/registry.json').read_bytes())
    return frozenset(row['repo'] for row in registry['repositories'])


def transport_failure(error):
    """A temporary download fault may switch transport. Never sidestep a rate or permission response."""
    return not isinstance(error, HTTPError) or error.code in (408, 500, 502, 503, 504)


def read_response(res, limit=MAX_SOURCE):
    if res.status != 200 or 'Content-Range' in res.headers or urlsplit(res.geturl()).scheme != 'https':
        raise ValueError('Unexpected source response')
    length = res.headers.get('Content-Length')
    if length is not None and (not length.isdecimal() or not 0 < int(length) <= limit):
        raise ValueError('Invalid source length')
    data = res.read(limit + 1)
    if length is not None and len(data) < int(length):
        raise IncompleteRead(data)
    if not data or len(data) > limit or (length is not None and len(data) != int(length)):
        raise ValueError('Empty, inconsistent or oversized source')
    return data

def get(name, url, *, dest=None, records=None, frozen=None):
    origin = urlsplit(url)
    if (not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*',name) or name.endswith('.')
            or name.lower() in ('sources.json','source-tags.json')
            or origin.scheme != 'https' or not origin.hostname or origin.username is not None or origin.fragment):
        raise ValueError('Invalid source filename or protocol')
    target = CACHE if dest is None else dest
    target.mkdir(exist_ok=True)
    if offline or frozen is not None:
        if frozen is None:
            frozen = json.loads((CACHE / 'sources.json').read_bytes())
        if name not in frozen:
            raise ValueError(f'Missing cached source receipt for {name}')
        with (CACHE / name).open('rb') as stream:
            data = stream.read(MAX_SOURCE + 1)
        if not 0 < len(data) <= MAX_SOURCE:
            raise ValueError(f'Invalid cached source size for {name}')
        if frozen[name] != {'url':url,'sha256':sha(data),'size':len(data)}:
            raise ValueError(f'Cached source mismatch for {name}')
    else:
        alternate = (pinned_github_contents(url, core_repositories())
                     if origin.netloc == 'raw.githubusercontent.com' else None)
        current = url
        for attempt in range(4):
            try:
                request = source_request(current)
                if current != url:
                    request.add_header('Accept', 'application/vnd.github.raw+json')
                with urlopen(request, timeout=100) as res:
                    if (origin.netloc in ('api.github.com','raw.githubusercontent.com','codeload.github.com')
                            and res.geturl() != current):
                        raise ValueError('Unexpected GitHub source redirect for '+name)
                    data = read_response(res, MAX_SOURCE)
                break
            except (OSError, IncompleteRead) as error:
                delay = retry_seconds(error, attempt)
                if isinstance(error, HTTPError):
                    error.close()
                if attempt == 3 or delay is None or delay > 180:
                    raise
                if alternate and transport_failure(error):
                    current = alternate if current == url else url
                print(f'Retrying {name} via {urlsplit(current).hostname} in {delay}s', flush=True)
                time.sleep(delay)
    if name != 'dbip-page.html' and data[:256].lstrip().lower().startswith((b'<!doctype html',b'<html')):
        raise ValueError('Unexpected HTML for '+name)
    if dest is not None:
        # Colliding repository basenames must not overwrite another worker's evidence.
        with (target / name).open('xb') as stream:
            stream.write(data)
    elif frozen is None:
        (target / name).write_bytes(data)
    if records is None:
        records = sources
    records[name] = {'url':url,'sha256':sha(data),'size':len(data)}
    return data

def revision(repo,branch,download=get):
    path = f'ref-{repo.split("/")[1]}.json'
    ref = json.loads(download(path,f'https://api.github.com/repos/{repo}/commits/{branch}'))['sha']
    if not re.fullmatch('[0-9a-f]{40}',ref):
        raise ValueError('Invalid commit for ' + repo)
    return ref

def unpack(data, limit):
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
        expanded = stream.read(limit + 1)
    if not 0 < len(expanded) <= limit:
        raise ValueError('Empty or oversized compressed source')
    return expanded

def dbip(download=get):
    html = download('dbip-page.html','https://db-ip.com/db/download/ip-to-country-lite').decode()
    m = re.search(r'([0-9a-f]{40})</dd>\s*</dl>.*?href=[\'"](https://download\.db-ip\.com/free/dbip-country-lite-\d{4}-\d{2}\.csv\.gz)',html,re.S)
    if m is None:
        raise ValueError('DB-IP CSV URL/checksum unavailable')
    data = download('country.csv.gz',m[2])
    if hashlib.sha1(unpack(data, 128 << 20)).hexdigest() != m[1]:
        raise ValueError('DB-IP published SHA1 and CSV do not match')

def geosite(download=get):
    repo = 'Loyalsoldier/v2ray-rules-dat'
    rel = json.loads(download('geosite-release.json',f'https://api.github.com/repos/{repo}/releases/latest'))
    tag = rel['tag_name']
    assets = {a['name']:a for a in rel['assets']}
    if (rel['draft'] is not False or rel['prerelease'] is not False
            or not re.fullmatch('[0-9]{12}',tag) or len(assets) != len(rel['assets'])):
        raise ValueError('Invalid GeoSite release')
    base = f'https://github.com/{repo}/releases/download/{tag}/'
    for name in ('geosite.dat','geosite.dat.sha256sum'):
        if assets[name]['browser_download_url'] != base+name:
            raise ValueError('Unexpected GeoSite asset URL')
    data = download('geosite.dat',base+'geosite.dat')
    raw = download('geosite.sha256',base+'geosite.dat.sha256sum')
    checksum = raw.decode('ascii').split()[0]
    for name,body in [('geosite.dat',data),('geosite.dat.sha256sum',raw)]:
        if assets[name]['size'] != len(body) or assets[name]['digest'] != 'sha256:'+sha(body):
            raise ValueError('GeoSite asset size or SHA256 mismatch')
    if sha(data) != checksum:
        raise ValueError('GeoSite SHA256 mismatch')
    return tag
