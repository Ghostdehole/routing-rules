import json
from ipaddress import ip_network
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from tests.wire_fixtures import prefix
from routing_rules.education.report import render
from routing_rules.education.rules import build_universities
from routing_rules.education.verify import Space, address_owners, audit_routes, check_ip_policy, inspect_evidence, verify_asset


def geo(*values):
    nets = map(ip_network, values)
    return b"".join(prefix(n.network_address, n.prefixlen) for n in nets)


class CampusVerification(TestCase):
    def test_shared_prefix_different_school_needs_review(self):
        four, six = ip_network("192.0.2.0/24"), ip_network("2001:db8::/48")
        self.assertEqual(address_owners([("A", four), ("A", four), ("B", six)]), {four, six})
        for family in [four, six]:
            left, right = family.subnets()
            self.assertEqual(address_owners([("A", left), ("B", right)]), {left, right})
            for nested in (left, right, family):
                with self.assertRaisesRegex(ValueError, "Overlapping"):
                    address_owners([("A", family), ("B", nested)])

    def test_whole_network_not_just_start_end_and_family(self):
        whole = ip_network("192.0.2.0/24")
        left, right = whole.subnets()
        space = Space([right, left, left])
        self.assertTrue(space.contains(whole))
        self.assertFalse(space.overlaps(ip_network("192.0.3.0/24")))
        self.assertFalse(space.overlaps(ip_network("::/0")))
        partial = Space([left, ip_network("192.0.2.192/26")])
        self.assertFalse(partial.contains(whole))
        self.assertTrue(partial.overlaps(whole))
        six = ip_network("2001:db8::/32")
        self.assertTrue(Space(list(six.subnets())).contains(six))

    def test_first_match_country_overlap_and_middle_gap(self):
        required = {ip_network("192.0.2.0/24")}
        tags = {"cn": geo("192.0.2.0/24"), "us": geo("192.0.3.0/24"), "provider": geo("192.0.2.64/27")}
        country = {"outbound": "direct", "ips": ["192.0.2.0/25", "192.0.2.128/25"]}
        later = {"id": "Shared", "outbound": "default", "ips": ["geoip:provider"]}
        check_ip_policy(required, [country, later], tags)
        pieces = [dict(country, ips=[p]) for p in country["ips"]]
        check_ip_policy(required, [pieces[0], later, pieces[1]], tags)
        with self.assertRaisesRegex(ValueError, "Non-direct"):
            check_ip_policy(required, [pieces[1], later, pieces[0]], tags)
        with self.assertRaisesRegex(ValueError, "Non-direct"):
            check_ip_policy(required, [later, country], tags)
        with self.assertRaisesRegex(ValueError, "missing"):
            check_ip_policy(required, [dict(country, ips=["192.0.2.0/25", "192.0.2.192/26"])], tags)
        with self.assertRaisesRegex(ValueError, "GeoIP us"):
            check_ip_policy(required, [country], dict(tags, us=geo("192.0.2.96/27")))
        with self.assertRaisesRegex(ValueError, "GeoIP cn"):
            check_ip_policy(required, [country], dict(tags, cn=geo("192.0.2.0/26", "192.0.2.128/25")))

    def test_missing_suffix_or_wrong_binary(self):
        with TemporaryDirectory() as tmp:
            asset = Path(tmp) / "school.json"
            asset.write_text(json.dumps({"rules": [{"domain_suffix": ["alpha.edu.cn"]}]}))
            verify_asset(Path(tmp), "school", {"lib.alpha.edu.cn"}, {"alpha.edu.cn"}, set(), None)
            for host in ("notalpha.edu.cn", "alpha.edu.cn.wrong.net"):
                with self.assertRaisesRegex(ValueError, "missing educational host"):
                    verify_asset(Path(tmp), "school", {host}, set(), set(), None)
            with self.assertRaisesRegex(ValueError, "suffix missing"):
                verify_asset(Path(tmp), "school", set(), {"beta.edu.cn"}, set(), None)
            def wrong_binary(cmd, **kwargs):
                Path(cmd[cmd.index("-o") + 1]).write_text(json.dumps({"rules": [{"domain": ["alpha.edu.cn"]}]}))
            with patch("routing_rules.education.verify.subprocess.run", side_effect=wrong_binary):
                with self.assertRaisesRegex(ValueError, "compiled artifact"):
                    verify_asset(Path(tmp), "school", set(), set(), set(), "compiler")

    def test_released_identity_services_and_provenance_cannot_be_forged(self):
        with TemporaryDirectory() as tmp:
            build_universities(Path(__file__).resolve().parents[2], Path(tmp))
            data = (Path(tmp) / "universities-coverage.json").read_bytes()
        report = json.loads(data)
        hosts, _, _, _, complete = inspect_evidence(report)
        self.assertGreater(complete, 0)
        self.assertGreater(len(hosts["teaching"]), 20)
        self.assertGreater(len(hosts["library"]), 100)
        self.assertEqual(report["counts"]["schools"], 3196)
        self.assertGreater(report["counts"]["routed_homepages"], 2100)
        page = render(report, {"public_hosts": 1}, 'tag</script><script id="bad">')
        self.assertNotIn('__UNIVERSITIES__', page)
        self.assertNotIn('<script id="bad">', page)
        payload = json.loads(page.split('id="dataset">', 1)[1].split("</script>", 1)[0])
        self.assertEqual(payload["schools"], report["schools"])
        self.assertTrue(payload["release"].startswith("tag</script>"))
        with self.assertRaisesRegex(ValueError, "incomplete"):
            render(report, {"public_hosts": 0}, "tag")
        for field, replacement in [("province", "改名"), ("name", "改名")]:
            forged = json.loads(data)
            forged["schools"][0][field] = replacement
            with self.assertRaises(ValueError):
                inspect_evidence(forged)
        forged = json.loads(data)
        school = next(s for s in forged["schools"] if s["code"] == "4112010065")
        official = school["services"]["official"]["evidence"]
        exact = next(f for f in official if f.get("domain") == "www.tjnu.edu.cn")
        official.append({**{k:v for k,v in exact.items() if k != "domain"}, "domain_suffix":"tjnu.edu.cn"})
        with self.assertRaisesRegex(ValueError, "Unreviewed university suffix"):
            inspect_evidence(forged)
        forged = json.loads(data)
        svc = next(s["services"]["vpn"] for s in forged["schools"] if "evidence" in s["services"]["vpn"])
        svc["evidence"][0]["covered_by"] = "foreign.edu.cn"
        with self.assertRaises(ValueError):
            inspect_evidence(forged)
        with self.assertRaisesRegex(ValueError, "mislabeled"):
            svc.pop("evidence")
            inspect_evidence(forged)
        forged = json.loads(data)
        forged["counts"]["all_required"] += 1
        with self.assertRaisesRegex(ValueError, "coverage counts"):
            inspect_evidence(forged)
        forged = json.loads(data)
        self.assertGreater(forged["counts"]["shared_lead_hosts"], 0)
        self.assertIn("www.plzyxy.com", forged["shared_homepage_leads"])
        forged["shared_homepage_leads"].popitem()
        with self.assertRaisesRegex(ValueError, "shared university homepage"):
            inspect_evidence(forged)
        forged = json.loads(data)
        dated = next(ev for s in forged["schools"] for ev in s["services"]["ipv6"].get("evidence", []))
        dated["published"] = "2099-01-01"
        with self.assertRaisesRegex(ValueError, "after it was checked"):
            inspect_evidence(forged)
        forged = json.loads(data)
        forged["counts"]["ipv6"] += 1
        with self.assertRaisesRegex(ValueError, "coverage counts"):
            inspect_evidence(forged)
        for kind, error in (("combined", "cross-check"), ("ror", "ROR record")):
            forged = json.loads(data)
            ref = next(r for s in forged["schools"]
                       if (r := s["services"]["official"].get("corroboration"))
                       and r.get("kind", "ror") == kind)
            if kind == "combined":
                ref["references"][0]["sha256"] = "0" * 64
            else:
                ref["record"] = "https://ror.org/012345678"
            with self.assertRaisesRegex(ValueError, error):
                inspect_evidence(forged)

    def test_service_wrong_in_only_one_ad_mode_blocks_candidate(self):
        from unittest.mock import Mock
        for affected in (True, False):
            engine = Mock()
            engine.choose.side_effect = lambda h, ads: ("Ads", "reject" if ads == affected else "direct")
            example = ({"library": {"lib.alpha.edu.cn"}}, set(), {ip_network("192.0.2.0/24")}, set(), 0)
            with TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / "geoip.dat").write_bytes(b"")
                with (patch("routing_rules.education.verify.read", side_effect=[{"counts": {}}, {"universities": {}}, []]),
                      patch("routing_rules.education.verify.inspect_evidence", return_value=example),
                      patch("routing_rules.education.verify.verify_asset"), patch("routing_rules.education.verify.check_ip_policy")):
                    with self.assertRaisesRegex(ValueError, "lib.alpha.edu.cn"):
                        audit_routes(root, engine)
