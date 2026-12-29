"""Synthetic route and DNS checks for two public OSS regions in desktop replay."""
import re
import unittest
from unittest.mock import Mock, patch

from domain_replay import COPILOT_RETAINED, first_hits, verify_oss_regions, verify_services_matrix
from test_reviewed_desktop import data, names


CHILD, PARENT = "PfAliyunIntl", "PfAlibabaIntl"
REGIONS = ("cn-hongkong.oss.aliyuncs.com", "eu-central-1.oss.aliyuncs.com")
CASES = [dict(host=h, expect="proxy", scope="endpoint") for h in REGIONS]
HOSTS = (*REGIONS, *("rr-oss-witness." + h for h in REGIONS))


def profile(decoded, *, direct=None, shadow=None, behind=False, dns_only=False):
    doc = {"outbounds": [dict(type="direct", tag="direct"), dict(type="socks", tag="proxy")],
           "route": dict(final="proxy", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
    if shadow:
        decoded = dict(decoded, PfOther=data(exact={shadow}))
    for plane in ("route", "dns"):
        order = [CHILD, PARENT, "PfGithubCopilot"]
        if shadow and (plane == "dns" or not dns_only):
            order.insert(1 if behind else 0, "PfOther")
        for key in order:
            target = (dict(outbound="direct" if direct == key else "proxy") if plane == "route"
                      else dict(server="Local-DNS" if direct == key else "Remote-DNS"))
            doc[plane]["rules"].append(dict(clash_mode="rule", rule_set=[names(key)], action="route", **target))
    return first_hits(doc, decoded)


class OssRegionTests(unittest.TestCase):
    def setUp(self):
        self.decoded = {CHILD: data(*REGIONS), PARENT: data(*REGIONS),
                        "PfGithubCopilot": data(exact=COPILOT_RETAINED),
                        "PfOverseasRegion": data(), "PfDomainsWorld": data()}
        self.good = profile(self.decoded)

    def test_only_public_apexes_count_and_both_profiles_check_buckets_and_parents(self):
        auto, manual = Mock(side_effect=self.good), Mock(side_effect=self.good)
        with patch("domain_replay.load_cases", return_value=CASES):
            result = verify_services_matrix(auto, manual, decoded=self.decoded)
        self.assertEqual(result, {"hosts": 2, "directions": {"proxy": 2}, "selector_hits": {}})
        for lookup in (auto, manual):
            for host in HOSTS:
                lookup.assert_any_call(host)
                lookup.assert_any_call(host, disabled=CHILD)

    def test_legacy_requires_both_suffixes_absent_and_no_public_endpoints(self):
        old = {key: data("oss-cn-hongkong.aliyuncs.com", "oss-eu-central-1.aliyuncs.com")
               for key in (CHILD, PARENT)}
        unused = Mock(side_effect=AssertionError("Legacy profile must not replay OSS"))
        verify_oss_regions(unused, unused, old, [])
        with self.assertRaisesRegex(ValueError, "OSS suffixes"):
            verify_oss_regions(unused, unused, old, CASES)
        for key in (CHILD, PARENT):
            for altered in (data(REGIONS[0]), data(*REGIONS), data(exact=REGIONS)):
                with self.subTest(key=key), self.assertRaisesRegex(ValueError, "OSS suffixes"):
                    verify_oss_regions(unused, unused, {**old, key: altered}, [])
        with self.assertRaisesRegex(ValueError, "OSS suffixes"):
            verify_oss_regions(unused, unused, self.decoded, [])

    def test_missing_or_inexact_bindings_and_matrix_drift(self):
        for i, host in enumerate(REGIONS):
            for cases in ([CASES[i]], [CASES[i]] * 2,
                          [CASES[i], dict(CASES[1 - i], scope="origin")],
                          [CASES[i], dict(CASES[1 - i], expect="direct")]):
                with self.assertRaisesRegex(ValueError, "OSS endpoint"):
                    verify_oss_regions(self.good, self.good, self.decoded, cases)
            other = REGIONS[1 - i]
            for key in (CHILD, PARENT):
                for altered in (None, data(), data(other), data(other, exact={host}), data(other, "." + host),
                                data(*REGIONS, "oss.aliyuncs.com"), data(*REGIONS, exact={host}),
                                dict(data(*REGIONS), r={re.compile(re.escape(host))})):
                    with self.subTest(key=key, host=host), self.assertRaisesRegex(ValueError, "OSS suffixes"):
                        verify_oss_regions(self.good, self.good, {**self.decoded, key: altered}, CASES)

    def test_wrong_direction_same_action_or_dns_only_shadowing_fails_on_either_profile(self):
        for key in (CHILD, PARENT):
            wrong = profile(self.decoded, direct=key)
            for lookups in ((wrong, self.good), (self.good, wrong)):
                with self.assertRaisesRegex(ValueError, "OSS selector"):
                    verify_oss_regions(*lookups, self.decoded, CASES)
            for host in HOSTS:
                for dns_only in (False, True):
                    broken = profile(self.decoded, shadow=host, behind=key == PARENT, dns_only=dns_only)
                    reason = "first-hit mismatch" if dns_only else "OSS selector"
                    for lookups in ((broken, self.good), (self.good, broken)):
                        with self.subTest(host=host, key=key, dns_only=dns_only):
                            with self.assertRaisesRegex(ValueError, reason):
                                verify_oss_regions(*lookups, self.decoded, CASES)
