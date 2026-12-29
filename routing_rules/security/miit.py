"""Incremental MIIT ledger. Names are reports, never network indicators."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
from http.client import HTTPException
from urllib.parse import urljoin, urlsplit
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

from .miit_source import ARTICLE, ATTACHMENT, CHANNELS, Reader, download, latest, trusted
from .miit_tables import ISSUES, PACKAGE

BASE = Path(__file__).resolve().parents[2] / 'sources/miit/reviewed.json'
COPY_REVIEWS = [dict(d['reviewed_copy'], primary=d['primary'], date=d['date'])
                for d in json.loads(BASE.with_name('discrepancies.json').read_bytes())
                if 'reviewed_copy' in d]
NOW = lambda: datetime.now(timezone(timedelta(hours=8))).date()
DAY_LIMIT = 180
ENTITY = 'security/miit/records.json'
SOURCE_ERRORS = (OSError, HTTPException, ValueError, TypeError, KeyError, IndexError,
                 AttributeError, RuntimeError, subprocess.SubprocessError)
RESERVED = {'com.tencent.mm','com.tencent.mobileqq','com.eg.android.AlipayGphone','com.android.vending',
            'com.google.android.gms','com.huawei.appmarket','com.android.settings','com.android.systemui',
            'com.android.chrome','org.telegram.messenger','com.xiaomi.market','com.tencent.android.qqdownloader'}


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',',':')) + '\n'


def key(x):
    return x['family'], x['date'][:4], tuple(x['batches'])


def validate(records, today):
    seen = set()
    for item in records:
        if (set(item) != {'article','family','attachment','date','batches','sha256','rows'}
            or not trusted(item['article'],ARTICLE) or not trusted(item['attachment'],ATTACHMENT)
            or not re.fullmatch('[0-9a-f]{64}',item['sha256']) or item['family'] not in CHANNELS
            or not date(2025,1,1) <= date.fromisoformat(item['date']) <= today
            or not 0 < len(item['rows']) <= 1200 or not item['batches']):
            raise ValueError('Unexpected MIIT document')
        counters = Counter()
        for n in item['batches']:
            identity = (item['family'],item['date'][:4],n)
            if type(n) != int or not 1 <= n < 100 or identity in seen:
                raise ValueError('Duplicate or unknown MIIT batch')
            seen.add(identity)
        for r in item['rows']:
            k = r['kind']
            allowed = {'name','number','page','batch','kind','company'}
            if k == 'rights':
                allowed.update(('version','product','issues'))
                if (r['product'] not in ('sdk','mini-program','app') or not r['issues']
                    or not set(r['issues']) <= set(ISSUES) | {'review'}):
                    raise ValueError('Unknown MIIT APP record')
            elif k in ('fraud','disposition'):
                allowed.update(('android','store_id'))
                if (('android' in r and (not PACKAGE.fullmatch(r['android']) or len(r['android'])>150))
                    or ('store_id' in r and not re.fullmatch('[0-9]{5,16}',r['store_id']))
                    or ('android' in r and 'store_id' in r)):
                    raise ValueError('Invalid terminal identity')
            else:
                raise ValueError('Unknown MIIT category')
            if (not set(r) <= allowed or r['batch'] not in item['batches'] or not 1 <= r['page'] <= 36
                or ('fraud' if k=='disposition' else k) != item['family']):
                raise ValueError('Invalid MIIT row')
            for field in set(r) & {'company','name','version'}:
                s = r[field]
                if (not 1<=len(s)<=150 or any(c in '<>' or unicodedata.category(c) in ('Cc','Cf') for c in s)):
                    raise ValueError('Unexpected string in MIIT table')
            counters[k,r['batch']] += 1
            if counters[k,r['batch']] != r['number']:
                raise ValueError('Missing MIIT record')
        if not all(counters[item['family'],b] for b in item['batches']):
            raise ValueError('Empty MIIT batch')
    return records


def extract(data,family,batches):
    # Untrusted attachments get a wall-clock limit and a separate parser process.
    proc = subprocess.run([sys.executable,'-m','routing_rules.security.miit_parser',family,
                           *map(str,batches)],input=data,stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL,timeout=24,check=True)
    return json.loads(proc.stdout)


def baseline(previous,today):
    seed = {key(x): x for x in validate(json.loads(BASE.read_bytes()),today)}
    if previous:
        if previous['schema'] != 1 or date.fromisoformat(previous['as_of']) > today:
            raise ValueError('Invalid MIIT baseline')
        for x in validate(previous['notices'],today):
            seed.setdefault(key(x),x)
    return seed


def reviewed_copy(previous, entry, prior):
    """Apply a human decision only to its exact past ledger, never to a later download."""
    if (not prior or entry['reason'] != 'replacement-needs-review' or
            entry['family'] != 'rights' or entry['article'] == prior['article'] or
            any(entry[k] != prior[k] for k in ('family', 'date', 'batches')) or
            not trusted(prior['article'], ARTICLE) or not trusted(prior['attachment'], ATTACHMENT)):
        return False
    mirror = urljoin(entry['article'], urlsplit(prior['attachment']).path)
    expected = dict(ledger_sha256=sha256(encode(previous).encode('utf8')).hexdigest(),
                    primary=prior['article'], article=entry['article'], attachment=mirror,
                    family=entry['family'], batches=entry['batches'], date=entry['date'],
                    sha256=prior['sha256'], count=len(prior['rows']))
    return trusted(mirror, ATTACHMENT) and any(encode(item) == encode(expected) for item in COPY_REVIEWS)


def unresolved(previous, records):
    """An outage or a disappearing index entry is not a review decision."""
    old = {key(x): x for x in (previous or {}).get('notices', [])}
    pending, seen = {}, set()
    for entry in (previous or {}).get('pending', []):
        if (set(entry) != {'family','date','article','batches','reason'}
                or entry['family'] not in CHANNELS or not trusted(entry['article'],ARTICLE)
                or entry['reason'] not in {'backlog','replacement-needs-review','missing-declared-count',
                                            'source-or-table-unavailable','missing-earlier-batch'}
                or not entry['batches'] or any(type(n) != int or not 1 <= n < 100 for n in entry['batches'])
                or entry['batches'] != sorted(set(entry['batches']))
                or date.fromisoformat(entry['date']).year < 2025):
            raise ValueError('Invalid pending MIIT review')
        identity = key(entry)
        if identity in seen:
            raise ValueError('Duplicate pending MIIT review')
        seen.add(identity)
        # Only explicit maintainer decisions may settle a replacement.
        # Older ledgers did not retain the newly seen PDF's digest.
        if reviewed_copy(previous, entry, records.get(identity)):
            continue
        # A different page for this batch cannot approve the disputed one.
        # Accept an edited baseline only for the specific article under review.
        if (identity in records and records[identity]['article'] == entry['article']
                and records[identity] != old.get(identity)):
            continue
        pending[identity] = entry
    return pending


def missing_batch(entry, records):
    """Do not publish newer terminal entries across a gap in the year's notices."""
    family, year, batches = key(entry)
    known = {n for f, y, sequence in records if f == family and y == year for n in sequence}
    return not set(range(1,max(batches)+1)) <= known.union(batches)


