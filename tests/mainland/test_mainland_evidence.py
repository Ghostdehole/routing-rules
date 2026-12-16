import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from routing_rules.mainland.evidence import (
    BGP, BGP_BASE, DNS, DNS_BASE, _domains, _ipv4_counts,
    _matches, _observed, _snapshot,
)
from routing_rules.core.sources import sha


class TestMainlandEvidence(unittest.TestCase):
    def test_literal_domains_preserve_label_boundaries(self):
        pool = _domains(b"# DNS\nserver=/Example.CN/1.2.3.4\nserver=/example.cn/1.2.3.4\n")
        self.assertEqual(pool, {"example.cn"})
        pools = {"first": pool, "second": {"service.example.cn"}}
        self.assertEqual(_matches("EXAMPLE.CN.", pools), ["first"])
        self.assertEqual(_matches("www.service.example.cn", pools), ["first", "second"])
        for nonmatch in ("notexample.cn", "example.cn.invalid", "example.com"):
            self.assertEqual(_matches(nonmatch, pools), [])
        for malformed in ("a..example.cn", "example.cn..", "*.example.cn", "a/example.cn",
                          "https://example.cn", "another host.example.cn"):
            with self.assertRaises(ValueError):
                _matches(malformed, pools)
        for bad in (b"# empty", b"server=/.example.cn/1.2.3.4", b"server=/*.cn/1.2.3.4",
                    b"address=/example.cn/1.2.3.4"):
            with self.assertRaises(ValueError):
                _domains(bad)

    def test_misaka_partial_overlaps_and_nested_prefixes(self):
        observed = _observed(b"# Comment\n0.0.0.0/29\n0.0.0.4/30\n0.0.0.12/30\n", 3)
        # Misaka 0..7,12..15. Local 2..8, official 4..12.
        self.assertEqual(_ipv4_counts([(2, 8)], [(4, 12)], observed), {
            "canonical_only_in_misaka": 2, "official_only_in_misaka": 1,
            "common_in_misaka": 4, "misaka_only": 5, "misaka_total": 12,
        })
        self.assertEqual(_ipv4_counts([], [], [(0, 2**32 - 1)])["misaka_only"], 2**32)

    def test_misaka_rejects_inconsistent_data(self):
        for sample, expected in ((b"", 0), (b"0.0.0.0/0", 1), (b"192.0.2.0/24", 2),
                                 (b"::/127", 1), (b"192.0.2.0/24\n192.0.2.0/24", 2)):
            with self.assertRaises(ValueError):
                _observed(sample, expected)

    @patch("routing_rules.mainland.evidence.fetch")
    def test_pin_size_hash_and_offline_replay(self, fetch):
        with tempfile.TemporaryDirectory() as directory:
            cache = Path(directory)
            data, rev = b"sample", "a" * 40
            fetch.return_value = data
            url = DNS_BASE + rev + "/" + DNS[0]
            info = {"url": url, "sha256": sha(data), "size": len(data)}
            with self.assertRaises(ValueError):
                _snapshot(cache, DNS[0], info, True)
            for bad in (url.replace("https", "http"), url.replace(rev, "main"),
                        url + "?extra", url.replace(DNS[0], DNS[1]), url + "/../" + DNS[0]):
                with self.assertRaises(ValueError):
                    _snapshot(cache, DNS[0], dict(info, url=bad), False)
            fetch.assert_not_called()
            first = _snapshot(cache, DNS[0], info, False)
            self.assertEqual(first, _snapshot(cache, DNS[0], info, True))
            fetch.assert_called_once_with(url, len(data))
            with self.assertRaises(ValueError):
                _snapshot(cache, DNS[0], dict(info, size=len(data) + 1), True)
            (cache / sha(data)).write_bytes(b"tamper")
            with self.assertRaises(ValueError):
                _snapshot(cache, DNS[0], info, True)
            bgp = {"url": BGP_BASE + rev + "/" + BGP, "revision": "b" * 40, "sha256": sha(data)}
            with self.assertRaises(ValueError):
                _snapshot(cache, BGP, bgp, False)
            self.assertEqual(fetch.call_count, 1)


if __name__ == "__main__":
    unittest.main()
