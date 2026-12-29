"""Prove the one reviewed TapTap delta using the real client serializer."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from routing_rules.clients.feeds import client_group
from routing_rules.extensions.build import directions
from routing_rules.extensions.catalog import SERVICES, service_terms
from routing_rules.extensions.reports import previous, reviewed_growth


KEY = "games-taptap-global"


def index_group(terms, info):
    tag = KEY + "-001"
    with TemporaryDirectory() as tmp:
        path = client_group(Path(tmp), tag, terms, info["policy"])["sing-box"]
        body = (Path(tmp) / path).read_bytes()
    source = {"path": path, "bytes": len(body), "sha256": sha256(body).hexdigest()}
    shard = {"id": tag, "count": len(terms), "part": "names",
             "files": {"sing-box": source, "srs": {"sha256": "0" * 64}}}
    return {"part": "names", "choices": directions(KEY, info), "enabled": False,
            "policy": info["policy"], "count": len(terms), "srs_bytes": 0, "shards": [shard]}


class TapTapGrowth(TestCase):
    def setUp(self):
        terms, info = service_terms(None, None, SERVICES[KEY])
        self.prior = index_group({("domain_suffix", "taptap.io")}, info)
        self.current = index_group(terms, info)

    def test_exact_forward_transition_and_unchanged_next_day(self):
        self.assertEqual(reviewed_growth(KEY, self.prior, self.current), 1)
        for old, delta in ((self.prior, 1), (self.current, 0)):
            report = previous({KEY: self.current}, {"groups": {KEY: old}})
            self.assertEqual(report["changes"][KEY]["delta"], delta)
        self.assertEqual(reviewed_growth(KEY, self.current, self.current), 0)
        with self.assertRaisesRegex(ValueError, "Review upstream size"):
            previous({KEY: self.prior}, {"groups": {KEY: self.current}})
        with self.assertRaisesRegex(ValueError, "Review upstream size"):
            previous({"other": self.current}, {"groups": {"other": self.prior}})

    def test_changed_scope_or_metadata_keeps_size_protection(self):
        edits = (("policy", "direct"), ("enabled", True), ("part", "ip"),
                 ("choices", ["default", "direct"]), ("shards.0.id", "other-001"),
                 ("shards.0.count", 3), ("shards.0.part", "ip"),
                 ("shards.0.files.sing-box.bytes", 0),
                 ("shards.0.files.sing-box.path", "sing-box/other.json"),
                 ("shards.0.files.sing-box.sha256", "0" * 64), ("shards", []))
        for side in (0, 1):
            for field, value in edits:
                pair = deepcopy((self.prior, self.current))
                obj = pair[side]
                *keys, final = field.split(".")
                for key in keys:
                    obj = obj[int(key) if key.isdigit() else key]
                obj[final] = value
                with self.subTest(field=field, side=side):
                    self.assertEqual(reviewed_growth(KEY, *pair), 0)
                    with self.assertRaisesRegex(ValueError, "Review upstream size"):
                        previous({KEY: pair[1]}, {"groups": {KEY: pair[0]}})
