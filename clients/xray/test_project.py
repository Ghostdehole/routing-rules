"""End-to-end policy checks with synthetic snapshots, never a user's config."""
import copy
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

import project as p


NOW = datetime(2027, 1, 1, 12, tzinfo=timezone.utc)
END = datetime(2027, 1, 3, tzinfo=timezone.utc)
LIVE = {"source_utc": "2027-01-01T00:00:00Z", "refresh_utc": "2027-01-01T08:00:00Z",
        "expires_utc": "2027-01-03T00:00:00Z", "on_expiry": ["global-pro", "cn-app-lite"]}


class Inputs:
    def __init__(self):
        self.index = {"groups": {}}
        self.files = {}
        self.refs = {"canonical": "fixture"}
        self.data = {"hosts": 2, "scope": "advertising only", "profiles": {}}
        self.files["ad-exceptions.json"] = self.data
        for key in p.PROFILES:
            sid = key + "-001"
            path = f"v2ray-routing/{sid}.json"
            raw = ["full:metrics.example.org", "domain:ads.example.org", "domain:example.com"]
            item = self.source(sid, raw)
            item["archive"] = {"v2ray-routing": {"path": path}}
            self.files[path] = p.record(raw)
            self.files["shared/" + path] = p.record(["full:example.com", "full:metrics.example.org",
                                                     "domain:click.example.com"])
            loss = [{"shard": sid, "kind": "domain_suffix", "includes_children": True, "value": root,
                     "apex_retained": keep, "preserved_children": preserved} for root, keep, preserved in [
                         ("example.com", True, ["click.example.com"]), ("ads.example.org", False, [])]]
            self.data["profiles"][key] = {"removed": loss, "suffix_losses": 2}
            self.index["groups"][key] = {"policy": "reject", "part": "names", "family": "filter",
                                         "enabled": False, "count": len(raw), "shards": [item]}
        self.combo = self.index["groups"][p.COMBO]
        self.combo.update(validity=copy.deepcopy(LIVE), ad_guard_for=list(p.PROFILES), ad_guards=[
            self.source("ad-guard-cn", ["full:ads.example.org"]),
            self.source("ad-guard-world", ["full:login.example.com"])])

    def source(self, sid, words):
        path = f"sing-box/{sid}.json"
        rules = []
        for prefix, kind in [("full:", "domain"), ("domain:", "domain_suffix")]:
            names = [w[len(prefix):] for w in words if w.startswith(prefix)]
            if names:
                rules.append({kind: names})
        self.files[path] = {"version": 3, "rules": rules}
        return {"files": {"sing-box": {"path": path}}, "count": len(words), "part": "names", "id": sid}

    def json(self, path):
        return self.files[path]

    def names(self):
        return ("NOTICES.txt", "licenses/AWAvenue-GPL-3.0.txt", "licenses/Loyalsoldier-GPL-3.0.txt")

    def read(self, path):
        return path.encode()


