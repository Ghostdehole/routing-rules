"""Recheck filters which lose coverage, rather than comparing list lengths.

The old version supplies witnesses only. Never re-add expired or removed rules.
Only fetch versioned repository files, never look up any domain being evaluated.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re

from routing_rules.checks.public_services import first_hit
from routing_rules.clients.feeds import REPO, read
from routing_rules.core.admission import boundary
from routing_rules.core.advertising import parents
from routing_rules.extensions.catalog import COMBINED, COMBO, Core
from routing_rules.extensions.overlap import minimize, read_sets
from routing_rules.extensions.policy import render_program
from routing_rules.extensions.testing import matcher_for
from routing_rules.mainland.sources import MIB, fetch

PHISH = 'phishing-active'
PACKS = (*COMBO, PHISH)
SECURITY = ('threat-mini', PHISH)
CHILD = 'rr-audit.'


def checked(raw, expected, label):
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('Filter digest mismatch: ' + label)
    return raw


def prior_parts(prior, root, local=None):
    """Reuse identical files, or fetch the exact tag already pinned in the build job."""
    tag = prior['tag']
    if not re.fullmatch(r'extensions-[0-9]{12}-[0-9a-f]{12}-[0-9a-f]{16}', tag):
        raise ValueError('Unpinned previous filter tag')
    refs = []
    for layer in PACKS:
        group = prior['groups'][layer]
        if not 1 <= len(group['shards']) <= 128 or group['part'] != 'names':
            raise ValueError('Invalid previous name filter ' + layer)
        for i, part in enumerate(group['shards'], 1):
            ref = part['files']['sing-box']
            if (ref['path'] != f'sing-box/{layer}-{i:03d}.json'
                    or not 0 < ref['bytes'] <= 4*MIB):
                raise ValueError('Invalid previous shard ' + layer)
            refs.append((layer, part['count'], ref))

    def load(item):
        _, _, ref = item
        name = ref['path']
        if local is not None:
            raw = (local / name).read_bytes()
        else:
            current = root / name
            raw = current.read_bytes() if current.is_file() else b''
            if hashlib.sha256(raw).hexdigest() != ref['sha256']:
                raw = fetch(f'https://raw.githubusercontent.com/{REPO}/{tag}/{name}', ref['bytes'])
        if len(raw) != ref['bytes']:
            raise ValueError('Invalid previous shard length ' + name)
        return checked(raw, ref['sha256'], name)

    result = {layer: (set(), set()) for layer in PACKS}
    with ThreadPoolExecutor(max_workers=4) as pool:
        for (layer, count, ref), raw in zip(refs, pool.map(load, refs), strict=True):
            doc = json.loads(raw)
            if any('ip_cidr' in r for r in doc['rules']):
                raise ValueError('Address in previous name filter')
            exact, suffix = boundary(doc)
            if len(exact) + len(suffix) != count or (layer == PHISH and suffix):
                raise ValueError('Unexpected previous predicates: ' + ref['path'])
            result[layer][0].update(exact)
            result[layer][1].update(suffix)
    for layer, values in result.items():
        if sum(map(len, values)) != prior['groups'][layer]['count']:
            raise ValueError('Incomplete previous filter ' + layer)
    # The combined input is the verified, minimized union, not another vote.
    exact, suffix = (set.union(*(result[k][i] for k in COMBO)) for i in (0, 1))
    stems, literals = minimize(suffix, exact)
    result[COMBINED] = (literals, stems)
    if len(literals) + len(stems) != prior['groups'][COMBINED]['count']:
        raise ValueError('Previous combined coverage differs from its components')
    return result


def lost(before, after):
    """An exact replacement preserves the apex but not a removed subtree."""
    old_exact, old_suffix = before
    exact, suffix = after
    for kind, candidates in [('domain', old_exact - exact), ('domain_suffix', old_suffix - suffix)]:
        for host in sorted(candidates):
            if suffix.isdisjoint(parents(host)):
                yield kind, host


def hits(layer, host):
    exact, suffix = layer
    return host in exact or not suffix.isdisjoint(parents(host))


def check_witness(matcher, profiles, layers, host):
    active = [key for key in (*SECURITY, 'threat-medium') if hits(layers[key], host)]
    outcomes = {key: first_hit(matcher, program, key, host) for key, program in profiles.items()}
    if outcomes['preset'][1] != 'reject' and any(key in SECURITY for key in active):
        raise ValueError('Still covered by an active threat feed: ' + host)
    return {'host':host, 'listed':active, 'first':outcomes}


def audit(core, root, prior_index, old_ads, local=None):
    prior, current = read(prior_index), read(root/'index.json')
    if (prior['tag'] != read(root/'diff.json')['previous']
            or prior['core']['canonical_tag'] != read(core.pub/'export/data/diff.json')['from']):
        raise ValueError('Mixed filter baselines')
    manifest = read(core.dist/'manifest.json')
    admission = manifest['advertising']['admission']
    before = prior_parts(prior, root, local)
    before['ads'] = boundary(json.loads(checked(old_ads.read_bytes(), admission['previous_sha256'], 'prior ads')))
    groups = current['groups']
    layers = {}
    for key, part, rows in read_sets(root, {k:groups[k] for k in (*before, 'threat-medium') if k != 'ads'}):
        if part != 'names' or any(kind not in ('domain', 'domain_suffix') for kind, _ in rows):
            raise ValueError('Unexpected current name layer ' + key)
        layers[key] = ({h for k,h in rows if k == 'domain'}, {h for k,h in rows if k == 'domain_suffix'})
    layers['ads'] = boundary(json.loads(checked((core.dist/'ads.json').read_bytes(),
                                               manifest['assets']['ads.json']['sha256'], 'current ads')))
    preset = render_program(core, groups, {PHISH:'reject'}, ['balanced'], slots={'ads-cn-extra':'reject'})
    preset['options'] = {**preset['options'], 'extra_ads':True}
    profiles = {'baseline':core.base, 'strict':core.strict, 'preset':preset}
    matcher = matcher_for(core, root, groups)
    report = {'from':prior['tag'], 'to':current['tag'], 'scope':'lost coverage in the same layer; '
              'current offline route and DNS first hits only, within source validity windows',
              'layers':{}, 'witnesses':{}}
    witnesses = report['witnesses']
    print('### 本批移出或收窄的域名范围\n')
    print('每行按同一过滤层计算，层间可重合。后三列为原名在本批增强方案的路由和 DNS 回放，不代表曾被设备拦截。\n')
    print('|过滤层|失去原覆盖的项|直连|代理|拒绝|\n|---|---:|---:|---:|---:|')
    for key, previous in before.items():
        removed = list(lost(previous, layers[key]))
        totals = Counter()
        for kind, host in removed:
            names = [host]
            if kind == 'domain_suffix' and len(CHILD + host) <= 253:
                names.append(CHILD + host)
            for name in names:
                if name not in witnesses:
                    witnesses[name] = check_witness(matcher, profiles, layers, name)
            totals[witnesses[host]['first']['preset'][1]] += 1
        report['layers'][key] = {'removed':removed, 'preset_apex':totals}
        print(f"|{key}|{len(removed)}|{totals['direct']}|{totals['proxy']}|{totals['reject']}|")
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('core', 'extensions', 'previous', 'old_ads', 'out'):
        parser.add_argument(name, type=Path)
    parser.add_argument('--local-prior', type=Path, help='Use a complete local snapshot and disable downloading')
    args = parser.parse_args()
    result = audit(Core(args.core), args.extensions, args.previous, args.old_ads, args.local_prior)
    args.out.write_text(json.dumps(result, ensure_ascii=False, separators=(',',':')) + '\n', encoding='utf8')
