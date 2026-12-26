"""Independent first-hit, protection and legacy reissue checks."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from routing_rules.checks import regional_profiles as checks
from routing_rules.clients.feeds import compact, digest, write
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy import regional
from routing_rules.policy.replay import Matcher
from routing_rules.policy.routing import policy, STRICT_OPTIONS
from tests.test_regional import catalog, ledger


def sealed_core(root, legacy=False):
    c, b = root / "clients", root / "data"
    c.mkdir()
    b.mkdir()
    spec = ledger()
    (groups, scenes, transports), matcher = catalog(c, spec)
    for key in regional.project(spec):
        (c / f"sing-box/{key}.srs").write_bytes(key.encode())
    if legacy:
        groups = [g for g in groups if g["id"] not in regional.GROUPS]
        scenes = {k:v for k,v in scenes.items() if k not in regional.GROUPS}
    core = SimpleNamespace(clients=c, groups=groups, base=policy(groups, scenes, transports),
                           strict=policy(groups, scenes, transports, STRICT_OPTIONS))
    write(c / "catalog.json", compact({"canonical_tag":spec["basis"], "groups":groups}))
    write(c / "policy.json", compact(core.base))
    write(c / "strict-policy.json", compact(core.strict))
    write(b / "scenario-sources.json", compact({"groups":scenes,
          "evidence":{} if legacy else {regional.SOURCE:spec}}))
    for directory in (c,b):
        write(directory / "SHA256SUMS", "".join(
            f"{digest(f)}  {f.relative_to(directory).as_posix()}\n"
            for f in sorted(directory.rglob("*")) if f.is_file()))
    ch, bh = digest(c / "SHA256SUMS"), digest(b / "SHA256SUMS")
    rev = sha256((ch + bh).encode()).hexdigest()[:16]
    tag = "feeds-" + spec["basis"][6:] + "-" + rev
    write(c / "index.json", compact(dict(feed_tag=tag, canonical_tag=spec["basis"],
          client_checksums_sha256=ch, data_checksums_sha256=bh)))
    return core, matcher, spec, tag


class RegionalProfiles(unittest.TestCase):
    def test_explicit_witness_lists_are_bounded(self):
        doc = checks.load_protection()
        self.assertEqual((len(doc["heavy_strict"]), len(checks.strict_hosts()), len(doc["protected"])),
                         (22, 44, 19))
        for key, value in (("basis", "old"), ("protected", doc["protected"][:-1]),
                           ("heavy_strict", ["collect.moomoo.com"] * 22),
                           ("heavy_strict", sorted(doc["heavy_strict"][1:] + ["other.example"]))):
            with self.subTest(key=key), patch.object(checks, "read", return_value={**doc,key:value}):
                with self.assertRaises(ValueError):
                    checks.load_protection()

    def test_only_reviewed_global_pro_plus_hits_in_heavy_strict(self):
        allowed = {h:"global-pro-plus-003" for h in checks.strict_hosts()}
        host = "collect.moomoo.com"
        def run(profile="heavy-strict", h=host, key="global-pro-plus-003", action="reject", dns=None, active=True):
            matcher = Mock()
            matcher.evaluate.side_effect = [(key, action), dns or (key, "reject")]
            return checks.replay(matcher, {}, profile, {h:"proxy"}, allowed if active else {})
        self.assertEqual(run()["reject"], 1)
        self.assertEqual(run(h=regional.CHILD + host)["reject"], 1)
        self.assertEqual(run(key=regional.LATE, action="proxy", dns=(regional.LATE,"remote"), active=False)["proxy"], 1)
        for change in ({"profile":"balanced-strict"}, {"profile":"preset"}, {"h":"real." + host},
                       {"key":"global-pro-plus-03"}, {"key":"global-pro-plus-003-other"},
                       {"key":"phishing-active-001"}, {"dns":("global-pro-plus-004","reject")},
                       {"action":"direct", "dns":("global-pro-plus-003","adg")},
                       {"key":"Final","action":"proxy","dns":("Final","remote"),"active":False}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                run(**change)

    def test_active_ad_predicates_win_until_their_source_withdraws(self):
        m = Matcher(None, [])
        host, threat = "ad.example", "threat.example"
        names = ("phishing-active-001", "balanced-combined-001", "ads-cn-extra", "PfAdsSafe")
        groups = {key:{"shards":[{"id":key+"-001","part":"names"}]}
                  for key in ("phishing-active", "balanced-combined")}
        def put(key, *hosts):
            m.cache[key,"names"] = DomainSet(("domain", h) for h in hosts)
        for key in (*names,"ad-guard-cn","ad-guard-world"):
            put(key)
        put(names[0], threat)
        put(names[1], host, threat)
        put("ad-guard-cn", threat)
        put(regional.WORLD, host, threat)
        rows = [dict(id=k, part="names", outbound="reject", dns="reject") for k in names]
        rows[1]["exclude_ad_hosts"] = {"ad-guard-cn":"a.srs", "ad-guard-world":"b.srs"}
        service = dict(id=regional.WORLD, part="names", outbound="default", dns="remote")
        def active():
            with patch.object(checks, "require_guards", return_value=[{"id":"ad-guard-cn"},{"id":"ad-guard-world"}]):
                return checks.current_protection(m, groups, [host, threat])
        self.assertEqual(active(), {host:names[1], threat:names[0]})
        for profile in checks.PROTECTED_PROFILES:
            checks.check_protected(m, {"order":[*rows,service]}, profile, [host,threat], active())
            with self.assertRaisesRegex(ValueError, "lost protection"):
                checks.check_protected(m, {"order":[service,*rows]}, profile, [host], active())
        put(names[1])
        self.assertEqual(active(), {threat:names[0]})
        checks.check_protected(m, {"order":[*rows,service]}, "preset", [host,threat], active())
        put(names[2], host)
        self.assertEqual(active()[host], "ads-cn-extra")
        with self.assertRaisesRegex(ValueError, "lost protection"):
            checks.check_protected(m, {"order":[service,*rows]}, "balanced-cn", [host], active())

    def test_live_strict_reject_cannot_be_hidden_by_the_default_direction(self):
        host, layer = "collect.moomoo.com", "global-pro-plus-003"
        m = Matcher(None, [])
        m.cache[layer,"names"] = DomainSet([("domain_suffix", host)])
        groups = {"global-pro-plus":{"shards":[{"id":layer, "part":"names"}]}}
        m.cache[regional.WORLD,"names"] = DomainSet([("domain_suffix",host)])
        with patch.object(checks, "require_guards", return_value=[]):
            active = checks.current_protection(m, groups, checks.strict_hosts(), heavy=True)
        self.assertEqual(active, {host:layer, regional.CHILD + host:layer})
        program = {"order":[dict(id=regional.WORLD, part="names", outbound="default", dns="remote")]}
        with self.assertRaisesRegex(ValueError, "lost protection"):
            checks.replay(m, program, "heavy-strict", {host:"proxy"}, active)

    def test_incomplete_or_reordered_new_core_fails_closed(self):
        with TemporaryDirectory() as tmp:
            core, matcher, spec, _ = sealed_core(Path(tmp))
            with patch.object(regional, "load_policy", return_value=spec):
                self.assertEqual(checks.checked_policy(core, matcher), spec)
                expected = [*regional.EARLY,regional.LATE]
                checks.check_order(core.base, expected)
                altered = deepcopy(core.base)
                altered["order"] = [r for r in altered["order"] if r["id"] != regional.WORLD]
                with self.assertRaises(ValueError):
                    checks.check_order(altered, expected)
                altered = deepcopy(core.base)
                next(r for r in altered["order"] if r["id"] == regional.LATE)["dns"] = "adg"
                with self.assertRaisesRegex(ValueError, "DNS binding"):
                    checks.check_order(altered, expected)
                (core.clients / f"sing-box/{regional.CN}.srs").write_bytes(b"wrong batch")
                with self.assertRaisesRegex(ValueError, "Unverified subscription"):
                    checks.checked_policy(core, matcher)

    def test_only_known_sealed_baseline_can_omit_review(self):
        with TemporaryDirectory() as tmp:
            core, matcher, _, tag = sealed_core(Path(tmp), legacy=True)
            with self.assertRaisesRegex(ValueError, "unrecognized core"):
                checks.checked_policy(core, matcher)
            with patch.object(checks, "LEGACY_FEED", tag):
                self.assertIsNone(checks.checked_policy(core, matcher))
                (core.clients / "policy.json").write_text("{}", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "Unverified subscription"):
                    checks.checked_policy(core, matcher)
