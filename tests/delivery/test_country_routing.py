import gzip
import ipaddress
from pathlib import Path
import tempfile
import unittest

from routing_rules.core.build import country_baselines
from routing_rules.checks.country_check import verify_countries
from routing_rules.core.geo import build_ip, cidrs, tags
from tests.wire_fixtures import field, prefix


def source_group(name, *networks, inverse=False):
    body = field(1, name.encode("ascii"))
    for network in map(ipaddress.ip_network, networks):
        body += prefix(network.network_address, network.prefixlen)
    if inverse:
        body += b"\x18\x01"  # GeoIP.inverse_match = true
    return field(1, body)


class CountryRouting(unittest.TestCase):
    def test_optional_upstream_groups_do_not_change_country_routing(self):
        cn = source_group("CN", "192.0.2.0/31")
        private = source_group("PRIVATE", "10.0.0.0/8")
        original = country_baselines(cn + private)
        expanded = country_baselines(
            cn + source_group("CN-WITHOUT-BGP", "192.0.2.2/31") + private
            + source_group("FUTURE", "2001:db8::/32")
        )
        self.assertEqual(original, {"cn": [ipaddress.ip_network("192.0.2.0/31")],
                                    "private": [ipaddress.ip_network("10.0.0.0/8")]})
        self.assertEqual(expanded, original)
        database = gzip.compress(b"192.0.2.0,192.0.2.3,US\n")
        exported = tags(build_ip(database, expanded)[0])
        self.assertEqual(set(exported), {"cn", "private", "us"})
        self.assertEqual(list(cidrs(exported["us"])), [ipaddress.ip_network("192.0.2.2/31")])

    def test_required_source_groups_must_be_present_nonempty_positive_and_unique(self):
        for name, network, other, other_network in (
            ("CN", "192.0.2.0/24", "PRIVATE", "10.0.0.0/8"),
            ("PRIVATE", "10.0.0.0/8", "CN", "192.0.2.0/24"),
        ):
            for case, group in (
                ("missing", b""),
                ("empty", source_group(name)),
                ("inverse", source_group(name, network, inverse=True)),
                ("duplicate", source_group(name, network) * 2),
            ):
                with self.subTest(name=name, case=case), self.assertRaises(ValueError):
                    country_baselines(source_group(other, other_network) + group)

    def test_country_ownership_holes_and_minimal_prefixes(self):
        raw = gzip.compress(b"192.0.2.0,192.0.2.7,US\n"
                            b"192.0.2.8,192.0.2.11,US\n"
                            b"192.0.2.12,192.0.2.15,HK\n"
                            b"2001:db8::,2001:db8::f,HK\n")
        cn = list(map(ipaddress.ip_network, ["192.0.2.2/31", "192.0.2.8/31",
                                              "192.0.2.12/30", "2001:db8::4/126"]))
        groups, _, _, conflicts = build_ip(raw, {"cn": cn, "provider": cn})
        parsed = tags(groups)
        self.assertEqual([str(n) for n in cidrs(parsed["us"])],
                         ["192.0.2.0/31", "192.0.2.4/30", "192.0.2.10/31"])
        self.assertEqual([str(n) for n in cidrs(parsed["hk"])], ["2001:db8::/126", "2001:db8::8/125"])
        self.assertEqual(set(cidrs(parsed["provider"])), set(cn))
        self.assertEqual(conflicts, {"US": {"ipv4_addresses": "4"},
                                    "HK": {"ipv4_addresses": "4", "ipv6_addresses": "4"}})
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "countries.csv.gz"
            src.write_bytes(raw)
            self.assertEqual(verify_countries(src, parsed, cn, conflicts), 3)
            with self.assertRaisesRegex(ValueError, "coverage mismatch"):
                verify_countries(src, {**parsed, "us": parsed["hk"]}, cn, conflicts)

    def test_adjacent_overseas_ranges_merge_and_duplicate_geography_is_rejected(self):
        raw = gzip.compress(b"192.0.2.0,192.0.2.3,US\n192.0.2.4,192.0.2.7,US\n")
        cn = [ipaddress.ip_network("198.51.100.0/27")]
        decoded = tags(build_ip(raw, {"cn": cn})[0])
        self.assertEqual(list(map(str, cidrs(decoded["us"]))), ["192.0.2.0/29"])
        invalid = gzip.compress(b"192.0.2.0,192.0.2.7,US\n192.0.2.3,192.0.2.3,HK\n")
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            build_ip(invalid, {"cn": cn})
