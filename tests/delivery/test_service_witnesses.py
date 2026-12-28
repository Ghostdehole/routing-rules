from unittest import TestCase
from unittest.mock import Mock

from routing_rules.checks.public_services import accept, load_cases, replay, validate


class PublicServiceChecks(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = {row["host"]: row for row in load_cases()}

    def test_adobe_assets_and_sign_follow_the_platform_after_ad_guards(self):
        from routing_rules.security.guard_evidence import inventory

        for host in ("assets.adobe.com", "secure.na2.adobesign.com"):
            with self.subTest(host=host):
                case = self.cases[host]
                self.assertEqual((case["expect"], case["scope"]), ("proxy", "endpoint"))
                self.assertIn(host, inventory())
                for profile in ("baseline", "strict", "preset", "balanced", "balanced-cn",
                                "balanced-strict", "heavy-strict", "desktop"):
                    accept(case, profile, "PfAdobe", "proxy")
                    with self.assertRaisesRegex(ValueError, "unexpectedly blocked"):
                        accept(case, profile, "balanced-combined-001", "reject")
                    for owner in ("Final", "PfGoogle"):
                        with self.subTest(profile=profile, owner=owner):
                            matcher = Mock()
                            matcher.evaluate.side_effect = [(owner, "proxy"), (owner, "remote")]
                            with self.assertRaisesRegex(ValueError, "expected PfAdobe"):
                                replay(matcher, {}, profile, [case])

    def test_no_private_metadata_or_unscoped_claims(self):
        base = self.cases["www.bilibili.com"]
        for update in ({"origin_device": "redacted"}, {"evidence": "https://example.org/?token=example"},
                       {"scope": "notbilibili.com"}, {"scope": "com.cn"},
                       {"strict_filter": "dynamic-hosts"}):
            with self.subTest(fields=list(update)), self.assertRaises(ValueError):
                validate({**base, **update})

    def test_matching_actions_do_not_hide_wrong_owner(self):
        matcher = Mock()
        matcher.evaluate.side_effect = [("PfWechat", "direct"), ("PfDomesticRegion", "adg")]
        with self.assertRaisesRegex(ValueError, "disagrees"):
            replay(matcher, {}, "preset", [self.cases["servicewechat.com"]])
        matcher.evaluate.side_effect = [("PfApple", "proxy"), ("PfApple", "adg")]
        with self.assertRaisesRegex(ValueError, "disagrees"):
            replay(matcher, {}, "desktop", [self.cases["account.apple.com"]])

    def test_overlay_exceptions_are_not_general_block_exceptions(self):
        case = self.cases["sunlogin.oray.com"]
        accept(case, "heavy-strict", "dynamic-hosts-001", "reject")
        for profile, layer in (("preset", "dynamic-hosts-001"), ("desktop", "balanced-combined-004"),
                               ("heavy-strict", "phishing-active-001"), ("heavy-strict", "dynamic-hosts-fake")):
            with self.assertRaisesRegex(ValueError, "unexpectedly blocked"):
                accept(case, profile, layer, "reject")
        with self.assertRaises(ValueError):
            accept(self.cases["account.apple.com"], "heavy-strict", "native-apple-001", "reject")
        with self.assertRaises(ValueError):
            accept(self.cases["metrics.icloud.com"], "desktop", "phishing-active-001", "reject")

    def test_mesh_and_stun_are_profile_specific(self):
        control = self.cases["login.tailscale.com"]
        accept(control, "balanced-cn", "mesh-tailscale-001", "direct")
        with self.assertRaises(ValueError):
            accept(control, "desktop", "mesh-tailscale-001", "direct")
        with self.assertRaises(ValueError):
            accept(control, "balanced-cn", "PfDomesticRegion", "direct")
        stun = self.cases["stun.l.google.com"]
        accept(stun, "strict", "rtc-world-reject", "reject")
        for profile in ("preset", "desktop"):
            with self.assertRaises(ValueError):
                accept(stun, profile, "rtc-world-reject", "reject")

    def test_observe_allows_region_changes_but_detects_false_positives(self):
        case = next(c for c in self.cases.values() if c["expect"] == "observe")
        for action in ("direct", "proxy"):
            accept(case, "desktop", "region", action)
        with self.assertRaises(ValueError):
            accept(case, "desktop", "balanced-combined-001", "reject")
