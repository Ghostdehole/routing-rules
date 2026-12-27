"""Replay fixed subscription failures without consulting the network."""
from io import BytesIO
from os import environ
from unittest import TestCase
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from routing_rules.mainland import sources

REPO = sources.REPO
REF = 'extensions-202612252203-665b44bf4f3f-85770a8b49c31cd0'
RAW = f'https://raw.githubusercontent.com/{REPO}/{REF}/index.json'
API = f'https://api.github.com/repos/{REPO}/contents/index.json?ref={REF}'


def err(code, **headers):
    return HTTPError(RAW, code, 'backend failure', headers, None)


def response(data=b'verified', status=200, url=RAW, **headers):
    obj = BytesIO(data)
    obj.status = status
    obj.headers = headers
    obj.geturl = lambda: url
    return obj


@patch.dict(environ, {'GITHUB_API_READ_TOKEN': 'fixture'})
@patch.object(sources.time, 'sleep')
@patch.object(sources, 'build_opener')
class FixedReferenceTests(TestCase):
    def test_overloaded_backend_uses_original_ref_and_raw_bytes(self, opener, sleep):
        client = opener.return_value.open
        client.side_effect = [err(503, **{'Retry-After': '4'}), response(url=API)]
        self.assertEqual(sources.fetch(RAW), b'verified')
        a, b = [call.args[0] for call in client.call_args_list]
        self.assertEqual([a.full_url, b.full_url], [RAW, API])
        self.assertIsNone(a.get_header('Authorization'))
        self.assertEqual(b.get_header('Accept'), 'application/vnd.github.raw+json')
        self.assertEqual(b.get_header('Authorization'), 'Bearer fixture')
        self.assertNotIn('Authorization', b.headers)
        sleep.assert_called_once_with(4)

    def test_pinned_subdirectories_preserve_path_and_ref(self, opener, sleep):
        for name in ('SHA256SUMS', 'coverage.json', 'security/miit/records.json'):
            path = RAW.replace('extensions-', 'feeds-').replace('index.json', name)
            self.assertEqual(sources.pinned_contents_url(path),
                             API.replace('extensions-', 'feeds-').replace('index.json', name))
        for url in (RAW.replace(REF, 'main'), RAW.replace(REF, 'feeds'), RAW + '?ref=main',
                    RAW.replace(REPO, 'third/party'), RAW.replace('index', '../index'),
                    RAW.replace('/index', '//index'), RAW.replace('index', '%2e%2e/index'),
                    RAW.replace('index', 'branch#name'), RAW.replace('https:', 'http:')):
            self.assertIsNone(sources.pinned_contents_url(url))

    def test_short_read_and_timeouts_have_finite_retry(self, opener, sleep):
        client = opener.return_value.open
        client.side_effect = [response(b'short', **{'Content-Length': '15'}),
                              URLError('timeout'), err(502), err(503)]
        with self.assertRaises(HTTPError):
            sources.fetch(RAW)
        self.assertEqual([x.args[0].full_url for x in client.call_args_list], [RAW, API, RAW, API])
        self.assertEqual([x.args[0] for x in sleep.call_args_list], [1, 2, 4])

    def test_mainland_sources_retry_only_reviewed_files_at_the_same_commit(self, opener, sleep):
        client = opener.return_value.open
        revision = 'ab' * 20
        for repo, files in [('misakaio/chnroutes2', ('LICENSE', 'README.md', 'chnroutes.txt')),
                            ('felixonmars/dnsmasq-china-list', ('apple.china.conf', 'google.china.conf',
                                                              'accelerated-domains.china.conf'))]:
            for filename in files:
                url = f'https://raw.githubusercontent.com/{repo}/{revision}/{filename}'
                alt = f'https://api.github.com/repos/{repo}/contents/{filename}?ref={revision}'
                client.reset_mock()
                client.side_effect = [err(503), response(b'signed', url=alt)]
                self.assertEqual(sources.fetch(url), b'signed')
                a,b = [call.args[0] for call in client.call_args_list]
                self.assertEqual([a.full_url,b.full_url],[url,alt])
                self.assertEqual(b.get_header('Accept'), 'application/vnd.github.raw+json')
                self.assertIsNone(a.get_header('Authorization'))
                self.assertNotIn('Authorization', b.headers)
                for changed in (url.replace(revision,'master'),url.replace(revision,revision[:12]),
                                url.replace(filename,'other/'+filename),url+'?bad=1',
                                url.replace(repo,'other/project')):
                    self.assertIsNone(sources.pinned_contents_url(changed))
        client.side_effect = [err(503), response(url=alt.replace(revision,'master'))]
        with self.assertRaisesRegex(ValueError, 'Redirected'):
            sources.fetch(url)

    def test_not_found_denied_partial_and_invalid_size_fail_closed(self, opener, sleep):
        client = opener.return_value.open
        for failure in (err(404), err(403), err(429, **{'Retry-After': '1000'}),
                        response(status=206), response(**{'Content-Range': 'bytes 0-7/48'}),
                        response(**{'Content-Length': '17'}), response(b'x'*17),
                        response(b''), response(**{'Content-Length': 'not-an-int'})):
            client.reset_mock()
            client.side_effect = [failure]
            with self.assertRaises((ValueError, HTTPError)):
                sources.fetch(RAW, 16)
            self.assertEqual(client.call_count, 1)
        sleep.assert_not_called()

    def test_rate_limits_and_other_repositories_stay_on_original_endpoint(self, opener, sleep):
        client = opener.return_value.open
        for url, failure in [(RAW, err(429, **{'Retry-After': '7'})),
                             (RAW.replace(REPO, 'other/repository'), err(503))]:
            client.reset_mock()
            client.side_effect = [failure, response(url=url)]
            self.assertEqual(sources.fetch(url), b'verified')
            self.assertEqual([c.args[0].full_url for c in client.call_args_list], [url, url])
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [7, 1])
