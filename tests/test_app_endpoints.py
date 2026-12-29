"""Offline checks of the endpoint manifest and its binding to ranked selectors."""
from copy import deepcopy
import json
from pathlib import Path
from unittest import TestCase
from urllib.parse import urlsplit

from routing_rules.policy import app_endpoints as apps


# Preserve the reviewed identities independently of the code reading the manifest.
# Additional evidence and probes may be appended without replacing existing hosts.
REVIEWED = {
    "model-studio-international": ("help.aliyun.com", "PfAlibabaIntl", "PfAliyunIntl",
        "cn-hongkong.dashscope.aliyuncs.com dashscope-intl.aliyuncs.com dashscope-us.aliyuncs.com "
        "trial.ap-southeast-1.maas.aliyuncs.com trial.cn-hongkong.maas.aliyuncs.com"),
    "coding-international": ("www.alibabacloud.com", "PfAlibabaIntl", "PfAliyunIntl",
        "coding-intl.dashscope.aliyuncs.com token-plan.ap-southeast-1.maas.aliyuncs.com"),
    "cmhk-prepaid": ("omniapi.hk.chinamobile.com", "PfOverseasRegion", "PfChinamobileIntl",
        "omniapi.hk.chinamobile.com"),
    "cmhk-portal": ("www.hk.chinamobile.com", "PfOverseasRegion", "PfChinamobileIntl",
        "www.hk.chinamobile.com"),
    "cmhk-policy": ("protocol.verification.hk.chinamobile.com", "PfOverseasRegion", "PfChinamobileIntl",
        "protocol.verification.hk.chinamobile.com"),
    "cmi-portal": ("www.cmi.chinamobile.com", "PfOverseasRegion", "PfChinamobileIntl",
        "www.cmi.chinamobile.com"),
    "taptap-international": ("developer.taptap.cn", "PfOverseasRegion", None, "open.tapapis.com"),
    "apple-private-compute": ("support.apple.com", "PfApple", "PfAppleIntelligence", "cp4.cloudflare.com"),
    "microsoft-online": ("learn.microsoft.com", "PfMicrosoft", None,
        "clientconfig.microsoftonline-p.net login.windows-ppe.net partnerservices.getmicrosoftkey.com"),
    "outlook-discovery": ("learn.microsoft.com", "PfMicrosoft", None, "prod-global-autodetect.acompli.net"),
    "azure-rights": ("learn.microsoft.com", "PfAzure", None, "api.aadrm.de"),
    "minecraft-education": ("edusupport.minecraft.net", "PfXbox", "PfMojang", "login.minecrafteduservices.com"),
    "git-windows-updates": ("github.com", "PfOverseasRegion", None, "gitforwindows.org"),
    "ntfy-official": ("docs.ntfy.sh", "PfOverseasRegion", None, "ntfy.sh"),
    "signal-verification": ("github.com", "PfDomainsWorld", "PfSignal", "signalcaptchas.org"),
    "github-copilot-service": ("docs.github.com", "PfGithubCopilot", None,
        "copilot-reports.github.com origin-tracker.githubusercontent.com "
        "production-copilot-host-austriaeast.webpubsub.azure.com "
        "production-copilot-host-centralus-02.webpubsub.azure.com "
        "production-copilot-host-centralus.webpubsub.azure.com "
        "production-copilot-host-eastasia.webpubsub.azure.com "
        "production-copilot-host-westus3.webpubsub.azure.com "
        "production-copilot-host.webpubsub.azure.com"),
}
SIGNAL_SOURCE = ("https://github.com/signalapp/Signal-iOS/blob/0ea898eb41ac77a1cb3ed97a394f33645fd06c22/"
                 "SignalServiceKit/Environment/TSConstants.swift")
SHARED_ZONES = [region + ".maas.aliyuncs.com" for region in
                ("ap-northeast-1", "ap-southeast-1", "cn-hongkong", "eu-central-1", "us-east-1")]
PUBLIC_MAAS = {host for _, _, _, hosts in REVIEWED.values()
               for host in hosts.split() if host.endswith(".maas.aliyuncs.com")}
