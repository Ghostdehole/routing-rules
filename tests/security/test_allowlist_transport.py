"""Offline checks for immutable GitHub allowlist evidence downloads."""
from http.client import IncompleteRead
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler

from routing_rules.security.allowlists import inputs


def response(url, body=b'payload', status=200, **headers):
    stream=BytesIO(body)
    stream.status=status
    stream.geturl=lambda: url
    stream.headers=headers
    return stream


def failure(url, code=503, **headers):
    return HTTPError(url,code,'upstream error',headers,None)


class AllowlistTransportTests(TestCase):
    def setUp(self):
        self.open=self.enterContext(patch.object(inputs,'urlopen'))
        self.sleep=self.enterContext(patch.object(inputs.time,'sleep'))
        self.registry=inputs.sources()
        self.source=next(s for s in self.registry if s['host']=='github' and s['mode']=='daily')
        self.rev='a'*40
        self.path=self.source['files'][0]['path']
        self.raw=inputs.address(self.source,self.rev,self.path)
        self.api=inputs.api(self.source)+'contents/'+self.path+'?ref='+self.rev

    @patch.dict('os.environ',{'GITHUB_API_READ_TOKEN':'fixture-token'})
    def test_503_reads_only_same_commit_and_file_without_forwarding_token(self):
        self.open.side_effect=[failure(self.raw),response(self.api)]
        self.assertEqual(inputs.fetch(self.raw),b'payload')
        raw,api=[c.args[0] for c in self.open.call_args_list]
        self.assertEqual([raw.full_url,api.full_url],[self.raw,self.api])
        self.assertIsNone(raw.get_header('Authorization'))
        self.assertEqual(api.get_header('Authorization'),'Bearer fixture-token')
        self.assertEqual(api.get_header('Accept'),'application/vnd.github.raw+json')
        moved=HTTPRedirectHandler().redirect_request(api,None,302,'Found',{},self.raw)
        self.assertIsNone(moved.get_header('Authorization'))
        self.sleep.assert_called_once_with(1)

    def test_no_alternate_for_unregistered_files_repositories_or_mutable_refs(self):
        frozen=next(s for s in self.registry if s['mode']=='archive')
        gitlab=next(s for s in self.registry if s['host']=='gitlab')
        for url in [inputs.api(self.source)+'commits/HEAD',self.raw.replace(self.rev,'main'),
                    self.raw.replace(self.rev,self.rev[:12]),self.raw+'?ref=main',
                    self.raw.replace(self.source['project'],'unknown/project'),
                    inputs.address(self.source,self.rev,'not-reviewed.txt'),
                    inputs.address(frozen,self.rev,frozen['license_path']),
                    inputs.address(gitlab,self.rev,gitlab['license_path'])]:
            with self.subTest(url=url):
                self.open.reset_mock()
                self.open.side_effect=failure(url)
                with self.assertRaises(HTTPError):
                    inputs.fetch(url)
                self.open.assert_called_once()
        self.sleep.assert_not_called()

    def test_untrusted_origins_never_receive_a_request(self):
        for url in [self.raw.replace('https:','http:'),self.raw.replace('.com/','.com.invalid/'),
                    self.api.replace('api.github.com','api.github.com@other.invalid')]:
            with self.assertRaises(ValueError):
                inputs.fetch(url)
        self.open.assert_not_called()

    def test_each_daily_github_file_and_license_has_an_exact_alternate(self):
        for s in self.registry:
            if s['host']!='github' or s['mode']!='daily':
                continue
            for path in [s['license_path'],*(f['path'] for f in s['files'])]:
                raw=inputs.address(s,s['reviewed'],path)
                api=inputs.api(s)+'contents/'+path+'?ref='+s['reviewed']
                self.open.side_effect=[failure(raw),response(api)]
                self.assertEqual(inputs.fetch(raw),b'payload',raw)

    def test_short_read_retries_once_and_never_returns_partial_bytes(self):
        short={'Content-Length':'9'}
        self.open.side_effect=[response(self.raw,**short),response(self.api),
                               failure(self.raw),response(self.api,**short)]
        self.assertEqual(inputs.fetch(self.raw),b'payload')
        with self.assertRaises(IncompleteRead):
            inputs.fetch(self.raw)
        self.assertEqual(self.open.call_count,4)

    def test_redirect_status_range_and_size_checks_apply_to_both_transports(self):
        with patch.object(inputs,'MAXIMUM',7):
            self.open.side_effect=[response(self.raw,**{'Content-Length':'7'})]
            self.assertEqual(inputs.fetch(self.raw),b'payload')
            for url in (self.raw,self.api):
                for bad in [response(url+'-moved'),response(url,status=206),
                            response(url,**{'Content-Range':'bytes 0-6/10'}),
                            response(url,**{'Content-Length':'8'}),
                            response(url,**{'Content-Length':'6'}),
                            response(url,b''),response(url,b'oversize')]:
                    self.open.side_effect=([failure(self.raw)] if url==self.api else [])+[bad]
                    with self.assertRaises(ValueError):
                        inputs.fetch(self.raw)

    def test_refusals_limits_and_excessive_wait_do_not_switch_endpoints(self):
        for code in (403,404,429,503):
            self.open.side_effect=failure(self.raw,code,**{'Retry-After':'99' if code==503 else '2'})
            with self.assertRaises(HTTPError):
                inputs.fetch(self.raw)
        self.sleep.assert_not_called()
        self.open.side_effect=[failure(self.raw,**{'Retry-After':'3'}),failure(self.api,429)]
        with self.assertRaises(HTTPError):
            inputs.fetch(self.raw)
        self.sleep.assert_called_once_with(3)
        self.assertEqual(self.open.call_count,6)

    def test_unapproved_license_and_wrong_pinned_bytes_never_enter_cache(self):
        s=self.source
        head=inputs.api(s)+'commits/HEAD'
        with TemporaryDirectory() as tmp:
            cache=Path(tmp)
            for live,rev,status in [(True,self.rev,'license-review'),(False,s['reviewed'],'unavailable')]:
                raw=inputs.address(s,rev,s['license_path'])
                api=inputs.api(s)+'contents/'+s['license_path']+'?ref='+rev
                lookup=[response(head,json.dumps({'sha':rev}).encode())] if live else []
                self.open.side_effect=lookup+[failure(raw),response(api,b'changed license')]
                record=inputs.collect_one(s,cache,live=live,offline=False)
                self.assertEqual((record['status'],record['files']),(status,[]))
                self.assertFalse(list(cache.iterdir()))

    def test_reviewed_bytes_still_require_their_digest_and_replay_offline(self):
        body=b'news.qq.com\n'
        item={'path':self.path,'syntax':'host','sha256':inputs.sha(body),'bytes':len(body),'names':1}
        s={**self.source,'reviewed':self.rev,'files':[item]}
        license_url=inputs.address(s,self.rev,s['license_path'])
        license_data=(inputs.ROOT/s['notice']).read_bytes()
        with TemporaryDirectory() as tmp:
            cache=Path(tmp)
            self.open.side_effect=[response(license_url,license_data),failure(self.raw),
                                   response(self.api,b'shop.qq.com\n'),failure(self.raw),response(self.api,body)]
            self.assertEqual(inputs.collect_one(s,cache,live=False,offline=False)['status'],'unavailable')
            self.assertFalse((cache/item['sha256']).exists())
            report=inputs.collect_one(s,cache,live=False,offline=False)
            self.assertEqual(report['status'],'reviewed')
            self.assertEqual((cache/item['sha256']).read_bytes(),body)
            self.assertEqual(inputs.collect_one(s,cache,live=False,offline=True),report)
            self.assertEqual(self.open.call_count,5)
