"""Exercise release drift without network access, subscriptions or a GUI."""
from contextlib import redirect_stdout
from io import BytesIO, StringIO
import json
from pathlib import Path
import re
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from edition import HERE, REGIONAL, WEB_IDS, priority_swaps, reconcile, release_alignment, stage, table
from first_hit import proxy_samples, service_owners
from verify import REPO, check_directory_priority, check_maintenance, check_swaps, contents_fallback, extensions, fetch
from domain_replay import first_hits
from loopback import check_directory_files, exercise_directory


def service(label, rank):
    return dict(id="Pf" + label.capitalize(), label=label, rank=rank, domains=["geosite:" + label],
                ips=[], outbound="inherit", position="before_proxyfront", aliases=[])


class PinnedDownloads(unittest.TestCase):
    edition = "202612252203-0123456789ab-0123456789abcdef"
    root = f"https://raw.githubusercontent.com/{REPO}/"

    @staticmethod
    def response(body, length=None):
        response = BytesIO(body)
        response.headers = {"Content-Length": str(len(body) if length is None else length)}
        return response

    def test_contents_only_accepts_pinned_release_paths(self):
        for scope, path in (("feeds", "index.json"), ("feeds", "SHA256SUMS"),
                            ("extensions", "sing-box/balanced-combined-001.srs")):
            tag = scope + "-" + self.edition
            self.assertEqual(contents_fallback(f"{self.root}{tag}/{path}"),
                             f"https://api.github.com/repos/{REPO}/contents/{path}?ref={tag}")
        for path in ("extensions/index.json", "feeds/SHA256SUMS", "extensions-broken/index.json",
                     f"feeds-{self.edition}/sing-box/x.srs", f"extensions-{self.edition}/../index.json",
                     f"extensions-{self.edition}/index.json?ref=main", f"extensions-{self.edition}/sing-box/x.js"):
            self.assertIsNone(contents_fallback(self.root + path))
        self.assertIsNone(contents_fallback(self.root.replace(REPO, "other/repo") + "feeds-" + self.edition + "/index.json"))

    @patch("verify.time.sleep")
    @patch("verify.urllib.request.urlopen")
    def test_503_then_contents_keeps_tag_and_rechecks_digest(self, request, sleep):
        tag = "extensions-" + self.edition
        url = self.root + tag + "/index.json"
        request.side_effect = [HTTPError(url, 503, "Backend.max_conn reached", {}, None), self.response(b"{}")]
        with self.assertRaisesRegex(AssertionError, "Invalid extension asset index.json"):
            extensions(None, {"extensions": tag, "extensions_index_sha256": "0" * 64}, None, b"")
        self.assertEqual(request.call_count, 2)
        self.assertEqual(request.call_args_list[0].args[0].full_url, url)
        other = request.call_args_list[1].args[0]
        self.assertEqual(other.full_url, f"https://api.github.com/repos/{REPO}/contents/index.json?ref={tag}")
        self.assertEqual(other.get_header("Accept"), "application/vnd.github.raw+json")
        self.assertFalse(other.has_header("Authorization"))

    @patch("verify.time.sleep")
    @patch("verify.urllib.request.urlopen")
    def test_short_reads_api_outage_and_size_cap(self, request, sleep):
        url = self.root + "extensions-" + self.edition + "/sing-box/example.srs"
        request.side_effect = [OSError("raw down"), self.response(b"SRS")]
        self.assertEqual(fetch(url, 3), b"SRS")
        self.assertEqual(request.call_count, 2)
        request.reset_mock()
        request.side_effect = [self.response(b"S", 3), OSError("API down"), self.response(b"SRS")]
        self.assertEqual(fetch(url, 3), b"SRS")
        self.assertEqual([call.args[0].full_url for call in request.call_args_list], [url, contents_fallback(url), url])
        request.reset_mock()
        request.side_effect = [OSError("raw down"), self.response(b"SRS!")]
        with self.assertRaisesRegex(ValueError, "too large"):
            fetch(url, 3)
        self.assertEqual(request.call_count, 2)
        request.reset_mock()
        request.side_effect = OSError("all down")
        with self.assertRaisesRegex(OSError, "all down"):
            fetch(url, 3)
        self.assertEqual(request.call_count, 3)


