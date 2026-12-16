import io
import json
import unittest
from contextlib import redirect_stdout
from datetime import date
from unittest.mock import patch
from urllib.error import URLError

import routing_rules.education.public_directories as directory

class PublicDirectoryTests(unittest.TestCase):
    def setUp(self):
        data = directory.ROOT / "universities"
        self.seed = json.loads((data / "public-directories.json").read_text(encoding="utf-8"))
        self.roster = json.loads((data / "roster.json").read_text(encoding="utf-8"))
        self.today = date.fromisoformat("2026-12-13")
        self.pages = {}
        for kind, snapshot in self.seed.items():
            suffix = "图书馆" if kind == "library" else ""
            links = [f'<a href="https://{host}"><span>{name}</span>{suffix}</a>'
                     for name, host in snapshot["entries"].items()]
            page = "<h1>" + directory.SECTIONS[kind] + "</h1>" + "".join(links)
            if kind == "library":
                page += '<div>国外在线图书馆</div><a href="https://lib.other.edu.cn">清华大学图书馆</a>'
            self.pages[snapshot["source"]] = page.encode()

    def test_refreshes_domestic_public_records(self):
        result = directory.refresh(self.seed, self.seed, self.roster, self.today, self.pages.__getitem__)
        for kind in self.seed:
            self.assertEqual(result[kind]["entries"], self.seed[kind]["entries"])
            self.assertEqual(result[kind]["checked"], self.today.isoformat())

    def test_library_migrates_from_previous_release_without_fetching_old_url(self):
        old = {**self.seed["library"], "source": directory.LEGACY_LIBRARY, "checked": "2026-12-10"}
        previous = {**self.seed, "library": old}
        requests = []

        def get(url):
            requests.append(url)
            return self.pages[url]

        result = directory.refresh(self.seed, previous, self.roster, self.today, get)
        self.assertCountEqual(requests, directory.SOURCES.values())
        self.assertEqual(result["library"], {**self.seed["library"], "checked": self.today.isoformat()})
        self.assertEqual(old["source"], directory.LEGACY_LIBRARY)
        with self.assertRaisesRegex(ValueError, "provenance"):
            directory.refresh(previous, result, self.roster, self.today, get)

    def test_library_migration_keeps_old_provenance_on_outage_then_retries(self):
        old = {**self.seed["library"], "source": directory.LEGACY_LIBRARY, "checked": "2026-12-10"}
        previous = {**self.seed, "library": old}

        def outage(url):
            if url == directory.SOURCES["library"]:
                raise URLError("publisher unavailable")
            return self.pages[url]

        with redirect_stdout(io.StringIO()):
            fallback = directory.refresh(self.seed, previous, self.roster, self.today, outage)
        self.assertEqual(fallback["library"], old)
        retried = directory.refresh(self.seed, fallback, self.roster, self.today, self.pages.__getitem__)
        self.assertEqual(retried["library"], {**self.seed["library"], "checked": self.today.isoformat()})

    def test_library_rejects_unreviewed_sources_before_network_access(self):
        with patch.object(directory, "open_publisher") as opened:
            for url in (directory.LEGACY_LIBRARY, "https://192.168.1.1/", "http://www.lib.pku.edu.cn/",
                        "https://www.lib.pku.edu.cn/unreviewed"):
                with self.subTest(url=url), self.assertRaises(ValueError):
                    directory.fetch(url)
                invalid = {**self.seed, "library": {**self.seed["library"], "source": url}}
                with self.subTest(seed=url), self.assertRaisesRegex(ValueError, "provenance"):
                    directory.refresh(invalid, invalid, self.roster, self.today)
                if url != directory.LEGACY_LIBRARY:
                    with self.subTest(previous=url), self.assertRaisesRegex(ValueError, "provenance"):
                        directory.refresh(self.seed, invalid, self.roster, self.today)
            opened.assert_not_called()

    def test_waf_and_outage_preserve_previous_success(self):
        previous = {k: {**v, "checked": "2026-12-11"} for k, v in self.seed.items()}
        def unavailable(url):
            if url == previous["official"]["source"]:
                raise TimeoutError()
            return b"<html><head><title>Just a moment</title></head></html>"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(directory.refresh(self.seed, previous, self.roster, self.today, unavailable), previous)

    def test_bad_urls_and_changed_campus_domain_are_rejected(self):
        for url in ["http://lib.a.edu.cn:123", "https://user@lib.a.edu.cn", "https://lib.a.edu.cn@other.net",
                    "https://lib.a.edu.cn.evil.org", "https://x.example.org"]:
            self.assertIsNone(directory.school_host(url))
        url = self.seed["library"]["source"]
        self.pages[url] = self.pages[url].replace(b"www.lib.tsinghua.edu.cn", b"lib.pku.edu.cn")
        with self.assertRaisesRegex(ValueError, "domain"):
            directory.refresh(self.seed, self.seed, self.roster, self.today, self.pages.__getitem__)

    def test_malformed_or_truncated_directory_fails_closed(self):
        url = self.seed["library"]["source"]
        self.pages[url] = "<html><h1>国内在线图书馆</h1><p>国外在线图书馆</p></html>".encode()
        with self.assertRaisesRegex(ValueError, "drift"):
            directory.refresh(self.seed, self.seed, self.roster, self.today, self.pages.__getitem__)
        self.pages[url] = b"<html><p>unknown content</p></html>"
        with self.assertRaisesRegex(ValueError, "section"):
            directory.refresh(self.seed, self.seed, self.roster, self.today, self.pages.__getitem__)


if __name__ == "__main__":
    unittest.main()
