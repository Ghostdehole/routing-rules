import gzip
import hashlib
import ipaddress
import json
from pathlib import Path
import tempfile
import unittest

from tests.wire_fixtures import field, prefix, varint
from routing_rules.mainland.compare import _coverage, compare, compare_groups


def geo_data(entries):
    return field(1, field(1, b"CN") + entries)


def networks(*values):
    return b"".join(prefix(net.network_address, net.prefixlen)
                    for net in map(ipaddress.ip_network, values))


def srs(**rule):
    return {"version": 1, "rules": [rule]}


class MainlandComparison(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.out = self.base / "reports"
        self.ip = self.base / "geoip.dat"
        self.ip.write_bytes(geo_data(networks("192.0.2.0/29", "192.0.2.0/30", "2001:db8::/32")))
        self.site = self.base / "geosite.dat"
        entries = [(3, "login.Example"), (3, "example"), (2, "cn"), (3, "notexample"),
                   (2, "narrow.example"), (0, "news"), (1, "^Case$")]
        self.site.write_bytes(geo_data(b"".join(
            field(2, b"\x08" + varint(kind) + field(2, value.encode())) for kind, value in entries)))
        self.domains = srs(domain_suffix=[".example", "cn", "cn"], domain=["www.gov.cn"],
                           domain_regex=["^case$"], domain_keyword=["news"])
        self.addresses = srs(ip_cidr=["192.0.2.2/31", "192.0.2.3/32", "192.0.2.8/30",
                                      "2001:db8::/33", "2001:db8:8000::/33", "::/127"])

    def run_compare(self):
        return compare(self.base, self.domains, self.addresses, self.out)

    def read(self, report, name):
        data = (self.out / name).read_bytes()
        rows = [json.loads(line) for line in gzip.decompress(data).splitlines()]
        self.assertEqual(report["files"][name], {"records": len(rows),
                                                "sha256": hashlib.sha256(data).hexdigest()})
        return rows

    def test_exact_ranges_overlap_duplicates_and_ipv6_precision(self):
        report = self.run_compare()
        self.assertEqual(report["ipv4"], {"canonical": "8", "official": "6", "common": "2",
                                          "canonical_only": "6", "official_only": "4"})
        self.assertEqual(report["ipv6"]["common"], str(2**96))
        self.assertEqual(report["ipv6"]["official"], str(2**96 + 2))
        self.assertEqual(report["ipv6"]["canonical_only"], "0")
        rows = self.read(report, "ip-diff.ndjson.gz")
        self.assertEqual([(r["side"], r["kind"], r["value"]) for r in rows], [
            ("canonical_only", "ipv4", "192.0.2.0/31"),
            ("canonical_only", "ipv4", "192.0.2.4/30"),
            ("official_only", "ipv4", "192.0.2.8/30"),
            ("official_only", "ipv6", "::/127"),
        ])
        self.addresses["rules"][0]["ip_cidr"].reverse()
        self.assertEqual(self.run_compare(), report)

    def test_apex_and_subdomains_distinct_and_regex_is_not_executed(self):
        report = self.run_compare()
        stats = report["domains"]
        self.assertEqual((stats["common"], stats["canonical_only"], stats["official_only"]),
                         (2, 5, 3))
        rows = self.read(report, "domain-diff.ndjson.gz")
        self.assertEqual({r["value"]: r["coverage"] for r in rows}, {
            "login.example": "covered_by_suffix", "example": "no_literal_cover",
            "notexample": "no_literal_cover", "narrow.example": "covered_by_suffix",
            "www.gov.cn": "covered_by_suffix", ".example": "no_literal_cover",
            "^Case$": "incomparable", "^case$": "incomparable",
        })
        self.assertEqual(stats["coverage"]["canonical_only"]["covered_by_suffix"], 2)
        self.assertEqual(stats["coverage"]["official_only"]["incomparable"], 1)

    def test_identical_inputs_emit_empty_valid_archives(self):
        self.domains = srs(domain=["login.example", "example", "notexample"],
                           domain_suffix=["cn", "narrow.example"],
                           domain_keyword=["news"], domain_regex=["^Case$"])
        self.addresses = srs(ip_cidr=["192.0.2.0/29", "2001:db8::/32"])
        report = self.run_compare()
        for name in ("ip-diff.ndjson.gz", "domain-diff.ndjson.gz"):
            self.assertEqual(self.read(report, name), [])

    def test_inclusive_and_strict_suffix_coverage_requires_correct_apex(self):
        apex = {("domain", "example")}
        children = {("domain_suffix", ".example")}
        inclusive = {("domain_suffix", "example")}
        self.assertEqual(_coverage("domain_suffix", ".example", apex), "no_literal_cover")
        self.assertEqual(_coverage("domain", "example", children), "no_literal_cover")
        self.assertEqual(_coverage("domain_suffix", "example", children), "no_literal_cover")
        self.assertEqual(_coverage("domain_suffix", "example", children | apex), "covered_by_suffix")
        self.assertEqual(_coverage("domain_suffix", ".example", inclusive), "covered_by_suffix")
        self.assertEqual(_coverage("domain_suffix", ".example", children), "covered_by_suffix")

    def test_named_groups_and_attributes_require_a_real_counterpart(self):
        def exact(value, label=None):
            attr = field(3, field(1, label) + b"\x10\x01") if label else b""
            return field(2, b"\x08\x03" + field(2, value) + attr)

        record = (field(1, b"EXAMPLE") + exact(b"one.example", b"CN")
                  + exact(b"two.example", b"!cn") + exact(b"three.example"))
        self.site.write_bytes(self.site.read_bytes() + field(1, record))
        sample = srs(domain=["one.example", "one.example", "other.example"])
        groups = compare_groups(self.base, {
            "geosite-cn.srs": None, "geoip-cn.srs": None,
            "geosite-example.srs": sample, "geosite-example@cn.srs": sample,
            "geosite-example@!cn.srs": sample, "geosite-example@ads.srs": sample,
            "geosite-example-cn.srs": sample,
        })
        self.assertEqual(len(groups), 5)
        self.assertEqual(groups["geosite-example.srs"]["canonical"], 3)
        self.assertEqual(groups["geosite-example@cn.srs"], {
            "status": "compared", "canonical": 1, "official": 2, "common": 1,
            "canonical_only": 0, "official_only": 1})
        self.assertEqual(groups["geosite-example@!cn.srs"]["canonical"], 1)
        self.assertEqual(groups["geosite-example@!cn.srs"]["common"], 0)
        for unmapped in ("geosite-example@ads.srs", "geosite-example-cn.srs"):
            self.assertEqual(groups[unmapped], {"status": "unmapped", "official": 2})

    def test_named_ip_groups_single_and_mixed_family_counts(self):
        def group(name, *nets):
            return field(1, field(1, name) + networks(*nets))

        self.ip.write_bytes(self.ip.read_bytes() + group(b"AA", "192.0.2.0/30", "192.0.2.1/32")
                            + group(b"BB", "2001:db8::/32"))
        groups = compare_groups(self.base, {
            "geoip-aa.srs": srs(ip_cidr=["192.0.2.0/31", "192.0.2.2/31", "192.0.2.2/32"]),
            "geoip-bb.srs": srs(ip_cidr=["2001:db8::/33", "192.0.2.1/32"]),
            "geoip-cc.srs": srs(ip_cidr="192.0.2.3/32"),
        })
        aa = groups["geoip-aa.srs"]
        self.assertEqual(aa["status"], "compared")
        self.assertEqual(aa["ipv4"], {"canonical": "4", "official": "4", "common": "4",
                                      "canonical_only": "0", "official_only": "0"})
        self.assertEqual(set(aa["ipv6"].values()), {"0"})
        bb = groups["geoip-bb.srs"]
        self.assertEqual(bb["ipv4"]["official_only"], "1")
        self.assertEqual(bb["ipv6"]["common"], str(2**95))
        self.assertEqual(bb["ipv6"]["canonical_only"], str(2**95))
        self.assertEqual(groups["geoip-cc.srs"], {
            "status": "unmapped", "ipv4": {"official": "1"}, "ipv6": {"official": "0"}})

    def test_non_cn_unsupported_is_local_and_patterns_are_opaque(self):
        self.ip.write_bytes(self.ip.read_bytes() +
                            field(1, field(1, b"REVERSE") + networks("::1/128") + b"\x18\x01"))
        self.site.write_bytes(self.site.read_bytes() +
                              field(1, field(1, b"TEST") + field(2, b"\x08\x01" + field(2, b"^Hi$"))))
        docs = {"geosite-example.srs": self.addresses,
                "geosite-test@cn.srs": srs(domain=["example", "例子.test"]),
                "geosite-literal.srs": srs(domain_suffix=["*.example"]),
                "geosite-unsupported.srs": srs(domain=["example"], invert=True),
                "geoip-reverse.srs": self.addresses,
                "geoip-malformed.srs": None,
                "geoip-unexpected.srs": srs(ip_cidr=["192.0.2.3/24"]),
                "geoip-private.srs": srs(ip_cidr=["::/0"])}
        groups = compare_groups(self.base, {**docs, "geosite-test.srs": srs(domain_regex="^hi$")})
        for name in docs:
            self.assertEqual(groups[name], {"status": "unsupported"})
        good = groups["geosite-test.srs"]
        self.assertEqual(good["status"], "compared")
        self.assertEqual(good["common"], 0)
        self.assertEqual((good["canonical_patterns"], good["official_patterns"]), (1, 1))

    def test_invalid_or_uninterpretable_rules_are_not_silently_flattened(self):
        for bad in (srs(), srs(domain="example"), srs(domain=[""]), srs(domain=["bad..name"]),
                    srs(domain=[".example"]), srs(domain_suffix=["..example"]),
                    srs(domain=["example"], invert=True), srs(domain=["example"], port=[443]),
                    srs(domain=["example"], ip_cidr=["192.0.2.0/24"]),
                    {"version": True, "rules": [{"domain": ["example"]}]},
                    {"version": 100, "rules": [{"domain": ["example"]}]}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                compare(self.base, bad, self.addresses, self.out)
        for bad in (["192.0.2.0/24"], ["192.0.2.1/24", "::1/128"], ["0.0.0.0/0", "::1/128"]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                compare(self.base, self.domains, srs(ip_cidr=bad), self.out)
        for bad in (b"", geo_data(b""), geo_data(networks("192.0.2.0/24", "::1/128") + b"\x18\x01")):
            self.ip.write_bytes(bad)
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.run_compare()
        self.assertFalse(self.out.exists())
