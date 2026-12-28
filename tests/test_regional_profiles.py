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

    def test_balanced_requires_scoped_terms_in_pro_and_the_selected_pack(self):
        host = "collect.my.moomoo.com"
        child = regional.CHILD + host
        reviewed = checks.load_protection()
        self.assertEqual(set(reviewed["balanced_telemetry"]), {host, "collect.sg.moomoo.com"})
        matcher = Matcher(None, [])
        groups = {k: {"shards": [{"id": k + "-002"}]} for k in ("global-pro", "balanced-combined")}
        source, pack = "global-pro-002", "balanced-combined-002"

        def put(key, terms):
            matcher.cache[key, "names"] = DomainSet(terms)

        def active():
            with patch.object(checks, "require_guards", return_value=[{"id": "ad-guard-world"}]):
                return checks.telemetry_hits(matcher, groups, reviewed)

        put("ad-guard-world", [])
        for key in (source, pack):
            put(key, [("domain_suffix", host)])
        self.assertEqual(active(), {host: pack, child: pack})
        put("ad-guard-world", [("domain", host)])
        self.assertEqual(active(), {child: pack})
        put("ad-guard-world", [])
        for key in (source, pack):
            put(key, [("domain", host)])
        self.assertEqual(active(), {host: pack})
        put(source, [])
        with self.assertRaisesRegex(ValueError, "combined"):
            active()
        put(pack, [])
        self.assertEqual(active(), {})
        put(source, [("domain_suffix", host)])
        with self.assertRaisesRegex(ValueError, "Lost"):
            active()
        put(pack, [("domain_suffix", "moomoo.com")])
        with self.assertRaisesRegex(ValueError, "broader"):
            active()

    def test_balanced_scoped_term_cannot_mask_other_matches(self):
        host, parent = "collect.my.moomoo.com", "my.moomoo.com"
        child = regional.CHILD + host
        reviewed = checks.load_protection()
        layers = ("global-pro", "balanced-combined")
        groups = {k: {"shards": [{"id": k + suffix} for suffix in ("-001", "-002")]} for k in layers}
        matcher = Matcher(None, [])
        scoped = [("domain_suffix", host)]

        def active(layer, extra, separate=False):
            for key in layers:
                matcher.cache[key + "-001", "names"] = DomainSet(scoped)
                matcher.cache[key + "-002", "names"] = DomainSet([])
            suffix = "-002" if separate else "-001"
            matcher.cache[layer + suffix, "names"] = DomainSet([extra] if separate else [*scoped, extra])
            with patch.object(checks, "require_guards", return_value=[]):
                return checks.telemetry_hits(matcher, groups, reviewed)

        for layer in layers:
            for extra in (("domain", parent), ("domain_suffix", "login." + parent),
                          ("domain_regex", r"^login\.my\.moomoo\.com$")):
                with self.subTest(layer=layer, unrelated=extra):
                    self.assertEqual(active(layer, extra), {host: "balanced-combined-001",
                                                            child: "balanced-combined-001"})
            for extra in (("domain_suffix", parent), ("domain_suffix", "." + parent),
                          ("domain_suffix", "." + host), ("domain_keyword", parent),
                          ("domain_regex", r"\.my\.moomoo\.com$")):
                for separate in (False, True):
                    with self.subTest(layer=layer, term=extra, separate=separate):
                        with self.assertRaisesRegex(ValueError, "broader.*" + layer):
                            active(layer, extra, separate)

    def test_balanced_telemetry_cannot_suppress_other_profiles_or_brands(self):
        host, pack = "collect.sg.moomoo.com", "balanced-combined-002"

        def run(profile="preset", name=host, owner=pack, action="reject", dns=None):
            matcher = Mock()
            matcher.evaluate.side_effect = [(owner, action), dns or (owner, "reject")]
            return checks.replay(matcher, {}, profile, {name: "proxy"}, {}, {host: pack})

        for profile in checks.BALANCED_PROFILES:
            self.assertEqual(run(profile)["reject"], 1)
        for invalid in ({"profile": "baseline"}, {"profile": "strict"}, {"profile": "heavy-strict"},
                        {"owner": "balanced-combined-001"}, {"owner": "phishing-active-001"},
                        {"name": "moomoo.com"}, {"name": "login.sg.moomoo.com"},
                        {"dns": (pack, "remote")}, {"owner": "PfFutu", "action": "proxy",
                                                    "dns": ("PfFutu", "remote")}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                run(**invalid)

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
