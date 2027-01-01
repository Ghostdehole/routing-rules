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


def selector_hosts(expressions, catalog):
    """Probe complete name boundaries, including www-only exceptions, without DNS I/O."""
    hosts=set()

    def add(kind, value):
        if kind == 3 or (kind == 2 and '.' in value):
            hosts.add(value)
        if kind == 2:
            # A portal can override the www record without masking the rest
            # of the suffix. An exact record never owns either synthetic child.
            for label in ('www', 'rr-witness'):
                candidate=label+'.'+value
                if len(candidate)<=253:
                    hosts.add(candidate)

    for expr in expressions:
        kind,value=expr.split(':',1)
        if kind=='geosite':
            name,_,attr=value.partition('@')
            for record,host in catalog.entries(name)[attr]:
                add(record,host)
        elif kind in ('full','domain'):
            add(3 if kind=='full' else 2,value)
    return sorted(hosts,key=lambda s:(len(s),s))
