"""Public service exports are an optional exact subset of already direct routes."""
import tempfile
from collections import Counter
from pathlib import Path
import unittest

from routing_rules.clients.feeds import CANONICAL, client_group, compact, curated_rows, read, write
from routing_rules.checks.feeds_check import check_gov
from routing_rules.clients.feeds_gov import WINDOWS, service_windows, snapshot
from routing_rules.mainland.directory import PAGES


def direct(host, ads):
    return "PfDomesticRegion", "direct"


class PublicWindows(unittest.TestCase):
    def test_optional_reviewed_hosts_only(self):
        rules, ledger = snapshot("tag", direct)
        parts = Counter(r["kind"] for r in ledger["records"])
        self.assertEqual(parts, {"region": 32, "department": 44})
        self.assertNotIn("gov-direct.json", CANONICAL)
        hosts = rules["rules"][0]["domain"]
        self.assertEqual(hosts, sorted({r["host"] for r in ledger["records"]}))
        for record in ledger["records"]:
            self.assertEqual(record["source"], PAGES[record["kind"] + "-nav"])
        self.assertIn("beijing.gjzwfw.gov.cn", hosts)
        self.assertIn("moe.gjzwfw.gov.cn", hosts)
        for row in read(WINDOWS)["windows"]:
            if row["scope"] != "service":
                self.assertNotIn(row["host"], hosts)
        self.assertFalse(set(hosts) & {"gov.cn", "gjzwfw.gov.cn", "example.gjzwfw.gov.cn"})

    def test_invalid_evidence_or_nonservice_host(self):
        for host in ("*.gjzwfw.gov.cn", "gov.cn", "www.gov.cn", "child.a.gjzwfw.gov.cn",
                     "a.gjzwfw.gov.cn.evil.test", None, "127.0.0.1"):
            data = read(WINDOWS)
            data["windows"][0]["host"] = host
            with self.subTest(host=host), self.assertRaises(ValueError):
                list(service_windows(data))
        for change in ("wrong_page", "no_source", "duplicate"):
            data = read(WINDOWS)
            if change == "wrong_page":
                data["sources"]["region-nav"] = "https://example.test/"
            elif change == "no_source":
                data["windows"][0]["sources"] = []
            else:
                data["windows"].append(data["windows"][0])
            with self.subTest(change=change), self.assertRaises(ValueError):
                list(service_windows(data))

    def test_no_override_in_either_ad_mode(self):
        for disposition in (("PfAdsSafe", "reject"), ("Default", "default"),
                            ("PfSteamDownloadCn", "direct"), ("PfDomesticRegion", "default")):
            for mode in (True, False):
                def choose(host, ads):
                    return disposition if mode == ads and host == "tj.gjzwfw.gov.cn" else direct(host, ads)
                rules, ledger = snapshot("tag", choose)
                self.assertNotIn("tj.gjzwfw.gov.cn", rules["rules"][0]["domain"])
                self.assertEqual(["tj.gjzwfw.gov.cn"], [r["host"] for r in ledger["excluded"]])
        with self.assertRaises(ValueError):
            snapshot("tag", lambda host, ads: ("Default", "default"))

    def test_client_rules_and_tampered_export(self):
        rules, ledger = snapshot("tag", direct)
        hosts = rules["rules"][0]["domain"]
        with tempfile.TemporaryDirectory() as d:
            clients, bulk = Path(d) / "clients", Path(d) / "data"
            files = client_group(clients, "gov-direct", curated_rows(rules), "direct")
            self.assertEqual([f"HOST,{h},direct" for h in hosts],
                             (clients / files["quantumult-x"]).read_text().splitlines())
            self.assertEqual([f"DOMAIN,{h}" for h in hosts],
                             (clients / files["mihomo"]).read_text().splitlines())
            self.assertEqual([f"full:{h}" for h in hosts],
                             read(clients / files["v2ray-routing"])["routing"]["rules"][0]["domain"])
            write(bulk / "gov-direct.json", compact(rules))
            write(bulk / "gov-direct-provenance.json", compact(ledger))
            entry = {"gov-direct.json": {"provenance_file": "gov-direct-provenance.json"}}
            write(bulk / "provenance.json", compact({"inputs": entry}))
            group = {"outbound": "direct", "program": "routing", "files": files}
            index = {"canonical_tag": "tag", "counts": {"gov_direct_hosts": len(hosts)}}
            self.assertEqual(check_gov(bulk, clients, group, index), hosts)
            write(clients / files["sing-box"], compact({"version": 3, "rules": [{"domain_suffix": hosts}]}))
            with self.assertRaises(ValueError):
                check_gov(bulk, clients, group, index)
