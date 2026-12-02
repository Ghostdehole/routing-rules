"""Freeze public data inputs for one atomic release."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import io
import json
import tarfile
from sources import CACHE, dbip, geosite, get, revision, sources

ASN = {'facebook':[32934,63293], 'netflix':[2906,40027], 'twitter':[13414,35995]}

def fetch():
    with ThreadPoolExecutor(10) as pool:
        jobs=[pool.submit(dbip),pool.submit(geosite)]
        repos=[('felixonmars/dnsmasq-china-list','master'),('gaoyifan/china-operator-ip','ip-lists'),
               ('Loyalsoldier/geoip','release'),('ipverse/as-ip-blocks','master'),
               ('hagezi/dns-blocklists','main')]
        refs={repo:pool.submit(revision,repo,branch) for repo,branch in repos}
        urls={'apnic.txt':'https://ftp.apnic.net/stats/apnic/delegated-apnic-latest',
              'google.json':'https://www.gstatic.com/ipranges/goog.json',
              'github-meta.json':'https://api.github.com/meta',
              'google-cloud.json':'https://www.gstatic.com/ipranges/cloud.json',
              'telegram.txt':'https://core.telegram.org/resources/cidr.txt',
              'cloudfront.json':'https://ip-ranges.amazonaws.com/ip-ranges.json',
              'fastly.json':'https://api.fastly.com/public-ip-list',
              'cloudflare-v4.txt':'https://www.cloudflare.com/ips-v4',
              'cloudflare-v6.txt':'https://www.cloudflare.com/ips-v6'}
        def raw(repo,path):
            return f'https://raw.githubusercontent.com/{repo}/{refs[repo].result()}/{path}'
        for name in ('accelerated-domains.china.conf','apple.china.conf','google.china.conf'):
            urls[name]=raw(repos[0][0],name)
        for name in ('china.txt','china6.txt'):
            urls[name]=raw(repos[1][0],name)
        for name in ('geoip-only-cn-private.dat','geoip-only-cn-private.dat.sha256sum','text/tor.txt'):
            urls[name.split('/')[-1]]=raw(repos[2][0],name)
        for members in ASN.values():
            for n in members:
                urls[f'as{n}.json']=raw(repos[3][0],f'as/{n}/aggregated.json')
        urls['as36459.json']=raw(repos[3][0],'as/36459/aggregated.json')
        urls['ads-light.txt']=raw(repos[4][0],'adblock/light.txt')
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
