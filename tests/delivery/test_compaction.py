import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from routing_rules.delivery.reports import guard_groups, redundant_hosts


class CompactionGuard(TestCase):
    def setUp(self):
        self.kept = {('domain_suffix', 'example.test'): set(), ('domain', 'api.local.test'): {'cn'}}
        self.before = {**self.kept, **{('domain', f'h{x}.cdn.example.test'): set() for x in range(100)}}

    def test_rejects_loss_widening_and_attribution_changes(self):
        self.assertTrue(redundant_hosts(self.before, self.kept))
        for removed in [('domain', 'notexample.test'), ('domain', 'example.test.invalid'),
                        ('domain_suffix', 'ad.example.test'), ('domain_regex', 'x.example.test'),
                        ('domain', 'bad..example.test')]:
            self.assertFalse(redundant_hosts({**self.before, removed:set()}, self.kept))
        marked = {**self.before, ('domain','h0.cdn.example.test'):{'cn'}}
        self.assertFalse(redundant_hosts(marked, self.kept))
        self.assertFalse(redundant_hosts(self.before, {**self.kept, ('domain','api.local.test'):set()}))
        self.assertFalse(redundant_hosts(self.before, {**self.kept, ('domain_suffix','test'):set()}))
        self.assertFalse(redundant_hosts(self.before, {}))

    def test_verify_both_releases_and_actual_matcher_counts(self):
        key = 'PfExample'
        current = {**{str(i):100 for i in range(1200)}, key:2}
        prior = {**current, key:102}
        spec = dict(id=key, domains=['geosite:brand'], ips=[], rank=1, outbound='default')
        with TemporaryDirectory() as root, patch('routing_rules.delivery.reports.tags') as tags, \
                patch('routing_rules.delivery.reports.domain_tag', side_effect=lambda entries: entries):
            paths = [Path(root)/n for n in ('before','after')]
            tags.side_effect = lambda label: {'brand': self.before if label==b'before' else self.kept}
            for path in paths:
                path.mkdir()
                (path/'policy.json').write_text(json.dumps([spec]))
                (path/'catalog.json').write_text('[]')
                (path/'geosite.dat').write_bytes(path.name.encode())
            proof = guard_groups(current, prior, paths)
            self.assertEqual(proof[key]['redundant_hosts'], 100)
            for count in (1, 3):
                with self.assertRaisesRegex(ValueError, 'dropped'):
                    guard_groups({**current, key:count}, prior, paths)
            for change in ({'outbound':'direct'}, {'ips':['geoip:brand']},
                           {'domains':['geosite:brand@cn']}, {'domains':['geosite:brand','full:z.example.test']}):
                (paths[1]/'policy.json').write_text(json.dumps([{**spec,**change}]))
                with self.assertRaisesRegex(ValueError, 'dropped'):
                    guard_groups(current, prior, paths)
