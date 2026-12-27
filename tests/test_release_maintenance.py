"""Offline checks for changes between publication, the atomic push and retirement."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from routing_rules.clients.feeds import digest
from routing_rules.delivery import promote, publish, retention
from tests.delivery.test_retention import PIN, TAG, edition


REVISION = 'e' * 40
COMMITS = {'feeds': 'a' * 40, 'extensions': 'b' * 40}
HASHES = {'SHA256SUMS': PIN, 'release.json': PIN, 'router.tar.gz': 'd' * 64}


class Activation(unittest.TestCase):
    def setUp(self):
        self.active = edition(12, target_commitish=REVISION)
        self.active['assets'].append(dict(name='router.tar.gz', state='uploaded',
                                          digest='sha256:' + HASHES['router.tar.gz']))
        self.old = edition(1)
        self.previous = self.old['tag_name']
        self.current = TAG
        self.heads = {'main': REVISION, 'feeds': 'old-feed', 'extensions': 'old-extension'}
        self.advance = Mock(side_effect=self.heads.update)
        self.run = Mock()

    def activate(self):
        # Stub Git and GitHub writes. The retirement checks still run against both API reads.
        def publish_candidate(target, tag, files, guard):
            guard()
            self.pointer = self.current

        self.pointer = self.previous
        with patch.object(promote, 'release', side_effect=publish_candidate), \
             patch.object(promote, 'latest', side_effect=lambda: self.pointer), \
             patch.object(promote, 'remote_ref', side_effect=lambda name: self.heads[name.split('/')[-1]]), \
             patch.object(promote, 'advance', self.advance), patch.object(promote, 'run', self.run):
            promote.activate(Path('candidate'), TAG, HASHES, COMMITS, REVISION, self.previous)

    def test_reselection_of_previous_release_blocks_branch_push(self):
        self.current = self.previous
        with self.assertRaisesRegex(RuntimeError, 'Superseded'):
            self.activate()
        self.advance.assert_not_called()
        self.run.assert_not_called()

    def test_failed_push_restores_and_verifies_the_previous_selection(self):
        self.advance.side_effect = RuntimeError('push failed')
        self.run.side_effect = lambda *args: setattr(self, 'pointer', args[3])
        with self.assertRaisesRegex(RuntimeError, 'push failed'):
            self.activate()
        self.run.assert_called_once_with('gh', 'release', 'edit', self.previous, '--latest')
        self.assertEqual(self.pointer, self.previous)

    def test_unconfirmed_rollback_is_reported(self):
        self.advance.side_effect = RuntimeError('push failed')
        with self.assertRaisesRegex(RuntimeError, 'selection could not be confirmed'):
            self.activate()

    def test_lost_acknowledgement_and_newer_release_never_trigger_rollback(self):
        for outcome in ('accepted', 'superseded'):
            def fail(commits):
                if outcome == 'accepted':
                    self.heads.update(commits)
                else:
                    self.pointer = 'newer-release'
                raise RuntimeError('connection lost')

            self.advance.side_effect = fail
            self.heads.update(feeds='old-feed', extensions='old-extension')
            with self.subTest(outcome=outcome), self.assertRaisesRegex(RuntimeError, 'connection lost'):
                self.activate()
            self.run.assert_not_called()

    def test_changed_active_assets_or_commit_keep_previous_public(self):
        assets = self.active['assets']
        for delta in (dict(target_commitish='0' * 40), dict(assets=assets[:-1]),
                      dict(assets=assets[:-1] + [dict(assets[-1], digest='sha256:' + PIN)])):
            current = {**self.active, **delta}
            with self.subTest(change=delta), \
                 patch.object(retention, 'inventory', return_value=[self.active, self.old]), \
                 patch.object(retention, 'gh', side_effect=list(map(json.dumps, [current, self.old]))) as gh:
                with self.assertRaisesRegex(ValueError, 'Release changed'):
                    self.activate()
                self.assertEqual(gh.call_count, 2)
                self.assertTrue(all('--method' not in call.args for call in gh.call_args_list))

    def test_missing_asset_before_inventory_is_also_refused(self):
        self.active['assets'].pop()
        with patch.object(retention, 'inventory', return_value=[self.active, self.old]), \
             patch.object(retention, 'gh') as gh, self.assertRaisesRegex(ValueError, 'Current edition changed'):
            self.activate()
        gh.assert_not_called()

    def test_unchanged_release_can_complete_cleanup(self):
        replies = [self.active, self.old, dict(self.old, draft=True)]
        with patch.object(retention, 'inventory', side_effect=[[self.active, self.old], [self.active]]), \
             patch.object(retention, 'gh', side_effect=list(map(json.dumps, replies))) as gh, \
             patch.object(retention.time, 'sleep'):
            self.activate()
        self.advance.assert_called_once_with(COMMITS)
        self.run.assert_not_called()
        gh.assert_called_with('api', '--method', 'PATCH', retention.ROOT + '/1', '-F', 'draft=true')


class DraftOwnership(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        receipt = self.root / 'release.json'
        receipt.write_bytes(b'{}')
        self.hashes = {receipt.name: digest(receipt)}
        assets = [dict(name=receipt.name, state='uploaded', digest='sha256:' + self.hashes[receipt.name])]
        self.draft = edition(12, draft=True, published_at=None, target_commitish=REVISION, assets=assets)
        env = patch.dict(os.environ, GITHUB_REPOSITORY='test/rules', GITHUB_SHA=REVISION)
        env.start()
        self.addCleanup(env.stop)

    def test_changed_draft_cannot_be_published_even_if_all_assets_match(self):
        for delta in (dict(target_commitish='0' * 40), dict(author={'login': 'owner'}),
                      dict(id=42), dict(published_at='2026-12-01')):
            reads = [json.dumps([[self.draft]]), json.dumps([[{**self.draft, **delta}]])]
            with self.subTest(change=delta), patch.object(publish, 'gh', side_effect=reads) as gh:
                with self.assertRaisesRegex(ValueError, 'Remote draft verification'):
                    publish.release(self.root, TAG, self.hashes, Mock())
                self.assertTrue(all(call.args[0] == 'api' for call in gh.call_args_list))

    def test_final_readback_rejects_a_different_release_or_commit(self):
        for delta in (dict(id=42), dict(target_commitish='0' * 40)):
            draft = json.dumps([[self.draft]])
            published = dict(self.draft, draft=False, published_at='2026-12-01', **delta)
            replies = [draft, draft, '', json.dumps([[published]]), TAG]
            with self.subTest(change=delta), patch.object(publish, 'gh', side_effect=replies):
                with self.assertRaisesRegex(ValueError, 'Latest release not verified'):
                    publish.release(self.root, TAG, self.hashes, Mock())