class DesktopEditions(unittest.TestCase):
    def test_shard_changes_rebuild_the_library_without_catalog_changes(self):
        source = (HERE / "on-generate.js").read_text(encoding="utf-8")
        catalog = [dict(id=row[0], label=row[1], rank=i)
                   for i, row in enumerate(json.loads(table(source, "catalog")), 1)]
        seed = json.loads((HERE / "protection-seed.json").read_bytes())
        original = (HERE / "rulesets.yaml").read_bytes()
        with tempfile.TemporaryDirectory() as temp:
            for count in (2, 3):
                # The parser and digest get their own real-index tests. Isolate
                # the boundary between the validated snapshot and the artifact.
                snapshot = dict(seed, counts=[1, 1, count, 1])
                index = Path(temp) / "verified.json"
                with patch("edition.protection_snapshot", return_value=snapshot) as validated:
                    dest, added = stage(Path(temp) / str(count), [], catalog, protection_index=index)
                validated.assert_called_once_with(dest, index)
                self.assertFalse(added)
                self.assertEqual(json.loads((dest / "protection-seed.json").read_bytes()), snapshot)
                records = [json.loads(line[2:]) for line in (dest / "rulesets.yaml").read_bytes().splitlines()]
                shards = [r["url"].split("/")[-1] for r in records if "/global-pro-" in r["url"]]
                self.assertEqual(shards, [f"global-pro-{i:03}.srs" for i in range(1, count + 1)])
                self.assertEqual((HERE / "rulesets.yaml").read_bytes(), original)

    def test_regional_assets_are_atomic_and_native_direct_is_separate(self):
        inventory = {f"sing-box/{key}.srs" for key in REGIONAL}
        self.assertFalse(release_alignment({"sing-box/PfAcer.srs"}))
        self.assertTrue(release_alignment(inventory))
        for missing in inventory:
            with self.assertRaisesRegex(ValueError, "regional"):
                release_alignment(inventory - {missing})
        with self.assertRaisesRegex(ValueError, "regional"):
            release_alignment(inventory | {"sing-box/reviewed-extra.srs"})
        compact = sorted(inventory - {"sing-box/reviewed-cn.srs"})
        root = "https://example.invalid/"
        items = [{"tag": "rr." + name, "url": root + name} for name in compact]
        profile = {"route": {"rule_set": items}}
        result = {"plan": [[Path(name).stem, "names", "default", name] for name in compact],
                  "catalog": [], "full": profile, "custom": profile}
        files = inventory | {"sing-box/ads-cn-extra.srs"}
        self.assertEqual(check_directory_files(result, root, files), {"full": len(compact), "custom": len(compact)})
        for missing in files:
            with self.assertRaisesRegex(ValueError, "binaries"):
                check_directory_files(result, root, files - {missing})

    def test_pre_alignment_release_has_no_new_urls_and_can_upgrade(self):
        source = (HERE / "on-generate.js").read_text(encoding="utf-8")
        rows = json.loads(table(source, "catalog"))
        catalog = [dict(id=r[0], label=r[1], rank=i) for i, r in enumerate(rows, 100)]
        with tempfile.TemporaryDirectory() as temp:
            old, added = stage(Path(temp) / "old", [], catalog, aligned=False)
            self.assertFalse(added)
            self.assertNotIn("sing-box/reviewed-", (old / "rulesets.yaml").read_text(encoding="utf-8"))
            subprocess.run(["node", "-e", """
              const assert = require("node:assert/strict");
              const {full, compact} = require("./check-profile.cjs");
              const {expand} = require("./full.cjs");
              const legacy = require(process.argv[1] + "/check-profile.cjs");
              const sites = new Set(["PfCiticsHk", "PfHkFinanceWeb", "PfHkPublicWeb", "PfHkMobileWeb", "PfFutuWeb", "PfFinanceWeb"]);
              const orig = rows => rows.filter(([key]) => !key.startsWith("reviewed-") && !sites.has(key));
              assert.deepEqual(legacy.compact.plan, orig(compact.plan));
              assert.deepEqual(legacy.full.plan, orig(full.plan));
              assert.deepEqual(legacy.full.labels, Object.fromEntries(orig(Object.entries(full.labels))));
              assert.deepEqual(legacy.full.regionalPlatforms, []);
              for (const [key] of compact.plan.filter(([id]) => id.startsWith("reviewed-"))) {
                const plan = compact.plan.filter(([id]) => id !== key);
                assert.throws(() => expand({...compact, plan}), /跨端服务/);
              }
              const plan = structuredClone(compact.plan);
              plan.find(([key]) => key === "reviewed-world")[2] = "direct";
              assert.throws(() => expand({...compact, plan}), /跨端服务/);
            """, str(old)], cwd=HERE, check=True, timeout=15)

    def test_compact_catalog_and_native_protection_have_independent_inventories(self):
        root = "https://example.invalid/"
        def profile(*files):
            return {"route": {"rule_set": [{"tag": "rr." + name, "url": root + name} for name in files]}}
        core, extra, native = "core.srs", "sing-box/PfExtra.srs", "sing-box/ads-cn-extra.srs"
        result = {"plan": [["core", "names", "default", core], ["stun", "protocol", "direct", "stun"]],
                  "catalog": [["PfExtra", "Example", "world"]], "custom": profile(core), "full": profile(core, extra)}
        files = {core, extra, native, "extensions/one.srs"}
        self.assertEqual(check_directory_files(result, root, files), {"custom": 1, "full": 2})
        for bad in (files - {native}, files | {"stray.srs"}, files - {extra}):
            with self.assertRaises(ValueError):
                check_directory_files(result, root, bad)
        for bad in (profile(core), profile(core, native), profile(core, extra, native), profile(core, extra, extra)):
            with self.assertRaises(ValueError):
                check_directory_files(dict(result, full=bad), root, files)

    def test_directory_runner_accounts_for_each_fixture_without_opening_sockets(self):
        root = "https://example.invalid/"
        def fixture(*files):
            entries = [dict(tag="rr." + name, url=root + name, update_interval="1d") for name in files]
            return {"outbounds": [], "route": {"rule_set": entries}}
        base, opt = "core.srs", "sing-box/PfControl.srs"
        files = {name: name.encode() for name in (base, opt, "sing-box/ads-cn-extra.srs")}
        result = dict(example=fixture(), labels={}, plan=[["core", "names", "default", base]],
                      catalog=[["PfControl", "Control", "PfAdsSafe"]], custom=fixture(base), full=fixture(base, opt))
        output = StringIO()
        with (tempfile.TemporaryDirectory() as d, redirect_stdout(output),
              patch("loopback.running") as running, patch("loopback.probe"), patch("loopback.lookup")):
            running.return_value.__enter__.return_value.return_value = {"proxies": {}}
            exercise_directory(None, Path(d), result, SimpleNamespace(files=files, ports={}), root, Path(d) / "assets")
        self.assertIn("custom: 1 verified SRS", output.getvalue())
        self.assertIn("full: 2 verified SRS", output.getvalue())

    def test_guide_tracks_the_real_full_preset(self):
        plan = json.loads(subprocess.check_output(
            ["node", "-e", "console.log(JSON.stringify(require('./check-profile.cjs').full.plan))"], cwd=HERE))
        check_maintenance(plan)
        with self.assertRaisesRegex(ValueError, "AGENTS"):
            check_maintenance([row for row in plan if row[0] != "ads-cn-extra"])
        with self.assertRaisesRegex(ValueError, "AGENTS"):
            check_maintenance(plan[::-1])
        with self.assertRaisesRegex(ValueError, "AGENTS"):
            check_maintenance(plan, (HERE.parents[1] / "AGENTS.md").read_text(encoding="utf-8")
                              .replace("dot-doq | transport | default", "dot-doq | transport | direct"))

    def test_first_hits_fail_for_wrong_dns_or_earlier_parent(self):
        ad = dict(clash_mode="rule", rule_set=["rr.ads-cn-extra.names"])
        parent = dict(clash_mode="rule", rule_set=["rr.video-cn.names"], action="route")
        decoded = {"video-cn": dict(s={"bilibili.com"}, d=set(), r=set()),
                   "ads-cn-extra": dict(d={"cm.bilibili.com"}, s=set(), r=set())}
        config = {"outbounds": [{"type": "direct", "tag": "direct"}, {"type": "socks", "tag": "proxy"}],
                  "route": {"final": "proxy", "rules": [dict(ad, action="reject"), dict(parent, outbound="direct")]},
                  "dns": {"final": "Remote-DNS", "rules": [dict(ad, action="predefined", rcode="NXDOMAIN"),
                                    dict(parent, server="Local-DNS")]}}
        first = first_hits(config, decoded)
        self.assertEqual(first("cm.bilibili.com"), ("ads-cn-extra", "reject"))
        self.assertEqual(first("video.cm.bilibili.com"), ("video-cn", "direct"))
        self.assertEqual(first("cm.bilibili.com.invalid"), ("Final", "proxy"))
        config["dns"]["rules"][1]["server"] = "Remote-DNS"
        with self.assertRaisesRegex(ValueError, "mismatch"):
            first_hits(config, decoded)("www.bilibili.com")
        config["route"]["rules"].reverse()
        with self.assertRaisesRegex(ValueError, "mismatch"):
            first_hits(config, decoded)("cm.bilibili.com")

    def test_unknown_host_follows_real_fallback_chain(self):
        config = {"outbounds": [dict(tag="final", type="selector", outbounds=["choice"]),
                                dict(tag="choice", type="selector", outbounds=["proxy", "direct", "final"]),
                                dict(tag="direct", type="direct"), dict(tag="proxy", type="socks")],
                  "route": dict(final="final", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
        self.assertEqual(first_hits(config, {})("unknown.invalid"), ("Final", "proxy"))
        for tag in ("direct", "final"):
            config["outbounds"][1]["default"] = tag
            with self.assertRaises(ValueError):
                first_hits(config, {})
        config["outbounds"][1]["default"] = "proxy"
        config["dns"]["final"] = "Local-DNS"
        with self.assertRaisesRegex(ValueError, "fallback"):
            first_hits(config, {})

    def test_account_can_be_shadowed_without_losing_the_whole_selector(self):
        keys = ("Other", "Account")
        tags = {k: "exit-" + k for k in keys}
        doc = {
            "route": {"rules": [dict(rule_set=["rr." + k + ".names"], action="route",
                                     outbound=tags[k]) for k in keys]},
            "dns": {"rules": [dict(rule_set=["rr." + k + ".names"], action="route",
                                   server="Remote-DNS") for k in keys]},
        }
        cases = [dict(hosts=["login.example.org"], direction="proxy", owner="Parent",
                      desktop_owner="Account")]
        decoded = {"Other": {"d": set(), "s": set(), "r": set()},
                   "Account": {"d": set(), "s": {"example.org"}, "r": set()}}

        def verify(block=False):
            return service_owners(doc, tags, decoded, lambda host: block, cases)

        self.assertEqual(verify()["login.example.org"][0], "Account")
        with self.assertRaises(AssertionError):
            verify(True)
        decoded["Other"]["r"].add(re.compile(r"^login\.example\.org$"))
        # The old root-domain witness is still reachable through Account.
        with self.assertRaises(AssertionError):
            verify()
        doc["route"]["rules"].reverse()
        with self.assertRaises(AssertionError):
            verify()
        doc["dns"]["rules"].reverse()
        verify()
        doc["dns"]["rules"][0]["server"] = "Local-DNS"
        with self.assertRaises(AssertionError):
            verify()

    def setUp(self):
        self.known = [["PfFirst", "first", "hong-kong"], ["PfLast", "last", "hong-kong"]]
        self.release = [service("first", 1), service("new", 2), service("last", 3)]

    def test_reject_removed_duplicate_unsafe_and_out_of_order(self):
        for rows in (self.release[1:], self.release * 2, self.release[::-1]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                reconcile([], self.known, [], rows)
        for change in (dict(id="PfOptNew"), dict(id="Pf../escape"), dict(ips=["192.0.2.1"]),
                       dict(domains=["geosite:first"]), dict(label="bad;name"), dict(private=True),
                       dict(outbound="reject"), dict(locked=True), dict(position="before_world"), dict(rank=1)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                reconcile([], self.known, [], [self.release[0], self.release[1] | change, self.release[2]])

    def test_rank_changes_cannot_cross_a_different_action(self):
        rows = [[k, "names", "default", k + ".srs"] for k in ("PfA", "PfB", "PfFixed", "PfC")]
        rows[2][2] = "direct"
        policy = [dict(id=k, outbound=action, rank=4-i) for i, (k, _, action, _) in enumerate(rows)]
        plan, _, _ = reconcile(rows, [], policy, [])
        self.assertEqual(plan, [rows[1], rows[0], rows[2], rows[3]])

    def test_size_drift_keeps_new_slot_and_reviewed_order(self):
        catalog = [service("last", 1), service("new", 2), service("first", 3)]
        _, directory, additions = reconcile([], self.known, [], catalog)
        expected = ["PfFirst", "PfNew", "PfLast"]
        self.assertEqual([r[0] for r in directory], expected)
        self.assertEqual(additions, {"PfNew": "new"})
        self.assertEqual(set(priority_swaps([r["id"] for r in catalog], expected)),
                         {("PfLast", "PfNew"), ("PfLast", "PfFirst"), ("PfNew", "PfFirst")})
        for change in (dict(domains=["geosite:other"]), dict(outbound="direct"),
                       dict(aliases=["parent"]), dict(ips=["192.0.2.1"]), dict(locked=True),
                       dict(position="before_world"), dict(private=True), dict(label="changed")):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "Sensitive"):
                reconcile([], self.known, [], [catalog[0] | change, *catalog[1:]])
        for target in ("PfAdsSafe", ""):
            with self.subTest(target=target), self.assertRaisesRegex(ValueError, "Sensitive"):
                reconcile([], [self.known[0], ["PfLast", "last", target]], [], catalog)

    def test_only_proven_disjoint_swaps_can_ship(self):
        precedence = {"before": {"PfParent": ["PfChild"]}, "rejectByDefault": []}
        entries = {"PfParent": [{"domain_suffix": ["one.example"]}],
                   "PfChild": [{"domain": "child.example"}]}

        def check(rule):
            entries["PfOther"] = [rule]
            check_swaps([("PfOther", "PfParent")], entries.__getitem__, precedence)

        check({"domain_suffix": ["someone.example", "sub.child.example"]})
        for rule in ({"domain": "one.example"}, {"domain": ["WWW.One.Example"]},
                     {"domain_suffix": ["example"]}, {"domain_suffix": "a.one.example"},
                     {"domain": "child.example"}, {"domain_suffix": ["child.example"]},
                     {"domain_regex": ["^other$"]}, {"domain_keyword": ["example"]},
                     {"domain_suffix": [".example"]}, {"domain": []}):
            with self.subTest(rule=rule), self.assertRaises(ValueError):
                check(rule)
        precedence["rejectByDefault"].append("PfOther")
        with self.assertRaisesRegex(ValueError, "Reject priority"):
            check({"domain": "other.example"})

    def test_international_size_drift_checks_every_inversion(self):
        # Reproduce run 132 with the reviewed native slots, not a brand exemption.
        ids = ["PfXiaomiIntl", "PfCiticIntl", "PfEspressifIntl", "PfXiaohongshuIntl"]
        names = ["xiaomi", "citic", "espressif", "xiaohongshu"]
        known = [[k, n + " 国际业务", "PfOverseasRegion"] for k, n in zip(ids, names)]
        daily = [dict(id=k, label=label, rank=i, domains=["geosite:" + label.split()[0] + "@!cn"],
                      ips=[], outbound="inherit", position="before_world", aliases=[])
                 for i, (k, label, _) in enumerate(known[1:] + known[:1], 203)]
        _, projected, additions = reconcile([], known, [], daily)
        self.assertEqual(projected, known)
        self.assertFalse(additions)
        pairs = list(priority_swaps([r["id"] for r in daily], [s[0] for s in projected]))
        self.assertEqual(set(pairs), {(k, ids[0]) for k in ids[1:]})
        decoded = {k: [{"domain_suffix": n + ".example"}] for k, n in zip(ids, names)}
        precedence = dict(before={}, rejectByDefault=[])
        check_swaps(pairs, decoded.__getitem__, precedence)
        for i in range(1, len(ids)):
            with self.subTest(other=ids[i]), self.assertRaisesRegex(ValueError, "priority conflict"):
                changed = decoded | {ids[0]: [{"domain": "cdn." + names[i] + ".example"}]}
                check_swaps(pairs, changed.__getitem__, precedence)
        for change in (dict(domains=["geosite:citic"]), dict(domains=["geosite:citic@cn"]),
                       dict(domains=["geosite:xiaomi@!cn"]), dict(domains=["geosite:citic@!cn", "domain:extra.test"]),
                       dict(ips=["203.0.113.1"]), dict(position="before_proxyfront"), dict(outbound="direct"),
                       dict(locked=True), dict(private=True), dict(aliases=["unreviewed"]), dict(label="other 国际业务")):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "Sensitive"):
                reconcile([], known, [], [daily[0] | change, *daily[1:]])
        with self.assertRaisesRegex(ValueError, "New service"):
            reconcile([], known[1:], [], daily)
        with self.assertRaisesRegex(ValueError, "Sensitive"):
            reconcile([], [[ids[0], known[0][1], "PfAdsSafe"], *known[1:]], [], daily)

    def test_international_aliases_pure_sites_and_pinned_application_domains(self):
        known = [["PfOppoIntl", "oppo 国际业务", "PfOverseasRegion", "oneplus"],
                 ["PfDola", "dola 国际业务", "PfOverseasRegion"]]
        daily = [dict(id=k, label=label, rank=i, domains=["geosite:" + label.split()[0] + "@!cn"],
                      ips=[], outbound="inherit", position="before_world", aliases=alias)
                 for i, (k, label, _, *alias) in enumerate(reversed(known), 1)]
        self.assertEqual(reconcile([], known, [], daily)[1], known)
        with self.assertRaisesRegex(ValueError, "Sensitive"):
            reconcile([], known, [], [daily[0], daily[1] | dict(aliases=["renamed"])])
        known = [["PfSignal", "signal", "hong-kong"], self.known[0]]
        row = service("signal", 2) | dict(domains=["geosite:signal", "full:signalcaptchas.org"])
        self.assertEqual(reconcile([], known, [], [service("first", 1), row])[1], known)
        with self.assertRaisesRegex(ValueError, "Sensitive"):
            reconcile([], known, [], [service("first", 1), row | dict(domains=["geosite:signal", "domain:org"])])

    def test_finite_directory_suffix_proof_checks_every_child_and_parent(self):
        from verify import domain_terms
        pattern = r"(^|\.)bilibili3(0[1-9]|1[0-2])\.xyz$"
        family = [{"domain_regex": [pattern]}, {"domain_suffix": ["bili2.cc", "bili888.com", "bili999.com"]}]
        cases = {f"bilibili{i}.xyz" for i in range(301, 313)}
        self.assertEqual(domain_terms("PfBilibili2", family),
                         (set(), cases | {"bili2.cc", "bili888.com", "bili999.com"}))
        precedence = {"before": {"PfRegru": ["PfChild"]}, "rejectByDefault": []}
        blocks = {"PfBilibili2": family, "PfRegru": [{"domain_suffix": "reg.ru"}],
                  "PfChild": [{"domain": ["bilibili300.xyz", "bilibili313.xyz", "xbilibili301.xyz"]}]}
        pairs = [("PfBilibili2", "PfRegru")]
        check_swaps(pairs, blocks.__getitem__, precedence)
        for field, value in ([("domain", s) for s in sorted(cases)] +
                             [("domain", "www.BiliBili301.xyz"), ("domain_suffix", "xyz"),
                              ("domain_suffix", "sub.bilibili312.xyz"), ("domain", "bili888.com"),
                              ("domain_regex", pattern)]):
            blocks["PfChild"] = [{field: value}]
            with self.subTest(field=field, value=value), self.assertRaisesRegex(ValueError, "priority conflict"):
                check_swaps(pairs, blocks.__getitem__, precedence)

    def test_reordering_rejects_unproven_or_excessive_regexes_even_next_to_literals(self):
        from verify import domain_terms
        for pat in (r"(^|\.)a|b$", r"(^|\.)a.*\.xyz$", r"(^|\.)foo", "^example$",
                    r"(^|\.)foo.bar$", r"(^|\.)foo\.xyz$|bar$", r"(^|\.)a[0-9][0-9][0-9][0-9]\.xyz$",
                    r"(^|\.)[a-z]\..*$", r"(^|\.)\.xyz$", [], None, 42, [r"(^|\.)ok$", "unsafe"]):
            with self.subTest(pattern=pat), self.assertRaises(ValueError):
                domain_terms("PfUnknown", [{"domain_suffix": "other.test", "domain_regex": pat}])

    def test_cannot_substitute_unreviewed_order_or_move_new_service(self):
        code = (HERE / "on-generate.js").read_text(encoding="utf-8")
        ids = [r[0] for r in json.loads(re.search(r"const catalog = (\[.*?\n  \]);", code, re.DOTALL)[1])]
        with self.assertRaisesRegex(AssertionError, "Reviewed catalog"):
            check_directory_priority(ids, ids[::-1], {}, {})
        with self.assertRaisesRegex(AssertionError, "release slot"):
            check_directory_priority(["PfNew", *ids], [*ids, "PfNew"], {"PfNew": "new"}, {})

    def test_aggregate_can_mask_independent_bindings(self):
        hosts = {"PfThreads": "threads.net", "PfHuggingface": "huggingface.co",
                 "PfXai": "grok.com", "PfGooglefcm": "mtalk.google.com"}
        rules = {key: {"s": {name}, "d": set()} for key, name in hosts.items()}
        rules["PfAggregate"] = {"s": set(hosts.values()), "d": set()}
        shadowed = proxy_samples(["PfAggregate", *hosts], hosts, rules)
        self.assertEqual(shadowed, dict.fromkeys(hosts))
        self.assertEqual(proxy_samples(list(hosts), hosts, rules), hosts)

    def test_next_service_has_its_own_remote_selector(self):
        code = (HERE / "on-generate.js").read_text(encoding="utf-8")
        rows = json.loads(re.search(r"const catalog = (\[.*?\n  \]);", code, re.DOTALL)[1])
        catalog = [dict(id=r[0], label=r[1], rank=i * 2) for i, r in enumerate(rows, 1)]
        catalog.insert(1, service("synthetic", 3))
        with tempfile.TemporaryDirectory() as base:
            dst, added = stage(Path(base) / "template", [], catalog)
            self.assertEqual(added, {"PfSynthetic": "synthetic"})
            subprocess.run(["node", "-e", """
              const assert = require("node:assert/strict");
              const {full} = require("./check-profile.cjs");
              assert.equal(full.labels.PfSynthetic, "新增平台 · synthetic");
              assert.deepEqual(full.plan.filter(r => r[0] === "PfSynthetic"),
                [["PfSynthetic", "names", "default", "sing-box/PfSynthetic.srs"]]);
              const registry = require("./native.cjs").resources().filter(r => r.url.endsWith("/PfSynthetic.srs"));
              assert.equal(registry.length, 1);
              assert.equal(registry[0].format, "binary");
            """], cwd=dst, check=True, timeout=15)

    def test_daily_upgrades_across_rank_and_catalog_changes(self):
        source = (HERE / "on-generate.js").read_text(encoding="utf-8")
        rows = json.loads(re.search(r"const catalog = (\[.*?\n  \]);", source, re.DOTALL)[1])
        catalog = [dict(id=r[0], label=r[1], rank=i) for i, r in enumerate(rows, 100)]
        platforms = [dict(id="PfMicrosoftCopilot", outbound="default", rank=1),
                     dict(id="PfGoogleConnectivity", outbound="default", rank=2)]
        extra = [service("synthetic", 10000), service("another", 10001), service("third", 10002)]
        with tempfile.TemporaryDirectory() as temp:
            # Simulate count-driven swaps as well as additions across successive upgrades.
            shifted = list(catalog)
            ids = [r["id"] for r in shifted]
            for key in ("PfAnexia", "PfVercel"):
                i = ids.index(key)
                shifted[i] = service(shifted[i]["label"], shifted[i]["rank"])
            a, b = ids.index("PfAnexia"), ids.index("PfVercel")
            shifted[a], shifted[b] = shifted[b] | {"rank": shifted[a]["rank"]}, shifted[a] | {"rank": shifted[b]["rank"]}
            from routing_rules.policy.public_web import SLOTS
            self.assertEqual(set(SLOTS), WEB_IDS)
            web = [dict(id=k, rank=n, outbound=SLOTS[k]) for n, k in enumerate(SLOTS, 10)]
            builds = [stage(Path(temp) / f"day-{i}", policy + web, (shifted if i % 2 else catalog) + extra[:count])[0]
                      for i, (policy, count) in enumerate([
                          ([], 1), (platforms, 1), (platforms, 2), ([], 3), (platforms, 3)
                      ])]
            legacy = stage(Path(temp) / "pre-review", [], catalog, aligned=False)[0]
            subprocess.run(["node", "-e", """
              const assert = require("node:assert/strict");
              const path = require("node:path");
              const sub = { type: "Subscription", id: "demo", tag: "demo" };
              const base = {
                id: "fixture", name: "fixture", script: {code: ""},
                experimental: {clash_api: {external_controller: "127.0.0.1:1"},
                  cache_file: {enabled: true, cache_id: "fixture"}},
                outbounds: [
                  {id: "select", tag: "select", type: "selector", outbounds: [sub]},
                  {id: "local", tag: "local", type: "selector",
                    outbounds: [{type: "Built-in", id:"direct", tag:"direct"}]}
                ],
                route: {rules: [], rule_set: []},
                dns: {rules: [], final: "Remote-DNS", servers: [
                  {id:"Local-DNS", tag:"Local-DNS", type:"local"},
                  {id:"Remote-DNS", tag:"Remote-DNS", type:"tls", server:"192.0.2.1", detour:"select"}
                ]}
              };
              for(const block of [base.route,base.dns]) {
                for(const payload of ["direct","global"])
                  block.rules.push({type:"clash_mode",enable:true,payload,action:"route",outbound:"local"});
                block.rules.push({type:"InsertionPoint"});
              }
              const opts = {id: "test", cacheId: "test-cache"};
              let prior = require(path.join(process.argv[1],"native.cjs")).asNative(base,opts);
              for(const dir of [process.cwd(), ...process.argv.slice(2)]) {
                const next = require(path.join(dir,"native.cjs"));
                const changed = structuredClone(prior);
                changed.script.code += "\\n// not a verified daily template";
                assert.throws(() => next.upgrade(changed), /无法识别/);
                const unexpected = structuredClone(prior);
                unexpected.script.code = unexpected.script.code.replace("split/PfWechat.names.srs", "changed.srs");
                assert.throws(() => next.upgrade(unexpected), /无法识别/);
                prior = next.upgrade(prior);
                assert.deepEqual(prior, next.asNative(base, opts));
              }
            """, str(legacy), *map(str, builds)], cwd=HERE, timeout=40, check=True)


if __name__ == "__main__":
    unittest.main()
