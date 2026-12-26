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


def response(body, size=None):
    stream = BytesIO(body)
    stream.headers = {'Content-Length': str(len(body) if size is None else size)}
    return stream


def busy(code=503, **headers):
    return HTTPError(URL, code, 'Backend.max_conn reached', headers, None)


class ExtensionTransportTests(TestCase):
    def setUp(self):
        self.sleep = self.enterContext(patch.object(inputs.time, 'sleep'))
        self.open = self.enterContext(patch.object(inputs, 'urlopen'))

    @patch.dict('os.environ', {'GITHUB_API_READ_TOKEN': 'fixture-only'})
    def test_overloaded_raw_switches_to_exact_file_and_commit(self):
        self.open.side_effect = [busy(), response(b'payload')]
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
        self.open.side_effect = [response(b'p', 7), busy(429, **{'Retry-After':'6'}),
                                 ConnectionResetError(), response(b'payload')]
        self.assertEqual(inputs.fetch(URL), b'payload')
        self.assertEqual([c.args[0].full_url for c in self.open.call_args_list], [URL,API,URL,URL])
        self.assertEqual([c.args[0] for c in self.sleep.call_args_list], [1,6,4])

    def test_exhaustion_reports_the_missing_file(self):
        self.open.side_effect = [busy() for _ in range(4)]
        with self.assertRaises(HTTPError) as failed:
            inputs.fetch(URL)
        self.assertEqual(self.open.call_count, 4)
        self.assertIn(URL, str(failed.exception.__notes__))

    def test_missing_or_excessive_wait_stops_immediately(self):
        self.open.side_effect = [busy(404), busy(503, **{'Retry-After':'999'})]
        for _ in range(2):
            with self.assertRaises(HTTPError):
                inputs.fetch(URL)
        self.assertEqual(self.open.call_count, 2)
        self.sleep.assert_not_called()

    def test_excessive_wrong_or_empty_body_never_retries(self):
        self.open.side_effect = [response(b'p', inputs.LIMIT+1), response(b'payload', 1), response(b'')]
        for _ in range(3):
            with self.assertRaises(ValueError):
                inputs.fetch(URL)
        self.assertEqual(self.open.call_count, 3)
        self.sleep.assert_not_called()

    def test_wrong_license_from_alternate_is_not_cached_or_published(self):
        self.open.side_effect = [busy(), response(b'other license')]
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
        self.open.side_effect = [busy(), response(b'{}')]
        self.assertEqual(inputs.fetch(url), b'{}')
        self.assertEqual([c.args[0].full_url for c in self.open.call_args_list], [url,url])
