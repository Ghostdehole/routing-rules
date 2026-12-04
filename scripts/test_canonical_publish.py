import hashlib
import io
import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from canonical_latest import latest
from feeds import CANONICAL


class Latest(unittest.TestCase):
    def test_selected_baseline_beyond_first_page(self):
        tag = "rules-202612031234-1234567890ab"
        def gh(request, **kwargs):
            self.assertEqual(request.full_url, "https://api.github.com/repos/test/rules/releases/latest")
            return io.BytesIO(json.dumps({"tag_name": tag, "draft": False, "prerelease": False}).encode())
        with patch("canonical_latest.urlopen", side_effect=gh):
            self.assertEqual(latest("test/rules"), tag)

    def test_missing_baseline_requires_positive_repository_identity(self):
        not_found = HTTPError("url", 404, "missing", {}, None)
        with patch("canonical_latest.urlopen", side_effect=[not_found, io.BytesIO(b'{"full_name":"Test/Rules"}')]):
            self.assertEqual(latest("test/rules", allow_empty=True), "")
        with patch("canonical_latest.urlopen", side_effect=not_found):
            with self.assertRaises(HTTPError):
                latest("test/rules", allow_empty=True)
        forbidden = HTTPError("url", 403, "forbidden", {}, None)
        with patch("canonical_latest.urlopen", side_effect=forbidden):
            with self.assertRaises(HTTPError):
                latest("test/rules", allow_empty=True)

    def test_reselect_verified_archive_and_reject_corrupted_archive(self):
        script = Path(__file__).with_name("publish.py")
        def sha(data):
            return hashlib.sha256(data).hexdigest()
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            records = {}
            for name in CANONICAL - {"SHA256SUMS"}:
                raw = b'{"upstream_geosite":"202612031234"}' if name == "manifest.json" else name.encode()
                (root / name).write_bytes(raw)
                records[name] = sha(raw)
            checks = "".join(f"{records[n]}  {n}\n" for n in sorted(records)).encode()
            records["SHA256SUMS"] = sha(checks)
            (root / "SHA256SUMS").write_bytes(checks)
            tag = "rules-202612031234-" + sha(checks)[:12]
            other = "rules-202612041234-1234567890ab"
            pointer, edits = other, []
            remote = [{"name": n, "digest": "sha256:" + s} for n, s in records.items()]
            def gh(call, **kwargs):
                nonlocal pointer
                args = call[1:]
                if args[:2] == ["api", "--paginate"]:
                    return json.dumps([[{"tag_name": tag, "draft": False, "prerelease": False, "assets": remote}]])
                if args[:2] == ["api", "repos/test/rules/releases/latest"]:
                    return pointer
                self.assertEqual(args, ["release", "edit", tag, "--latest"])
                pointer = tag
                edits.append(tag)
                return ""
            with patch("sources.DIST", root), patch("os.environ", {"GITHUB_REPOSITORY":"test/rules"}), \
                    patch("subprocess.check_output", side_effect=gh):
                for _ in range(2):
                    with self.assertRaises(SystemExit) as result:
                        runpy.run_path(str(script))
                    self.assertEqual(result.exception.code, 0)
                self.assertEqual(edits, [tag])
                pointer = other
                remote[0]["digest"] = "sha256:" + "0" * 64
                with self.assertRaisesRegex(ValueError, "Published tag conflict"):
                    runpy.run_path(str(script))
                self.assertEqual(pointer, other)
