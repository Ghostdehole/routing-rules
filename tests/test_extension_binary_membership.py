"""Bind full and guarded binaries to the same logical shard."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from routing_rules.checks.extension_binaries import paired_providers
from routing_rules.clients.feeds import compact, digest


class ExtensionBinaryMembership(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        files = {}
        for fmt, path in {'srs': 'sing-box/a.srs', 'mrs': 'mrs/a.domain.mrs',
                          'sing-box': 'sing-box/a.json'}.items():
            self.write(path, fmt)
            files[fmt] = dict(path=path, sha256=digest(self.root/path))
        self.groups = {'global-pro': {'shards': [dict(id='a', files=files)]}}
        self.write('ad-exceptions.json', {'profiles': {'global-pro': {'removed': [dict(shard='a')]}}})
        self.refs('shared/', 'shared/')

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(compact(data), encoding='utf-8')

    def refs(self, sing, mihomo):
        for client, prefix, path in [('sing-box', sing, 'sing-box/a.srs'),
                                     ('mihomo', mihomo, 'mrs/a.domain.mrs')]:
            if prefix:
                self.write(prefix + path, 'guarded')
            self.write('subscriptions/' + client + '.json', {
                'groups': [dict(id='global-pro', files=[prefix+path], common=[prefix+path])]})

    def test_index_and_guarded_files_are_checked(self):
        self.assertEqual(len(paired_providers(self.root, self.groups)), 2)
        self.write('mrs/a.domain.mrs', 'swapped')
        with self.assertRaisesRegex(ValueError, 'Unsealed'):
            paired_providers(self.root, self.groups)

    def test_scope_mismatch_between_clients(self):
        self.refs('shared/', '')
        with self.assertRaisesRegex(ValueError, 'different scopes'):
            paired_providers(self.root, self.groups)

    def test_both_clients_losing_the_same_exception(self):
        self.refs('', '')
        with self.assertRaisesRegex(ValueError, 'shard order'):
            paired_providers(self.root, self.groups)

    def test_no_overlap_still_requires_shared_subscriptions(self):
        self.write('ad-exceptions.json', {'profiles': {'global-pro': {'removed': []}}})
        self.assertEqual(len(paired_providers(self.root, self.groups)), 2)
        self.refs('', '')
        with self.assertRaisesRegex(ValueError, 'shard order'):
            paired_providers(self.root, self.groups)

    def test_unbound_binary(self):
        self.write('shared/mrs/stale.domain.mrs', 'unexpected')
        with self.assertRaisesRegex(ValueError, 'Unbound'):
            paired_providers(self.root, self.groups)
