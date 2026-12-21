"""Security, data boundary and offline policy fixtures for the observation job."""
from pathlib import Path
import gzip
import hashlib
import io
import tarfile
import tempfile
from unittest import TestCase
from unittest.mock import patch

from routing_rules.clients.feeds import read
from routing_rules.delivery.reports import public_coverage
from routing_rules.mainland.audit import DATA, FILES, group_stats, references, validate_candidate
from routing_rules.mainland.policy import (DomainSet, Replay, government_samples, hostname, public_summary,
                                           samples, suffixes, summarize, test_proposals as simulate)
from routing_rules.mainland.sources import (SecureRedirect, checksums, load_release, validate_index, verify_archive)
from routing_rules.core.sources import sha


def packed(files):
    dest = io.BytesIO()
    with tarfile.open(mode="w", fileobj=dest) as tar:
        for name, payload in files:
            member = tarfile.TarInfo("commit/" + name)
            member.size = len(payload)
            tar.addfile(member, io.BytesIO(payload))
    return gzip.compress(dest.getvalue())


class AuditGuardrails(TestCase):
    def test_immutable_tag_pair_and_root(self):
        index = {"schema": 1, "client_checksums_sha256": "a"*64, "data_checksums_sha256": "b"*64,
                 "canonical_tag": "rules-202612102204-09549c5037f1"}
        root = sha(("a"*64 + "b"*64).encode())
        index["feed_tag"] = "feeds-" + index["canonical_tag"][6:] + "-" + root[:16]
        validate_index(index)
        for key in ("canonical_tag", "feed_tag", "client_checksums_sha256", "data_checksums_sha256"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate_index({**index, key: index[key][:-1] + "d"})
        for name in ("../x", "/tmp/test", "other.dat", "policy.json\n"):
            raw = ("0"*64 + "  " + name + "\n").encode()
            with self.assertRaises(ValueError):
                checksums(raw, sha(raw), {"policy.json"})

    def test_missing_damaged_or_unrecognized_assets(self):
        valid = ("a"*64 + "  a.dat\n").encode()
        self.assertIn("a.dat", checksums(valid, sha(valid)))
        with self.assertRaises(ValueError):
            checksums(valid, "0"*12)
        with self.assertRaises(ValueError):
            checksums(valid*2, sha(valid*2))
        with self.assertRaises(OSError):
            SecureRedirect().redirect_request(None, None, 302, "", {}, "http://example.org/")
        with tempfile.TemporaryDirectory() as temp, patch("routing_rules.mainland.sources.fetch") as network:
            with self.assertRaises(FileNotFoundError):
                load_release(Path(temp), True)
            network.assert_not_called()

    def test_blob_identity_completeness_and_duplicates(self):
        name, data = "geoip-cn.srs", b"SRSdemo"
        info = {"size": len(data), "git_blob_sha1": hashlib.sha1(b"blob 7\0" + data).hexdigest()}
        sample = {"checked_binary": name, "checked_sha256": sha(data)}
        args = ({name: info}, sample, {name})
        contents = [(name, data)]
        result, files = verify_archive(packed(contents), *args)
        self.assertEqual(result["verified_files"], 1)
        self.assertEqual(files[name], data)
        for bad in ([], contents * 2, [("../x.srs", data)], [(name, b"SRSDEMO")],
                    [(name, b"SRS")], [(name, b"NOTdemo")]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify_archive(packed(bad), *args)

    def test_service_ids_urls_and_exact_hypothesis(self):
        windows, services = [read(DATA / file) for file in ("windows.json", "services.json")]
        subjects = list(samples(windows, services, read(DATA / "industry.json")))
        self.assertGreaterEqual(len({s["host"] for s in subjects if s["host"]}), 164)
        self.assertGreaterEqual(sum(s["directory"] == "industry" for s in subjects), 39)
        self.assertEqual(sum(s.get("kind") == "region" for s in subjects), 32)
        self.assertTrue(any(s["host"] == "cet.neea.edu.cn" for s in subjects))
        proposals = read(DATA / "hypotheses.json")
        observed = [{**s, "rule": "Default", "action": "default"} for s in subjects]
        case = simulate(observed, proposals)[0]
        self.assertEqual((case["hypothetical"], case["negative_tests"], case["rule"]),
                         ("direct", 4, "Default"))
        for row in observed:
            row.update(rule="PfSomething", action="default")
        self.assertEqual(simulate(observed, proposals)[0]["hypothetical"], "default")
        proposals["cases"][0]["host"] = "example.invalid"
        with self.assertRaises(ValueError):
            simulate(observed, proposals)
        windows["windows"].append(windows["windows"][0])
        with self.assertRaises(ValueError):
            list(samples(windows, services))

    def test_cities_share_the_audit_lock_and_keep_exact_citations(self):
        self.assertIn("cities.json", FILES)
        windows, _, subjects = government_samples(DATA)
        city_data = read(DATA/"cities.json")
        city_rows = [r for r in subjects if r["directory"] == "cities"]
        self.assertEqual({s["citations"][0] for s in city_rows}, {r["url"] for r in city_data["records"]})
        stats = summarize([{**s, "status":"covered"} for s in subjects])
        self.assertGreaterEqual(stats["public"]["distinct_hosts"], 164)
        self.assertGreaterEqual(stats["cities"]["distinct_hosts"], 11)
        self.assertEqual(stats["all"]["covered_hosts"], len({s["host"] for s in subjects}))
        self.assertEqual(stats["all"]["uncovered_hosts"], [])
        services = read(DATA/"services.json")
        for bad in ("http://www.sh.gov.cn/", "https://www.gov.cn.example/", "https://a@www.sh.gov.cn/"):
            city_data["records"][0]["url"] = bad
            with self.subTest(url=bad), self.assertRaises(ValueError):
                list(samples(windows, services, cities=city_data))

    def test_combined_client_replay_deduplicates_and_lists_uncovered_hosts(self):
        class Matcher:
            def evaluate(self, program, host, dns=False, udp=False):
                if program == "strict" and udp and host == "miss.gov.cn":
                    return "Other","reject"
                return "Domestic","adg" if dns else "direct"

        subjects = [
            {"id":"region", "host":"same.gov.cn", "directory":"windows", "kind":"region", "scope":"portal"},
            {"id":"unsure", "host":None, "directory":"windows", "kind":"department", "scope":"unknown"},
            {"id":"city", "host":"same.gov.cn", "directory":"cities", "scope":"portal"},
            {"id":"gap", "host":"miss.gov.cn", "directory":"cities", "scope":"portal"},
        ]
        with self.assertRaises(ValueError):
            public_coverage(Matcher(), {"default":"default"}, subjects)
        stats = public_coverage(Matcher(), {"default":"default","strict":"strict"}, subjects)
        self.assertEqual(stats["probes"], 12)
        self.assertEqual(stats["public"]["distinct_hosts"], 1)
        self.assertEqual(stats["cities"]["distinct_hosts"], 2)
        self.assertEqual(stats["all"]["distinct_hosts"], 2)
        self.assertEqual(stats["all"]["covered_hosts"], 1)
        self.assertEqual(stats["all"]["uncovered_hosts"], ["miss.gov.cn"])
        self.assertEqual(stats["all"]["unknown_ids"], ["unsure"])
        self.assertEqual(stats["failures"], [dict(profile="strict", host="miss.gov.cn",
                                              query="udp443", rule="Other", expected="direct", actual="reject")])
        for term in ("miss.gov.cn","unsure","通用后缀"):
            self.assertIn(term, public_summary(stats))

    def test_dns_and_policy_boundaries(self):
        self.assertEqual(hostname("Foo.政务."), "foo.xn--zfr164b")
        for bad in ("x..gov.cn", "https://www.gov.cn", "a.example:80", "10.0.0.1", "x.gov.cn.."):
            with self.assertRaises(ValueError):
                hostname(bad)
        match = DomainSet([("domain_suffix", "gov.cn"), ("domain", "test.example")])
        self.assertTrue(match.matches("abc.gov.cn", suffixes("abc.gov.cn")))
        for h in ("gov.cn.evil.invalid", "notgov.cn", "z.test.example"):
            self.assertFalse(match.matches(h, suffixes(h)))
        engine = Replay.__new__(Replay)
        engine.rows = [("PfAdsSafe", "reject", [match]), ("Domestic", "direct", [match])]
        self.assertEqual(engine.choose("abc.gov.cn"), ("PfAdsSafe", "reject"))
        self.assertEqual(engine.choose("abc.gov.cn", False), ("Domestic", "direct"))
        self.assertEqual(engine.choose("notgov.cn"), ("Default", "default"))

    def test_release_rejects_either_ad_mode_or_homepage_regression(self):
        uni = {"schools": 1, "homepages": {"distinct_hosts": 1, "review": 0, "direct": 1, "schools_checked": 1}}
        with (patch("routing_rules.mainland.audit.Replay") as replay,
              patch("routing_rules.mainland.audit.business_checks", return_value=[{"ok": True}]),
              patch("routing_rules.mainland.audit.overview", return_value=uni)):
            for failure in ("www.ciiczhaopin.com", "zwdt.sh.gov.cn"):
                for affected in (True, False):
                    def choose(host, ads):
                        if host == failure and ads == affected:
                            return "Default", "default"
                        return "PfDomesticRegion", "direct"
                    replay.return_value.choose.side_effect = choose
                    with self.assertRaisesRegex(ValueError, failure):
                        validate_candidate(Path("."))
            replay.return_value.choose.side_effect = None
            replay.return_value.choose.return_value = ("PfDomesticRegion", "direct")
            uni["homepages"]["review"] = 1
            with self.assertRaisesRegex(ValueError, "university"):
                validate_candidate(Path("."))

    def test_references_reject_unpinned_links_or_missing_names(self):
        repo, name, rev = "SagerNet/sing-geosite", "geosite-cn@ads.srs", "a"*40
        row = {"commit": rev, "git_blob_sha1": "b"*40, "size": 42}
        items = {repo: {name: row}}
        locks = {repo: {"commit": rev, "selected_sha256": {name: "f"*64}}}
        ref = references(items, locks, [name])[name]
        self.assertEqual(ref["url"], f"https://raw.githubusercontent.com/{repo}/{rev}/{name}")
        self.assertEqual(ref["sha256"], "f"*64)
        with self.assertRaises(ValueError):
            references(items, locks, ["missing.srs"])
        row["url"] = "https://example.invalid/latest.srs"
        with self.assertRaises(ValueError):
            references(items, locks, [name])

    def test_unmapped_not_equal_to_unsupported(self):
        rows = {"one": {"status": "unmapped"}, "two": {"status": "unsupported"},
                "three": {"status": "compared"}}
        self.assertEqual(group_stats(rows), {"total": 3, "compared": 1,
                                              "unmapped": ["one"], "unsupported": ["two"]})
