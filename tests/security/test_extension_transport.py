"""Offline transport failures for the extension licensing and rule inputs."""
from io import BytesIO
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler

from routing_rules.extensions import inputs


REV = 'a' * 40
ROOT = 'https://raw.githubusercontent.com/v2fly/domain-list-community/'
URL = ROOT + REV + '/data/category-games-!cn'
API = 'https://api.github.com/repos/v2fly/domain-list-community/contents/data/category-games-%21cn?ref=' + REV


def response(body, size=None, *, url=URL, status=200):
    stream = BytesIO(body)
    stream.status = status
    stream.geturl = lambda: url
    stream.headers = {'Content-Length': str(len(body) if size is None else size)}
    return stream


def busy(code=503, *, url=URL, **headers):
    return HTTPError(url, code, 'Backend.max_conn reached', headers, None)


class ExtensionTransportTests(TestCase):
    def setUp(self):
        self.sleep = self.enterContext(patch.object(inputs.time, 'sleep'))
        self.open = self.enterContext(patch.object(inputs, 'urlopen'))

    @patch.dict('os.environ', {'GITHUB_API_READ_TOKEN': 'fixture-only'})
    def test_overloaded_raw_switches_to_exact_file_and_commit(self):
        self.open.side_effect = [busy(), response(b'payload', url=API)]
        self.assertEqual(inputs.fetch(URL), b'payload')
        raw, api = [call.args[0] for call in self.open.call_args_list]
        self.assertEqual([raw.full_url, api.full_url], [URL, API])
        self.assertIsNone(raw.get_header('Authorization'))
        self.assertEqual(api.get_header('Authorization'), 'Bearer fixture-only')
        self.assertEqual(api.get_header('Accept'), 'application/vnd.github.raw+json')
        moved = HTTPRedirectHandler().redirect_request(api, None, 302, 'Found', {}, URL)
        self.assertIsNone(moved.get_header('Authorization'))
        self.sleep.assert_called_once_with(1)

    def test_every_reviewed_path_but_no_mutable_ref_or_unreviewed_repo(self):
        tasks = list(inputs.check_files()) + [(k,n) for k in inputs.ORIGINS for n in ('LICENSE','README.md')]
        for key, name in tasks:
            url = f'https://raw.githubusercontent.com/{inputs.ORIGINS[key]}/{REV}/{name}'
            self.assertTrue(inputs.pinned_contents(url).endswith('?ref='+REV), name)
        for url in (URL.replace(REV, 'main'), URL.replace(REV, REV[:12]),
                    URL.replace('v2fly/', 'other/'), URL.replace('.com/', '.com.example/'),
                    URL+'?ref=main', URL+'#file', ROOT+REV+'/../x', ROOT+REV+'//x', API):
            self.assertIsNone(inputs.pinned_contents(url), url)

    def test_short_read_and_rate_limit_share_retry_budget(self):
        self.open.side_effect = [response(b'p', 7), busy(429, url=API, **{'Retry-After':'6'}),
                                 ConnectionResetError(), response(b'payload')]
        self.assertEqual(inputs.fetch(URL), b'payload')
        self.assertEqual([c.args[0].full_url for c in self.open.call_args_list], [URL,API,API,URL])
        self.assertEqual([c.args[0] for c in self.sleep.call_args_list], [1,6,4])

    def test_rate_limits_do_not_switch_endpoints_or_consume_the_alternate(self):
        for code in (403, 429):
            with self.subTest(code=code):
                self.open.reset_mock()
                self.sleep.reset_mock()
                headers = {'Retry-After':'6'}
                self.open.side_effect = [busy(code, **headers), busy(), busy(code, url=API, **headers),
                                         response(b'payload', url=API)]
                self.assertEqual(inputs.fetch(URL), b'payload')
                self.assertEqual([c.args[0].full_url for c in self.open.call_args_list], [URL,URL,API,API])
                self.assertEqual([c.args[0] for c in self.sleep.call_args_list], [6,2,6])

    def test_rejects_partial_or_redirected_responses_on_both_endpoints(self):
        for endpoint in (URL, API):
            partial = response(b'p', url=endpoint)
            partial.headers['Content-Range'] = 'bytes 0-0/7'
            for stream in (partial, response(b'p', url=endpoint, status=206),
                           response(b'p', url=endpoint.replace('https:', 'http:')),
                           response(b'p', url=endpoint.replace(REV, 'main'))):
                with self.subTest(endpoint=endpoint, stream=stream):
                    self.open.reset_mock()
                    self.sleep.reset_mock()
                    self.open.side_effect = [busy(), stream] if endpoint == API else [stream]
                    with self.assertRaises(ValueError):
                        inputs.fetch(URL)
                    self.assertEqual(self.open.call_count, 2 if endpoint == API else 1)
                    self.assertEqual(self.sleep.call_count, 1 if endpoint == API else 0)

    def test_rejects_non_https_or_lookalike_sources_before_request(self):
        for url in (URL.replace('https:', 'http:'), API.replace('.com/', '.com.example/')):
            with self.assertRaises(ValueError):
                inputs.fetch(url)
        self.open.assert_not_called()

    def test_exhaustion_reports_the_missing_file(self):
        self.open.side_effect = [busy(), busy(url=API), busy(), busy()]
        with self.assertRaises(HTTPError) as failed:
            inputs.fetch(URL)
        self.assertEqual([c.args[0].full_url for c in self.open.call_args_list], [URL,API,URL,URL])
        self.assertIn(URL, str(failed.exception.__notes__))

    def test_missing_or_excessive_wait_stops_immediately(self):
        self.open.side_effect = [busy(404), busy(403), busy(503, **{'Retry-After':'999'})]
        for _ in range(3):
            with self.assertRaises(HTTPError):
                inputs.fetch(URL)
        self.assertEqual(self.open.call_count, 3)
        self.sleep.assert_not_called()

    def test_excessive_wrong_or_empty_body_never_retries(self):
        self.open.side_effect = [response(b'p', inputs.LIMIT+1), response(b'payload', 1), response(b'')]
        for _ in range(3):
            with self.assertRaises(ValueError):
                inputs.fetch(URL)
        self.assertEqual(self.open.call_count, 3)
        self.sleep.assert_not_called()

    @patch.object(inputs, 'LIMIT', 3)
    def test_extension_limit_without_content_length(self):
        for body in (b'abc', b'abcd'):
            stream = response(body)
            stream.headers.clear()
            self.open.return_value = stream
            if len(body) == inputs.LIMIT:
                self.assertEqual(inputs.fetch(URL), body)
            else:
                with self.assertRaises(ValueError):
                    inputs.fetch(URL)
        self.sleep.assert_not_called()

    def test_wrong_license_from_alternate_is_not_cached_or_published(self):
        source = next(iter(inputs.SOURCES.values()))
        url = f"https://raw.githubusercontent.com/{source['repo']}/{source['reviewed_commit']}/LICENSE"
        self.open.side_effect = [busy(url=url), response(b'other license', url=inputs.pinned_contents(url))]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaisesRegex(ValueError, 'License review required'):
                inputs.acquire(root/'cache', root/'out')
            self.assertFalse(list(root.rglob('*')))
            with self.assertRaisesRegex(ValueError, 'Missing local source'):
                inputs.acquire(root/'cache', root/'out', offline=True)
        self.assertEqual(self.open.call_count, 2)

    def test_revision_lookup_never_becomes_a_contents_request(self):
        url = 'https://api.github.com/repos/v2fly/domain-list-community/commits/master'
        self.open.side_effect = [busy(url=url), response(b'{}', url=url)]
        self.assertEqual(inputs.fetch(url), b'{}')
        self.assertEqual([c.args[0].full_url for c in self.open.call_args_list], [url,url])
