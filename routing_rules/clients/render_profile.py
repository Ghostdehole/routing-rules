"""Render a local sing-box fragment from a single verified routing export. No networking."""
import argparse
from pathlib import Path
import sys

from routing_rules.clients.feeds import compact, digest, read
from routing_rules.policy.routing import policy, render
from routing_rules.policy.slots import activate, expected_for, indexed


def verified_files(directory, expected):
    sums = directory / 'SHA256SUMS'
    if digest(sums) != expected:
        raise ValueError('Index and checksums do not belong to the same export')
    hashes = {}
    for line in sums.read_text(encoding='utf-8').splitlines():
        checksum, name = line.split('  ', 1)
        if name in hashes or len(checksum) != 64:
            raise ValueError('Invalid or ambiguous checksums')
        hashes[name] = checksum

    def checked(name):
        path = directory / name
        if (name not in hashes or not path.resolve().is_relative_to(directory.resolve())
                or digest(path) != hashes[name]):
            raise ValueError('Unverified subscription file: ' + name)
        return path

    return checked


def profile(clients, options, data=None, selections=None):
    index = read(clients / 'index.json')
    files = verified_files(clients, index['client_checksums_sha256'])
    bulk = verified_files(data or clients.parent / 'data', index['data_checksums_sha256'])
    manifest = read(files('manifest.json'))
    catalog = read(files('catalog.json'))
    if (manifest['schema'] != 2 or manifest['canonical_tag'] != index['canonical_tag']
            or catalog['canonical_tag'] != index['canonical_tag']
            or manifest['published_catalog']['sha256'] != digest(clients / 'catalog.json')):
        raise ValueError('Incompatible routing catalog or mixed release')
    scenes = read(bulk('scenario-sources.json'))['groups']
    base = read(files('policy.json'))
    args = (catalog['groups'], scenes, base['transports'])
    if expected_for(base,policy(*args),args[0]) != base or render(base) != read(files('sing-box.json')):
        raise ValueError('Policy mismatch. Use the generator revision for this release.')
    program = policy(*args, options)
    if selections:
        program = activate(indexed(program,args[0]),selections)
    config = render(program)
    for entry in config['route']['rule_set']:
        files(entry['path'])
    return config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('clients', type=Path, help='verified export/clients directory')
    parser.add_argument('--data', type=Path, help='matching release data directory (default ../data)')
    parser.add_argument('--slot',action='append',default=[],metavar='ID=ACTION',
                        help='explicit routing service, for example PfPaypal=hy2')
    for option, key, value in (
            ('reject-foreign-stun', 'reject_foreign_stun', True),
            ('block-foreign-quic', 'block_foreign_quic', True),
            ('extra-ads', 'extra_ads', True),
            ('allow-encrypted-dns', 'block_encrypted_dns', False),
            ('disable-firefox-canary', 'firefox_canary', False)):
        parser.add_argument('--' + option, dest=key, action='store_const', const=value)
    args = vars(parser.parse_args())
    clients, data = args.pop('clients'), args.pop('data')
    raw=args.pop('slot')
    options = {k: v for k, v in args.items() if v is not None}
    selections=dict(item.split('=',1) for item in raw)
    if len(selections)!=len(raw):
        parser.error('Each slot must be selected at most once')
    config = profile(clients, options, data, selections)
    sys.stdout.buffer.write((compact(config) + '\n').encode('utf-8'))


if __name__ == '__main__':
    main()
