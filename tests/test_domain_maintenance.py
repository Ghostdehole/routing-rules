"""Regression tests for the shared domain decoder and the offline routing oracle."""
import json
from pathlib import Path
import re
import subprocess
import unittest
from unittest.mock import patch

from routing_rules.clients.feeds import domain_tag
from routing_rules.core.advertising import HOST, parse_light
from routing_rules.core.build import validate_geosite
from routing_rules.core.geo import domain_records, domains, fields, tags
from routing_rules.core.regex_compat import ambiguous_repeat, python_regex
from routing_rules.mainland.policy import DomainSet, suffixes
from routing_rules.policy.adapter import ReleaseCatalog
from tests.wire_fixtures import field, varint


def term(kind, text, *attributes):
    code = b"" if kind is None else b"\x08" + varint(kind)
    return field(2, code + field(2, text.encode()) + b"".join(field(3, a) for a in attributes))


class GeoDataParsing(unittest.TestCase):
    def test_bad_field_numbers_truncation_and_uint64_overflow(self):
        self.assertEqual(list(fields(b"\x08" + varint(2**64 - 1))), [(1, 2**64 - 1)])
        for raw in (b"\0\0", varint(1 << 32) + b"\x00", b"\x80", b"\x08\x80", b"\x12\x80",
                    b"\x12\x03x", b"\x08" + varint(2**64)):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                list(fields(raw))

    def test_category_must_have_one_unambiguous_code(self):
        cn = field(1, b"CN")
        for record in (b"", b"\x08\x01", field(1, b""), field(1, b"bad\nname"),
                       cn + cn, cn + field(1, b"CN-WITHOUT-BGP")):
            with self.subTest(record=record), self.assertRaises(ValueError):
                tags(field(1, record))
        with self.assertRaises(ValueError):
            tags(field(1, cn) + field(1, field(1, b"cn")))
        self.assertEqual(set(tags(field(1, field(1, b"GEOLOCATION-!CN")))), {"geolocation-!cn"})

    def test_wire_rows_and_typed_attributes_remain_lossless(self):
        key = field(1, b"CN")
        rx = r"^api-\S+\.example$"
        flags = [key, key + b"\x10\0", key + b"\x18\0", key + b"\x18" + varint(2**64 - 1)]
        record = (term(None, "keyword") + term(2, "CN") + term(3, "Api.Example")
                  + b"".join(term(1, rx, attr) for attr in flags))
        self.assertEqual(list(domains(record))[:3], [(0, "keyword"), (2, "CN"), (3, "Api.Example")])
        self.assertEqual(list(domains(record, "cn")), [(1, rx)] * 4)
        self.assertEqual([attrs[0] for kind, _, attrs in domain_records(record) if kind == 1], [
            {"key": "CN"}, {"key": "CN", "bool": False},
            {"key": "CN", "int": 0}, {"key": "CN", "int": -1}])
        self.assertEqual(domain_tag(record)["domain_regex", rx], {
            '{"key":"CN"}', '{"bool":false,"key":"CN"}', '{"int":0,"key":"CN"}',
            '{"int":-1,"key":"CN"}'})
        catalog = ReleaseCatalog.__new__(ReleaseCatalog)
        catalog.site = {"test": record}
        self.assertEqual(catalog.entries("test")["cn"], {(1, rx)})
        self.assertIn((3, "api.example"), catalog.entries("test")[""])

    def test_decoder_rejects_wrong_wire_types_missing_and_ambiguous_fields(self):
        text = field(2, b"valid.example")
        key = field(1, b"cn")
        bad = [b"\x10\x01", field(2, b""), term(4, "valid.example"), term(0, ""),
               term(1, "a\x00b"), term(3, "bad\nname"), field(2, b"\x08\x03\x10\x01"),
               field(2, field(1, b"3") + text), field(2, b"\x08\x02\x08\x03" + text),
               field(2, text + text), field(2, text + b"\x18\x01"), field(2, text + field(4, b"x"))]
        for attr in (b"", key + key, key + b"\x10\x02", key + b"\x10\0\x18\0",
                     key + b"\x10\0\x10\x01", field(1, b""), field(1, b"\n"), key + field(2, b"1")):
            bad.append(term(3, "valid.example", attr))
        for record in bad:
            with self.subTest(record=record):
                with self.assertRaises(ValueError):
                    list(domains(record, "unrelated"))
                with self.assertRaises(ValueError):
                    domain_tag(record)

    def test_all_categories_and_rows_including_duplicates_reach_validation(self):
        pattern = r"^service-\S+\.example$"
        good = {"main": term(2, "cn") + term(0, "keyword"),
                "optional": (term(3, "x.example", field(1, b"!cn")) + term(1, pattern) * 2)}

        def native(command, **kwargs):
            self.assertEqual(command[:6], ["core", "--disable-color", "rule-set", "match", "-f", "source"])
            self.assertTrue(kwargs["check"])
            rules = json.loads(Path(command[6]).read_text(encoding="utf8"))
            self.assertEqual(rules["rules"], [{"domain_regex": [pattern, pattern]}])

        with patch("routing_rules.core.build.subprocess.run", side_effect=native) as run:
            self.assertEqual(validate_geosite(good, "core"), {
                "domain": 1, "domain_keyword": 1, "domain_suffix": 1, "domain_regex": 2, "attributes": 1})
            run.assert_called_once()
        with patch("routing_rules.core.build.subprocess.run", side_effect=subprocess.CalledProcessError(1, "core")):
            with self.assertRaises(subprocess.CalledProcessError):
                validate_geosite(good, "core")
        for bad in (b"", term(3, "bad..example"), term(1, "("), term(2, "valid.example") + term(3, "")):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "optional"):
                validate_geosite({**good, "optional": bad}, "core")


