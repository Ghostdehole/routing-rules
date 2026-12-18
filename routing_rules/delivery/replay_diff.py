"""Compare like-for-like decisions, separately from current policy overlays."""
from collections import Counter


def decisions(replay, coverage):
    """Index by profile and complete query, not test name or hostname alone."""
    rows = replay.get('cases')
    if (replay.get('schema') != 2 or not isinstance(rows, list) or not rows
            or replay['tested'] != len(rows)
            or {k: v for k, v in replay.items() if k != 'cases'} != coverage['regression']
            or Counter(r['profile'] for r in rows) != replay['by_profile']
            or sum(r['test'].startswith('wechat-') for r in rows) != replay['wechat']):
        raise ValueError('Replay does not match its coverage report')
    fields = {'host': str, 'ip': str, 'port': int, 'protocol': str, 'udp': bool, 'dns': bool}
    results = {}
    for row in rows:
        q = row['query']
        if not isinstance(q, dict) or not q or not row['profile'] or not row['winner']:
            raise ValueError('Missing replay identification')
        # Preserve addresses, ports, protocol and transport. JSON booleans
        # must not silently compare equal to the integers 0 and 1.
        if any(fields.get(k) is not type(v) for k, v in q.items()):
            raise ValueError('Unexpected replay query')
        actions = ('reject', 'remote', 'adg') if q.get('dns') else ('reject', 'proxy', 'direct')
        if row['actual'] != row['expected'] or row['actual'] not in actions:
            raise ValueError('Unverified replay decision')
        key = row['profile'], tuple(sorted(q.items()))
        value = (row['winner'], row['actual'])
        if results.setdefault(key, value) != value:
            raise ValueError('Conflicting replay decisions for one input')
    return results


def delta(before, after):
    def item(key):
        profile, query = key
        return {'profile': profile, 'query': dict(query)}
    both = before.keys() & after.keys()
    changes = [{**item(k), 'previous': before[k], 'current': after[k]}
               for k in sorted(both) if before[k] != after[k]]
    return {
        'compared': len(both),
        'dns_compared': sum(bool(dict(q).get('dns')) for _, q in both),
        'changed': changes,
        'action_changes': sum(r['previous'][1] != r['current'][1] for r in changes),
        'added': [item(k) for k in sorted(after.keys() - before.keys())],
        'removed': [item(k) for k in sorted(before.keys() - after.keys())],
    }


def platform_samples(old, current, replay):
    """An unchanged overlay (e.g. public DoH rejection) is not a new block."""
    changed, overlays = [], []
    for row in replay['cases']:
        if row['profile'] != 'default' or row['test'] != 'platform':
            continue
        host = row['query']['host']
        previous, canonical = old.choose(host), current.choose(host)
        effective = (row['winner'], row['actual'])
        item = dict(host=host, previous=previous, canonical=canonical, effective=effective)
        if previous != canonical:
            changed.append(item)
        action = {'hy2': 'proxy', 'default': 'proxy'}.get(canonical[1], canonical[1])
        if (canonical[0], action) != effective:
            overlays.append(item)
    return changed, overlays
