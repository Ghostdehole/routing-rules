from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from routing_rules.checks.filter_changes import (
    COMBINED, PACKS, PHISH, check_witness, lost, prior_parts,
)


class FilterChangeTests(unittest.TestCase):
    def test_covered_exact_is_not_lost_and_retained_apex_is_not_a_subtree(self):
        old = ({"keep.a.example", "old.example", "notsame.example"},
               {"one.a.example", "same.example", "narrow.example"})
        now = ({"narrow.example", "old.example"}, {"a.example", "same.example"})
        self.assertEqual(list(lost(old, now)), [
            ("domain", "notsame.example"), ("domain_suffix", "narrow.example")])

    def test_withdrawal_cannot_hide_an_active_threat_or_override_dns(self):
        host = "a.example"
        profiles = {"preset": {}}
        layers = {"threat-mini": (set(), set()), PHISH: (set(), set()),
                  "threat-medium": (set(), {"example"})}
        def replay(route="proxy", dns="remote", resolver="test"):
            matcher = Mock()
            matcher.evaluate.side_effect = [("test", route), (resolver, dns)]
            return check_witness(matcher, profiles, layers, host)
        self.assertEqual(replay()["listed"], ["threat-medium"])
        for dns, owner in (("adg","test"), ("remote","other")):
            with self.assertRaisesRegex(ValueError, "disagrees with DNS"):
                replay(dns=dns, resolver=owner)
        for key, data in (("threat-mini", (set(), {"example"})), (PHISH, ({host}, set()))):
            layers[key] = data
            with self.assertRaisesRegex(ValueError, "active threat"):
                replay()
            self.assertEqual(replay("reject", "reject")["first"]["preset"], ("test", "reject"))
            layers[key] = (set(), set())

    def test_pinned_shards_are_verified_and_identical_content_is_reused(self):
        tag = "extensions-202612252203-0123456789ab-0123456789abcdef"
        payload = json.dumps({"version": 3, "rules": [{"domain": ["one.example"]}]}).encode()
        groups = {COMBINED: {"count": 1}}
        prior = {"tag": tag, "groups": groups}
        refs = {}
        for key in PACKS:
            refs[key] = {"path": f"sing-box/{key}-001.json", "bytes": len(payload),
                         "sha256": sha256(payload).hexdigest()}
            groups[key] = {"count": 1, "part": "names",
                           "shards": [{"files": {"sing-box": refs[key]}, "count": 1}]}
        with tempfile.TemporaryDirectory() as tmp, patch(
                "routing_rules.checks.filter_changes.fetch", return_value=payload) as get:
            root = Path(tmp)
            (root / "sing-box").mkdir()
            for key in PACKS:
                if key != PHISH:
                    (root / refs[key]["path"]).write_bytes(payload)
            self.assertEqual(prior_parts(prior, root)[COMBINED], ({"one.example"}, set()))
            get.assert_called_once()
            self.assertTrue(get.call_args.args[0].endswith("/"+tag+"/"+refs[PHISH]["path"]))
            (root / refs[PHISH]["path"]).write_bytes(payload)
            prior_parts(prior, root, root)
            get.assert_called_once()
            refs[PHISH]["sha256"] = "0"*64
            with self.assertRaisesRegex(ValueError, "digest"):
                prior_parts(prior, root, root)
            refs[PHISH]["path"] = "../ads.json"
            with self.assertRaisesRegex(ValueError, "shard"):
                prior_parts(prior, root)
            prior["tag"] = "extensions"
            with self.assertRaisesRegex(ValueError, "Unpinned"):
                prior_parts(prior, root)
