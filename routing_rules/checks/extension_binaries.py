"""Read back sealed extension providers and the common subscription subset."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

from routing_rules.checks.provider_files import read_binary
from routing_rules.checks.srs_membership import verify_tree
from routing_rules.clients.feeds import digest, read
from routing_rules.clients.native import WORKERS, split_matchers
from routing_rules.security.ad_guards import AD_PROFILES, parts, require_guards


def router_capacity(groups):
    """Mirror MT3600BE v1.6.14 filters.lua on the sealed, native SRS files."""
    def size(shard):
        n = shard['files']['srs']['bytes']
        if type(n) is not int or not 3 < n <= 3 << 20:
            raise ValueError('Router SRS size outside limits: ' + shard['id'])
        return n

    def group_bytes(key):
        group = groups[key]
        shards = group['shards']
        if not 1 <= len(shards) <= 32:
            raise ValueError(f'Router requires 1–32 shards for {key}, got {len(shards)}')
        total = sum(map(size, shards))
        if total != group['srs_bytes']:
            raise ValueError('Router SRS total mismatch: ' + key)
        return total

    # The router stages both sides of the expiry switch plus both guards.
    # Phishing has an independent download budget even when enabled alongside ads.
    filters = sum(map(size, require_guards(groups)))
    filters += sum(group_bytes(k) for k in ('balanced-combined', 'global-pro', 'cn-app-lite'))
    for profile, total in (('filters', filters), ('phishing', group_bytes('phishing-active'))):
        if total > 12 << 20:
            raise ValueError(f'Router {profile} exceeds 12 MiB: {total} bytes')


def paired_providers(root, groups):
    """Require the same group, shard and common/full scope in both catalogues."""
    files = {}
    projections = read(root / 'ad-exceptions.json')['profiles']
    if projections.keys() != AD_PROFILES.intersection(groups):
        raise ValueError('Incorrect guarded extension inventory')
    for shard in parts(groups):
        key = shard['id']
        refs = shard['files']
        srs, mrs = refs['srs']['path'], refs['mrs']['path']
        if (not key or key != Path(key).name or srs != f'sing-box/{key}.srs'
                or refs['sing-box']['path'] != f'sing-box/{key}.json'
                or mrs not in (f'mrs/{key}.domain.mrs', f'mrs/{key}.ipcidr.mrs')
                or srs in files):
            raise ValueError('Invalid extension binary mapping: ' + key)
        for kind in ('sing-box', 'srs', 'mrs'):
            path = root / refs[kind]['path']
            if path.is_symlink() or not path.is_file() or digest(path) != refs[kind]['sha256']:
                raise ValueError('Unsealed extension binary input: ' + path.name)
        files[srs] = mrs

    def rows(client):
        return read(root / 'subscriptions' / (client + '.json'))['groups']

    seen = set()
    for sing, mihomo in zip(rows('sing-box'), rows('mihomo'), strict=True):
        key = sing['id']
        if key != mihomo['id'] or key not in groups or key in seen:
            raise ValueError('Extension subscription order mismatch: ' + key)
        seen.add(key)
        changed = {row['shard'] for row in projections.get(key, {}).get('removed', [])}
        shards = groups[key]['shards']
        if not shards or not changed <= {s['id'] for s in shards}:
            raise ValueError('Incorrect guard scope: ' + key)
        prefix = 'shared/' if key in AD_PROFILES else ''
        expected = [prefix + s['files']['srs']['path'] for s in shards]
        for view in ('files', 'common'):
            if sing[view] != expected:
                raise ValueError('Wrong extension shard order: ' + key)
            for src, provider in zip(sing[view], mihomo[view], strict=True):
                if provider != prefix + files[src.removeprefix('shared/')]:
                    raise ValueError('MRS and SRS refer to different scopes: ' + key)
                files[src] = provider
    if seen != set(groups) or not seen:
        raise ValueError('Incomplete extension provider inventory')
    for suffix, expected in (('srs', set(files)), ('mrs', set(files.values()))):
        actual = {p.relative_to(root).as_posix() for p in root.rglob('*.' + suffix)}
        if actual != expected:
            raise ValueError('Unbound or missing extension binary: ' + str(sorted(actual ^ expected)[:3]))
    return files


def verify(root):
    index = root / 'index.json'
    if index.stat().st_size > 1 << 20:
        raise ValueError('Router extension index exceeds 1 MiB')
    groups = read(index)['groups']
    router_capacity(groups)
    providers = paired_providers(root, groups)
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(min(3, WORKERS)) as pool:
        def check(item):
            name, path = item
            source = (root / name).with_suffix('.json')
            target = root / path
            mode = target.stem.rsplit('.', 1)[1]
            if source.is_symlink() or target.is_symlink() or not target.is_file():
                raise ValueError('Unsafe extension provider: ' + path)
            split = split_matchers(read(source))
            if {k for k, v in split.items() if v} != {mode}:
                raise ValueError('Extension provider needs multiple behaviors: ' + path)
            stage = Path(tmp) / ('shared' if name.startswith('shared/') else 'full')
            stage.mkdir(exist_ok=True)
            read_binary(target, mode, split[mode], stage)
            return len(split[mode])

        members = sum(pool.map(check, providers.items()))
    # The main extension shards are decoded by extensions.native_check.verify_srs.
    common = verify_tree(root / 'shared') if any(k.startswith('shared/') for k in providers) else {}
    return {'mrs': len(providers), 'mrs_members': members, 'common': common}


if __name__ == '__main__':
    import sys
    print(verify(Path(sys.argv[1])))
