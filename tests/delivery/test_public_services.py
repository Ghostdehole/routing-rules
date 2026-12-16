"""Regression checks for sourced, host-only mainland service exceptions."""
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import urlsplit

from routing_rules.clients.feeds import client_group, curated_rows, read
from routing_rules.mainland.registry import service_hosts
from routing_rules.core.sources import ROOT


class PublicServices(unittest.TestCase):
    host = "www.ciiczhaopin.com"

    def test_employment_listing_is_traceable(self):
        data = read(ROOT / "policies/mainland-services.json")
        row, = (item for item in data["services"] if item["id"] == "ciic-careers")
        self.assertEqual(row["url"], "https://" + self.host + "/")
        date.fromisoformat(row["reviewed_on"])
        references = [urlsplit(url) for url in row["sources"]]
        self.assertTrue(all(ref.scheme == "https" and ref.path != "/" for ref in references))
        self.assertTrue({"www.moe.gov.cn", "jyb.tlu.edu.cn"} <= {ref.hostname for ref in references})

    def test_exact_exception_survives_client_export(self):
        hosts = service_hosts()
        self.assertEqual(hosts.count(self.host), 1)
        for neighbor in ("ciiczhaopin.com", "child." + self.host, "fake" + self.host,
                         self.host + ".example.invalid"):
            self.assertNotIn(neighbor, hosts)
        with TemporaryDirectory() as temp:
            root = Path(temp)
            rows = curated_rows({"rules": [{"domain": hosts}]})
            files = client_group(root, "PublicServices", rows, "direct")
            self.assertEqual(read(root / files["sing-box"])["rules"], [{"domain": hosts}])
            rules = read(root / files["v2ray-routing"])["routing"]["rules"]
            self.assertEqual(rules[0]["domain"], ["full:" + host for host in hosts])
            self.assertIn("DOMAIN," + self.host, (root / files["mihomo"]).read_text().splitlines())
            self.assertIn("HOST," + self.host + ",direct",
                          (root / files["quantumult-x"]).read_text().splitlines())
            self.assertTrue((root / files["egern"]).read_text().startswith("domain_set:\n"))
