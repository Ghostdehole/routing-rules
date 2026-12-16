"""Count optional filter coverage without treating alternative profiles as enabled."""
import ipaddress

from routing_rules.core.advertising import parents
from routing_rules.extensions.catalog import COMBINED, COMBO, EXCLUSIVE
from routing_rules.extensions.protection import minimal_hosts
from routing_rules.clients.feeds import curated_rows, digest, read


def read_sets(root, groups):
    """Use the per-shard output, so upstream line counts never inflate the report."""
    for key, group in groups.items():
        if group['family'] != 'filter':
            continue
        if group['policy'] != 'reject' or group['enabled'] is not False:
            raise ValueError('Unexpected filter policy '+key)
        values = set()
        for shard in group['shards']:
            ref = shard['files']['sing-box']
            path = root/ref['path']
            if digest(path) != ref['sha256']:
                raise ValueError('Changed filter shard '+key)
            rows = curated_rows(read(path))
            if len(rows) != shard['count'] or values.intersection(rows):
                raise ValueError('Duplicate or missing filter rows '+key)
            values.update(rows)
        if len(values) != group['count']:
            raise ValueError('Unexpected filter size '+key)
        yield key, group['part'], values


def minimize(suffixes, exact):
    # A suffix includes itself. An exact host cannot cover its children.
    stems = set(minimal_hosts(suffixes))
    return stems, {h for h in exact if stems.isdisjoint(parents(h))}


def summarize(sets):
    domain_sets, result, ranges = {}, {}, []
    for key, part, rows in sets:
        if part == 'names' and all(t in ('domain','domain_suffix') for t,_ in rows):
            domain_sets[key] = ({h for t,h in rows if t=='domain_suffix'},
                                {h for t,h in rows if t=='domain'})
        elif part == 'ranges' and all(t=='ipv4' for t,_ in rows):
            prefixes = [ipaddress.IPv4Network(cidr) for _,cidr in rows]
            ranges.extend(prefixes)
            result[key] = {'prefixes':len(prefixes),
                           'addresses':sum(n.num_addresses for n in ipaddress.collapse_addresses(prefixes))}
        else:
            raise ValueError('Unexpected filter scope '+key)

    stems, literal = domain_sets[COMBINED]
    components = [domain_sets[k] for k in COMBO]
    if minimize(*(set.union(*parts) for parts in zip(*components))) != (stems,literal):
        raise ValueError('Combined coverage differs from the three source packages')

    alternatives = {name for pair in EXCLUSIVE if COMBINED in pair for name in pair if name!=COMBINED}
    total = 0
    all_stems, all_exact = set(), set()
    for key, (suffixes, exact) in domain_sets.items():
        total += len(exact)+len(suffixes)
        all_stems.update(suffixes)
        all_exact.update(exact)
        # Compare coverage, not list membership. For example, if the reference
        # already blocks one host, a suffix covering the whole zone still adds scope.
        missing = sum(stems.isdisjoint(parents(h)) for h in suffixes)
        missing += sum(h not in literal and stems.isdisjoint(parents(h)) for h in exact)
        result[key] = {'suffixes':len(suffixes),'exact':len(exact),'outside_reference':missing,
                       'exclusive_with_reference':key in alternatives}

    reduced, singles = minimize(all_stems, all_exact)
    networks = list(ipaddress.collapse_addresses(ranges))
    return {'reference':COMBINED,'groups':result,'domain_groups':len(domain_sets),
            'ip_groups':len(result)-len(domain_sets),'raw_domains':total,
            'distinct_domains':len(all_stems)+len(all_exact),'suffixes':len(reduced),
            'exact':len(singles),'raw_prefixes':len(ranges),'prefixes':len(networks),
            'addresses':sum(n.num_addresses for n in networks),
            'union_conditions':len(reduced)+len(singles)+len(networks)}
