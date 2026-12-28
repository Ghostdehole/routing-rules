from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from routing_rules.checks.service_threats import service_names, compare, replay


class ServiceThreatTests(unittest.TestCase):
    def setUp(self):
        self.proof = {"evidence": {"guard.example": {}},
                      "unverified": [{"host": "review.example"}],
                      "security_overlap": {"threat-mini": ["review.example"],
                                           "phishing-active": []},
                      "excluded_by_threat_mini": []}

    def test_counts_repeated_roots_and_ineligible_names(self):
        service = {"program": "routing", "outbound": "direct", "id": "service",
                   "files": {"sing-box": "test.json"}}
        core = SimpleNamespace(clients=Path("."), groups=[
            service, dict(service, id="PfOptTest"), dict(service, outbound="reject"),
            dict(service, program="catalog")])
        with patch("routing_rules.checks.service_threats.read", return_value={"rules": [
                {"domain": ["same.example", "stats.example"],
                 "domain_suffix": ["same.example"], "domain_keyword": ["unused"]}]}) as source:
            self.assertEqual(service_names(core), ({"same.example", "stats.example"}, 3))
            source.assert_called_once()
            source.return_value = {"rules": [{"domain_suffix": "bad.example"}]}
            with self.assertRaisesRegex(ValueError, "Malformed"):
                service_names(core)

    def test_pro_is_not_a_prerequisite_and_suffix_is_label_bounded(self):
        names = {"review.example", "x.review.example", "preview.example", "stats.example"}
        rows = {("domain_suffix", "review.example"), ("domain", "stats.example")}
        hits, outside = compare("threat-mini", rows, names, self.proof)
        self.assertEqual(hits, names - {"preview.example"})
        self.assertEqual(outside, {"x.review.example", "stats.example"})

    def test_service_comparison_matches_dns_case_without_losing_occurrences(self):
        group = {"program": "routing", "outbound": "proxy", "id": "service",
                 "files": {"sing-box": "test.json"}}
        core = SimpleNamespace(clients=Path("."), groups=[group])
        doc = {"rules": [{"domain": ["PAY.Example", "x.REVIEW.example"],
                           "domain_suffix": ["pay.example"]}]}
        with patch("routing_rules.checks.service_threats.read", return_value=doc):
            names, terms = service_names(core)
        self.assertEqual((names, terms), ({"pay.example", "x.review.example"}, 3))
        rows = {("domain_suffix", "Review.Example"), ("domain", "Pay.Example")}
        self.assertEqual(compare("threat-mini", rows, names, self.proof), (names, names))

    def test_only_count_actual_service_hosts_and_verify_mini_exclusion(self):
        rows = {("domain", "guard.example"), ("domain", "review.example")}
        self.proof["security_overlap"]["threat-mini"].insert(0, "guard.example")
        with self.assertRaisesRegex(ValueError, "exceptions disagree"):
            compare("threat-mini", rows, {"review.example"}, self.proof)
        self.proof["excluded_by_threat_mini"] = ["guard.example"]
        self.assertEqual(compare("threat-mini", rows, {"review.example"}, self.proof),
                         ({"review.example"}, set()))
        self.proof["security_overlap"]["threat-mini"].clear()
        with self.assertRaisesRegex(ValueError, "PRO-scoped"):
            compare("threat-mini", rows, {"review.example"}, self.proof)

    def test_phishing_stays_exact(self):
        names = {"one.example", "two.one.example"}
        self.assertEqual(compare("phishing-active", {("domain", "one.example")}, names, self.proof),
                         ({"one.example"}, {"one.example"}))
        for bad in (set(), {("domain_suffix", "one.example")}):
            with self.assertRaisesRegex(ValueError, "Empty or broadened"):
                compare("phishing-active", bad, names, self.proof)

    def test_wrong_owner_or_one_sided_denial_fails(self):
        def check(route, dns):
            matcher = Mock()
            matcher.evaluate.side_effect = [route, dns]
            replay(matcher, {}, "threat-mini", {"mini-1", "mini-2"}, {"x.example"})

        reject = ("mini-2", "reject")
        check(reject, reject)
        for route, dns in [(reject, ("mini-1", "reject")), (reject, ("mini-2", "remote")),
                           (("mini-1", "direct"), ("mini-1", "adg")),
                           (("ads", "reject"), ("ads", "reject"))]:
            with self.subTest(route=route, dns=dns), self.assertRaises(ValueError):
                check(route, dns)
