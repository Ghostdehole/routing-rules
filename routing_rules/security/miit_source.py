"""Access only the public Ministry APP columns, their article pages and PDF tables."""
from datetime import date
import hashlib
from html import unescape
from html.parser import HTMLParser
import json
import re
import time
from urllib import parse, request

CHANNELS = {
    'rights': ('https://wap.miit.gov.cn/jgsj/xgj/APPqhyhqyzxzzxd/tzgg/index.html',
               'https://www.miit.gov.cn/jgsj/xgj/fwjd/index.html'),
    'fraud': ('https://www.miit.gov.cn/gyhxxhb/jgsj/wlaqglj/ffzldxwlzpy1/index.html',
              'https://www.miit.gov.cn/jgsj/waj/gzdt/index.html'),
}
COLUMN = '/api-gateway/jpaas-publish-server/front/page/build/unit'
ARTICLE = re.compile(r'/(?:gyhxxhb/)?(?:jgsj/(?:xgj|waj|wlaqglj)|xwfb/gxdt)/[a-zA-Z0-9_/]+/art/20\d\d/art_[a-f0-9]{32}\.html')
ATTACHMENT = re.compile(r'/cms_files/filemanager/[0-9]+/attach/20\d{3,4}/[a-f0-9]{32}\.pdf')
TITLE = {'rights': '侵害用户权益行为的APP', 'fraud':'涉诈情况突出APP'}
NUMERALS = '零一二三四五六七八九'
BATCHES = {str(n):n for n in range(1,100)}
for n in range(1,100):
    tens, units = divmod(n,10)
    prefix = (NUMERALS[tens] if tens > 1 else '') + '十' if tens else ''
    BATCHES[prefix + (NUMERALS[units] if units else '')] = n


def trusted(url, pattern):
    p = parse.urlsplit(url)
    return (p.scheme == 'https' and p.netloc in ('www.miit.gov.cn','wap.miit.gov.cn')
            and not p.query and not p.fragment and pattern.fullmatch(p.path) is not None)


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError('Unexpected redirect')


class Reader:
    def __init__(self, budget=90):
        self.deadline = time.monotonic() + budget
        self.opener = request.build_opener(NoRedirect)

    def __call__(self, url, *, referer=None):
        # A column request is built from the same fixed fields used by the
        # public list page. Never execute JavaScript or fetch an arbitrary URL.
        p = parse.urlsplit(url)
        if not (url in CHANNELS['fraud'] + CHANNELS['rights'] or trusted(url, ARTICLE)
                or trusted(url, ATTACHMENT) or
                (referer in CHANNELS['fraud'] + CHANNELS['rights'] and p.query
                 and url.split('?')[0] == parse.urljoin(referer,COLUMN))):
            raise ValueError('Not a public notice URL')
        limit = (8 if trusted(url, ATTACHMENT) else 2) * 1024**2
        headers = {'User-Agent':'Mozilla/5.0 (compatible; routing-rules/MIIT-Notices)'}
        if referer:
            headers.update(Referer=referer, Accept='application/json')
        remaining = self.deadline - time.monotonic()
        if remaining < 1:
            raise TimeoutError
        with self.opener.open(request.Request(url, headers=headers), timeout=min(10,remaining)) as f:
            content = f.read(limit+1)
            length = f.headers.get('Content-Length')
            if (len(content) > limit or f.status != 200 or
                    (length is not None and (not length.isdecimal() or len(content) != int(length)))):
                raise ValueError('Oversized or incomplete source')
            return content


class Column(HTMLParser):
    def __init__(self):
        super().__init__()
        self.data = None
        self.items = []
        self.link = None
        self.title = ''

    def handle_starttag(self, name, attrs):
        a = dict(attrs)
        if (name == 'script' and a.get('url') == COLUMN and 'querydata' in a):
            d = json.loads(a['querydata'].replace("'",'"'))
            required = {'pageType':'column','parseType':'buildstatic','tagId':'当前栏目_list','editType':'null'}
            ids = {'webId','tplSetId','pageId'}
            if (set(d) != ids | required.keys() or not required.items() <= d.items()
                    or not all(re.fullmatch('[a-f0-9]{32}',d[k]) for k in ids)):
                raise ValueError('Unexpected column template')
            self.data = d
        if name == 'a' and a.get('href'):
            self.link = a['href']
            self.title = a.get('title','')
        if name == 'li':
            self.link, self.title = None, ''

    def handle_data(self, s):
        if self.link and self.title and re.fullmatch(r'\s*20\d\d-\d\d-\d\d\s*', s):
            self.items.append((self.link, ''.join(self.title.split()), s.strip()))
            self.link = None


def matches(family, title):
    title = ''.join(title.upper().split())
    if TITLE[family] not in title or '通报' not in title:
        return []
    # Both 第十一、十二批 and 第十一、第十二批 denote one combined notice.
    title = re.sub(r'(?<=[0-9一二三四五六七八九十])、第', '、', title)
    parts = re.findall(r'(?<!总)第([0-9零一二三四五六七八九十百、]+)批',title)
    batches = [BATCHES.get(token) for part in parts for token in part.split('、')]
    if None in batches or batches != sorted(set(batches)):
        return []
    return batches


def latest(src, family, get):
    col = Column()
    col.feed(get(src).decode('utf8'))
    if not col.items and col.data:
        target = parse.urljoin(src,COLUMN)+'?'+parse.urlencode(col.data)
        col.feed(json.loads(get(target,referer=src))['data']['html'])
    found = {}
    for href, title, day in col.items[:60]:
        url = parse.urljoin(src,href)
        batches = matches(family,title)
        if date.fromisoformat(day).year >= 2025 and trusted(url,ARTICLE) and batches:
            found.setdefault((family,day[:4],tuple(batches)),{'family':family,'date':day,
                                                        'batches':batches,'article':url})
    if not found:
        raise ValueError('No verified list entries')
    return found


def download(entry,get):
    url = entry['article']
    if not trusted(url,ARTICLE):
        raise ValueError('Untrusted article')
    html = get(url).decode('utf8')
    title = re.search(r'<h1\b[^>]*>(.*?)</h1>', html, re.I|re.S)
    body = ''.join(unescape(re.sub('<[^>]+>','',html)).split())
    if (not title or matches(entry['family'],re.sub('<[^>]+>','',title[1]))!=entry['batches']
            or entry['date'] not in html):
        raise ValueError('Article and index disagree')
    links = set(ATTACHMENT.findall(html))
    if len(links)!=1:
        raise ValueError('Missing or multiple attachments')
    doc = parse.urljoin(url,links.pop())
    if not trusted(doc,ATTACHMENT):
        raise ValueError('Untrusted attachment')
    pdf = get(doc)
    if not pdf.startswith(b'%PDF-'):
        raise ValueError('Invalid PDF')
    total = re.search(r'(?:发现|显示，)([1-9]\d{0,3})款APP',body)
    return doc, hashlib.sha256(pdf).hexdigest(), pdf, int(total[1]) if total else None