TAGS = {
    "PfAliyunIntl": "aliyun@!cn", "PfChinamobileIntl": "chinamobile@!cn",
    "PfAppleIntelligence": "apple-intelligence", "PfMojang": "mojang",
    "PfSignal": "signal", "PfDomainsWorld": "geolocation-!cn",
    "PfGithubCopilot": "github-copilot",
    "PfAlibabaIntl": "alibaba@!cn", "PfApple": "apple", "PfXbox": "xbox",
    "PfMicrosoft": "microsoft", "PfAzure": "azure", "PfOverseasRegion": None,
}
PAIRS = {(p, c) for _, p, c, _ in REVIEWED.values() if c}
MODEL = "model-studio-international"


def manifest():
    return json.loads((Path(__file__).resolve().parents[1] / "policies/app-endpoints.json").read_bytes())


def entry(doc, name):
    return next(r for r in doc["services"] if r["key"] == name)


def catalog():
    children = {c for _, c in PAIRS}
    rows = [dict(id=key, rank=10 * i, outbound="inherit" if key in children else "default",
                 aliases=["legacy-" + key], ips=["geoip:sample"],
                 domains=["geosite:" + tag] if tag else ["full:legacy.example.org", "domain:old.example.org"])
            for i, (key, tag) in enumerate(TAGS.items(), 1)]
    rows.insert(2, dict(id="PfUnrelated", rank=25, outbound="direct", domains=["full:private.example.org"]))
    return rows


