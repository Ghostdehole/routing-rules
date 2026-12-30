"""Synthetic tests for the regional projection. No GUI state, binaries or network."""
import copy
import unittest
from unittest.mock import Mock, call, patch

from domain_replay import check_guard_order, check_manual, first_hits, logical_parts, verify_regional_sets
from domain_replay import verify_services_matrix, verify_compact_children
from edition import release_alignment
from first_hit import binding_only, proxy_samples
from verify import check_publication, check_reviewed_order


class ServiceSelectorTests(unittest.TestCase):
    def test_compact_children_catch_parent_shadow_and_dns_drift(self):
        families = {"PfBilibiliIntl": ["PfBilibiliCdnIntl"],
                    "PfBytedanceIntl": ["PfDola", "PfBytedanceAiCn"],
                    "PfAlibabaIntl": ["PfAlibabacloudIntl", "PfAliyunIntl"],
                    "PfTvb": ["PfMytvsuper"], "PfVerisign": ["PfVerisignPki"]}
        config = {"outbounds": [{"tag": k, "type": v} for k, v in (("direct", "direct"), ("proxy", "socks"))],
                  "route": {"rules": [], "final": "proxy"}, "dns": {"rules": [], "final": "Remote-DNS"}}
        decoded = {}
        for parent, children in families.items():
            suffix = parent.lower() + ".example"
            for key in children + [parent]:
                child = key != parent
                decoded[key] = data(key.lower() + "." + suffix if child else suffix)
                rule = dict(action="route", rule_set=[names(key)], clash_mode="rule")
                config["route"]["rules"].append(dict(rule, outbound="direct" if child else "proxy"))
                config["dns"]["rules"].append(dict(rule, server="Local-DNS" if child else "Remote-DNS"))
        decoded["PfBytedanceAiCn"]["s"].update(decoded["PfDola"]["s"])
        hits = verify_compact_children(config, decoded)
        self.assertEqual((len(hits), sum(hits.values())), (7, 14))
        rules = config["dns"]["rules"]
        rules[0], rules[1] = rules[1], rules[0]
        with self.assertRaisesRegex(ValueError, "first-hit mismatch"):
            verify_compact_children(config, decoded)
        rules = config["route"]["rules"]
        rules[0], rules[1] = rules[1], rules[0]
        with self.assertRaisesRegex(ValueError, "shadowed"):
            verify_compact_children(config, decoded)

    def test_exact_endpoints_keep_their_selector_in_both_profiles(self):
        for key, hosts in (
            ("PfZoho", ("analytics.zoho.com", "analytics.zoho.eu", "analytics.zoho.in")),
            ("PfAdobe", ("assets.adobe.com", "secure.na2.adobesign.com",
                         "dc-genai-access-provisioning-api.adobe.io", "app.marketo.com")),
        ):
            cases = [{"host": host, "expect": "proxy"} for host in hosts]
            with self.subTest(key=key), patch("domain_replay.load_cases", return_value=cases):
                auto = Mock(return_value=(key, "proxy"))
                manual = Mock(return_value=(key, "direct"))
                result = verify_services_matrix(auto, manual)
                self.assertEqual(result["directions"], {"proxy": len(hosts)})
                self.assertEqual(result["selector_hits"], {key: len(hosts)})
                self.assertEqual(manual.call_args_list, [call(host) for host in hosts])
                for fallback in ("Final", "PfDomainsWorld"):
                    wrong = Mock(return_value=(fallback, "proxy"))
                    with self.assertRaisesRegex(ValueError, f"expected {key}"):
                        verify_services_matrix(wrong, manual)
                    with self.assertRaisesRegex(ValueError, f"Manual .*expected {key}"):
                        verify_services_matrix(auto, wrong)

    def test_older_matrix_and_unreviewed_names_do_not_gain_selector_requirements(self):
        hosts = ("other.zoho.com", "child.analytics.zoho.com", "child.assets.adobe.com")
        cases = [{"host": host, "expect": "proxy"} for host in hosts]
        auto = Mock(return_value=("Final", "proxy"))
        manual = Mock()
        with patch("domain_replay.load_cases", return_value=cases):
            self.assertEqual(verify_services_matrix(auto, manual)["selector_hits"], {})
        self.assertEqual(auto.call_args_list, [call(host) for host in hosts])
        manual.assert_not_called()

    def test_unpaired_replay_still_checks_the_public_direction(self):
        case = {"host": "analytics.zoho.com", "expect": "proxy"}
        with patch("domain_replay.load_cases", return_value=[case]):
            self.assertEqual(verify_services_matrix(lambda host: ("Final", "proxy"))["selector_hits"], {})
            with self.assertRaisesRegex(ValueError, "expected proxy"):
                verify_services_matrix(lambda host: ("PfZoho", "direct"))


