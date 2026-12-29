"""A new app selector must never create a filter exemption."""
from unittest import TestCase
from unittest.mock import MagicMock, patch

from routing_rules.extensions import protection
from routing_rules.extensions.build import directions
from routing_rules.extensions.catalog import SERVICES, service_terms
from routing_rules.mainland.policy import DomainSet, suffixes
from routing_rules.policy.app_endpoints import exact_hosts


def signal_terms(spec):
    # Supply the unrelated community entry separately from the new exact host.
    with patch("routing_rules.extensions.catalog.dlc_lines", return_value=[["signal.org"]]) as dlc:
        result = service_terms(None, None, spec)
    dlc.assert_called_once_with(None, "signal")
    return result


class AppExtensionTests(TestCase):
    def projection(self, key, source):
        rows, info = service_terms(None, None, SERVICES[key])
        self.assertEqual(info["source"], source)
        self.assertEqual(info["policy"], "proxy")
        self.assertEqual(directions(key, info), ["default", "hy2"])
        return DomainSet(rows)

    def test_private_cloud_compute_exact_boundary(self):
        apple = self.projection("apple-intelligence", "https://support.apple.com/en-us/101555")
        self.assertIn("cp4.cloudflare.com", apple.exact)
        # Keep the four prior V2Fly data/apple-intelligence names alongside the new Apple host.
        for host in ("apple-relay.apple.com", "apple-relay.cloudflare.com",
                     "apple-relay.fastly-edge.com", "apple-relay.mask.apple-dns.net"):
            self.assertIn(host, apple.exact)
        for host in ("cloudflare.com", "cp40.cloudflare.com", "child.cp4.cloudflare.com",
                     "cp4.cloudflare.com.example.org", "api.cloudflare.com", "mask.icloud.com",
                     "mask-api.icloud.com", "account.apple.com"):
            with self.subTest(host=host):
                self.assertFalse(apple.matches(host, suffixes(host)))

    def test_taptap_overseas_login_preserves_mainland_and_store_boundaries(self):
        overseas = self.projection("games-taptap-global",
                                   "https://developer.taptap.cn/docs/en/sdk/taptap-login/taptap-oauth/")
        self.assertIn("open.tapapis.com", overseas.exact)
        self.assertTrue(overseas.matches("www.taptap.io", suffixes("www.taptap.io")))
        for host in ("open.tapapis.cn", "tapapis.com", "child.open.tapapis.com", "api.tapapis.com",
                     "open.tapapis.com.example.org", "www.taptap.cn", "www.taptap.com", "cdn.tapimg.com"):
            with self.subTest(host=host):
                self.assertFalse(overseas.matches(host, suffixes(host)))
        rows, info = service_terms(None, None, SERVICES["games-taptap-cn"])
        mainland = DomainSet(rows)
        self.assertEqual(info["policy"], "direct")
        self.assertTrue(mainland.matches("www.taptap.cn", suffixes("www.taptap.cn")))
        self.assertFalse(mainland.matches("open.tapapis.com", suffixes("open.tapapis.com")))

    def test_signal_verification_keeps_messaging_suffixes_and_only_adds_the_apex(self):
        spec = SERVICES["im-signal"]
        rows, info = signal_terms(spec)
        prior, _ = signal_terms({**spec, "exact": []})
        self.assertEqual(rows - prior, {("domain", "signalcaptchas.org")})
        self.assertFalse(prior - rows)
        self.assertEqual((info["family"], info["policy"]), ("messaging", "proxy"))
        self.assertEqual(directions("im-signal", info), ["default", "hy2"])
        signal = DomainSet(rows)
        for host in ("signalcaptchas.org", "chat.signal.org", "www.signal.art", "www.signal.group",
                     "www.signal.link", "www.signal.me", "www.signal.tube"):
            with self.subTest(host=host):
                self.assertTrue(signal.matches(host, suffixes(host)))
        for host in ("www.signalcaptchas.org", "signalcaptchas.org.example.org", "notsignalcaptchas.org",
                     "signalcaptcha.org", "signal-captchas.org"):
            with self.subTest(host=host):
                self.assertFalse(signal.matches(host, suffixes(host)))


