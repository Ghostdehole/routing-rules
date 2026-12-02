"""Check educational routing intent, domain boundaries and public address scope."""
import ipaddress
import json
from pathlib import Path
import unittest

GROUPS = json.loads(Path(__file__).with_name("education.json").read_text("utf-8"))["groups"]


def domain_matches(name, policy):
    candidate = name.lower().rstrip(".")
    return candidate in policy["domain"] or any(
        candidate == suffix or candidate.endswith("." + suffix)
        for suffix in policy["domain_suffix"]
    )


class EducationPolicy(unittest.TestCase):
    def test_bistu_services(self):
        for name in (
            "bistu.edu.cn", "www.bistu.edu.cn", "KC.BISTU.EDU.CN.",
            "smart.bistu.edu.cn", "lan.bistu.edu.cn", "wlan.bistu.edu.cn",
            "vpn.bistu.edu.cn", "vpn1.bistu.edu.cn", "mynet.bistu.edu.cn",
            "mail.bistu.edu.cn", "inc.bistu.edu.cn", "jxgl.bistu.edu.cn",
        ):
            with self.subTest(name=name):
                self.assertTrue(domain_matches(name, GROUPS["bistu"]))

    def test_chaoxing_services(self):
        self.assertEqual(GROUPS["chaoxing"]["geosite"], ["chaoxing"])
        for name in (
            "passport2.chaoxing.com", "mooc1.chaoxing.com", "mooc2-ans.chaoxing.com",
            "pan-yz.cldisk.com", "ssvideo.cn", "ssvideo.com.cn", "xuexitong.com",
            "xueyinonline.com", "www.xueyinonline.com", "erya.mooc.chaoxing.com",
        ):
            with self.subTest(name=name):
                self.assertTrue(domain_matches(name, GROUPS["chaoxing"]))

    def test_unrelated_domains(self):
        for name in (
            "fakebistu.edu.cn", "bistu.edu.cn.example.org", "bjtu.edu.cn",
            "notchaoxing.com", "chaoxing.com.example.org", "cldisk.com.example.org",
            "fakexueyinonline.com", "xueyinonline.com.example.org",
        ):
            self.assertFalse(any(domain_matches(name, policy) for policy in GROUPS.values()), name)

    def test_public_ip_scope(self):
        campus = [ipaddress.ip_network(s) for s in GROUPS["bistu"]["ip_cidr"]]
        self.assertTrue(any(ipaddress.ip_address("211.82.96.101") in n for n in campus))
        for addr in ("211.82.96.100", "211.82.96.102", "10.0.0.1", "2001:da8::1"):
            self.assertFalse(any(ipaddress.ip_address(addr) in n for n in campus), addr)
        for policy in GROUPS.values():
            self.assertTrue(policy["sources"])
            for prefix in policy["ip_cidr"]:
                self.assertTrue(ipaddress.ip_network(prefix).is_global)
        self.assertEqual(GROUPS["chaoxing"]["ip_cidr"], [])


if __name__ == "__main__":
    unittest.main()
