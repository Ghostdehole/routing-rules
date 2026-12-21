"""Read the actual provider files. Mihomo -t alone only checks the configuration."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from routing_rules.clients.feeds import SHARED_TYPES, curated_rows, read
from routing_rules.clients.feeds_quantumult import qx_context, qx_terms
from routing_rules.clients.native import WORKERS, check_mrs, run, split_matchers
from routing_rules.clients.portable import BASE, DEST
from routing_rules.delivery.toolchain import tool
from routing_rules.policy.scenarios import ADDRESS


def read_binary(path, behavior, expected, scratch):
    """Decode the final artifact with the official tool, including cache hits."""
    if behavior not in ('domain', 'ipcidr') or not expected or path.stat().st_size < 8:
        raise ValueError('Missing or empty MRS provider: ' + path.name)
    decoded = scratch / (path.name + '.txt')
    run(tool('mihomo'), 'convert-ruleset', behavior, 'mrs', path, decoded)
    rows = decoded.read_text(encoding='utf-8').splitlines()
    if not rows or any(not r or r != r.strip() for r in rows):
        raise ValueError('Empty or malformed MRS readback: ' + path.name)
    check_mrs(behavior, expected, rows)


def check_native_files(clients, keys, providers, scratch, catalog=None):
    """Match each provider name, file, and decoded membership to its own source."""
    keys = list(keys)
    if not keys or len(keys) != len(set(keys)) or any(
            not re.fullmatch('[a-zA-Z][a-zA-Z0-9-]*', key) for key in keys):
        raise ValueError('Invalid provider group inventory')

    def check_group(key):
        source = f'sing-box/{key}.json'
        files = {} if catalog is None else catalog[key]['files']
        if catalog is not None and files.get('sing-box') != source:
            raise ValueError('Provider source mismatch: ' + key)
        parts = split_matchers(read(clients / source))
        ids, paths = set(), {}
        for kind, members in parts.items():
            if not members:
                continue
            name = key + '-' + kind
            text = kind == 'residual'
            filename = 'mrs/' + key + '.' + kind + ('.list' if text else '.mrs')
            path = clients / filename
            spec = {'type': 'file', 'behavior': 'classical' if text else kind,
                    'format': 'text' if text else 'mrs', 'path': './' + filename}
            if providers.get(name) != spec or not path.is_file() or path.is_symlink():
                raise ValueError('Missing or inconsistent provider: ' + name)
            if text:
                if path.read_text(encoding='utf-8').splitlines() != sorted(members):
                    raise ValueError('Residual classical provider mismatch: ' + name)
            else:
                read_binary(path, kind, members, stage)
            ids.add(name)
            paths['mrs-' + kind] = filename
        if not ids or (catalog is not None and paths != {
                k: v for k, v in files.items() if k.startswith('mrs-')}):
            raise ValueError('Missing or unexpected companion: ' + key)
        return ids

    # Keep only a worker-sized number of large decoded sets in memory at once.
    with TemporaryDirectory(dir=scratch) as tmp, ThreadPoolExecutor(WORKERS) as pool:
        stage = Path(tmp)
        seen = set().union(*pool.map(check_group, keys))
    if seen != providers.keys():
        raise ValueError('Extra or unbound native provider')


def check_payload(path, expected):
    """Portable YAML uses a single payload list of JSON-quoted scalars."""
    lines = path.read_text(encoding='utf-8').splitlines()
    if not expected or not lines or lines[0] != 'payload:' or any(
            not line.startswith('  - "') for line in lines[1:]):
        raise ValueError('Malformed classical YAML provider: ' + path.name)
    actual = [json.loads(line[4:]) for line in lines[1:]]
    if len(actual) != len(expected) or set(actual) != expected:
        raise ValueError('Classical YAML membership mismatch: ' + path.name)


def check_active_files(clients, groups, providers):
    """Check active and optional mappings. Preserve names/ranges order and actions."""
    catalog = {g['id']: g for g in groups}
    remote = {k: {**meta, 'type': 'http', 'interval': 86400,
                  'url': BASE + meta['path'][2:], 'path': './providers/' + meta['path'][2:]}
              for k, meta in providers.items()}
    if read(clients / 'mihomo/rule-providers.yaml') != {'rule-providers': remote}:
        raise ValueError('Mihomo catalogue provider mismatch')
    native, yaml = {}, {}
    native_rules, yaml_rules = [], []
    for item in read(clients / 'policy.json')['order']:
        key, part = item['id'], item['part']
        if part not in ('names', 'ranges'):
            continue
        suffix = ',' + DEST[item['outbound']] + (',no-resolve' if part == 'ranges' else '')
        for kind in (('domain', 'residual') if part == 'names' else ('ipcidr',)):
            name = key + '-' + kind
            if name in remote:
                native[name] = remote[name]
                native_rules.append('RULE-SET,' + name + suffix)
        files = catalog[key]['files']
        entries = curated_rows(read(clients / files['sing-box']))
        context = qx_context(entries)
        wanted = set()
        for k, value in entries:
            if (k in ADDRESS) != (part == 'ranges'):
                continue
            terms = qx_terms(k, value, context)
            if terms and all(kind in SHARED_TYPES for kind, _ in terms):
                wanted.update(SHARED_TYPES[kind] + ',' + v for kind, v in terms)
        if not wanted:
            continue
        name = key + '-' + part
        path = (f'classical-yaml/{key}.yaml' if 'srs-names' not in files
                and 'classical' in files and 'quantumult-x' in files else f'portable/{key}.{part}.yaml')
        check_payload(clients / path, wanted)
        yaml[name] = {'type': 'http', 'behavior': 'classical', 'url': BASE + path,
                      'path': './providers/' + name + '.yaml', 'interval': 86400}
        yaml_rules.append('RULE-SET,' + name + suffix)
    for client, mapping, rules in (('mihomo', native, native_rules), ('clash', yaml, yaml_rules),
                                   ('stash', yaml, yaml_rules)):
        if read(clients / client / 'rules.yaml') != {
                'rule-providers': mapping, 'rules': rules + ['MATCH,PROXY']}:
            raise ValueError('Portable provider, action or order mismatch: ' + client)
