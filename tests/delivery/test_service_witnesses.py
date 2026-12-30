from unittest import TestCase
from unittest.mock import Mock

from routing_rules.checks.public_services import accept, load_cases, replay, validate


class PublicServiceChecks(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = {row["host"]: row for row in load_cases()}

    def test_guarded_witness_evidence_cannot_be_substituted(self):
        from routing_rules.security.guard_evidence import SERVICE_SCOPES
        protected = {host: url for _, url, names in SERVICE_SCOPES.values()
                     for host in names if host in self.cases}
        self.assertGreaterEqual(len(protected), 15)
        for host, link in protected.items():
            case = self.cases[host]
            with self.subTest(host=host):
                self.assertEqual((case["scope"], case["evidence"]), ("endpoint", link))
                with self.assertRaises(ValueError):
                    validate({**case, "evidence": "https://unrelated.example/docs"})
                with self.assertRaises(ValueError):
                    validate({**case, "scope": "origin", "evidence": "https://" + host + "/"})

    def test_adobe_services_follow_the_platform_after_ad_guards(self):
        from routing_rules.security.guard_evidence import inventory

        for host in ("assets.adobe.com", "secure.na2.adobesign.com",
                     "dc-genai-access-provisioning-api.adobe.io", "app.marketo.com"):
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

    def test_zoho_workspaces_are_proxy_endpoints_without_filter_overrides(self):
        url = "https://www.zoho.com/analytics/help/zohoanalytics-ip-address.html"
        for host in ("analytics.zoho.com", "analytics.zoho.eu", "analytics.zoho.in"):
            with self.subTest(host=host):
                case = self.cases[host]
                self.assertEqual(case, {"host": host, "expect": "proxy", "scope": "endpoint", "evidence": url})
                for change in ({"evidence": url + "?region=eu"}, {"evidence": url + "#copy"},
                               {"strict_filter": "global-pro"}, {"overlay": "apple-metrics"}):
                    with self.assertRaises(ValueError):
                        validate({**case, **change})
                for profile in ("baseline", "strict", "preset", "balanced", "balanced-cn",
                                "balanced-strict", "heavy-strict", "desktop"):
                    owner = "PfZoho" if profile == "desktop" else "PfDomainsWorld"
                    matcher = Mock()
                    matcher.evaluate.side_effect = [(owner, "proxy"), (owner, "remote")]
                    self.assertEqual(replay(matcher, {}, profile, [case]), {"proxy": 1})
                    with self.assertRaises(ValueError):
                        accept(case, profile, owner, "direct")
                    with self.assertRaisesRegex(ValueError, "unexpectedly blocked"):
                        accept(case, profile, "balanced-combined-001", "reject")

    def test_approved_services_and_pinned_document_queries(self):
        from routing_rules.security.guard_evidence import inventory
        groups = {
            "proxy": ("sdkgw.us1.twilio.com", "amplitude.zendesk.com", "gethelp.amplitude.com",
                      "www.planning-analytics.cloud.ibm.com"),
            "direct": ("open.snssdk.com", "shouji.sogou.com", "live-api.immomo.com",
                       "honorsearch-drcn.hiboard.hihonorcloud.com", "ru-api.xmpush.global.xiaomi.com",
                       "idmb-api.xmpush.global.xiaomi.com", "fr-api.xmpush.global.xiaomi.com"),
        }
        for direction, names in groups.items():
            for host in names:
                case = self.cases[host]
                self.assertIn(host, inventory())
                self.assertEqual((case["expect"], case["scope"]), (direction, "endpoint"))
                if "?" in case["evidence"]:
                    with self.assertRaises(ValueError):
                        validate({**case, "evidence": case["evidence"] + "&extra=1"})
                    with self.assertRaises(ValueError):
                        validate({**case, "host": "other.example.com"})

    def test_httpdns_management_witness_preserves_strict_bypass_control(self):
        from routing_rules.checks.public_services import check_app_cases

        host = "httpdns-api.aliyuncs.com"
        case = self.cases[host]
        self.assertEqual(case, {"host": host, "expect": "direct", "scope": "endpoint",
                                "evidence": "https://help.aliyun.com/zh/document_detail/435292.html",
                                "strict_filter": "bypass-strict"})
        for profile in ("baseline", "strict", "preset", "balanced", "balanced-cn", "balanced-strict", "desktop"):
            accept(case, profile, "httpdns-cn", "direct")
            with self.assertRaises(ValueError):
                accept(case, profile, "PfDomainsCn", "direct")
            with self.assertRaises(ValueError):
                accept(case, profile, "bypass-strict-001", "reject")
        accept(case, "heavy-strict", "bypass-strict-001", "reject")
        for owner in ("global-pro-001", "balanced-combined-004", "phishing-active-001", "threat-mini-001",
                      "threat-medium-001", "bypass-strict-fake", "doh-names-001"):
            with self.subTest(owner=owner), self.assertRaises(ValueError):
                accept(case, "heavy-strict", owner, "reject")
        with self.assertRaises(ValueError):
            validate({**case, "strict_filter": "global-pro"})
        old = [c for c in self.cases.values() if c["host"] != host]
        with self.assertRaisesRegex(ValueError, "httpdns-api"):
            check_app_cases(old)
        with self.assertRaisesRegex(ValueError, "httpdns-api"):
            check_app_cases([*old, {**case, "expect": "observe"}])

    def test_device_filters_are_not_a_general_bypass_for_ads(self):
        from routing_rules.checks.public_services import NATIVE_ENDPOINTS
        for host, group in NATIVE_ENDPOINTS.items():
            case = self.cases[host]
            accept(case, "heavy-strict", group + "-001", "reject")
            with self.assertRaises(ValueError):
                validate({**case, "strict_filter": "balanced-combined"})
            for profile, owner in (("preset", group), ("desktop", group), ("heavy-strict", "global-pro"),
                                   ("heavy-strict", "balanced-combined"), ("heavy-strict", "native-other")):
                with self.assertRaisesRegex(ValueError, "unexpectedly blocked"):
                    accept(case, profile, owner + "-001", "reject")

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
