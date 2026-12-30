"""Offline release pin tests. No API credentials, public requests or Git worktrees."""

from copy import deepcopy
from email.message import Message
import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import call, patch

if __package__:
    from . import release_pin as pin
else:
    import release_pin as pin


TAG = "rules-202601010010-123456abcdef"
COMMIT = "a" * 40
EXT = "extensions-" + TAG[6:] + "-" + "b" * 16
ORIGIN = "https://github.com/Ghostdehole/routing-rules/releases/"
URL = ORIGIN + "download/" + TAG + "/release.json"
CDN = "https://release-assets.githubusercontent.com/github-production-release-asset/123/file?sig=123"


class Response:
    def __init__(self, status, data=b"", *, redirect=None, length=None):
        self.status = status
        self.data = data
        self.headers = Message()
        if redirect is not None:
            self.headers["Location"] = redirect
        if length is not None:
            self.headers["Content-Length"] = str(length)

    def getheader(self, key):
        return self.headers.get(key)

    def read(self, limit):
        self.limit = limit
        return self.data[:limit]


class ReleasePinTest(unittest.TestCase):
    def setUp(self):
        directory = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.api = directory / "api.json"
        self.out = directory / "new"
        self.connect = self.enterContext(patch.object(pin, "HTTPSConnection"))
        self.conn = self.connect.return_value
        self.sleep = self.enterContext(patch.object(pin.time, "sleep"))
        self.doc = {
            "schema": 1,
            "refs": {"canonical": TAG, "commit": COMMIT, "extensions": EXT,
                     "feed": "feeds-" + TAG[6:] + "-" + "c" * 16,
                     "extensions_index_sha256": "d" * 64, "feed_index_sha256": "e" * 64},
            "files": {"extensions": {"index.json": "extensions-index.json"}},
            "sha256": {"extensions-index.json": "d" * 64, "SHA256SUMS": TAG[-12:] + "f" * 52},
        }
        self.meta = {
            "draft": False, "prerelease": False, "tag_name": TAG, "target_commitish": COMMIT,
            "html_url": ORIGIN + "tag/" + TAG, "published_at": "2026-01-01T01:30:45Z",
            "assets": [{"name": "release.json", "state": "uploaded", "browser_download_url": URL},
                       *({"name": key, "digest": "sha256:" + value, "state": "uploaded"}
                         for key, value in self.doc["sha256"].items())],
        }
        self.seal()

    def seal(self, raw=None):
        self.raw = raw if raw is not None else (json.dumps(self.doc, indent=2) + "\n").encode()
        self.digest = hashlib.sha256(self.raw).hexdigest()
        self.meta["assets"][0].update(size=len(self.raw), digest="sha256:" + self.digest)
        self.save(self.meta)

    def save(self, meta):
        self.api.write_bytes(json.dumps(meta).encode())

    def run_pin(self, *responses, commit=None):
        self.conn.getresponse.side_effect = responses
        pin.pin(self.api, self.out, commit)

    def reject(self, *responses, commit=None):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            self.run_pin(*responses, commit=commit)
        self.assertFalse(self.out.exists())

    def test_byte_exact_receipt_and_output_pins(self):
        response = Response(200, self.raw, length=len(self.raw))
        self.run_pin(response, commit=COMMIT)
        self.assertEqual(response.limit, len(self.raw) + 1)
        self.assertEqual({item.name: item.read_bytes() for item in self.out.iterdir()}, {
            "release.json": self.raw, "pin.txt": self.digest.encode(),
            "extensions.txt": EXT.encode(), "canonical.txt": TAG.encode()})
        with self.assertRaises(FileExistsError):
            self.run_pin()
        self.assertEqual(self.connect.call_count, 1)
        self.assertEqual((self.out / "release.json").read_bytes(), self.raw)

    def test_redirects_only_get_public_headers(self):
        with patch.dict(os.environ, GH_TOKEN="private-test-token", GITHUB_TOKEN="other-secret"):
            self.run_pin(Response(302, redirect=CDN),
                         Response(307, redirect="https://objects.githubusercontent.com/download"),
                         Response(200, self.raw))
        self.assertEqual(self.connect.call_args_list, [
            call("github.com", timeout=20), call("release-assets.githubusercontent.com", timeout=20),
            call("objects.githubusercontent.com", timeout=20)])
        self.assertEqual(self.conn.close.call_count, 3)
        self.assertEqual([c.args[1] for c in self.conn.request.call_args_list], [
            URL.removeprefix("https://github.com"), "/github-production-release-asset/123/file?sig=123", "/download"])
        for req in self.conn.request.call_args_list:
            self.assertEqual(req.args[0], "GET")
            self.assertEqual(req.kwargs["headers"], {"User-Agent": "routing-rules-xray"})

    def test_reject_redirect_before_connecting(self):
        bad = ["http://objects.githubusercontent.com/download", "https://github.com/other",
               "https://objects.githubusercontent.com.evil.test/file", "https://user@objects.githubusercontent.com/file",
               "https://objects.githubusercontent.com:444/x", "https://objects.githubusercontent.com//file",
               "https://objects.githubusercontent.com/file#fragment", "//objects.githubusercontent.com/file",
               "https://raw.githubusercontent.com/file", "https://evil.test/\\@objects.githubusercontent.com/file"]
        for link in bad:
            with self.subTest(link=link):
                self.connect.reset_mock()
                self.reject(Response(302, redirect=link))
                self.connect.assert_called_once_with("github.com", timeout=20)
        ambiguous = Response(302, redirect=CDN)
        ambiguous.headers["Location"] = CDN
        self.reject(ambiguous)
        self.reject(*[Response(301, redirect=CDN) for _ in range(4)])
        self.sleep.assert_not_called()

    def test_retry_truncated_response_and_timeout(self):
        self.run_pin(TimeoutError(), Response(200, self.raw[:-1]), Response(200, self.raw))
        self.assertEqual(self.sleep.call_args_list, [call(1), call(2)])
        self.assertEqual(self.conn.close.call_count, 3)

    def test_stop_after_three_failures(self):
        self.reject(Response(503), Response(429), Response(502))
        self.assertEqual(self.conn.close.call_count, 3)
        self.assertEqual(self.sleep.call_args_list, [call(1), call(2)])

    def test_reject_bad_response_without_fallback(self):
        for response in (Response(404), Response(200, self.raw + b" "),
                         Response(200, self.raw, length=900000), Response(200, b"x" * len(self.raw))):
            self.reject(response)
        self.sleep.assert_not_called()

    def test_write_failure_publishes_nothing(self):
        with patch.object(Path, "write_bytes", side_effect=[len(self.raw), OSError("disk full")]):
            with self.assertRaises(OSError):
                self.run_pin(Response(200, self.raw))
        self.assertEqual(list(self.api.parent.iterdir()), [self.api])

    def test_duplicate_and_invalid_api_json_skip_network(self):
        for data in (b'{"tag_name":"a","tag_name":"b"}', b'{"id":NaN}', b'[1]', b'{"unfinished":'):
            self.api.write_bytes(data)
            self.reject()
        self.connect.assert_not_called()

    def test_metadata_fails_before_network(self):
        self.reject(commit="0" * 40)
        for field, wrong in (("draft", True), ("prerelease", True), ("target_commitish", "main"),
                             ("tag_name", "rules-latest"), ("html_url", "https://github.com/other"),
                             ("published_at", "9999-01-01T00:00:00Z"), ("assets", []),
                             ("assets", self.meta["assets"] * 2)):
            with self.subTest(field=field):
                self.save(dict(self.meta, **{field: wrong}))
                self.reject()
        for field, wrong in (("digest", "sha256:" + "A" * 64), ("state", "new"), ("size", 0),
                             ("size", True), ("size", pin.RECEIPT_LIMIT + 1),
                             ("browser_download_url", URL.replace("github.com", "github.com.evil.test")),
                             ("browser_download_url", URL + "?x=1")):
            with self.subTest(field=field):
                meta = deepcopy(self.meta)
                meta["assets"][0][field] = wrong
                self.save(meta)
                self.reject()
        self.api.write_bytes(b" " * (pin.API_LIMIT + 1))
        self.reject()
        self.connect.assert_not_called()

    def test_reject_signed_but_mixed_release(self):
        refs = self.doc["refs"].copy()
        for key, other in (("commit", "0" * 40), ("canonical", TAG + "-wrong"),
                           ("feed", "feeds"), ("extensions", "extensions"),
                           ("extensions", EXT.replace("123456", "654321")), ("extensions", EXT + "\n"),
                           ("feed_index_sha256", "123"), ("extensions_index_sha256", "0" * 64)):
            with self.subTest(key=key):
                self.doc["refs"] = dict(refs, **{key: other})
                self.seal()
                self.reject(Response(200, self.raw))
        self.doc["refs"] = refs
        self.seal(b'{"schema":1,' + self.raw[1:])
        self.reject(Response(200, self.raw))
        self.seal()
        self.meta["assets"][1]["digest"] = "sha256:" + "1" * 64
        self.save(self.meta)
        self.reject(Response(200, self.raw))


if __name__ == "__main__":
    unittest.main()
