from collections import defaultdict
from functools import cache
from routing_rules.core.geo import fields, tags
from routing_rules.core.sources import CACHE as HERE, DIST

class ReleaseCatalog:
    def __init__(self):
        self.site=tags((DIST/'geosite.dat').read_bytes())
        self.ip=tags((DIST/'geoip.dat').read_bytes())

    @cache
    def entries(self,tag):
        output=defaultdict(set)
        for key,record in fields(self.site[tag]):
            if key!=2: continue
            kind=0
            value=''
            attrs=set()
            for k,v in fields(record):
                if k==1: kind=v
                elif k==2: value=bytes(v).decode()
                elif k==3: attrs.update(bytes(x).decode().lower() for n,x in fields(v) if n==1)
            pair=(kind,value if kind==1 else value.lower())
            for a in attrs|{''}: output[a].add(pair)
        return output
