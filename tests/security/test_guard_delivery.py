"""Read the delivered client files independently of the raw advertising lists."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from routing_rules.checks.ad_projection import verify_guarded_text
from routing_rules.clients.feeds import client_group, compact, read
from routing_rules.clients.guarded import subtract


class GuardDelivery(TestCase):
    formats = ('classical-yaml', 'egern', 'v2ray-routing')

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        raw = {('domain_suffix', 'vendor.example'), ('domain_suffix', 'ads.example'),
               ('domain', 'one.example')}
        self.safe, _ = subtract(raw, {'login.vendor.example'})
        self.assertEqual(self.safe, {('domain', 'vendor.example'), ('domain_suffix', 'ads.example'),
                                     ('domain', 'one.example')})
        self.raw = client_group(self.root, 'global-pro-001', raw, 'reject')
        projected = client_group(self.root / 'shared', 'global-pro-001', self.safe, 'reject')
        self.files = {fmt: 'shared/' + path for fmt, path in projected.items()}

    def reject(self, fmt, data):
        target = self.root / self.files[fmt]
        original = target.read_bytes()
        self.assertNotEqual(original, data)
        try:
            target.write_bytes(data)
            with self.assertRaises(ValueError):
                verify_guarded_text(self.root, self.files, self.safe)
        finally:
            target.write_bytes(original)

    def test_same_size_matcher_set_with_unguarded_parent(self):
        verify_guarded_text(self.root, self.files, self.safe)
        for fmt in self.formats:
            with self.subTest(fmt=fmt):
                self.reject(fmt, (self.root / self.raw[fmt]).read_bytes())

    def test_empty_shard_or_file(self):
        with self.assertRaisesRegex(ValueError, 'Empty'):
            verify_guarded_text(self.root, self.files, set())
        for fmt in self.formats:
            with self.subTest(fmt=fmt):
                self.reject(fmt, b'')

    def test_yaml_missing_duplicate_and_extra_rows(self):
        for fmt in ('classical-yaml', 'egern'):
            rows = (self.root / self.files[fmt]).read_bytes().splitlines(keepends=True)
            for bad in (rows[:-1], rows + [rows[-1]], rows + [rows[0]],
                        rows + [b'  - "login.vendor.example"\n']):
                with self.subTest(fmt=fmt, last=bad[-1]):
                    self.reject(fmt, b''.join(bad))

    def test_xray_requires_one_rule_and_the_original_outbound_placeholder(self):
        path = self.root / self.files['v2ray-routing']
        rule, = read(path)['routing']['rules']
        for rules in ([], [rule, rule], [dict(rule, outboundTag='direct')],
                      [dict(rule, domain=rule['domain'][:-1])],
                      [dict(rule, domain=rule['domain'] + rule['domain'][:1])],
                      [dict(rule, ip=['192.0.2.1/32'])]):
            with self.subTest(rules=rules):
                self.reject('v2ray-routing', (compact({'routing': {'rules': rules}})+'\n').encode())
        self.reject('v2ray-routing', path.read_bytes().replace(b'"domain":', b'"domain":[],"domain":'))