def refresh(previous=None, *, today=None, get=None, parse=extract):
    today = today or NOW()
    records = baseline(previous,today)
    read = get or Reader()
    status, pending = {}, unresolved(previous,records)
    for family, urls in CHANNELS.items():
        old = (previous or {}).get('status',{}).get(family,{})
        current = status[family] = dict(last_verified=old.get('last_verified') or '2026-12-16',
                                        mode='retained',discovered=0,added=0)
        prior_head = max(x['date'] for x in records.values() if x['family']==family)
        candidates = {}
        for url in urls:
            try:
                items = latest(url,family,read)
                if max(x['date'] for x in items.values()) < prior_head:
                    continue
                candidates = items
                current['index'] = url
                break
            except SOURCE_ERRORS:
                continue
        if not candidates:
            current['reason'] = 'index-unavailable-or-stale'
            continue
        current['discovered'] = len(candidates)
        queue = sorted(candidates.values(),key=lambda x:(x['date'],x['batches']))
        # Retry recoverable pending entries and process preceding batches first.
        # A replacement needs manual review even if the original reappears.
        todo = [x for x in queue if (x == queue[-1] or key(x) not in records or key(x) in pending)
                and pending.get(key(x),{}).get('reason') != 'replacement-needs-review']
        for i,entry in enumerate(todo):
            reason = None
            identity = key(entry)
            prior = records.get(identity)
            try:
                if i>=5:
                    reason = 'backlog'
                elif not prior and missing_batch(entry,records):
                    reason = 'missing-earlier-batch'
                else:
                    link,digest,pdf,count = download(entry,read)
                    if prior:
                        if (prior['sha256'] != digest or prior['date'] != entry['date']
                                or prior['article'] != entry['article'] or prior['attachment'] != link
                                or (count is not None and count != sum(r['kind']==family for r in prior['rows']))):
                            reason = 'replacement-needs-review'
                        elif count is None:
                            reason = 'missing-declared-count'
                    elif count is None:
                        reason = 'missing-declared-count'
                    else:
                        rows = parse(pdf, family,entry['batches'])
                        if sum(r['kind']==family for r in rows)!=count:
                            raise ValueError('Announced number of applications differs')
                        candidate = dict(entry,attachment=link,sha256=digest,rows=rows)
                        validate([*records.values(),candidate],today)
                        records[identity] = candidate
                        current['added'] += 1
            except SOURCE_ERRORS:
                reason = 'source-or-table-unavailable'
            if reason:
                pending[identity] = dict(entry,reason=reason)
            else:
                pending.pop(identity,None)
        if any(x['family']==family for x in pending.values()):
            current['mode'] = 'partial' if current['added'] else 'retained'
        else:
            current.update(mode='verified',last_verified=today.isoformat())
    documents = sorted(records.values(),key=lambda x:(x['date'],x['family']))
    return {'schema':1,'notices':validate(documents,today),'as_of':today.isoformat(),
            'status':status,'pending':sorted(pending.values(),key=key)}