class PublicationTests(unittest.TestCase):
    def test_compatibility_replay_requires_a_full_matching_release_commit(self):
        sha = "a" * 40
        check_publication({"target_commitish": sha}, {"refs": {"commit": sha}})
        for target, ref in ((sha, "b" * 40), (sha, None), (None, None), ("main", "main"),
                            (sha[:39], sha[:39]), (sha.upper(), sha.upper()), ("g" * 40, "g" * 40)):
            with self.subTest(target=target, ref=ref), self.assertRaisesRegex(ValueError, "release commit"):
                check_publication({"target_commitish": target}, {"refs": {"commit": ref}})
        with self.assertRaisesRegex(ValueError, "release commit"):
            check_publication({"target_commitish": sha}, {})

    def test_follow_up_requires_both_the_commit_and_run(self):
        sha, run = "a" * 40, "12345"
        for target, ref, commit, source, expected in (
            (sha, sha, sha, run, (sha, run)),
            ("b" * 40, sha, sha, run, None),
            (sha, "b" * 40, sha, run, None),
            ("b" * 40, "b" * 40, "b" * 40, run, None),
            (sha, sha, "b" * 40, run, None),
            (sha, sha, sha, "12346", None),
            (sha, sha, sha, None, None),
        ):
            args = ({"target_commitish": target}, {"refs": {"commit": ref}},
                    {"build": {"commit": commit, "run": source, "attempt": "1"}}, (sha, run, "1"))
            if expected:
                check_publication(*args)
            else:
                with self.subTest(args=args), self.assertRaises(ValueError):
                    check_publication(*args)

    def test_attempts_bind_followup_but_permit_a_reused_successful_build(self):
        sha = "a" * 40
        for built, trigger in (("1", "1"), ("2", "3"), ("2", "1"), ("0", "3"),
                               (None, "2"), ("1", None), ("1", "0"), ("01", "1"), (True, "1")):
            args = ({"target_commitish": sha}, {"refs": {"commit": sha}},
                    {"build": {"commit": sha, "run": "91", "attempt": built}}, (sha, "91", trigger))
            if (built, trigger) in (("1", "1"), ("2", "3")):
                self.assertEqual(check_publication(*args), {"run": "91", "commit": sha,
                                 "build_attempt": built, "trigger_attempt": trigger})
            else:
                with self.subTest(built=built, trigger=trigger), self.assertRaises(ValueError):
                    check_publication(*args)


def projection(native):
    keys = ["PfSteamCommunity", "PfBrand", "reviewed-world-specific", "reviewed-cn-specific",
            "reviewed-world", "shopping-cn", "PfDomesticRegion", "reviewed-world-late", "PfDomainsCn"]
    if native:
        keys[1:3] = ["reviewed-world-specific", "reviewed-cn", "PfBrand"]
    direct = {"reviewed-cn", "reviewed-cn-specific", "shopping-cn", "PfDomesticRegion", "PfDomainsCn"}
    return [[k, "names", "direct" if k in direct else "default", "sing-box/" + k + ".srs"] for k in keys]


def names(key):
    return "rr." + key + ".names"


def data(*suffixes, exact=()):
    return {"s": set(suffixes), "d": set(exact), "r": set()}


