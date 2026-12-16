"""Verify the original API request is the only one that receives a credential."""
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler
from routing_rules.core.sources import retry_seconds, source_request

class RequestTests(unittest.TestCase):
    @patch.dict('os.environ', {'GITHUB_API_READ_TOKEN':'test-token'})
    def test_original_origin_only(self):
        req=source_request('https://api.github.com/repos/org/repo/commits/main')
        self.assertEqual(req.get_header('Authorization'), 'Bearer test-token')
        self.assertNotIn('Authorization', req.headers)
        for url in ['http://api.github.com/', 'https://raw.githubusercontent.com/o/r/main/x',
                    'https://github.com/o/r', 'https://api.github.com.evil.invalid/',
                    'https://api.github.com@external.invalid/', 'https://api.github.com:7777/',
                    'https://assets.example.org/blob', 'https://api.github.com/moved']:
            with self.subTest(url=url):
                redirect=HTTPRedirectHandler().redirect_request(req,None,302,'Found',{},url)
                self.assertIsNone(redirect.get_header('Authorization'))
                if not url.endswith('/moved'):
                    self.assertIsNone(source_request(url).get_header('Authorization'))

    @patch.dict('os.environ', {'GITHUB_API_READ_TOKEN':''})
    def test_anonymous_local_use(self):
        self.assertIsNone(source_request('https://api.github.com/meta').get_header('Authorization'))

    @patch('routing_rules.core.sources.time.time',return_value=100)
    def test_retry(self,_):
        def delay(code,headers):
            return retry_seconds(HTTPError('https://api.github.com/',code,'HTTP error',headers,None),0)
        self.assertIsNone(delay(403,{}))
        self.assertEqual(delay(429,{'Retry-After':'8'}),8)
        self.assertEqual(delay(403,{'X-RateLimit-Remaining':'0','X-RateLimit-Reset':'142'}),43)
        self.assertIsNone(delay(404,{}))
        self.assertEqual(delay(503,{}),1)

if __name__=='__main__': unittest.main()
