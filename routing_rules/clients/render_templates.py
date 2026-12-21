"""Render rolling or fully pinned client templates from one local feeds checkout."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

from routing_rules.clients.feeds import REPO, compact, write
from routing_rules.clients.portable import BASE
from routing_rules.mainland.sources import checksums, validate_index


TEMPLATES = ('mihomo/rules.yaml', 'mihomo/rule-providers.yaml', 'clash/rules.yaml',
             'stash/rules.yaml', 'surge/rules.conf', 'shadowrocket/rules.conf',
             'loon/rules.conf', 'quantumult-x/rules.conf')
LEAF = re.compile(
    r'(?:mrs/[A-Za-z0-9-]+\.(?:(?:domain|ipcidr)\.mrs|residual\.list)'
    r'|(?:classical|quantumult-x)/[A-Za-z0-9-]+\.list|classical-yaml/[A-Za-z0-9-]+\.yaml'
    r'|portable/[A-Za-z0-9-]+\.(?:names|ranges)\.(?:(?:qx\.|surge\.)?list|yaml))')
URL = re.compile(r'https?://[^,\s"]+', re.IGNORECASE)


def render_templates(clients, destination, mode='pinned', index_sha256=None):
    """The feed tag depends on the checksums. Render after sealing, outside that tree."""
    clients, destination = clients.resolve(), destination.resolve()
    if mode not in ('pinned', 'rolling') or destination.is_relative_to(clients) or destination.exists():
        raise ValueError('Use pinned or rolling mode and a new output path outside the feed')
    raw_index = (clients / 'index.json').read_bytes()
    actual = sha256(raw_index).hexdigest()
    if index_sha256 is not None and actual != index_sha256:
        raise ValueError('Feed index does not match the release receipt')
    index = json.loads(raw_index)
    validate_index(index)
    pinned = f"https://raw.githubusercontent.com/{REPO}/{index['feed_tag']}/"
    if index['stable'] != BASE or index['pinned'] != pinned:
        raise ValueError('Unexpected feed URL')
    prefix = pinned if mode == 'pinned' else BASE
    sums = checksums((clients / 'SHA256SUMS').read_bytes(), index['client_checksums_sha256'])
    checked = {}

    def verified(name):
        path = clients / name
        if (name not in sums or path.is_symlink() or not path.is_file()
                or not path.resolve().is_relative_to(clients)):
            raise ValueError('Unsealed or unsafe template dependency: ' + name)
        data = path.read_bytes()
        if not data or sha256(data).hexdigest() != sums[name]:
            raise ValueError('Template dependency checksum mismatch: ' + name)
        checked[name] = sums[name]
        return data

    def replace(url):
        name = url.removeprefix(BASE)
        # Only single-purpose rule files can be children. A second template,
        # query, redirect, relative path or arbitrary URL is never a rule leaf.
        if not url.startswith(BASE) or not LEAF.fullmatch(name):
            raise ValueError('Unexpected child URL: ' + url)
        if name not in checked:
            payload = verified(name)
            if not name.endswith('.mrs') and b'://' in payload:
                raise ValueError('A rule leaf cannot include another URL: ' + name)
        return prefix + name

    templates = {}
    for name in TEMPLATES:
        source = verified(name).decode('utf-8')
        if name.endswith('.yaml'):
            profile = json.loads(source)
            providers = profile['rule-providers']
            for item in providers.values():
                if item.get('type') != 'http' or not re.fullmatch(
                        r'\./providers/(?:mrs/)?[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+', item['path']):
                    raise ValueError('Unexpected remote provider in ' + name)
                item['url'] = replace(item['url'])
                if mode == 'pinned':
                    # A cached rolling provider cannot satisfy a pinned lookup.
                    item['path'] = './providers/' + index['feed_tag'] + '/' + item['path'].removeprefix('./providers/')
            result = compact(profile) + '\n'
            count = len(providers)
        else:
            result, count = URL.subn(lambda m: replace(m.group()), source)
        links = URL.findall(result)
        if not count or len(links) != count or any(not url.startswith(prefix) for url in links):
            raise ValueError('Unresolved nested template reference: ' + name)
        templates[name] = result
    receipt = {'mode': mode, 'feed_tag': index['feed_tag'], 'index_sha256': actual,
               'base': prefix, 'verified_sources': checked,
               'outputs': {n: sha256(v.encode()).hexdigest() for n, v in templates.items()}}
    # Validate every parent and child before creating any user-visible output.
    destination.mkdir(parents=True)
    for name, data in templates.items():
        write(destination / name, data)
    write(destination / 'templates.json', compact(receipt) + '\n')
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('clients', type=Path, help='one complete local feeds checkout')
    parser.add_argument('destination', type=Path, help='new directory outside the checkout')
    parser.add_argument('--mode', choices=('pinned', 'rolling'), default='pinned')
    parser.add_argument('--index-sha256', help='verified release.json refs.feed_index_sha256')
    args = parser.parse_args()
    result = render_templates(**vars(args))
    print(result['feed_tag'], result['mode'], len(result['verified_sources']), 'verified files')