def records_at(path=None):
    if path:
        data = json.loads(Path(path).read_bytes())
        notices = validate(data['notices'],date.fromisoformat(data['as_of']))
        unresolved(data, {key(x):x for x in notices})
        return data
    return refresh(get=lambda *a,**kw: b'')


def terminal(data):
    """Only explicit Android identifiers. Never reverse package names into domains."""
    notices = data['notices']
    as_of = date.fromisoformat(data['as_of'])
    validate(notices,as_of)
    updated, disposed, by_name = {}, {}, {}
    for notice in notices:
        when = date.fromisoformat(notice['date'])
        for row in notice['rows']:
            pkg = row.get('android')
            if row['kind']=='disposition':
                if pkg:
                    disposed[pkg] = max(when,disposed.get(pkg,date.min))
                if row.get('company'):
                    ident = row['name'],row['company']
                    by_name[ident] = max(when,by_name.get(ident,date.min))
            elif row['kind']=='fraud' and pkg and row.get('company') and pkg not in RESERVED:
                if when >= updated.get(pkg,(date.min,None))[0]:
                    updated[pkg] = (when,(row['name'],row['company']))
    return sorted(pkg for pkg,(when,ident) in updated.items()
                  if when > max(disposed.get(pkg,date.min),by_name.get(ident,date.min))
                  and (as_of-when).days <= DAY_LIMIT)


def summary(data):
    count = Counter(r['kind'] for item in data['notices'] for r in item['rows'])
    labels = {'rights':'应用与 SDK 用户权益','fraud':'涉诈情况通报'}
    lines = ['## 工信部公开通报', '', '核对日期为 '+data['as_of']+'（北京时间）。按批次逐行统计，同一应用可能多次出现。','',
             '| 栏目 | 抓取状态 | 最近完整核验 | 最新已收录通报 | 记录 | 新增原件 |',
             '| --- | --- | --- | --- | ---: | ---: |']
    for family,label in labels.items():
        row = data['status'][family]
        mode = {'verified':'在线核验通过','retained':'沿用已核验记录','partial':'部分更新'}[row['mode']]
        newest = max(x['date'] for x in data['notices'] if x['family']==family)
        lines.append(f"| [{label}]({CHANNELS[family][0]}) | {mode} | {row['last_verified']} | {newest} | {count[family]} | {row['added']} |")
    lines += ['', f"另列已处置记录 {count['disposition']} 条。待核对原件 {len(data['pending'])} 份。",
              f'近 {DAY_LIMIT} 天有明确包名且满足条件的 Android 应用共 {len(terminal(data))} 个，仅供终端按需选择。默认关闭。',
              '通报记录反映特定时间和版本的情况。处置表独立保留，按包名或同名同主体剔除。不会把应用名、包名、开发者或备案主体转换成域名或 IP。','']
    for x in data['pending']:
        lines.append(f"- [{x['date']} 原件]({x['article']}) · {x['reason']}")
    return '\n'.join(lines)+'\n'


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('--previous',type=Path)
    cli.add_argument('--output',type=Path,required=True)
    args = cli.parse_args()
    before = records_at(args.previous) if args.previous else None
    data = refresh(before)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(encode(data),encoding='utf8')
    print(summary(data))
    for family,status in data['status'].items():
        if status['mode']!='verified':
            print(f"::notice::MIIT {family} {status['mode']}, last verified {status['last_verified']}")


if __name__=='__main__':
    main()