class TestProject(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)
        self.s = Inputs()

    def check(self, now=NOW):
        with tempfile.TemporaryDirectory(dir=self.root) as work:
            info = p.project(self.s, Path(work), now)
            for key, profile in info["profiles"].items():
                for item in profile["shards"]:
                    body = (Path(work) / item["path"]).read_bytes()
                    self.assertEqual(p.digest(body), item["sha256"])
                    rule, = json.loads(body)["routing"]["rules"]
                    self.assertEqual(rule["outboundTag"], "SELECT_OUTBOUND")
                    positive = self.s.files["shared/" + item["path"]]["routing"]["rules"][0]["domain"]
                    self.assertEqual(rule["domain"][:len(positive)], positive)
                    regex = rule["domain"][len(positive):]
                    self.assertEqual(len(regex), 2)
                    self.assertTrue(all(word.startswith("regexp:") for word in regex))
                    for label, want in [("login.example.com", False), ("LOGIN.EXAMPLE.COM", False),
                                        ("example.com", False), ("ads.example.org", False),
                                        ("child.ads.example.org", True), ("logins.example.com", True),
                                        ("sub.login.example.com", True), ("child.example.com.evil", False)]:
                        self.assertEqual(any(re.fullmatch(x[7:], label) for x in regex), want, label)
            return info

    def test_only_in_original_slots(self):
        x = self.check()
        self.assertIs(x["enabled"], False)
        self.assertEqual(set(x["profiles"]), set(p.PROFILES))
        for profile in x["profiles"].values():
            self.assertIs(profile["enabled"], False)
            self.assertEqual(len(profile["shards"]), 1)

    def test_expiry_is_exclusive(self):
        profiles = self.check(END)["profiles"]
        self.assertEqual(profiles[p.COMBO]["omitted"], "expired")
        self.assertEqual(profiles[p.COMBO]["shards"], [])
        for key in p.FALLBACK:
            self.assertEqual(len(profiles[key]["shards"]), 1)

    def test_no_silent_fallback_for_bad_inputs(self):
        for m in [
            lambda: self.s.combo.update(policy="direct"),
            lambda: self.s.combo.update(enabled=True),
            lambda: self.s.combo.update(count=4),
            lambda: self.s.combo["validity"].update(on_expiry=["global-pro-plus"]),
            lambda: self.s.combo["validity"].update(source_utc="2028-01-01T00:00:00Z"),
            lambda: self.s.combo["ad_guard_for"].append("phishing-active"),
            lambda: self.s.combo["ad_guards"].pop(),
            lambda: self.s.data.update(hosts=3),
            lambda: self.s.data["profiles"][p.COMBO]["removed"][0].update(shard="cn-app-lite-001"),
            lambda: self.s.data["profiles"][p.COMBO]["removed"][0].update(apex_retained=False),
            lambda: self.s.data["profiles"][p.COMBO]["removed"][0].update(preserved_children=["login.example.com"]),
            lambda: self.s.files["shared/v2ray-routing/balanced-combined-001.json"].update(dns={}),
            lambda: self.s.files["sing-box/ad-guard-cn.json"].update(rules=[{"domain_suffix": ["example.org"]}]),
            lambda: self.s.files["v2ray-routing/balanced-combined-001.json"]["routing"]["rules"][0].update(
                outboundTag="direct"),
        ]:
            with self.subTest(line=m.__code__.co_firstlineno):
                self.s = Inputs()
                m()
                with self.assertRaises(ValueError):
                    self.check()

    def test_malformed_input(self):
        for bad in ("bad_name.example", "bad.tld-", "10.0.0.1", "test.Example", "http://example.org"):
            with self.assertRaises(ValueError):
                p.name(bad)

    def test_atomic_and_no_overwrite(self):
        destination = self.root / "out"
        with patch("project.datetime", wraps=datetime) as clock:
            clock.now.return_value = NOW
            with patch("check_xray.check", side_effect=ValueError("test rejection")):
                with self.assertRaisesRegex(ValueError, "test rejection"):
                    p.build(self.s, destination, Path("test"))
            self.assertEqual(list(self.root.iterdir()), [])
            with patch("check_xray.check", return_value={"files": 4}):
                clock.now.side_effect = [NOW, END]
                with self.assertRaisesRegex(ValueError, "expired during"):
                    p.build(self.s, destination, Path("test"))
                self.assertFalse(destination.exists())
                clock.now.side_effect = None
                p.build(self.s, destination, Path("test"))
                ledger = (destination / "SHA256SUMS").read_text().splitlines()
                self.assertEqual(len(ledger), 9)
                paths = [line.split("  ", 1)[1] for line in ledger]
                self.assertEqual(paths, sorted(paths))
                self.assertNotIn(b"\r", (destination / "README.md").read_bytes())
                for line in ledger:
                    checksum, path = line.split("  ", 1)
                    self.assertEqual(p.digest((destination / path).read_bytes()), checksum)
                with self.assertRaisesRegex(ValueError, "fresh output"):
                    p.build(self.s, destination, Path("test"))
