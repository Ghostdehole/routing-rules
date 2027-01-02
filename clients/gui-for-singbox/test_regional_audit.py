"""Check that new region/brand collisions surface even without a ledger change."""
import re
import unittest
from unittest.mock import call, patch

from domain_replay import first_hits, matches
from edition import HERE
from first_hit import decode_domains, exercise_regions, mock_direct, proxy_samples
from loopback import HOST, LOCAL, REMOTE
from regional_audit import audit, compact_profile, compare, overlap_hosts, telemetry_hits
from routing_rules.policy.regional import CHILD
from test_reviewed_desktop import data, names, profile


class RegionalCollisionTests(unittest.TestCase):
    def test_only_stale_pushes_pin_all_tables_before_desktop_replay(self):
        workflow = (HERE.parents[1] / ".github/workflows/gui-for-singbox.yml").read_text(encoding="utf-8")
        push = workflow.split('if [[ "$GITHUB_EVENT_NAME" == push ]]; then', 1)[1]
        guard, replay = push.split('if [[ "$shipped" != "$GITHUB_SHA" ]]; then', 1)
        self.assertIn('.target_commitish', guard)
        self.assertIn('^[0-9a-f]{40}$', guard)
        replay = replay.split("\n            fi", 1)[0]
        fetch, install = replay.split('unset GH_TOKEN', 1)
        for policy, filename in (("public-services", "services"), ("regional", "regional"),
                                 ("route-dns-cases", "routes"), ("public-web", "web")):
            endpoint = f"repos/Ghostdehole/routing-rules/contents/policies/{policy}.json?ref=$shipped"
            self.assertIn(endpoint, fetch)
            self.assertIn(f'> "$RUNNER_TEMP/shipped-{filename}.json"', fetch)
            copy = f'cp "$RUNNER_TEMP/shipped-{filename}.json" policies/{policy}.json'
            self.assertEqual(workflow.count(copy), 1)
            for check in ("validate_cases(", "regional.project(", "regional.witnesses(",
                          "validate_routes(", "public_web.validate(", "public_web.check_cases(",
                          "validate_web_cases(routes, web)"):
                self.assertLess(install.index(check), install.index(copy))
        self.assertIn('--require-reviewed --published-by "$PUBLISH_SHA" "$PUBLISH_RUN" "$PUBLISH_ATTEMPT"', workflow)

    def test_only_a_live_approved_ad_shard_can_mask_a_regional_binding(self):
        host = "collect.site.test"
        protection = {"balanced_telemetry": [host]}
        key = "balanced-combined-002"
        decoded = {"ad-guard-cn": data(), "ad-guard-world": data(), key: data(host)}
        self.assertEqual(telemetry_hits(decoded, protection), {host: key, CHILD + host: key})
        decoded["ad-guard-cn"] = data(exact=[host])
        self.assertEqual(telemetry_hits(decoded, protection), {CHILD + host: key})
        decoded[key] = data("site.test")
        with self.assertRaisesRegex(ValueError, "broader"):
            telemetry_hits(decoded, protection)
        decoded[key] = data()
        decoded["global-pro-plus-002"] = data(host)
        self.assertEqual(telemetry_hits(decoded, protection), {})

    def test_telemetry_suffix_must_not_hide_a_parent_blocking_siblings(self):
        host, sibling = "collect.my.brand.test", "download.my.brand.test"
        protection = {"balanced_telemetry": [host]}
        key = "balanced-combined-001"
        decoded = {"ad-guard-cn": data(), "ad-guard-world": data(), key: data(host),
                   "PfBrand": data("brand.test"), "reviewed-cn": data(),
                   "reviewed-world-specific": data()}
        for manual in (False, True):
            with self.subTest(manual=manual):
                config = profile(manual)
                decoded[key] = data(host)
                before = first_hits(config, decoded)
                self.assertEqual(before(host), (key, "reject"))
                self.assertEqual(before(sibling), ("PfBrand", "proxy"))
                decoded[key] = data(host, "my.brand.test")
                after = first_hits(config, decoded)
                self.assertEqual(after(host), (key, "reject"))
                self.assertEqual(after(sibling), (key, "reject"))
                with self.assertRaisesRegex(ValueError, "broader"):
                    telemetry_hits(decoded, protection)

    def test_telemetry_checks_every_matching_term_and_shard(self):
        host = "collect.my.brand.test"
        protection = {"balanced_telemetry": [host]}
        guards = {"ad-guard-cn": data(), "ad-guard-world": data()}
        for group in ("balanced-combined", "global-pro"):
            key, other = group + "-001", group + "-002"
            exact = data("other.my.brand.test", exact=[host, "my.brand.test"])
            self.assertEqual(telemetry_hits({**guards, key: exact}, protection), {host: key})
            approved = data(host, exact=[host])
            self.assertEqual(telemetry_hits({**guards, key: approved}, protection),
                             {host: key, CHILD + host: key})
            with self.assertRaisesRegex(ValueError, "duplicate"):
                telemetry_hits({**guards, key: approved, other: data(exact=[host])}, protection)
            with self.assertRaisesRegex(ValueError, "broader"):
                telemetry_hits({**guards, key: data("." + host)}, protection)
            for parent in ("my.brand.test", ".my.brand.test", "brand.test"):
                for shards in ({key: data(parent, exact=[host, CHILD + host])},
                               {key: approved, other: data(parent)},
                               {other: data(parent), key: approved}):
                    with self.subTest(group=group, parent=parent, shards=list(shards)):
                        with self.assertRaisesRegex(ValueError, "broader"):
                            telemetry_hits({**guards, **shards}, protection)
            pattern = data(host)
            pattern["r"].add(re.compile(r"\.my\.brand\.test$"))
            with self.assertRaisesRegex(ValueError, "broader"):
                telemetry_hits({**guards, key: pattern}, protection)

    def test_strict_suffix_never_claims_the_apex_or_a_similar_label(self):
        sets = {"reviewed-cn": data(".brand.test"), "PfBrand": data("brand.test"),
                "reviewed-world-specific": data(), "balanced-combined-001": data(),
                "ad-guard-cn": data(), "ad-guard-world": data()}
        verdict = first_hits(profile(), sets)
        self.assertEqual(verdict("brand.test"), ("PfBrand", "proxy"))
        self.assertEqual(verdict("a.b.brand.test"), ("reviewed-cn", "direct"))
        self.assertEqual(verdict("otherbrand.test"), ("Final", "proxy"))
        self.assertEqual(overlap_hosts(sets, {"PfBrand"}, {"reviewed-cn"}), {CHILD + "brand.test"})
        order = ["reviewed-cn", "PfBrand"]
        self.assertEqual(proxy_samples(order, order, sets), {
            "reviewed-cn": "rr-witness.brand.test", "PfBrand": "brand.test"})

    def test_regex_case_is_explicit_in_the_decoded_binary(self):
        rows = [{"domain_regex": [r"^UPPER\.test$", r"(?i)^FOLDED\.test$", r"^\w+\.ascii$"]}]
        raw = decode_domains("fixture", rows)
        self.assertFalse(matches("upper.test", raw))
        self.assertTrue(matches("folded.test", raw))
        self.assertTrue(matches("alpha.ascii", raw))
        self.assertFalse(matches("é.ascii", raw))
        with self.assertRaisesRegex(ValueError, "Unsupported"):
            decode_domains("fixture", [{"domain": "home.test", "port": 443}])

    def test_nested_scopes_both_ways_and_no_partial_label_matches(self):
        sets = {"b": data("brand.test", "service.cn.test", "notcn.test",
                          exact=["exact.cn.test", "child.apex.test"]),
                "d": data("domestic.brand.test", "cn.test", exact=["one.brand.test", "apex.test"])}
        self.assertEqual(overlap_hosts(sets, {"b"}, {"d"}), {
            "domestic.brand.test", CHILD + "domestic.brand.test", "one.brand.test",
            "service.cn.test", CHILD + "service.cn.test", "exact.cn.test"})

    def test_same_root_does_not_turn_an_exact_hit_into_a_subtree(self):
        sets = {"b": data("apex.test"), "d": data(exact=["apex.test"])}
        self.assertEqual(overlap_hosts(sets, {"b"}, {"d"}), {"apex.test"})
        sets["d"]["r"].add(re.compile(r"^[a-z-]+\.apex\.test$"))
        self.assertEqual(overlap_hosts(sets, {"b"}, {"d"}), {"apex.test", CHILD + "apex.test"})

    def test_new_direction_drift_is_not_ignored(self):
        def expected(_):
            return "domestic", "direct"
        compare({"a.test"}, lambda _: ("local", "direct"), expected)
        with self.assertRaisesRegex(ValueError, "a.test"):
            compare({"a.test"}, lambda _: ("brand", "proxy"), expected)

    def test_reference_preserves_guards_and_uses_catalog_order(self):
        cfg = profile()
        for section in ("route", "dns"):
            for name in ("PfAdsSafe", "fallback"):
                target = {"outbound": "direct"} if section == "route" else {"server": "Local-DNS"}
                cfg[section]["rules"].append(dict(action="route", clash_mode="rule",
                                                  rule_set=[names(name)], **target))
        plan = [[key, "names", "direct", "unused"] for key in ("PfAdsSafe", "folded", "fallback")]
        subset = compact_profile(cfg, plan, {"folded.names": ["fallback.names"]})
        sets = {"balanced-combined-001": data("tracker.test"), "ad-guard-cn": data(),
                "ad-guard-world": data(), "PfAdsSafe": data(), "fallback": data("test")}
        hit = first_hits(subset, sets)
        self.assertEqual(hit("tracker.test"), ("balanced-combined-001", "reject"))
        self.assertEqual(hit("normal.test"), ("fallback", "direct"))
        self.assertEqual(hit("not.testx"), ("Final", "proxy"))


