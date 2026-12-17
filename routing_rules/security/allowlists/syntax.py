"""Accept a deliberately small, non-executable subset of the upstream formats."""
from collections import Counter
import re

from routing_rules.security.ad_guards import valid

FORMATS = ('host','exception','literal-regex')
ABP = re.compile(r'@@\|{1,2}([a-zA-Z0-9.-]+)\^(?:\||\$important)?')
LITERAL = re.compile(r'/\^([a-zA-Z0-9-]+(?:\\\.[a-zA-Z0-9-]+)+)\$/')
RESERVED = ('localhost','local','example','test','invalid','onion','internal',
            'arpa','lan','home','corp','alt','localdomain','example.net','example.org','example.com')
MAXIMUM = 6 << 20


def parse(data, form):
    if form not in FORMATS or not data or len(data)>MAXIMUM or b'\0' in data:
        raise ValueError('Unsafe candidate list')
    rows=data.decode('utf-8-sig').splitlines()
    if len(rows)>185000 or not rows or any(len(s)>128000 for s in rows):
        raise ValueError('Unexpected candidate file shape')
    names=set()
    stats=Counter()
    for row in rows:
        s=row.strip()
        if not s or s.startswith(('#','!',';','[')):
            continue
        if s.lower().startswith(('<!doctype','<html','<body','<script')):
            raise ValueError('Unexpected HTML response')
        if form=='host':
            value=re.split(r'\s+#',s,maxsplit=1)[0].rstrip()
        else:
            m=(ABP if form=='exception' else LITERAL).fullmatch(s)
            if not m:
                stats['unsupported']+=1
                continue
            value=m[1].replace('\\.','.')
        # This is only an exact-name observation. Never execute a regex,
        # inherit $important or emit a suffix from a third-party exception.
        h=value.lower()
        if (not value.isascii() or not valid(h) or h in RESERVED or
                h.endswith(tuple('.'+x for x in RESERVED))):
            stats['invalid']+=1
        elif h in names:
            stats['duplicates']+=1
        else:
            names.add(h)
    return names, {k:stats[k] for k in ('duplicates','unsupported','invalid')}
