"""Do not let a fallback with the right action hide an incorrect service assignment."""
from unittest import TestCase

from routing_rules.checks.public_services import accept, load_cases


class ServiceOwners(TestCase):
    def test_production_login_and_manifest(self):
        cases = {row["host"]: row for row in load_cases()}
        for host, direction, core, extension in (
            ("accounts.feishu.cn", "direct", "feishu-cn", "brand-feishu-cn"),
            ("accounts.larksuite.com", "proxy", "PfLarkGlobal", "brand-lark"),
            ("translucenttb.github.io", "proxy", "PfGithub", "dev-github"),
        ):
            case = cases[host]
            self.assertEqual(case["expect"], direction)
            for profile in ("preset", "desktop", "baseline", "strict"):
                with self.subTest(host=host, profile=profile):
                    accept(case, profile, core, direction)
                    for wrong in ("Final", "PfDomainsCn", "PfDomainsWorld", extension + "-001"):
                        with self.assertRaises(ValueError):
                            accept(case, profile, wrong, direction)
            for profile in ("balanced", "balanced-cn", "balanced-strict", "heavy-strict"):
                with self.subTest(host=host, profile=profile):
                    accept(case, profile, extension + "-001", direction)
                    for wrong in (core, "Final", extension, extension + "-other-001"):
                        with self.assertRaises(ValueError):
                            accept(case, profile, wrong, direction)