class ExactServiceProtection(TestCase):
    tap = "open.tapapis.com"
    apple = "cp4.cloudflare.com"
    minecraft = "login.minecrafteduservices.com"
    signal = "signalcaptchas.org"
    specs = {s["id"]: s for s in protection.LOCK["blocklists"]}

    def guard(self, extra=None, *, groups=None, extensions=True):
        if groups is None:
            groups = {"PfAppleIntelligence": self.apple, "PfXbox": self.minecraft, "PfMojang": self.minecraft}
        services = dict(extra or {})
        if extensions:
            for key in ("games-taptap-global", "apple-intelligence"):
                services[key] = service_terms(None, None, SERVICES[key])
            services["im-signal"] = signal_terms(SERVICES["im-signal"])
        core = MagicMock()
        core.by_id = groups
        core.rows.side_effect = lambda k: {("domain", groups[k])} if k in groups else set()
        # Use the real game_keys lookup for both community inclusions and Xbox.
        with (patch("routing_rules.extensions.catalog.dlc_lines", return_value=[["include:mojang"]]),
              patch.object(protection, "tags", return_value={}),
              patch.object(protection, "SHARED", ())):
            return protection.Protect(core, services, None)

    def abp(self, guard, key, *hosts):
        spec = {**self.specs[key], "count": len(hosts)}
        return protection.parse_list(spec, ["||" + h + "^" for h in hosts], guard)[0]

    def phishing(self, guard, hosts, exception="unused.example.org"):
        spec = {**self.specs["phishing-active"], "count": len(hosts), "exceptions": {"count": 1}}
        return protection.active_phishing(spec, hosts, [exception], guard)

    def test_extensions_and_core_hosts_only_add_review_checks(self):
        self.assertEqual(self.guard(groups={}).reviewed_exact, {self.tap, self.apple, self.signal})
        for key, host in (("PfMojang", self.minecraft), ("PfXbox", self.minecraft),
                          ("PfAppleIntelligence", self.apple)):
            with self.subTest(key=key):
                single = self.guard(groups={key: host}, extensions=False)
                self.assertEqual(single.reviewed_exact, {host})
                self.assertFalse(single.overlaps(host))
        guard = self.guard()
        self.assertEqual(guard.reviewed_exact, {self.tap, self.apple, self.minecraft, self.signal})
        self.assertTrue(guard.overlaps("www.taptap.io"))
        self.assertTrue(guard.overlaps("apple-relay.cloudflare.com"))
        self.assertTrue(guard.overlaps("chat.signal.org"))
        for host in guard.reviewed_exact:
            self.assertNotIn(host, guard.exact | guard.suffix)
            self.assertFalse(guard.overlaps(host))
            self.assertFalse(guard.overlaps("child." + host))

    def test_every_independent_threat_must_stop_on_any_app_even_without_a_service_pack(self):
        hosts = exact_hosts()
        names = {p for host in hosts for p in suffixes(host) if "." in p}
        # Exercise both an unprotected host and a separate service which would
        # otherwise silently subtract that host or an ancestor from a filter.
        other = {"legacy": ({("domain", h) for h in hosts}, {"family": "development"})}
        for extra in (None, other):
            guard = self.guard(extra, groups={}, extensions=False)
            self.assertFalse(guard.reviewed_exact)
            for key in ("threat-mini", "threat-medium", "fraud", "badware-hoster"):
                for name in names:
                    with self.subTest(key=key, name=name, overlap=bool(extra)):
                        with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                            self.abp(guard, key, name, "other.example.org")
            for host in hosts:
                with self.subTest(key="phishing-active", host=host, overlap=bool(extra)):
                    with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                        self.phishing(guard, [host, "one.example.org", "two.example.org", "three.example.org"])

    def test_threat_checks_do_not_extend_ads_or_convert_exact_phishing_to_suffixes(self):
        guard = self.guard(groups={}, extensions=False)
        host = "trial.cn-hongkong.maas.aliyuncs.com"
        parent = "cn-hongkong.maas.aliyuncs.com"
        other = ["child." + host, "vpc." + parent, host + ".example.org", "unrelated.example.org",
                 "one.example.org", "two.example.org"]
        for key in ("threat-mini", "threat-medium", "fraud", "badware-hoster"):
            self.assertEqual(self.abp(guard, key, *other), {("domain_suffix", h) for h in other})
        rows, stats = self.phishing(guard, [parent, *other, host], exception=host)
        self.assertEqual(stats["source_exceptions"], 2)
        self.assertEqual(rows, {("domain", h) for h in [parent, *other[1:]]})
        for key in ("global-pro", "global-pro-plus", "cn-app-lite", "popup", "doh-names"):
            self.assertEqual(self.abp(guard, key, host, "unrelated.example.org"),
                             {("domain_suffix", host), ("domain_suffix", "unrelated.example.org")})

    def test_source_phishing_exceptions_never_exempt_a_different_threat_feed(self):
        guard = self.guard()
        other = ["one.example.org", "two.example.org", "three.example.org"]
        for parent in ("cloudflare.com", "chinamobile.com"):
            for host in exact_hosts():
                if not host.endswith("." + parent):
                    continue
                with self.subTest(host=host):
                    rows, stats = self.phishing(guard, [host, *other], exception=parent)
                    self.assertEqual(rows, {("domain", h) for h in other})
                    self.assertEqual(stats["source_exceptions"], 1)
                    with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                        self.phishing(guard, [host, *other])
                    with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                        self.abp(guard, "threat-mini", parent, *other)

    def test_no_change_to_preexisting_filter_exemptions(self):
        prior = {"im-signal": signal_terms({**SERVICES["im-signal"], "exact": []})}
        for key, host in (("games-taptap-global", self.tap), ("apple-intelligence", self.apple)):
            spec = dict(SERVICES[key])
            spec["exact"] = [h for h in spec["exact"] if h != host]
            prior[key] = service_terms(None, None, spec)
        before = self.guard(prior, groups={}, extensions=False)
        after = self.guard()
        self.assertEqual(before.reviewed_exact, set())
        for name in ("exact", "suffix", "ancestors", "locked_suffix", "tenant_anchors", "tenant_zones"):
            self.assertEqual(getattr(before, name), getattr(after, name), name)

    def test_legacy_and_independent_wider_protections_still_win(self):
        child = "child." + self.tap
        self.assertTrue(self.guard(groups={"PfXbox": self.tap}).overlaps(child))
        for family, kind, name in (("games", "domain", self.tap), ("messaging", "domain", self.tap),
                                   ("development", "domain_suffix", "tapapis.com")):
            with self.subTest(family=family):
                other = {"another": ({(kind, name)}, {"family": family})}
                guard = self.guard(other)
                self.assertTrue(guard.overlaps(child))
                self.assertEqual(self.abp(guard, "global-pro", self.tap, child, "other.example.org"),
                                 {("domain_suffix", "other.example.org")})
                with self.assertRaisesRegex(ValueError, "review"):
                    self.abp(guard, "threat-mini", self.tap, "other.example.org")

    def test_exact_parent_protected_by_another_service_is_still_held(self):
        parent = "tapapis.com"
        guard = self.guard({"other": ({("domain", parent)}, {"family": "development"})})
        accepted = ["child." + self.tap, "api." + parent, "other.example.org"]
        rows, stats = self.phishing(guard, [parent, *accepted])
        self.assertEqual(rows, {("domain", h) for h in accepted})
        self.assertEqual(stats["held_anchor"], 1)

    def test_suffix_conflicts_stop_instead_of_erasing_unlisted_children(self):
        guard = self.guard()
        for key in ("global-pro", "global-pro-plus", "cn-app-lite", "popup", "native-apple",
                    "bypass-strict", "doh-names", "threat-mini", "threat-medium", "fraud", "badware-hoster"):
            for host in (self.tap, self.apple, self.minecraft, self.signal, "tapapis.com", "minecrafteduservices.com"):
                with self.subTest(key=key, host=host), self.assertRaisesRegex(ValueError, "review"):
                    self.abp(guard, key, host, "other.example.org")
            # A pre-existing Apple service already protects the Cloudflare parent from ads.
            if key in ("threat-mini", "threat-medium", "fraud", "badware-hoster"):
                with self.subTest(key=key), self.assertRaisesRegex(ValueError, "review"):
                    self.abp(guard, key, "cloudflare.com", "other.example.org")
            other = ["child." + h for h in guard.reviewed_exact] + ["openlog.tapapis.com", "api.tapapis.com"]
            self.assertEqual(self.abp(guard, key, *other), {("domain_suffix", h) for h in other})

    def test_phishing_checks_only_actual_matches_after_upstream_exceptions(self):
        guard = self.guard()
        accepted = ["tapapis.com", "minecrafteduservices.com", "openlog.tapapis.com", "api.tapapis.com"]
        accepted.extend("child." + host for host in guard.reviewed_exact)
        for host in guard.reviewed_exact:
            with self.subTest(host=host), self.assertRaisesRegex(ValueError, "review"):
                self.phishing(guard, [host, *accepted])
            rows, stats = self.phishing(guard, [host, *accepted], exception=host)
            self.assertEqual(rows, {("domain", h) for h in accepted if h != "child." + host})
            self.assertEqual(stats["source_exceptions"], 2)