class ManifestTests(TestCase):
    def invalid(self, key="taptap-international", **changes):
        doc = manifest()
        entry(doc, key).update(changes)
        with self.subTest(service=key, change=changes), self.assertRaises(ValueError):
            apps.validate(doc)

    def test_original_hosts_official_sources_and_owners_survive(self):
        doc = manifest()
        self.assertEqual(apps.validate(doc), apps.SERVICES)
        self.assertEqual(apps.EVIDENCE_SITES, {key: r[0] for key, r in REVIEWED.items()})
        self.assertEqual({row["key"] for row in doc["services"]}, set(REVIEWED))
        for key, (site, parent, child, hosts) in REVIEWED.items():
            row = entry(doc, key)
            src = urlsplit(row["source"])
            with self.subTest(key=key):
                self.assertEqual((src.scheme, src.netloc, src.query, src.fragment), ("https", site, "", ""))
                self.assertTrue(src.path.strip("/"))
                self.assertEqual((row["default"], row.get("selector")), (parent, child))
                self.assertLessEqual(set(hosts.split()), set(row["exact"]))
        self.assertFalse(any("suffix" in row for row in doc["services"]))

    def test_signal_verification_is_an_exact_host_with_pinned_ios_evidence(self):
        row = entry(manifest(), "signal-verification")
        self.assertEqual(row["source"], SIGNAL_SOURCE)
        self.assertEqual(row["exact"], ["signalcaptchas.org"])
        self.invalid(row["key"], source=SIGNAL_SOURCE + "#L190-L191")
        self.invalid(row["key"], suffix=row["exact"])
        for host in ("*.signalcaptchas.org", "domain:signalcaptchas.org", ".signalcaptchas.org"):
            self.invalid(row["key"], exact=[host])

    def test_copilot_keeps_its_upstream_rules_and_adds_only_documented_exact_names(self):
        row = entry(manifest(), "github-copilot-service")
        self.assertEqual(row["source"], "https://docs.github.com/en/copilot/reference/copilot-allowlist-reference")
        self.assertNotIn("selector", row)
        expected = REVIEWED[row["key"]][3].split()
        self.assertEqual(row["exact"], expected)
        groups = catalog()
        apps.bind(groups)
        owner = next(g for g in groups if g["id"] == "PfGithubCopilot")
        self.assertEqual(owner["domains"], ["geosite:github-copilot"] + ["full:" + h for h in expected])
        for zone in ("github.com", "githubusercontent.com", "webpubsub.azure.com"):
            self.invalid(row["key"], suffix=[zone])
            self.invalid(row["key"], exact=["*." + zone])

    def test_incomplete_and_substituted_manifest_fails_in_any_order(self):
        doc = manifest()
        doc["services"].reverse()
        self.assertEqual(apps.validate(doc), doc["services"])
        for key in REVIEWED:
            fewer = [r for r in doc["services"] if r["key"] != key]
            with self.subTest(omitted=key), self.assertRaises(ValueError):
                apps.validate({**doc, "services": fewer})
        for replacement in ("unknown", "apple-private-compute", "bad/key"):
            doc = manifest()
            entry(doc, "taptap-international")["key"] = replacement
            with self.subTest(replacement=replacement), self.assertRaises(ValueError):
                apps.validate(doc)

    def test_scope_schema_and_service_identity(self):
        doc = manifest()
        for change in ({"schema": True}, {"schema": 1.0}, {"schema": 2}, {"scope": "allow"},
                       {"reviewed": "2026-02-30"}, {"extra": []}, {"services": []},
                       {"services": doc["services"] + [doc["services"][0]]}):
            with self.subTest(change=next(iter(change))), self.assertRaises(ValueError):
                apps.validate({**doc, **change})
        for change in ({"default": "PfUnknown"}, {"selector": None}, {"selector": "PfUnknown"},
                       {"selector": "PfOverseasRegion"}, {"outbound": "direct"}, {"allow": True}):
            self.invalid(**change)

    def test_sensitive_links_and_wrong_evidence_authority(self):
        for url in ("http://developer.taptap.cn/doc", "https:///doc", "https://developer.taptap.cn/white space",
                    "https://developer.taptap.cn/", "https://developer.taptap.cn/doc?",
                    "https://developer.taptap.cn/doc#", "https://developer.taptap.cn/doc\\other",
                    "https://developer.taptap.cn/doc\x01", "https://developer.taptap.cn/doc\n",
                    "https://user:example@developer.taptap.cn/doc", "https://developer.taptap.cn:443/doc",
                    "https://developer.taptap.cn/doc?token=example", "https://developer.taptap.cn/doc#key=example",
                    "https://developer.taptap.cn.evil.org/doc", "https://127.0.0.1/secret",
                    "https://not_a_domain/test", "https://support.apple.com/en-us/101555"):
            self.invalid(source=url)
        for key in REVIEWED:
            self.invalid(key, source="https://unreviewed.example.org/doc")

    def test_exact_host_normalization_and_uniqueness(self):
        for host in ("", "localhost", "127.0.0.1", "*.tapapis.com", ".tapapis.com", "open.tapapis.com.",
                     "open.tapapis.com:443", "user@tapapis.com", "tapapis.com/path", "OPEN.tapapis.com",
                     "open..tapapis.com", "bad-.com", "a" * 64 + ".org", ".".join(["a" * 63] * 4), None):
            self.invalid(exact=[host])
        for names in ([], "open.tapapis.com", ["open.tapapis.com"] * 2, ["z.example.org", "a.example.org"],
                      ["cp4.cloudflare.com"]):
            self.invalid(exact=names)

    def test_no_extension_to_shared_regional_suffixes(self):
        for key in REVIEWED:
            self.invalid(key, suffix=SHARED_ZONES)
        for suffix in ([SHARED_ZONES[1]], ["maas.aliyuncs.com"], ["*.aliyuncs.com"], ["aliyuncs.com"], []):
            self.invalid(MODEL, suffix=suffix)
        for host in ("*.maas.aliyuncs.com", "domain:" + SHARED_ZONES[0], "." + SHARED_ZONES[0]):
            self.invalid(MODEL, exact=[host])


