"""Exercise same-revision candidate recovery against the complete school roster."""
from copy import deepcopy
from http.client import IncompleteRead
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError

from routing_rules.education.directory import fetch, refresh_or_retain, write_snapshot
from routing_rules.education.rules import build_universities, read

ROOT = Path(__file__).resolve().parents[2]


class CandidateRecovery(TestCase):
    @patch("routing_rules.education.directory.print")
    @patch("routing_rules.education.directory.refresh", side_effect=TimeoutError())
    def test_pinned_directory_must_reproduce_every_row(self, refresh, notice):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            base = root / "universities"
            base.mkdir()
            for name in ("roster.json", "homepage-leads.json"):
                copyfile(ROOT / "universities" / name, base / name)
            with self.assertRaises(TimeoutError):
                refresh_or_retain(root)
            build_universities(ROOT, root)
            previous = root / "previous-universities.json"
            report = read(root / "universities-coverage.json")
            old = {"homepage_directory": report["homepage_directory"], "schools": [
                {k: row[k] for k in ("name", "code", "homepage_leads") if k in row}
                for row in report["schools"]]}
            write_snapshot(previous, old)
            self.assertEqual(refresh_or_retain(root), read(base / "homepage-leads.json"))
            notice.assert_called_once()
            for change in ("sha256", "identifier", "name", "hosts", "removal"):
                candidate = deepcopy(old)
                school = next(s for s in candidate["schools"] if s.get("homepage_leads"))
                if change == "sha256":
                    candidate["homepage_directory"]["sha256"] = "a" * 64
                elif change == "identifier":
                    school["code"] = "0000000000"
                elif change == "name":
                    school["name"] += "新校名"
                elif change == "hosts":
                    school["homepage_leads"] = ["example.org"]
                else:
                    candidate["schools"].pop()
                write_snapshot(previous, candidate)
                with self.subTest(change=change), self.assertRaises(ValueError):
                    refresh_or_retain(root)
            write_snapshot(previous, old)
            for error in (ValueError("wrong license"), HTTPError("", 404, "", {}, None)):
                refresh.side_effect = error
                with self.assertRaises(type(error)):
                    refresh_or_retain(root)

    @patch("routing_rules.education.directory.time.sleep")
    @patch("routing_rules.education.directory.urlopen")
    def test_truncated_download_retries_and_stops_at_limits(self, request, pause):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = b"complete"
        request.side_effect = [IncompleteRead(b"x"), TimeoutError(), response]
        self.assertEqual(fetch("https://example.org/", 100), b"complete")
        self.assertEqual(pause.call_count, 2)
        request.side_effect = [HTTPError("", 429, "", {}, None)]
        with self.assertRaises(HTTPError):
            fetch("https://example.org/", 100)
        self.assertEqual(pause.call_count, 2)
