import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from routing_rules.delivery import retention as policy
from routing_rules.delivery.feeds_publish import verify

TAG = 'rules-202612152204-' + 'a'*12
PIN = 'c'*64


def edition(identifier, **updates):
    row = dict(id=identifier, author={'login': 'github-actions[bot]'}, immutable=False, draft=False,
               prerelease=False, tag_name=TAG if identifier == 12 else TAG[:-2]+f'{identifier:02d}',
               published_at=f'2026-12-{identifier:02d}T06:00:00Z',
               assets=[dict(name=name, state='uploaded', digest='sha256:'+PIN)
                       for name in ('SHA256SUMS', 'release.json')])
    return {**row, **updates}


class Editions(unittest.TestCase):
    def test_only_completed_older_generated_releases(self):
        side = 'feeds-v1-202612152204-'+'0'*12+'-'+'f'*16
        rows = [edition(12),edition(1),edition(2,prerelease=True,tag_name=side),
                edition(3,author={'login':'owner'}),edition(4,immutable=True),edition(5,draft=True),
                edition(6,prerelease=True),edition(7,tag_name='manual'),edition(8,assets=[]),
                edition(9,published_at='2026-12-30T10:00:00Z'),edition(15)]
        self.assertEqual(policy.plan(rows,TAG,PIN),[1,2])
        for invalid in [rows[1:],rows+rows[:1],[edition(12, draft=True)]]:
            with self.assertRaises(ValueError):
                policy.plan(invalid,TAG,PIN)
        with self.assertRaises(ValueError):
            policy.plan(rows,TAG,'d'*64)

    def test_only_reversible_patch_and_verified_readback(self):
        guard=Mock()
        with patch.object(policy,'inventory',side_effect=[[edition(12),edition(1)],[edition(12)]]) as inv, \
             patch.object(policy,'gh',side_effect=[json.dumps(edition(12)),json.dumps(edition(1)),
                                                   json.dumps(edition(1,draft=True))]) as api, \
             patch.object(policy.time,'sleep'):
            policy.retire(TAG,PIN,guard)
            self.assertEqual(guard.call_count,3)
            self.assertEqual(inv.call_count,2)
            api.assert_called_with('api','--method','PATCH',policy.ROOT+'/1','-F','draft=true')

    def test_new_latest_never_archived(self):
        with patch.object(policy,'inventory',return_value=[edition(12),edition(1)]), \
             patch.object(policy,'gh',return_value=json.dumps(edition(15))) as api:
            with self.assertRaisesRegex(ValueError,'changed'):
                policy.retire(TAG,PIN,Mock())
            self.assertEqual(api.call_count,1)

    def test_changed_candidates_and_moved_head_never_archived(self):
        original=[edition(12),edition(1)]
        for candidate in (edition(1,author={'login':'owner'}),edition(1,tag_name='manual'),
                          edition(1,body='manual edit'),edition(1,immutable=True),
                          edition(1,assets=[{'name':'SHA256SUMS','state':'uploaded','digest':'other'}])):
            with patch.object(policy,'inventory',return_value=original), \
                 patch.object(policy,'gh',side_effect=[json.dumps(original[0]),json.dumps(candidate)]) as api:
                with self.assertRaisesRegex(ValueError,'changed'):
                    policy.retire(TAG,PIN,Mock())
                self.assertEqual(api.call_count,2)
        with patch.object(policy,'inventory',return_value=original), \
             patch.object(policy,'gh',side_effect=list(map(json.dumps,original))) as api:
            with self.assertRaisesRegex(RuntimeError,'superseded'):
                policy.retire(TAG,PIN,Mock(side_effect=[None,RuntimeError('superseded')]))
            self.assertEqual(api.call_count,2)

    def test_checksums_cannot_approve_a_version_subtree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for directory in ['v2','V3','nested/v10']:
                path=root/directory/'useful.json'
                path.parent.mkdir(parents=True)
                path.write_bytes(b'{}')
                (root/'SHA256SUMS').write_text(hashlib.sha256(b'{}').hexdigest()+'  '+directory+'/useful.json\n')
                with self.assertRaisesRegex(ValueError,'version directory'):
                    verify(root)
                path.unlink()
                path.parent.rmdir()

    def test_main_sources_also_use_a_single_layout(self):
        import os
        import re
        import subprocess
        root=Path(__file__).resolve().parents[2]
        if not (root/'.git').exists():
            self.skipTest('Source archive without Git index')
        paths=subprocess.check_output(['git','ls-files','-z'],cwd=root,
            env={**os.environ,'GIT_CONFIG_COUNT':'0'}).decode('utf8').split('\0')
        self.assertFalse([p for p in paths if re.search(r'(^|/)v[0-9]+/',p,re.I)])