def profile(manual=False):
    label = "brand 〔1〕" if manual else "brand"
    config = {"outbounds": [dict(type="direct", tag="direct"), dict(type="socks", tag="proxy"),
                            dict(type="selector", tag=label, default="proxy", outbounds=["proxy", "direct"])],
              "route": dict(final="proxy", rule_set=[], rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
    for section in ("route", "dns"):
        rules = config[section]["rules"]
        def target(exit):
            if section == "dns":
                return dict(action="route", server="Local-DNS" if exit == "direct" else "Remote-DNS")
            return dict(action="route", outbound=exit)
        rules.append(dict(type="logical", mode="and", rules=[
            dict(clash_mode="rule", rule_set=["rrfilter.balanced-combined-001"]),
            dict(rule_set=["rrfilter.ad-guard-cn", "rrfilter.ad-guard-world"], invert=True)],
            **(dict(action="reject") if section == "route" else dict(action="predefined", rcode="NXDOMAIN"))))
        for slot, exit in (("reviewed-world-specific", "proxy"), ("reviewed-cn", "direct")):
            if manual:
                rules.append(dict(type="logical", mode="and", rules=[
                    dict(clash_mode="rule", rule_set=[names("PfBrand")]), dict(rule_set=[names(slot)])],
                    **target(label)))
            rules.append(dict(clash_mode="rule", rule_set=[names(slot)], **target(exit)))
        rules.append(dict(clash_mode="rule", rule_set=[names("PfBrand")], **target(label)))
    return config


class RegionalChecks(unittest.TestCase):
    def setUp(self):
        self.raw = {"PfBrand": data("service.invalid"), "reviewed-cn": data("service.invalid"),
                    "reviewed-world-specific": data(exact=["api.service.invalid"]),
                    "balanced-combined-001": data(exact=["ad.service.invalid", "except.service.invalid"]),
                    "ad-guard-cn": data(exact=["except.service.invalid"]), "ad-guard-world": data()}

    def test_reviewed_anchors_and_legacy(self):
        for native in (False, True):
            rows = projection(native)
            self.assertTrue(check_reviewed_order(rows, native=native))
            self.assertFalse(check_reviewed_order([r for r in rows if not r[0].startswith("reviewed-")], native=native))
            for i, row in enumerate(rows):
                if not row[0].startswith("reviewed-"):
                    continue
                gap = i if row[0] == "reviewed-cn" else i + 1
                misplaced = rows[:gap] + [["PfOther"]] + rows[gap:]
                for bad in (rows + [row], rows[:i] + rows[i + 1:], misplaced):
                    with self.assertRaises(ValueError):
                        check_reviewed_order(bad, native=native)

    def test_missing_or_more_specific_set(self):
        files = {r[-1] for r in projection(True) if r[0].startswith("reviewed-")}
        self.assertTrue(release_alignment(files))
        self.assertFalse(release_alignment({"sing-box/old.srs"}))
        for file in files:
            with self.assertRaises(ValueError):
                release_alignment(files - {file})
        with self.assertRaises(ValueError):
            verify_regional_sets(self.raw)

    def test_scope_substitution_at_constant_count(self):
        from routing_rules.policy.regional import load_policy, project
        projected = project(load_policy())
        decoded = {k: data() for k in projected}
        for key, terms in projected.items():
            for kind, name in terms:
                decoded[key]["d" if kind == "domain" else "s"].add(name)
        self.assertEqual(verify_regional_sets(decoded), {k: len(v) for k, v in projected.items()})
        group = next(d for d in decoded.values() if d["d"] - d["s"])
        root = next(iter(group["d"] - group["s"]))
        group["d"].remove(root)
        group["s"].add(root)
        with self.assertRaisesRegex(ValueError, "scope changed"):
            verify_regional_sets(decoded)

    def test_phishing_and_ads_precede_regions(self):
        auto = profile()
        threats = ["rrfilter.phishing-active-001"]
        tags = threats + ["rrfilter.balanced-combined-001", "rrfilter.ad-guard-cn", "rrfilter.ad-guard-world"]
        auto["route"]["rule_set"] = [{"tag": t} for t in tags]
        for plane in ("route", "dns"):
            rules = auto[plane]["rules"]
            rejected = dict(action="reject") if plane == "route" else dict(action="predefined", rcode="NXDOMAIN")
            rules[:1] = [dict(rejected, clash_mode="rule", rule_set=threats),
                         dict(rejected, clash_mode="rule", rule_set=[names("PfTaboola")]), rules[0],
                         dict(rejected, clash_mode="rule", rule_set=[names("ads-cn-extra")])]
        check_guard_order(auto)
        domestic = auto["route"]["rules"][3]
        domestic["method"] = "drop"
        with self.assertRaises(ValueError):
            check_guard_order(auto)
        domestic["method"] = "default"
        check_guard_order(auto)
        for plane in ("route", "dns"):
            for i in (0, 2):
                broken = copy.deepcopy(auto)
                rules = broken[plane]["rules"]
                rules.insert(5, rules.pop(i))
                with self.assertRaises(ValueError):
                    check_guard_order(broken)
        # A verified, expired phishing feed is absent from the active inventory.
        for plane in ("route", "dns"):
            auto[plane]["rules"].pop(0)
        auto["route"]["rule_set"].pop(0)
        check_guard_order(auto)

    def test_first_brand_and_nxdomain(self):
        auto, manual = profile(), profile(True)
        self.assertEqual(check_manual(auto, manual, {"PfBrand": "brand"}, []), {"PfBrand": "brand 〔1〕"})
        normal, chosen = (first_hits(p, self.raw) for p in (auto, manual))
        self.assertEqual(normal("api.service.invalid"), ("reviewed-world-specific", "proxy"))
        self.assertEqual(normal("sub.api.service.invalid"), ("reviewed-cn", "direct"))
        for host in ("service.invalid", "except.service.invalid"):
            self.assertEqual(normal(host), ("reviewed-cn", "direct"))
            self.assertEqual(chosen(host), ("PfBrand", "proxy"))
        for check in (normal, chosen):
            self.assertEqual(check("ad.service.invalid"), ("balanced-combined-001", "reject"))
            self.assertEqual(check("notservice.invalid"), ("Final", "proxy"))
        self.assertEqual(first_hits(binding_only(manual), self.raw)("ad.service.invalid"), ("PfBrand", "proxy"))
        restricted = copy.deepcopy(auto)
        restricted["route"]["rules"][2]["port"] = 80
        with self.assertRaises(ValueError):
            first_hits(restricted, self.raw)
        broken = copy.deepcopy(manual)
        broken["dns"]["rules"][3]["server"] = "Local-DNS"
        with self.assertRaises(ValueError):
            check_manual(auto, broken, {"PfBrand": "brand"}, [])
        with self.assertRaisesRegex(ValueError, "mismatch"):
            first_hits(broken, self.raw)("service.invalid")

    def test_intersection_needs_both_terms_and_preceding_auto_brand_keeps_priority(self):
        manual = profile(True)
        self.raw["PfEarlier"] = data(exact=["auto.service.invalid"])
        for part in ("route", "dns"):
            rules = manual[part]["rules"]
            auto = dict(rules[4], type="logical", mode="and", rules=[
                dict(clash_mode="rule", rule_set=[names("reviewed-cn")]),
                dict(rule_set=[names("PfEarlier")])])
            del auto["rule_set"], auto["clash_mode"]
            rules.insert(3, auto)
        first = first_hits(manual, self.raw)
        self.assertEqual(first("auto.service.invalid"), ("reviewed-cn", "direct"))
        self.assertEqual(first("ad.service.invalid"), ("balanced-combined-001", "reject"))
        self.assertEqual(first("service.invalid"), ("PfBrand", "proxy"))
        self.raw["PfBrand"]["s"].add("another.invalid")
        self.raw["reviewed-cn"]["s"].add("only-region.invalid")
        self.assertEqual(first("only-region.invalid"), ("reviewed-cn", "direct"))
        self.assertEqual(first("another.invalid"), ("PfBrand", "proxy"))

    def test_malformed_intersections_fail_closed(self):
        guard, positive = profile(True)["route"]["rules"][:2]
        for bad in (dict(guard, mode="or"), dict(positive, invert=True), dict(positive, rules=positive["rules"][:1]),
                    dict(positive, network="udp"), dict(positive, rcode="NXDOMAIN"),
                    dict(guard, rules=[guard["rules"][0], dict(invert=True, rule_set=[
                        "rrfilter.ad-guard-cn", "rrfilter.ad-guard-world.0000000000000001"])]),
                    dict(positive, rules=[positive["rules"][0], dict(rule_set=[names("PfOther")])]),
                    dict(guard, rules=[guard["rules"][0], dict(guard["rules"][1], invert=False)]),
                    dict(positive, rules=[positive["rules"][0], dict(positive["rules"][1], invert=True)])):
            with self.assertRaises(ValueError):
                logical_parts(bad)

    def test_exact_root_does_not_hide_suffix_witness(self):
        raw = {"earlier": data(exact=["service.invalid"]), "brand": data("service.invalid")}
        self.assertEqual(proxy_samples(list(raw), {"brand"}, raw)["brand"], "rr-witness.service.invalid")


if __name__ == "__main__":
    unittest.main()
