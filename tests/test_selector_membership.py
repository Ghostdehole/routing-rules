"""Equal-sized edits must not pass by preserving counts and regenerating checksums."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from routing_rules.checks.check_native import check_geo_providers
from routing_rules.checks.selector_identity import ADS_REF, EXTRAS, SelectorAudit, scenarios
from routing_rules.checks.srs_membership import signature, verify_tree
from routing_rules.clients.feeds import compact, digest


class Selectors(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "sing-box").mkdir()
        self.write("policy.json", [
            dict(id="Group", domains=["geosite:brand@cn", "full:manual.example"], ips=["geoip:cn"], outbound="direct"),
            dict(id="PfAdsSafe", domains=[ADS_REF], ips=[], outbound="reject"),
        ])
        self.write("catalog.json", [dict(id="Extra", domains=["geosite:brand"], ips=[], outbound="inherit")])
        self.audit = SelectorAudit(self.root)
        self.groups = {}
        self.sizes = {}
        for name in EXTRAS:
            self.observe(name+".json", name, "domain", name+".example")
            self.group(name, [{"domain": [name+".example"]}], "reject" if name == "ads" else "direct")
        self.observe("policy.json", "Group", "domain", "manual.example")
        self.observe("geosite.dat", "brand", "domain", "cn.example", [{"key": "CN"}])
        self.observe("geosite.dat", "brand", "domain", "world.example")
        self.observe("geoip.dat", "cn", "ipv4", "192.0.2.0/24")
        self.group("cn-ip", [{"ip_cidr": ["192.0.2.0/24"]}], "direct")
        self.group("Group", [{"domain": ["manual.example", "cn.example"]}, {"ip_cidr": ["192.0.2.0/24"]}], "direct")
        self.group("Extra", [{"domain": ["world.example", "cn.example"]}], "inherit")
        self.group("PfAdsSafe", [{"domain": ["ads.example"]}], "reject")
        self.defs = {"scene": dict(id="scene", action="proxy", label="scene")}
        self.write("scenario-sources.json", {"groups": self.defs})
        self.record = dict(group="scene", kind="domain", value="test.example")
        self.archive([self.record])
        self.group("scene", [{"domain": ["test.example"]}], "default")
        self.write("coverage.json", {"group_sizes": self.sizes})

    def write(self, name, obj):
        (self.root/name).write_text(compact(obj), encoding="utf-8")

    def archive(self, rows):
        with gzip.open(self.root/"scenario-records.jsonl.gz", "wt", encoding="utf-8") as stream:
            for row in rows:
                stream.write((row if isinstance(row, str) else compact(row)) + "\n")

    def observe(self, source, name, kind, value, attrs=()):
        self.audit.observe(dict(source=source, group=name, kind=kind, value=value, attributes=attrs))

    def group(self, key, terms, action):
        files = {"sing-box": "sing-box/"+key+".json", "srs": "sing-box/"+key+".srs"}
        self.write(files["sing-box"], {"version": 3, "rules": terms})
        count = sum(len(v) for r in terms for v in r.values())
        self.groups[key] = dict(id=key, label=key, files=files, matchers=count, outbound=action,
                                program="advertising" if key in ("ads", "PfAdsSafe") else "routing")
        self.sizes[key] = count

    def verify(self):
        return self.audit.verify(self.root, self.root, self.groups)

    def test_independent_policy_catalog_ip_ads_and_scene(self):
        self.assertEqual(self.verify(), {"policy.json": (2, 4), "catalog.json": (1, 2),
                                         "curated": (6, 6), "scenarios": (1, 1)})

    def test_same_count_wrong_attribute_and_duplicate(self):
        for second in ("world.example", "manual.example"):
            self.group("Group", [{"domain": ["manual.example", second]}, {"ip_cidr": ["192.0.2.0/24"]}], "direct")
            with self.assertRaisesRegex(ValueError, "Client matcher"):
                self.verify()

    def test_shifted_actions_swapped_binaries_and_coverage(self):
        initial = deepcopy(self.groups)
        for field, value in [("outbound", "direct"), ("program", "advertising")]:
            self.groups["scene"][field] = value
            with self.assertRaises(ValueError):
                self.verify()
            self.groups = deepcopy(initial)
        self.groups["scene"]["files"]["srs"] = "sing-box/Group.srs"
        with self.assertRaises(ValueError):
            self.verify()
        self.groups = initial
        self.write("coverage.json", {"group_sizes": dict(self.sizes, extra=1)})
        with self.assertRaises(ValueError):
            self.verify()

    def test_scenario_mismatch_duplicate_injection_missing_or_bad_key(self):
        r = self.record
        for records in ([], [r, r], [dict(r, value="different.example")],
                        [dict(r, group="other")], [dict(r, added=True)],
                        [dict(r, kind="source")], [dict(r, value=12)],
                        [compact(r).replace("{", '{"kind":"ipv4",')]):
            self.archive(records)
            with self.assertRaises(ValueError):
                self.verify()
        self.archive([r, dict(r, group="next"), dict(r, value="new.example")])
        with self.assertRaisesRegex(ValueError, "repeated scenario"):
            list(scenarios(self.root/"scenario-records.jsonl.gz", dict(self.defs, next=dict(id="next"))))


class NativeContents(TestCase):
    def test_equivalent_prefixes_and_singletons_but_not_lost_addresses(self):
        def nets(*values):
            return signature({"version": 3, "rules": [{"ip_cidr": list(values)}]})
        same = nets("192.0.2.0/31", "2001:db8::/127")
        self.assertEqual(same, nets("192.0.2.0/32", "192.0.2.1/32", "2001:db8::1/128", "2001:db8::/128"))
        self.assertNotEqual(same, nets("192.0.2.0/30", "2001:db8::/127"))
        self.assertNotEqual(same, nets("192.0.2.0/31", "2001:db8::/128"))
        self.assertEqual(signature({"version": 3, "rules": [{"domain": ["a"]}]}),
                         signature({"version": 3, "rules": [{"domain": "a"}]}))

    def test_conjunction_and_apex_scope_are_not_interchangeable(self):
        def sig(*rows):
            return signature({"version": 3, "rules": rows})
        self.assertNotEqual(sig({"network": "udp", "port": 443}), sig({"network": "udp"}, {"port": 443}))
        self.assertNotEqual(sig({"domain": "a"}), sig({"domain_suffix": "a"}))
        for invalid in ({"domain": "a", "ip_cidr": "192.0.2.0/24"}, {"port": True},
                        {"package_name": []}, {"domain": {"unknown": True}}):
            with self.assertRaises(ValueError):
                sig(invalid)

    def test_decode_actual_file_and_content_addressed_geo_links(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "split").mkdir()
            raw = root / "sample.json"
            raw.write_text(json.dumps({"version": 3, "rules": [{"domain": ["a.example"]}]}))
            (root / "sample.srs").write_bytes(b"test")
            tmp = root / "split" / "raw"
            tmp.write_bytes(b"geo")
            value = digest(tmp)
            tmp.rename(root / "split" / ("geo-" + value + ".srs"))

            def readback(*args):
                Path(args[-2]).write_bytes(raw.read_bytes())
            with patch("routing_rules.checks.srs_membership.run", side_effect=readback):
                self.assertEqual(verify_tree(root, native_hashes=[value])["geo_links"], 1)
                with self.assertRaisesRegex(ValueError, "No reviewed source"):
                    verify_tree(root)
            def swapped(*args):
                Path(args[-2]).write_bytes(raw.read_bytes().replace(b"a.example", b"b.example"))
            with patch("routing_rules.checks.srs_membership.run", side_effect=swapped):
                with self.assertRaisesRegex(ValueError, "Incorrect"):
                    verify_tree(root, native_hashes=[value])

    def test_geo_mrs_needs_its_own_companion(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            data = {("domain", "a.example"), ("domain_keyword", "word")}
            providers = {"domain": {"file": "one.mrs"}, "residual": {"file": "other.list"}}
            path = root / "other.list"
            path.write_text("DOMAIN-KEYWORD,word\n")
            with patch("routing_rules.checks.check_native.read_binary") as decode:
                check_geo_providers(root, root, "one", data, providers)
                decode.assert_called_once_with(root/"one.mrs", "domain", {"a.example"}, root)
                with self.assertRaises(ValueError):
                    check_geo_providers(root, root, "one", data, {"domain": providers["domain"]})
                path.write_text("DOMAIN-KEYWORD,else\n")
                with self.assertRaises(ValueError):
                    check_geo_providers(root, root, "one", data, providers)