class DomainBoundaries(unittest.TestCase):
    def test_literal_go_counts_do_not_expand_to_extra_hosts_in_replay(self):
        for token in ("{,2}", "{01}", "{1,02}", "{00,3}", "{,}"):
            pattern = rf"^(cdnx{token}|good)\.example$"
            with self.subTest(token=token):
                self.assertTrue(ambiguous_repeat(pattern))
                self.assertFalse(python_regex(pattern).search("cdnx.example"))
                self.assertTrue(python_regex(pattern).search("good.example"))
                self.assertTrue(python_regex(pattern).search("cdnx" + token + ".example"))
        for pattern in (r"x{0,2}", r"x{1,}", r"x\{,2}", r"[a{,2}]", r"[]a{,2}]"):
            self.assertFalse(ambiguous_repeat(pattern))
            self.assertEqual(python_regex(pattern).pattern, pattern)

    def test_literal_size_and_label_limits(self):
        longest = ".".join(["a" * 63] * 3 + ["b" * 61])
        self.assertEqual(len(longest), 253)
        for name in (longest, "cn", "xn--fsqu00a.example", "_service._tcp.example"):
            self.assertEqual(list(domains(term(2, name))), [(2, name)])
        for name in (longest + "c", "a" * 64 + ".example", "-bad.example", "bad-.example",
                     ".example", "example.", "bad..example", "*.example", "x.example:443"):
            for kind in (2, 3):
                with self.subTest(kind=kind, name=name), self.assertRaises(ValueError):
                    list(domains(term(kind, name)))

    def test_adblock_only_folds_ascii_and_bounds_the_name_inside_the_filter(self):
        longest = ".".join(["a" * 63] * 3 + ["b" * 61])
        self.assertEqual(parse_light(["||Ads.Example^", "||" + longest + "^",
                                      "@@||" + longest + "^$important", "||safe.example^$badfilter"]),
                         ({"ads.example", longest}, {longest, "safe.example"}))
        for name in (longest + "c", "a" * 64 + ".example", "x.invalid-", "\u212a.example",
                     "\u017f.example", "\u0131.example", "\u0130.example"):
            with self.subTest(name=name):
                self.assertIsNone(re.fullmatch(HOST, name, re.I))
                self.assertEqual(parse_light(["||" + name + "^"]), (set(), set()))
                with self.assertRaises(ValueError):
                    parse_light(["@@||" + name + "^"])

    def test_strict_suffix_and_canonical_regex_semantics(self):
        strict = DomainSet([("domain_suffix", ".Service.Example")])
        for name, hit in (("service.example", False), ("a.service.example", True),
                          ("a.b.service.example", True), ("fakeservice.example", False),
                          ("service.example.invalid", False)):
            self.assertEqual(strict.matches(name, suffixes(name)), hit, name)
        host = "api.example"
        for pattern, expected in ((r"^API\.example$", False), (r"(?i)^API\.example$", True),
                                  (r"^\S+\.example$", True), (r"^\s+\.example$", False)):
            group = DomainSet([("domain_regex", pattern)])
            self.assertEqual(group.matches(host, suffixes(host)), expected)
        for kind, name in (("domain_regex", ""), ("domain_keyword", ""), ("domain_suffix", "."),
                           ("domain_suffix", "..example")):
            with self.assertRaises(ValueError):
                DomainSet([(kind, name)])


if __name__ == "__main__":
    unittest.main()
