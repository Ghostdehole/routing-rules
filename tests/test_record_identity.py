"""A recomputed row count and file checksum cannot establish source attribution."""
from copy import deepcopy
import gzip
from ipaddress import ip_address
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from routing_rules.checks.feeds_check import check_records
from routing_rules.clients.feeds import compact, jsonl_archive, write
from tests.wire_fixtures import field, prefix


def _domain(group, value, kind="domain", source="geosite.dat", attrs=()):
    return dict(group=group, value=value, kind=kind, source=source, attributes=list(attrs))


def _ip(group, value, source="geoip.dat"):
    return dict(group=group, value=value, kind="ipv6" if ":" in value else "ipv4", source=source)


def _tag(name, *members):
    return field(1, field(1, name.encode()) + b"".join(members))


def _host(name, *attrs):
    return field(2, b"\x08\x03" + field(2, name.encode()) + b"".join(field(3, a) for a in attrs))


class RecordIdentity(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.canonical = Path(tmp.name) / "core"
        self.bulk = Path(tmp.name) / "feed"
        self.canonical.mkdir()
        self.bulk.mkdir()
        key = field(1, b"cn")
        # Two source rows merge to one matcher with three distinct attributes.
        (self.canonical / "geosite.dat").write_bytes(
            _tag("AA", _host("a.test", key, key + b"\x10\x00"),
                 _host("a.test", key + b"\x18\x00"), _host("extra.test"))
            + _tag("BB", _host("b.test"), _host("extra.test")))
        (self.canonical / "geoip.dat").write_bytes(
            _tag("AA", prefix(ip_address("192.0.2.0"), 24), prefix(ip_address("2001:db8::"), 32))
            + _tag("BB", prefix(ip_address("192.0.2.0"), 24)))
        self.domains = [
            _domain("aa", "a.test", attrs=[{"key": "cn", "bool": False}, {"int": 0, "key": "cn"}, {"key": "cn"}]),
            _domain("aa", "extra.test"), _domain("bb", "b.test"), _domain("bb", "extra.test")]
        self.ips = [_ip("aa", "192.0.2.0/24"), _ip("aa", "2001:db8::/32"), _ip("bb", "192.0.2.0/24")]
        for group in ("education-direct", "cn-supplement", "ads", "gov-direct", "cn-bgp-agreement"):
            root = self.bulk if group in ("gov-direct", "cn-bgp-agreement") else self.canonical
            source = group + ".json"
            if group == "cn-bgp-agreement":
                rule = {"ip_cidr": ["192.0.2.0/25"]}
                self.ips.append(_ip(group, "192.0.2.0/25", source))
            else:
                rule = {"domain": [group + ".test"]}
                self.domains.append(_domain(group, group + ".test", source=source))
            write(root / source, compact({"rules": [rule]}))
        write(self.canonical / "policy.json", compact([
            {"id": "Active", "domains": ["geosite:aa@cn", "full:shop.test", "domain:shop.test"],
             "ips": ["geoip:aa", "192.0.2.1/32"]}]))
        write(self.canonical / "catalog.json", compact([
            {"id": "Option", "domains": ["keyword:shop", "regexp:^shop"], "ips": ["cidr:2001:db8::/48"]}]))
        self.domains.extend([_domain("Active", "shop.test", kind, "policy.json")
                             for kind in ("domain", "domain_suffix")])
        self.domains.extend([_domain("Option", "shop", "domain_keyword", "catalog.json"),
                             _domain("Option", "^shop", "domain_regex", "catalog.json")])
        self.ips.extend([_ip("Active", "192.0.2.1/32", "policy.json"),
                         _ip("Option", "2001:db8::/48", "catalog.json")])

    def save(self, domains=None, ips=None):
        # Publish fresh counts even for damaged data. A count-only check passes.
        counts = {}
        counts["domain_records"], counts["unique_domain_matchers"] = jsonl_archive(
            self.bulk / "domains.jsonl.gz", self.domains if domains is None else domains)
        counts["ip_records"], counts["unique_ip_prefixes"] = jsonl_archive(
            self.bulk / "ips.jsonl.gz", self.ips if ips is None else ips)
        return counts

    def test_cross_group_overlap_and_typed_attributes(self):
        counts = self.save(self.domains[1::-1] + self.domains[2:])
        self.assertEqual(counts["unique_domain_matchers"], len(self.domains) - 1)
        self.assertEqual(counts["unique_ip_prefixes"], len(self.ips) - 1)
        result = check_records(self.bulk, counts, self.canonical)
        self.assertEqual(result, (["gov-direct.test"], {
            k: [("domain", k + ".test")] for k in ("education-direct", "cn-supplement")}))
        self.assertEqual(check_records(self.bulk, counts), result)
        with self.assertRaisesRegex(ValueError, "count mismatch"):
            check_records(self.bulk, dict(counts, unique_ip_prefixes=0), self.canonical)

    def test_equal_count_replacement_and_wrong_ownership(self):
        for key, index, changes in [
                ("domains", 1, {"value": "other.test"}), ("domains", 2, {"group": "aa"}),
                ("domains", -1, {"source": "policy.json"}), ("domains", -2, {"kind": "domain"}),
                ("domains", 6, {"value": "wrong-ads.test"}), ("ips", 1, {"kind": "ipv4"}),
                ("ips", 3, {"value": "192.0.2.0/26"}), ("ips", -1, {"source": "policy.json"}),
                ("ips", 2, {"group": "aa"}), ("ips", -1, {"value": "2001:db8::/49"})]:
            rows = deepcopy(getattr(self, key))
            rows[index].update(changes)
            with self.subTest(key=key, index=index, changes=changes), self.assertRaises(ValueError):
                check_records(self.bulk, self.save(**{key: rows}), self.canonical)

    def test_swaps_keep_global_and_per_group_counts(self):
        expected = self.save()
        for key, a, b in (("domains", 0, 2), ("ips", 3, 4)):
            rows = deepcopy(getattr(self, key))
            rows[a]["value"], rows[b]["value"] = rows[b]["value"], rows[a]["value"]
            counts = self.save(**{key: rows})
            self.assertEqual(counts, expected)
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "Unexpected or duplicate"):
                check_records(self.bulk, counts, self.canonical)

    def test_false_zero_and_absent_are_distinct(self):
        for pos, change in ((0, {"bool": 0}), (1, {"int": False}), (1, {"int": 0.0}),
                            (1, {}), (2, {"bool": False}), (2, {"key": "CN"})):
            rows = deepcopy(self.domains)
            rows[0]["attributes"][pos] = {"key": "cn", **change}
            with self.subTest(pos=pos, change=change), self.assertRaisesRegex(ValueError, "attributes"):
                check_records(self.bulk, self.save(rows), self.canonical)

    def test_missing_duplicate_or_repeated_groups(self):
        for key in ("domains", "ips"):
            rows = getattr(self, key)
            for damaged in (rows[1:], rows[:-1], rows[2:], rows + rows[:1],
                            [rows[0], rows[0], *rows[2:]], rows + rows[-1:]):
                with self.subTest(key=key, length=len(damaged)), self.assertRaises(ValueError):
                    check_records(self.bulk, self.save(**{key: damaged}), self.canonical)

    def test_duplicate_json_keys_and_unexpected_fields(self):
        counts = self.save()
        path = self.bulk / "domains.jsonl.gz"
        with gzip.open(path, "rt", encoding="utf-8") as stream:
            text = stream.read()
        for extra in ('"source":"bad",', '"additional":true,'):
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                stream.write("{" + extra + text[1:])
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                check_records(self.bulk, counts, self.canonical)

    def test_ambiguous_platform_source_is_rejected(self):
        counts = self.save()
        write(self.canonical / "catalog.json", compact([
            {"id": "Active", "domains": ["keyword:shop"], "ips": []}]))
        with self.assertRaisesRegex(ValueError, "Duplicate platform ID"):
            check_records(self.bulk, counts, self.canonical)