class BindingTests(TestCase):
    def test_terms_are_sorted_unique_and_scoped_to_each_owner(self):
        all_hosts = {h for r in apps.SERVICES for h in r["exact"]}
        self.assertEqual(apps.exact_hosts(), all_hosts)
        self.assertEqual(apps.BASE, TAGS)
        for key in (*TAGS, "PfUnrelated"):
            rows = [r for r in apps.SERVICES if key in (r["default"], r.get("selector"))]
            exact = {h for row in rows for h in row["exact"]}
            with self.subTest(key=key):
                self.assertEqual(apps.exact_hosts(key), exact)
                self.assertEqual(apps.terms(key), sorted("full:" + h for h in exact))

    def test_shared_private_and_other_workspace_names_are_outside_additions(self):
        # These zones are shared with private endpoints. Even a valid regional
        # suffix must never become an app predicate or a synthetic subscription.
        for key in TAGS:
            terms = apps.terms(key)
            expected = PUBLIC_MAAS if key in ("PfAliyunIntl", "PfAlibabaIntl") else set()
            self.assertEqual({t for t in terms if t.endswith(".maas.aliyuncs.com")},
                             {"full:" + h for h in expected})
            for zone in SHARED_ZONES:
                self.assertNotIn("domain:" + zone, terms)
                for prefix in ("", "private.", "vpc.", "workspace.", "routing-probe."):
                    self.assertNotIn("full:" + prefix + zone, terms)

    def test_binding_appends_without_reordering_or_replacing_upstream_rows(self):
        rows = catalog()
        expected = deepcopy(rows)
        for row in expected:
            if row["id"] in TAGS:
                row["domains"].extend(apps.terms(row["id"]))
        apps.bind(rows)
        self.assertEqual(rows, expected)
        with self.assertRaises(ValueError):
            apps.bind(rows)
        self.assertEqual(rows, expected)

    def rejects_without_partial_binding(self, rows):
        original = deepcopy(rows)
        with self.assertRaises(ValueError):
            apps.bind(rows)
        self.assertEqual(rows, original)

    def test_missing_duplicate_rebound_and_changed_sources_abort_atomically(self):
        for key in TAGS:
            rows = catalog()
            row = next(r for r in rows if r["id"] == key)
            with self.subTest(key=key):
                self.rejects_without_partial_binding([r for r in rows if r is not row])
                self.rejects_without_partial_binding(rows + [deepcopy(row)])
                if TAGS[key]:
                    row["domains"] = ["geosite:unreviewed"]
                else:
                    row["domains"].append(apps.terms(key)[0])
                self.rejects_without_partial_binding(rows)

    def test_late_overseas_row_is_validated_before_first_append(self):
        for malformed in (None, {}, (), "full:legacy.example.org", [None], [""], [12]):
            rows = catalog()
            rows[-1]["domains"] = malformed
            with self.subTest(domains=malformed):
                self.rejects_without_partial_binding(rows)
        rows = catalog()
        rows[-1]["domains"] = []
        apps.bind(rows)
        self.assertEqual(rows[-1]["domains"], apps.terms("PfOverseasRegion"))

    def test_every_parent_must_remain_active(self):
        for parent in {r[1] for r in REVIEWED.values()}:
            for outbound in ("inherit", "direct", "reject", "hy2"):
                rows = catalog()
                next(r for r in rows if r["id"] == parent)["outbound"] = outbound
                with self.subTest(parent=parent, outbound=outbound):
                    self.rejects_without_partial_binding(rows)

    def test_selector_must_be_optional_and_rank_strictly_before_its_active_parent(self):
        for parent, child in PAIRS:
            for change in ({"outbound": "default"}, {"outbound": "hy2"}, {"rank": 0}, {"rank": 1}):
                rows = catalog()
                by_id = {r["id"]: r for r in rows}
                if "rank" in change:
                    change["rank"] += by_id[parent]["rank"]
                by_id[child].update(change)
                with self.subTest(target=child, change=change):
                    self.rejects_without_partial_binding(rows)


class OwnerTests(TestCase):
    def test_witnesses_cover_only_the_reviewed_exact_hosts_once(self):
        probes = list(apps.witnesses())
        actual = dict(probes)
        self.assertEqual(len(actual), len(probes))
        self.assertEqual(actual.keys(), apps.exact_hosts())
        self.assertLessEqual(PUBLIC_MAAS, actual.keys())
        for row in apps.SERVICES:
            for host in row["exact"]:
                self.assertEqual(actual[host], row)

    def test_verdict_requires_exact_owner_and_proxy_for_every_witness(self):
        for desktop in (False, True):
            expected = {}
            alternatives = {}
            for host, row in apps.witnesses():
                _, parent, child, _ = REVIEWED[row["key"]]
                owner = child if child and (desktop or child == "PfAppleIntelligence") else parent
                expected[host] = (owner, "proxy")
                alternatives[host] = {parent, child, "PfOverseasRegion", "Final"} - {owner, None}
            seen = []

            def verdict(host):
                seen.append(host)
                return expected[host]

            apps.check_owners(verdict, desktop=desktop)
            self.assertCountEqual(seen, expected.keys())
            for host, (owner, _) in expected.items():
                errors = [(owner, "direct"), (owner, "reject")] + [(k, "proxy") for k in alternatives[host]]
                for wrong in errors:
                    with self.subTest(host=host, desktop=desktop, wrong=wrong), self.assertRaises(ValueError):
                        apps.check_owners(lambda h: wrong if h == host else expected[h], desktop=desktop)
