"""Replay every current carrier GeoSite term without contacting customers or operators."""
import argparse
from collections import Counter
from pathlib import Path

from routing_rules.checks.route_dns_consistency import CHECKS
from routing_rules.clients.feeds import read
from routing_rules.core.geo import domains, tags
from routing_rules.policy.replay import Matcher


OPERATORS = ('chinamobile', 'chinaunicom', 'chinatelecom', 'chinabroadnet')
# Carrier ownership by itself is never an advertising exception. These roots
# also serve registration, measurement or identification functions. Classify
# them for review without forcing a connection or preventing a security deny.
MIXED = {'fxltsbl.com', 'vnet.cn', 'wosms.cn', 'wo-adv.cn', 'cmicapm.com'}


def witnesses(records, outside):
    if not records or not outside <= records:
        raise ValueError('Missing or inconsistent carrier data')
    for kind, name in sorted(records):
        if kind not in (2, 3) or not name or name.startswith('.') or name.endswith('.'):
            raise ValueError('Review new carrier expression: ' + repr((kind, name)))
        expected = 'proxy' if (kind, name) in outside else 'direct'
        if '.' in name or kind == 3:
            yield name, name, expected
        if kind == 2:
            yield name, 'rr-witness.' + name, expected


def verify(program, matcher, operator, records, outside):
    counts = Counter()
    for root, host, expected in witnesses(records, outside):
        owner, route = matcher.evaluate(program, host=host)
        resolver, dns = matcher.evaluate(program, host=host, dns=True)
        if (owner != resolver or dns != {'proxy':'remote','direct':'adg','reject':'reject'}.get(route)):
            raise ValueError(f'{operator} {host} route / DNS disagree: {owner}={route}, {resolver}={dns}')
        if root in MIXED and expected == 'direct' and route == 'reject':
            counts['mixed_reject'] += 1
        elif owner == 'Final' or route != expected:
            raise ValueError(f'{operator} {host} first matched {owner}={route}, expected {expected}')
        else:
            counts[route] += 1
        # A suffix match must end on a label boundary. There is no network I/O.
        neighbor = host + '.example.invalid'
        if (matcher.evaluate(program, host=neighbor)[1] != 'proxy' or
                matcher.evaluate(program, host=neighbor, dns=True)[1] != 'remote'):
            raise ValueError(f'{operator} unsafe carrier boundary at {neighbor}')
        counts['negative'] += 1
    return counts


def audit(dist, clients):
    site = tags((dist/'geosite.dat').read_bytes())
    matcher = Matcher(clients, read(clients/'catalog.json')['groups'])
    for operator in OPERATORS:
        source = site[operator]
        records, outside = set(domains(source)), set(domains(source, '!cn'))
        for profile in ('policy', 'strict-policy'):
            breakdown = verify(read(clients/(profile+'.json')), matcher, operator, records, outside)
            print(f'- {operator} ({profile}) · {len(records)} terms · {len(outside)} international · '
                  + ', '.join(f'{n} {key}' for key, n in sorted(breakdown.items())))
    total = sum(len(c['hosts']) for c in CHECKS if c['group'].startswith(('carrier_', 'unicom_')))
    print(f'- {total} service, storage and international witnesses in route_dns_consistency')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dist', type=Path)
    parser.add_argument('clients', type=Path)
    args = parser.parse_args()
    audit(args.dist, args.clients)
