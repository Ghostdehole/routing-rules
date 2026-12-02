"""Pinned input discovery and byte-level provenance."""
import hashlib
import gzip
import json
import os
import re
import time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.cache'
DIST = ROOT / 'dist'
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

def get(name, url):
    CACHE.mkdir(exist_ok=True)
    path = CACHE / name
    if offline:
        data = path.read_bytes()
        previous = json.loads((CACHE / 'sources.json').read_text())[name]
        if previous != {'url':url,'sha256':sha(data),'size':len(data)}:
            raise ValueError(f'Cached source mismatch for {name}')
    else:
        for attempt in range(4):
            try:
                with urlopen(source_request(url), timeout=100) as res:
                    data = res.read()
                break
            except OSError as error:
                delay = retry_seconds(error, attempt)
                if attempt == 3 or delay is None or delay > 180:
                    raise
                print(f'Retrying {name} in {delay}s', flush=True)
                time.sleep(delay)
        path.write_bytes(data)
    sources[name] = {'url':url,'sha256':sha(data),'size':len(data)}
    return data

def revision(repo,branch):
    path = f'ref-{repo.split("/")[1]}.json'
    ref = json.loads(get(path,f'https://api.github.com/repos/{repo}/commits/{branch}'))['sha']
    if not re.fullmatch('[0-9a-f]{40}',ref):
        raise ValueError('Invalid commit for ' + repo)
    return ref

def dbip():
    html = get('dbip-page.html','https://db-ip.com/db/download/ip-to-country-lite').decode()
    m = re.search(r'([0-9a-f]{40})</dd>\s*</dl>.*?href=[\'"](https://download\.db-ip\.com/free/dbip-country-lite-\d{4}-\d{2}\.csv\.gz)',html,re.S)
    if m is None:
        raise ValueError('DB-IP CSV URL/checksum unavailable')
    data = get('country.csv.gz',m[2])
    if hashlib.sha1(gzip.decompress(data)).hexdigest() != m[1]:
        raise ValueError('DB-IP published SHA1 and CSV do not match')

def geosite():
    repo = 'Loyalsoldier/v2ray-rules-dat'
    rel = json.loads(get('geosite-release.json',f'https://api.github.com/repos/{repo}/releases/latest'))
    assets = {a['name']:a for a in rel['assets']}
    a = assets['geosite.dat']
    data = get('geosite.dat',a['browser_download_url'])
    checksum = get('geosite.sha256',assets['geosite.dat.sha256sum']['browser_download_url']).decode().split()[0]
    if sha(data) != checksum or a['digest'] != 'sha256:'+checksum:
        raise ValueError('GeoSite SHA256 mismatch')
    return rel['tag_name']