class RegionalLoopbackTests(unittest.TestCase):
    @patch("first_hit.probe")
    @patch("first_hit.lookup")
    def test_every_automatic_path_and_manual_exit_for_one_selector(self, lookup, probe):
        brand, local, child = "service.invalid", "cn.service.invalid", "api.cn.service.invalid"
        source = {"desktop": "PfBrand", "router": "PfDomainsCn", "purpose": "fixture",
                  "reason": "test only", "confidence": "high", "sources": ["https://service.invalid/"]}
        spec = {"schema": 1, "basis": "rules-202601010000-000000000000", "boundaries": [],
                "decisions": [dict(source, kind="exact", value=brand, target="proxy"),
                              dict(source, kind="suffix", value=local, target="direct"),
                              dict(source, kind="exact", value=child, target="proxy")]}
        sets = {"PfBrand": data(brand), "reviewed-cn": data(local),
                "reviewed-world-specific": data(exact=[child]), "PfAdsSafe": data(),
                "balanced-combined-001": data(), "ad-guard-cn": data(), "ad-guard-world": data()}
        normal, manual = profile(), profile(True)
        for cfg in (normal, manual):
            for section in ("route", "dns"):
                reject = dict(action="reject") if section == "route" else dict(action="predefined", rcode="NXDOMAIN")
                cfg[section]["rules"].insert(1, dict(clash_mode="rule", rule_set=[names("PfAdsSafe")], **reject))
        plan = [["PfAdsSafe", "names", "reject", ""], ["reviewed-world-specific", "names", "default", ""],
                ["reviewed-cn", "names", "direct", ""]]
        automatic = first_hits(normal, sets)
        with patch("regional_audit.regional.load_policy", return_value=spec), \
                patch("regional_audit.load_protection", return_value={"protected": [], "balanced_telemetry": []}):
            report, samples = audit(normal, sets, {"PfBrand": "brand"}, plan, {}, automatic, first_hits(manual, sets))
            # A changed owner can leave every automatic answer and SRS term identical.
            # The replay must still reject the wrong batch's manual expectation.
            newer = dict(spec, decisions=[dict(row, desktop="PfNewBrand") for row in spec["decisions"]])
            with patch("regional_audit.regional.load_policy", return_value=newer), \
                    self.assertRaisesRegex(ValueError, "Regional routing .*PfNewBrand"):
                audit(normal, sets, {"PfBrand": "brand"}, plan, {}, automatic, first_hits(manual, sets))
        self.assertEqual((report["selectors"], report["selector_paths"]), (1, 3))
        self.assertEqual(samples, {("PfBrand", name) for name in (brand, local, child)})
        ports = {"b": 40101}
        exercise_regions(ports, samples, automatic=automatic)
        exercise_regions(ports, samples)
        self.assertEqual(lookup.call_args_list, [
            call(ports, child, REMOTE), call(ports, local, LOCAL), call(ports, brand, REMOTE),
            call(ports, child, REMOTE), call(ports, local, REMOTE), call(ports, brand, REMOTE)])
        self.assertEqual(probe.call_args_list, [
            call(ports, child, "a", port=443), call(ports, local, "b", port=443),
            call(ports, brand, "PfBrand", port=443), call(ports, child, "PfBrand", port=443),
            call(ports, local, "PfBrand", port=443), call(ports, brand, "PfBrand", port=443)])

        sets["balanced-combined-001"] = data(exact=[child])
        proof = {"protected": [], "balanced_telemetry": [child]}
        with patch("regional_audit.regional.load_policy", return_value=spec), \
                patch("regional_audit.load_protection", return_value=proof):
            def validate(selected, control=manual):
                return audit(normal, sets, {"PfBrand": "brand"}, plan, {}, first_hits(normal, sets),
                             selected, manual_config=control)
            checked, safe = validate(first_hits(manual, sets))
            self.assertEqual((checked["filtered_telemetry"], checked["manual"]), (1, 3))  # Includes the suffix boundary probe.
            self.assertNotIn(("PfBrand", child), safe)
            with self.assertRaisesRegex(ValueError, "bypassed"):
                validate(lambda h: ("PfBrand", "proxy"))
            with self.assertRaisesRegex(ValueError, "Regional routing"):
                validate(first_hits(manual, sets), normal)

    @patch("first_hit.probe")
    @patch("first_hit.lookup")
    def test_legacy_has_no_samples_and_wrong_owners_never_fall_back(self, lookup, probe):
        exercise_regions({}, set(), automatic=lambda _: self.fail("unexpected legacy query"))
        for hit in (("Final", "proxy"), ("PfOther", "proxy"), ("reviewed-cn", "proxy")):
            with self.assertRaisesRegex(ValueError, "Unexpected regional first hit"):
                exercise_regions({}, {("PfBrand", "service.invalid")}, automatic=lambda _: hit)
        lookup.assert_not_called()
        probe.assert_not_called()

    def test_direct_transport_is_loopback_only(self):
        fixture = {"outbounds": [{"type": "direct", "tag": "original", "bind_interface": "unused"},
                                 {"type": "block", "tag": "block"}]}
        mock_direct(fixture, {"b": 40101})
        self.assertEqual(fixture["outbounds"], [
            {"type": "socks", "tag": "original", "server": HOST, "server_port": 40101},
            {"type": "block", "tag": "block"}])


if __name__ == "__main__":
    unittest.main()
