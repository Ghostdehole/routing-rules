"""Publication must be replayable, isolated, and fail before discarding a good pair."""
from base64 import b64encode
import hashlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from routing_rules.clients.feeds import CANONICAL, digest, read
from routing_rules.delivery.materialize import plan
from routing_rules.delivery.promote import advance, guard
from routing_rules.delivery.publish import assemble, release
from routing_rules.clients.guide import html


class Publication(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.folders={k:self.root/k for k in ('core','feed','extensions')}
        for k,f in self.folders.items():
            f.mkdir()
            self.sample(k,{'NOTICES.txt':k,'shared.dat':'same'})

    def sample(self,k,values):
        f=self.folders[k]
        for n,s in values.items():
            (f/n).write_bytes(s.encode())
        sums=''.join(f'{digest(p)}  {p.name}\n' for p in f.iterdir() if p.name!='SHA256SUMS')
        (f/'SHA256SUMS').write_bytes(sums.encode())

    def test_unique_attachments(self):
        dest=self.root/'release'
        hashes=assemble(dest,self.folders,{})
        data=read(dest/'release.json')
        self.assertEqual({**data['sha256'],'release.json':digest(dest/'release.json')},hashes)
        self.assertIn('feed-SHA256SUMS',hashes)
        self.assertIn('extensions-SHA256SUMS',hashes)
        self.assertEqual(data['files']['feed']['shared.dat'],'shared.dat')
        self.assertEqual(data['files']['core']['shared.dat'],'shared.dat')
        for k,mapping in data['files'].items():
            for src,name in mapping.items():
                self.assertEqual(digest(self.folders[k]/src),hashes[name])

    def test_two_assets_cannot_silently_replace_each_other(self):
        self.sample('feed',{'shared.dat':'different'})
        with self.assertRaisesRegex(ValueError,'Conflicting'):
            assemble(self.root/'new',self.folders,{})

    def test_restore_renames_only_sealed_assets(self):
        tag='rules-202612151400-123456789abc'
        feed='feeds-'+tag[6:]+'-0123456789abcdef'
        (self.folders['core']/'shared.dat').unlink()
        self.sample('core',{k:k for k in CANONICAL-{'SHA256SUMS'}})
        dest=self.root/'public'
        hashes=assemble(dest,self.folders,{'canonical':tag,'feed':feed})
        data=read(dest/'release.json')
        meta={'tag_name':tag,'draft':False,'prerelease':False,
              'assets':[{'name':k,'digest':'sha256:'+v} for k,v in hashes.items()]}
        requests={p.as_posix():n for p,n,_ in plan(meta,data)}
        self.assertEqual(requests['dist/NOTICES.txt'],'NOTICES.txt')
        self.assertEqual(requests['export/data/NOTICES.txt'],'feed-NOTICES.txt')
        self.assertEqual(requests['export/data/SHA256SUMS'],'feed-SHA256SUMS')
        with self.assertRaises(ValueError):
            plan(dict(meta,assets=meta['assets']+meta['assets'][:1]),data)
        with self.assertRaises(ValueError):
            plan(dict(meta,draft=True),data)
        data['files']['feed']['NOTICES.txt']='NOTICES.txt'
        with self.assertRaises(ValueError):
            plan(meta,data)
        data['files']['feed']={'../NOTICES.txt':'NOTICES.txt'}
        with self.assertRaises(ValueError):
            plan(meta,data)

    def test_directory_is_local_hashed_and_does_not_evaluate_labels(self):
        page=html({'name':'</script><script>alert(1)</script><img src=x>'})
        self.assertNotIn('<img src=x>',page)
        self.assertEqual(page.count('<script>'),1)
        blob=page.split('<script>')[1].split('</script>')[0]
        self.assertIn('sha256-'+b64encode(hashlib.sha256(blob.encode()).digest()).decode(),page)
        dest=self.root/'complete'
        hashes=assemble(dest,self.folders,{},directory=page)
        self.assertEqual(hashes['subscriptions.html'],read(dest/'release.json')['sha256']['subscriptions.html'])
        self.assertEqual(hashes['subscriptions.html'],digest(dest/'subscriptions.html'))
        self.assertRaises(ValueError,html,{'name':'a'*(4*1024**2)})

    def test_reject_changes_after_staging(self):
        dest=self.root/'release'
        hashes=assemble(dest,self.folders,{})
        (dest/'NOTICES.txt').write_bytes(b'drift')
        with self.assertRaisesRegex(ValueError,'drift'):
            release(dest,'rules-202612150000-123456789abc',hashes,lambda:None)

    def test_resume_only_missing_files_from_an_owned_draft(self):
        import json
        tag='rules-202612150000-123456789abc'
        commit='5'*40
        dest=self.root/'release'
        hashes=assemble(dest,self.folders,{})
        assets=[dict(name=n,state='uploaded',digest='sha256:'+v) for n,v in hashes.items()]
        draft=dict(tag_name=tag,author={'login':'github-actions[bot]'},target_commitish=commit,
                   draft=True,prerelease=False,immutable=False,published_at=None,assets=assets[:-1])
        with patch.dict(os.environ,GITHUB_REPOSITORY='test/rules',GITHUB_SHA=commit):
            for mutation in [dict(author={'login':'owner'}),dict(target_commitish='elsewhere'),
                             dict(published_at='2026-12-15'),dict(assets=[{**assets[0],'digest':'bad'}]),
                             dict(assets=[assets[0],assets[0]])]:
                with patch('routing_rules.delivery.publish.gh',
                           return_value=json.dumps([[{**draft,**mutation}]])) as gh:
                    with self.assertRaisesRegex(ValueError,'Draft'):
                        release(dest,tag,hashes,lambda:None)
                    self.assertEqual(gh.call_count,1)
            full={**draft,'assets':assets}
            with patch('routing_rules.delivery.publish.gh',side_effect=[
                    json.dumps([[draft]]),'',json.dumps([[full]]),'',
                    json.dumps([[{**full,'draft':False}]]),tag]) as gh:
                release(dest,tag,hashes,lambda:None)
                self.assertEqual(gh.call_args_list[1].args,
                                 ('release','upload',tag,str(dest/assets[-1]['name'])))

    def test_stale_builder_cannot_advance(self):
        with patch('routing_rules.delivery.promote.remote_ref',return_value='moved'),patch('routing_rules.delivery.promote.latest',return_value='now'):
            with self.assertRaises(RuntimeError):
                guard('old','then','next')
            with self.assertRaises(RuntimeError):
                guard('moved','then','next')

    def test_advance_both_or_neither(self):
        with patch('routing_rules.delivery.promote.run') as invoke,patch('routing_rules.delivery.promote.remote_ref',side_effect=['A','B']):
            with self.assertRaises(ValueError):
                advance({'feeds':'A'})
            invoke.assert_not_called()
            advance({'feeds':'A','extensions':'B'})
            invoke.assert_called_once_with('git','push','--atomic','origin','A:refs/heads/feeds','B:refs/heads/extensions')
