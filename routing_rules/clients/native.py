"""Official SRS and MRS compilers. Never implement a binary codec here."""
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from threading import Lock
from routing_rules.delivery.toolchain import tool, VERSIONS

WORKERS = max(1, min(6, int(os.getenv('ROUTING_JOBS', os.cpu_count() or 2))))
ENV = {**os.environ, 'GOMAXPROCS':'1'}
ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / '.cache' / 'compiled'
_CACHE_LOCKS = tuple(Lock() for _ in range(256))


def run(*args, cwd=None, timeout=90):
    p = subprocess.run([str(a) for a in args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       env=ENV, cwd=cwd, timeout=timeout)
    msg = p.stdout.decode('utf-8','replace')
    if p.returncode:
        raise RuntimeError(f'{Path(args[0]).name} failed for {args[1:4]}: ' + msg[-800:])
    return msg


@lru_cache(maxsize=12)
def fingerprint(command):
    return hashlib.sha256(Path(shutil.which(str(command)) or command).read_bytes()).hexdigest()


def compile_file(exe, mode, raw, target):
    # Reuse only byte-identical local builds verified against their receipt.
    # CI starts with an empty cache. Never restore binaries from an untrusted job.
    key = hashlib.sha256(fingerprint(exe).encode() + b'/' + mode.encode() + b'/' + raw).hexdigest()
    # Identical core and vendor matchers can be compiled concurrently. A reader
    # on Windows prevents replacement of its open receipt. Keep independent
    # keys parallel, but compile and verify an identical input only once.
    with _CACHE_LOCKS[int(key[:2], 16)]:
        _compile_cached(exe, mode, raw, target, key)


def _compile_cached(exe, mode, raw, target, key):
    dest = CACHE / key[:2] / key
    dest.parent.mkdir(exist_ok=True, parents=True)
    target.parent.mkdir(exist_ok=True, parents=True)
    if dest.exists():
        data = dest.read_bytes()
        if len(data) > 32 and hashlib.sha256(data[32:]).digest() == data[:32]:
            target.write_bytes(data[32:])
            return
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        src = Path(tmp) / ('input.json' if mode == 'srs' else 'input.txt')
        dst = Path(tmp) / ('out.srs' if mode == 'srs' else 'out.mrs')
        src.write_bytes(raw)
        if mode == 'srs':
            run(exe, 'rule-set', 'compile', '--output', dst, src)
        else:
            run(exe, 'convert-ruleset', mode, 'text', src, dst)
            decoded = Path(tmp) / 'decoded.txt'
            run(exe, 'convert-ruleset', mode, 'mrs', dst, decoded)
            check_mrs(mode, raw.decode().splitlines(), decoded.read_text(encoding='utf-8').splitlines())
        binary = dst.read_bytes()
        if len(binary) < 8:
            raise ValueError('Empty compiled file')
        receipt = Path(tmp) / 'verified'
        receipt.write_bytes(hashlib.sha256(binary).digest() + binary)
        os.replace(receipt, dest)
        target.write_bytes(binary)


def minimal_domains(values):
    suffix = {v[2:] for v in values if v.startswith('+.')}
    for v in values:
        name = v.removeprefix('+.')
        labels = name.split('.')
        if not any('.'.join(labels[i:]) in suffix for i in range(int(v.startswith('+.')), len(labels))):
            yield v


def check_mrs(mode, expected, actual):
    if mode == 'domain':
        if set(minimal_domains(expected)) != set(minimal_domains(actual)):
            raise ValueError('MRS changed a domain or its apex semantics')
    else:
        from routing_rules.core.supplement import intervals
        if intervals(map(ipaddress.ip_network, expected)) != intervals(map(ipaddress.ip_network, actual)):
            raise ValueError('MRS changed the CIDR union')


def split_matchers(document):
    result = {'domain':set(), 'ipcidr':set(), 'residual':set()}
    from routing_rules.clients.feeds_mihomo import mihomo_regex
    for rule in document['rules']:
        if len(rule) != 1:
            raise ValueError('Compound rules must remain in the transport policy')
        (kind, values), = rule.items()
        # Our source JSON always uses lists. Iterating a scalar suffix would
        # turn one hostname into a set of unrelated single-character suffixes.
        if not isinstance(values, list) or not values:
            raise ValueError('Expected a nonempty matcher list for ' + kind)
        for v in values:
            if not isinstance(v, str) or not v:
                raise ValueError('Invalid matcher value for ' + kind)
            if kind == 'ip_cidr':
                result['ipcidr'].add(v)
            elif kind in ('domain','domain_suffix') and re.fullmatch(r'[a-zA-Z0-9_-]+(?:\.[a-zA-Z0-9_-]+)*', v):
                result['domain'].add(('+' + '.' if kind == 'domain_suffix' else '') + v.lower())
            else:
                prefix = {'domain_keyword':'DOMAIN-KEYWORD', 'domain_regex':'DOMAIN-REGEX',
                          'domain':'DOMAIN', 'domain_suffix':'DOMAIN-SUFFIX'}[kind]
                rendered = mihomo_regex(v) if kind == 'domain_regex' else v
                if not rendered or any(c in rendered for c in '\r\n,'):
                    raise ValueError('Unsafe residual matcher for Mihomo: ' + v)
                result['residual'].add(prefix + ',' + rendered)
    return result


def compile_clients(clients, src, groups, sing_box):
    from routing_rules.clients.feeds import CURATED, read, compact, write
    if 'sing-box version ' + VERSIONS['sing-box'] + '\n' not in run(sing_box, 'version').replace('\r',''):
        raise ValueError('Expected the pinned sing-box compiler')
    mihomo = tool('mihomo')
    if VERSIONS['mihomo'] not in run(mihomo, '-v'):
        raise ValueError('Expected the pinned Mihomo compiler')

    def build(group):
        name, files = group['id'], group['files']
        source = clients / files['sing-box']
        doc = read(source)
        binary = f'sing-box/{name}.srs'
        if name in CURATED:
            shutil.copyfile(src / (name+'.srs'), clients / binary)
        else:
            compile_file(sing_box, 'srs', source.read_bytes(), clients / binary)
        files['srs'] = binary
        parts = split_matchers(doc)
        providers = {}
        for variant, matchers in parts.items():
            if not matchers:
                continue
            residual = variant == 'residual'
            suffix = 'list' if residual else 'mrs'
            path = f'mrs/{name}.{variant}.{suffix}'
            if variant == 'domain':
                matchers = set(minimal_domains(matchers))
            payload = '\n'.join(sorted(matchers)) + '\n'
            if residual:
                write(clients / path, payload)
            else:
                compile_file(mihomo, variant, payload.encode(), clients / path)
            files['mrs-'+variant] = path
            providers[name+'-'+variant] = {
                'type':'file','behavior':'classical' if residual else variant,
                'format':'text' if residual else 'mrs','path':'./'+path}
        if not providers:
            raise ValueError('Group without a usable provider: '+name)
        if parts['domain'] or parts['residual']:
            if parts['ipcidr']:
                # An IP match must never preempt a later, more specific DNS name.
                for part in ('names','ranges'):
                    rows = [r for r in doc['rules'] if ('ip_cidr' in r) == (part == 'ranges')]
                    path = f'split/{name}.{part}'
                    write(clients/(path+'.json'),compact({'version':3,'rules':rows})+'\n')
                    compile_file(sing_box, 'srs', (clients/(path+'.json')).read_bytes(), clients/(path+'.srs'))
                    files['srs-'+part] = path+'.srs'
            group['has_names'] = True
        if parts['ipcidr']:
            group['has_ranges'] = True
        return providers

    providers = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for i, result in enumerate(pool.map(build, groups), 1):
            if set(providers) & result.keys():
                raise ValueError('Conflicting provider ID')
            providers.update(result)
            if i % 250 == 0 or i == len(groups):
                print(f'Compiled {i}/{len(groups)} client groups', flush=True)
    write(clients/'mrs/rule-providers.yaml',compact({'rule-providers':providers})+'\n')
    return providers
