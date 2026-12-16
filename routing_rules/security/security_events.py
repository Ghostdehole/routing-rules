"""Offline, manual triage of sanitized security events. Never publish local logs."""
import argparse
from collections import Counter, defaultdict
import csv
import io
import json
import sys
from pathlib import Path
from routing_rules.security.web_access import HOST

# Aliases are one issuer. Multiple issuers are still not votes for publication.
VENDORS = {
    'huorong': ['火绒', '火绒安全'],
    'microsoft': ['windows defender','defender','smartscreen','微软','microsoft defender'],
    'qihoo': ['360','360安全卫士','360杀毒','奇虎360'],
    'tencent': ['腾讯','腾讯电脑管家','电脑管家'],
    'kingsoft': ['金山','金山毒霸'],
    'eset': ['nod32'], 'kaspersky':['卡巴斯基'], 'bitdefender':[],
    'cisco':['talos','cisco talos'], 'malwarebytes':[], 'trendmicro':['趋势科技','trend micro'],
    'avast':['avg'], 'sophos':[], 'avira':['小红伞'], 'fsecure':['f-secure'],
    'clamav':[], 'other':['其他']
}
TYPES = {
    'phishing':['钓鱼','钓鱼网站','假冒网站','仿冒'],
    'malware':['恶意软件','木马','恶意下载'], 'fraud':['诈骗','欺诈'],
    'c2':['命令控制','僵尸网络'], 'mining':['挖矿'], 'ransomware':['勒索'],
    'pua':['捆绑','下载器','潜在不受欢迎的软件'], 'tracker':['跟踪','追踪器'],
    'ad':['广告'], 'unknown':['恶意网址拦截','恶意网址','可疑网址','未知']
}
MAX_ROWS = 50000


def aliases(values):
    return {v.casefold():k for k, names in values.items() for v in [k]+names}


def normalize(s):
    if not s.isascii():
        raise ValueError('Use the ASCII A-label for IDNs')
    h = s.strip().lower().removesuffix('.')
    if (len(h)>253 or HOST.fullmatch(h) is None or h.endswith('-') or
            h.endswith(('.lan','.local','.localdomain','.internal','.home','.arpa',
                        '.invalid','.test','.example','.localhost','.onion','.corp'))):
        raise ValueError('Only sanitized public hostnames are accepted')
    return h


def review(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows,None) not in (['vendor','host','category'],['厂商','域名','类别']):
        raise ValueError('Expected exactly vendor,host,category')
    origin, kind = aliases(VENDORS), aliases(TYPES)
    observations = defaultdict(Counter)
    for i, row in enumerate(rows, 1):
        if i>MAX_ROWS or len(row)!=3:
            raise ValueError('Invalid event structure at row '+str(i+1))
        try:
            provider, host, label = (v.strip() for v in row)
            key = normalize(host)
            observations[key][origin[provider.casefold()],kind[label.casefold()]] += 1
        except (ValueError,KeyError):
            raise ValueError('Use a known label and a hostname only, row '+str(i+1)) from None
    return {'scope':'local-review-only','auto_block':False,
            'hosts':[{'host':h,'reports':sum(c.values()),
                      'issuers':sorted(set(k for k,_ in c)),
                      'categories':sorted(set(v for _,v in c))}
                     for h,c in sorted(observations.items())]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file',type=Path,help='Local sanitized UTF-8 CSV, never a product database')
    parser.add_argument('--compare',type=Path,help='Local direct/ directory with pinned domain filters')
    parser.add_argument('--index-sha256',help='Expected digest from a trusted release of the extension index')
    args=parser.parse_args()
    if (args.compare is None)!=(args.index_sha256 is None):
        parser.error('Use --compare together with --index-sha256')
    try:
        from routing_rules.security.security_match import compare, local_bytes
        if args.file.suffix.lower()!='.csv':
            raise ValueError('Expected a local CSV of at most 8 MiB')
        raw=local_bytes(args.file,8*(1<<20))
        result=review(io.StringIO(raw.decode('utf-8-sig'),newline=''))
        if args.compare is not None:
            result=compare(result,args.compare,args.index_sha256)
    except (ValueError,KeyError,TypeError,csv.Error,OSError) as exc:
        sys.exit(str(exc) if type(exc) is ValueError else 'Check file encoding and format')
    print(json.dumps(result,indent=2,ensure_ascii=True))


if __name__=='__main__':
    main()
