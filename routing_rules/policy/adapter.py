from collections import defaultdict
from functools import cache
from routing_rules.core.geo import domain_records, tags
from routing_rules.core.sources import CACHE as HERE, DIST

class ReleaseCatalog:
    def __init__(self):
        self.site=tags((DIST/'geosite.dat').read_bytes())
        self.ip=tags((DIST/'geoip.dat').read_bytes())

    @cache
    def entries(self,tag):
        output=defaultdict(set)
        for kind, value, attributes in domain_records(self.site[tag]):
            attrs = {attr['key'].lower() for attr in attributes}
            pair=(kind,value if kind==1 else value.lower())
            for a in attrs|{''}: output[a].add(pair)
        return output
