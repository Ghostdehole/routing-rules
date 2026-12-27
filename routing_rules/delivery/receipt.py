"""Resolve published inputs from one sealed GitHub release, independent of moving branch heads."""
import json
import re

from routing_rules.clients.feeds import CANONICAL, REPO
from routing_rules.core.sources import sha
from routing_rules.delivery.publish import asset_name
from routing_rules.mainland.sources import MIB, fetch, validate_index


def checked_receipt(meta, raw):
    tag = meta['tag_name']
    assets = {a['name']: a['digest'] for a in meta['assets']}
    if (not re.fullmatch(r'rules-[0-9]{12}-[a-f0-9]{12}', tag)
            or meta['draft'] or meta['prerelease'] or not 0 < len(assets) <= 64
            or len(assets) != len(meta['assets']) or any(a['state'] != 'uploaded' for a in meta['assets'])
            or assets.pop('release.json', None) != 'sha256:' + sha(raw)):
        raise ValueError('Unverified release receipt')
    receipt = json.loads(raw)
    refs, sums, files = receipt['refs'], receipt['sha256'], receipt['files']
    if (receipt['schema'] != 1 or refs['canonical'] != tag
            or not re.fullmatch('[a-f0-9]{40}', refs['commit']) or refs['commit'] != meta['target_commitish']
            or set(files) != {'core', 'feed', 'extensions'} or set(files['core']) != CANONICAL
            or any('SHA256SUMS' not in names or 'NOTICES.txt' not in names for names in files.values())
            or not {'coverage.json', 'router.tar.gz', 'router-manifest.json'} <= files['feed'].keys()
            or files['extensions'].get('index.json') != 'extensions-index.json'
            or set(sums) != {v for names in files.values() for v in names.values()} | {'subscriptions.html'}
            or any(asset_name(scope, name) != public for scope, names in files.items() for name, public in names.items())
            or any(not re.fullmatch('[a-f0-9]{64}', value) for value in sums.values())
            or assets != {name: 'sha256:' + value for name, value in sums.items()}
            or refs['extensions_index_sha256'] != sums['extensions-index.json']
            or not sums['SHA256SUMS'].startswith(tag[-12:])):
        raise ValueError('Mixed or incomplete release snapshot')
    for key, prefix in [('feed', 'feeds'), ('extensions', 'extensions')]:
        if (not re.fullmatch(prefix + '-' + tag[6:] + '-[0-9a-f]{16}', refs[key])
                or not re.fullmatch('[a-f0-9]{64}', refs[key + '_index_sha256'])):
            raise ValueError('Invalid immutable subscription reference')
    return receipt


def published(tag):
    if not re.fullmatch(r'rules-[0-9]{12}-[a-f0-9]{12}', tag):
        raise ValueError('Unexpected comparison release')
    meta = json.loads(fetch(f'https://api.github.com/repos/{REPO}/releases/tags/{tag}', 4 * MIB))
    if meta['tag_name'] != tag:
        raise ValueError('Previous release changed')
    return checked_receipt(meta, fetch(f'https://github.com/{REPO}/releases/download/{tag}/release.json', MIB))


def pinned_index(receipt, key, *, snapshot=None):
    if key not in ('feed', 'extensions'):
        raise ValueError('Unknown subscription scope')
    refs = receipt['refs']
    base = f'https://raw.githubusercontent.com/{REPO}/{refs[key]}/'
    raw = fetch(base + 'index.json', 8 * MIB)
    if sha(raw) != refs[key + '_index_sha256']:
        raise ValueError('Subscription index does not match the release')
    data = json.loads(raw)
    if key == 'feed':
        validate_index(data)
        core = data
    else:
        if data['tag'] != refs[key] or data['source_commit'] != refs['commit']:
            raise ValueError('Extension index reference mismatch')
        core = data['core']
        validate_index({'schema': 1, **core})
    if (core['canonical_tag'] != refs['canonical'] or core['feed_tag'] != refs['feed']
            or core['data_checksums_sha256'] != receipt['sha256']['feed-SHA256SUMS']):
        raise ValueError('Interleaved feed and extension releases')
    if snapshot is not None:
        # Only transfer the exact verified bytes. A later publication may
        # retire the GitHub release before the next job starts.
        snapshot.write_bytes(raw)
    return base, data
