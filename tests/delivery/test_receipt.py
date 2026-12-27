"""A published release can precede the atomic update of the two subscription branches."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from routing_rules.clients.feeds import CANONICAL
from routing_rules.delivery.publish import asset_name
from routing_rules.delivery.receipt import checked_receipt, pinned_index, published
from routing_rules.delivery.reports import previous_sizes


def raw(obj):
    return json.dumps(obj, sort_keys=True).encode()


def sha(data):
    return sha256(data).hexdigest()


class ReceiptTest(unittest.TestCase):
    def setUp(self):
        scopes = {
            'core': CANONICAL,
            'feed': {'SHA256SUMS', 'NOTICES.txt', 'coverage.json', 'router.tar.gz', 'router-manifest.json'},
            'extensions': {'SHA256SUMS', 'NOTICES.txt', 'index.json'},
        }
        names = {key: {n: asset_name(key, n) for n in members} for key, members in scopes.items()}
        sums = {n: sha(n.encode()) for values in names.values() for n in values.values()}
        sums['subscriptions.html'] = sha(b'catalogue')
        self.tag = 'rules-202612010530-' + sums['SHA256SUMS'][:12]
        client, data = sha(b'clients'), sums['feed-SHA256SUMS']
        self.feed = dict(schema=1, canonical_tag=self.tag, data_checksums_sha256=data,
                         client_checksums_sha256=client,
                         feed_tag='feeds-' + self.tag[6:] + '-' + sha((client + data).encode())[:16])
        self.ext = dict(tag='extensions-' + self.tag[6:] + '-' + 'b'*16,
                        source_commit='f'*40, core=self.feed)
        sums['extensions-index.json'] = sha(raw(self.ext))
        refs = dict(canonical=self.tag, commit=self.ext['source_commit'], feed=self.feed['feed_tag'],
                    extensions=self.ext['tag'], feed_index_sha256=sha(raw(self.feed)),
                    extensions_index_sha256=sums['extensions-index.json'])
        self.snapshot = dict(schema=1, refs=refs, files=names, sha256=sums)
        self.meta = self.metadata(self.snapshot)

    @staticmethod
    def metadata(snapshot):
        hashes = {**snapshot['sha256'], 'release.json': sha(raw(snapshot))}
        return dict(tag_name=snapshot['refs']['canonical'], draft=False, prerelease=False,
                    target_commitish=snapshot['refs']['commit'],
                    assets=[dict(name=k, state='uploaded', digest='sha256:' + v) for k,v in hashes.items()])

    def test_uses_both_immutable_indexes_even_when_branches_are_unavailable(self):
        urls = {
            'releases/tags/' + self.tag: self.meta,
            'releases/download/' + self.tag + '/release.json': self.snapshot,
            self.feed['feed_tag'] + '/index.json': self.feed,
            self.ext['tag'] + '/index.json': self.ext,
        }
        def fetch(url, limit):
            return raw(urls[url.split('/routing-rules/')[1]])
        with patch('routing_rules.delivery.receipt.fetch', side_effect=fetch) as http:
            receipt = published(self.tag)
            self.assertEqual(pinned_index(receipt, 'feed')[1], self.feed)
            self.assertEqual(pinned_index(receipt, 'extensions')[1], self.ext)
            self.assertEqual(http.call_count, 4)

    def test_extension_baseline_survives_retirement_between_jobs(self):
        # Bind the first job's original bytes, including noncanonical whitespace.
        from routing_rules.extensions.release import identity, matches_prior

        previous = dict(self.ext, groups={'example': {'count': 11}})
        previous.update(identity(previous))
        payload = raw(previous) + b'\n'
        receipt = deepcopy(self.snapshot)
        receipt['refs']['extensions'] = previous['tag']
        receipt['refs']['extensions_index_sha256'] = receipt['sha256']['extensions-index.json'] = sha(payload)
        receipt = checked_receipt(self.metadata(receipt), raw(receipt))
        with TemporaryDirectory() as d:
            dest = Path(d)/'previous-extensions.json'
            with patch('routing_rules.delivery.receipt.fetch', return_value=payload) as fetch:
                pinned_index(receipt, 'extensions', snapshot=dest)
                fetch.side_effect = AssertionError('Archived release was queried again')
                self.assertEqual(dest.read_bytes(), payload)
                self.assertTrue(matches_prior(json.loads(dest.read_bytes())))
                self.assertEqual(fetch.call_count, 1)

    def test_snapshot_rejects_tampering_and_wrong_baseline_before_writing(self):
        other = dict(self.ext, core=dict(self.feed, canonical_tag='rules-202612010530-'+'a'*12))
        mixed = dict(self.ext, core=dict(self.feed, client_checksums_sha256=sha(b'other clients')))
        with TemporaryDirectory() as d:
            dest = Path(d)/'previous-extensions.json'
            for payload, checksum in [(raw(self.ext) + b' ', sha(raw(self.ext))),
                                      (raw(other), sha(raw(other))), (raw(mixed), sha(raw(mixed)))]:
                receipt = deepcopy(self.snapshot)
                receipt['refs']['extensions_index_sha256'] = receipt['sha256']['extensions-index.json'] = checksum
                with patch('routing_rules.delivery.receipt.fetch', return_value=payload), self.assertRaises(ValueError):
                    pinned_index(receipt, 'extensions', snapshot=dest)
                self.assertFalse(dest.exists())

    def test_workflow_passes_the_verified_index_without_a_second_release_lookup(self):
        from routing_rules.checks.lifecycle import ROOT, REGISTRY
        workflows = ROOT/'.github/workflows'
        self.assertIn('previous-extensions.json', json.loads((ROOT/REGISTRY).read_bytes())['dynamic'])
        main = (workflows/'rules.yml').read_text(encoding='utf-8')
        self.assertIn('previous-regression.json previous-extensions.json)', main)
        self.assertIn('needs.build.outputs.previous_extensions_sha', main)
        self.assertIn('dist export previous-extensions.json', (workflows/'feeds.yml').read_text(encoding='utf-8'))
        steps = (workflows/'extensions.yml').read_text(encoding='utf-8')
        self.assertNotIn('extensions.cli prior', steps)
        self.assertIn('inputs.previous_extensions_sha', steps)
        self.assertLess(steps.index('sha256sum --check'), steps.index('--previous .cache/prior.json'))

    def test_reject_drafts_incomplete_uploads_and_modified_files(self):
        files = self.meta['assets']
        for change in ({'draft': True}, {'prerelease': True}, {'target_commitish': 'a'*40},
                       {'assets': files[:-1]}, {'assets': files + files[:1]},
                       {'assets': [dict(files[0], state='starter')] + files[1:]},
                       {'assets': [dict(files[0], digest='sha256:'+'0'*64)] + files[1:]}):
            with self.subTest(key=list(change)), self.assertRaises(ValueError):
                checked_receipt({**self.meta, **change}, raw(self.snapshot))
        with self.assertRaises(ValueError):
            checked_receipt(self.meta, raw(self.snapshot) + b'\n')

    def test_reject_cross_edition_pins_and_unmapped_attachments(self):
        for field, value in [('feed', 'feeds'), ('extensions', 'extensions-200001010000-'+'a'*12+'-'+'b'*16),
                             ('extensions_index_sha256', '1'*64), ('feed_index_sha256', 'bad')]:
            s = deepcopy(self.snapshot)
            s['refs'][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                checked_receipt(self.metadata(s), raw(s))
        for section, key in [('core', 'policy.json'), ('feed', 'coverage.json'), ('extensions', 'index.json')]:
            s = deepcopy(self.snapshot)
            del s['files'][section][key]
            with self.assertRaises(ValueError):
                checked_receipt(self.metadata(s), raw(s))

    def test_changed_index_and_wrong_core_are_both_refused(self):
        for key, data in [('feed', dict(self.feed, canonical_tag='rules-200001010000-'+'1'*12)),
                          ('extensions', dict(self.ext, source_commit='0'*40)),
                          ('extensions', dict(self.ext, core=dict(self.feed, data_checksums_sha256='b'*64)))]:
            with patch('routing_rules.delivery.receipt.fetch', return_value=raw(data)):
                s = deepcopy(self.snapshot)
                with self.assertRaises(ValueError):
                    pinned_index(s,key)
                s['refs'][key + '_index_sha256'] = sha(raw(data))
                with self.assertRaises(ValueError):
                    pinned_index(s,key)

    def test_coverage_cannot_silently_disable_shrink_protection(self):
        sizes = {str(i): 12 for i in range(1200)}
        valid = dict(schema=2, groups=len(sizes), group_sizes=sizes, canonical_tag=self.tag)
        self.assertEqual(previous_sizes(valid, self.tag), sizes)
        for item in (None, {}, dict(valid, canonical_tag='other'), dict(valid, groups=1201),
                     dict(valid, group_sizes={}), dict(valid, group_sizes={**sizes, '0': True}),
                     dict(valid, group_sizes={**sizes, '1': 0})):
            with self.assertRaises(ValueError):
                previous_sizes(item,self.tag)
