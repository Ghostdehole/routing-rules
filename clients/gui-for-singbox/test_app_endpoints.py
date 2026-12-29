"""Offline first-match regressions for the full desktop app selectors."""
from collections import Counter
import unittest
from unittest.mock import Mock, patch

from domain_replay import first_hits, load_cases, verify_services_matrix
from routing_rules.policy import app_endpoints
from test_reviewed_desktop import data, names


CHATBOX = {"chatbox.run", "download-cdn.chatbox.run"}
SIGNAL = "signalcaptchas.org"
TRIALS = {"trial.ap-southeast-1.maas.aliyuncs.com", "token-plan.ap-southeast-1.maas.aliyuncs.com",
          "trial.cn-hongkong.maas.aliyuncs.com"}


def fixture(owners, *, direct=False, shadow=None, dns_only=False, parents=()):
    """Give each decoded set a real rule on each plane, including same-action collisions."""
    doc = {"outbounds": [dict(type="direct", tag="direct"), dict(type="socks", tag="proxy")],
           "route": dict(final="proxy", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
    decoded = {}
    for host, key in (*owners.items(), *parents):
        decoded.setdefault(key, data())["d"].add(host)
    normal_order = list(decoded)
    if shadow:
        host, key = shadow
        decoded[key] = data(exact=[host])
    for section in ("route", "dns"):
        order = normal_order.copy()
        if shadow and (section == "dns" or not dns_only):
            order.insert(0, shadow[1])
        for key in order:
            local = direct or key in ("PfDomesticRegion", "PfDomainsCn")
            target = (dict(outbound="direct" if local else "proxy") if section == "route"
                      else dict(server="Local-DNS" if local else "Remote-DNS"))
            doc[section]["rules"].append(dict(action="route", clash_mode="rule", rule_set=[names(key)], **target))
    return first_hits(doc, decoded)


class AppEndpointTests(unittest.TestCase):
    def setUp(self):
        self.owners = {h: row.get("selector", row["default"]) for h, row in app_endpoints.witnesses()}
        self.owners.update(dict.fromkeys(CHATBOX, "PfDomesticRegion"))
        self.cases = [dict(host=h, scope="endpoint", expect="direct" if h in CHATBOX else "proxy")
                      for h in sorted(app_endpoints.exact_hosts() | CHATBOX)]

    def run_matrix(self, auto, manual, cases=None):
        with patch("domain_replay.load_cases", return_value=self.cases if cases is None else cases):
            return verify_services_matrix(auto, manual)

    def test_current_public_cases_cover_every_exact_app_endpoint(self):
        wanted = set(app_endpoints.exact_hosts()) | CHATBOX
        cases = [c for c in load_cases() if c["host"] in wanted]
        public = {c["host"] for c in cases}
        self.assertEqual(public, wanted)
        self.assertEqual(set(self.owners), public)
        for host in TRIALS:
            self.assertEqual(self.owners[host], "PfAliyunIntl")
        auto = Mock(side_effect=fixture(self.owners))
        manual = Mock(side_effect=fixture(self.owners, direct=True))
        result = self.run_matrix(auto, manual, cases)
        self.assertEqual(result["hosts"], len(public))
        self.assertEqual(result["directions"], {"direct": len(CHATBOX), "proxy": len(public - CHATBOX)})
        self.assertEqual(result["selector_hits"], Counter(k for h, k in self.owners.items() if h not in CHATBOX))
        self.assertCountEqual((call.args[0] for call in auto.call_args_list), public)
        self.assertCountEqual((call.args[0] for call in manual.call_args_list), public - CHATBOX)

    def test_signal_verification_follows_the_selector_before_the_world_fallback(self):
        row, = (r for host, r in app_endpoints.witnesses() if host == SIGNAL)
        self.assertEqual((row["key"], row["exact"], row["default"], row["selector"]),
                         ("signal-verification", [SIGNAL], "PfDomainsWorld", "PfSignal"))
        parents = [(SIGNAL, "PfDomainsWorld")]
        auto = fixture(self.owners, parents=parents)
        manual = fixture(self.owners, direct=True, parents=parents)
        self.assertEqual(auto(SIGNAL), ("PfSignal", "proxy"))
        self.assertEqual(manual(SIGNAL), ("PfSignal", "direct"))
        self.assertEqual(self.run_matrix(auto, manual)["selector_hits"]["PfSignal"], 1)
        for host in ("child." + SIGNAL, "not" + SIGNAL, SIGNAL + ".example.invalid"):
            self.assertEqual(auto(host), ("Final", "proxy"))
            self.assertEqual(manual(host), ("Final", "proxy"))

    def test_legacy_origin_does_not_require_new_owner_or_manual_samples(self):
        old = [{"host": "ntfy.sh", "scope": "origin", "expect": "proxy"},
               {"host": "child.chatbox.run", "expect": "proxy"},
               {"host": "vpc.ap-southeast-1.maas.aliyuncs.com", "expect": "proxy"}]
        manual = Mock()
        result = self.run_matrix(lambda _: ("Final", "proxy"), manual, old)
        self.assertEqual(result["selector_hits"], {})
        manual.assert_not_called()

    def test_partial_batch_or_downgraded_expectation_fails(self):
        normal = fixture(self.owners)
        stale = [dict(c, scope="origin") if c["host"] == "ntfy.sh" else c for c in self.cases]
        with self.assertRaisesRegex(ValueError, "ntfy.sh"):
            self.run_matrix(normal, normal, stale)
        for i, case in enumerate(self.cases):
            rest = self.cases[:i] + self.cases[i + 1:]
            for broken in (rest, rest + [dict(case, expect="observe")]):
                with self.subTest(case=case), self.assertRaisesRegex(ValueError, case["host"]):
                    self.run_matrix(normal, normal, broken)

    def test_missing_owner_witness_cannot_silently_limit_the_manual_check(self):
        normal = fixture(self.owners)
        partial = [(h, row) for h, row in app_endpoints.witnesses() if h != "gitforwindows.org"]
        with patch.object(app_endpoints, "witnesses", return_value=partial):
            with self.assertRaisesRegex(ValueError, "owner witnesses"):
                self.run_matrix(normal, normal)

    def test_parent_and_same_direction_fallback_do_not_count_as_selector_hits(self):
        normal = fixture(self.owners)
        for host, fallback in (("dashscope-intl.aliyuncs.com", "PfAlibabaIntl"),
                               ("trial.cn-hongkong.maas.aliyuncs.com", "PfDomainsWorld"),
                               ("omniapi.hk.chinamobile.com", "PfDomainsWorld"),
                               ("cp4.cloudflare.com", "PfApple"),
                               ("login.minecrafteduservices.com", "PfXbox"),
                               (SIGNAL, "PfDomainsWorld"),
                               ("gitforwindows.org", "PfDomainsWorld"),
                               ("chatbox.run", "PfDomainsCn")):
            for dns_only in (False, True):
                broken = fixture(self.owners, shadow=(host, fallback), dns_only=dns_only)
                reason = "first-hit mismatch" if dns_only else "expected " + self.owners[host]
                with self.subTest(host=host, dns_only=dns_only), self.assertRaisesRegex(ValueError, reason):
                    self.run_matrix(broken, normal)
                if host not in CHATBOX:
                    with self.subTest(host=host, manual=True), self.assertRaisesRegex(ValueError, reason):
                        self.run_matrix(normal, broken)
