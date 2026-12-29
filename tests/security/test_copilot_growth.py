"""Exercise the reviewed Copilot expansion with the real parser and client serializer."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from unittest import TestCase
from unittest.mock import MagicMock, patch

from routing_rules.clients import feeds
from routing_rules.extensions import build, catalog, protection, reports
from routing_rules.mainland.policy import DomainSet, suffixes
from routing_rules.policy import app_endpoints


KEY = "ai-copilot"
SOURCE = "https://docs.github.com/en/copilot/reference/copilot-allowlist-reference"
AZURE = "webpubsub.azure.com"
ADDED = {"production-copilot-host" + location + "." + AZURE for location in
         ("", "-austriaeast", "-centralus", "-centralus-02", "-eastasia", "-westus3")}
ADDED.update({"copilot-reports.github.com", "origin-tracker.githubusercontent.com"})
LEGACY = {"copilot-proxy.githubusercontent.com", "copilot-workspace.githubnext.com",
          "copilotprodattachments.blob.core.windows.net", "production-copilot-host-westus." + AZURE}
TELEMETRY = {"copilot-telemetry-service.githubusercontent.com", "copilot-telemetry.githubusercontent.com"}
BASE = {("domain", h) for h in LEGACY} | {("domain_suffix", "githubcopilot.com")}


def projection():
    entries = [["githubcopilot.com"], *[["full:" + h] for h in sorted(LEGACY)],
               *[["full:" + h, "@telemetry"] for h in sorted(TELEMETRY)]]
    with patch.object(catalog, "dlc_lines", return_value=entries) as reader:
        result = catalog.service_terms(None, None, catalog.SERVICES[KEY])
    reader.assert_called_once_with(None, "github-copilot")
    return result


def group(terms, info):
    tag = KEY + "-001"
    with patch.object(feeds, "write") as output:
        path = feeds.client_group(Path(), tag, terms, info["policy"])["sing-box"]
    body, = [text.encode("utf-8") for (file, text), _ in output.call_args_list if file.as_posix() == path]
    source = {"path": path, "bytes": len(body), "sha256": sha256(body).hexdigest()}
    shard = {"id": tag, "part": "names", "count": len(terms),
             "files": {"sing-box": source, "srs": {"sha256": None}}}
    return {"part": "names", "enabled": False, "policy": info["policy"], "count": len(terms),
            "shards": [shard], "srs_bytes": None, "choices": build.directions(KEY, info)}


class CopilotGrowth(TestCase):
    def setUp(self):
        self.rows, self.info = projection()
        self.before, self.after = group(BASE, self.info), group(self.rows, self.info)

    def test_service_and_platform_review_the_same_eight_exact_names(self):
        self.assertEqual(catalog.SERVICES[KEY]["exact"], sorted(ADDED))
        self.assertEqual(self.info["source"], SOURCE)
        self.assertEqual(app_endpoints.exact_hosts("PfGithubCopilot"), ADDED)
        for host in ADDED:
            row = dict(app_endpoints.witnesses())[host]
            self.assertEqual((row["default"], row["source"]), ("PfGithubCopilot", SOURCE))
        self.assertEqual(self.info["omitted"], {"advertising_or_telemetry": 2})
        self.assertEqual(self.rows, BASE | {("domain", h) for h in ADDED})
        names = DomainSet(self.rows)
        self.assertTrue(names.matches("api.githubcopilot.com", suffixes("api.githubcopilot.com")))
        controls = {AZURE, "azure.com", "github.com", "githubusercontent.com", "other." + AZURE,
                    "production-copilot-host-westus2." + AZURE, "copilot-reports2.github.com"}
        for host in controls | TELEMETRY | {"child." + h for h in ADDED} | {h + ".example.org" for h in ADDED}:
            with self.subTest(host=host):
                self.assertFalse(names.matches(host, suffixes(host)))

    def test_only_the_exact_forward_diff_is_credited(self):
        self.assertEqual(reports.reviewed_growth(KEY, self.before, self.after), 8)
        for old, delta in ((self.before, 8), (self.after, 0)):
            diff = reports.previous({KEY: self.after}, {"groups": {KEY: old}})
            self.assertEqual(diff["changes"][KEY]["delta"], delta)
        self.assertEqual(reports.reviewed_growth(KEY, self.after, self.after), 0)
        for other in ("games-taptap-global", "dev-github", "ai-other"):
            self.rejected(self.before, self.after, other)
        self.rejected(self.after, self.before)

    def rejected(self, before, after, key=KEY):
        self.assertEqual(reports.reviewed_growth(key, before, after), 0)
        with self.assertRaisesRegex(ValueError, "Review upstream size"):
            reports.previous({key: after}, {"groups": {key: before}})

    def test_real_substitutions_and_broadening_fail_even_with_identical_counts(self):
        for host in ADDED:
            for replacement in (("domain_suffix", host), ("domain", "child." + host)):
                changed = self.rows - {("domain", host)} | {replacement}
                with self.subTest(replacement=replacement):
                    self.rejected(self.before, group(changed, self.info))
        changed = BASE - {("domain_suffix", "githubcopilot.com")} | {("domain", "api.githubcopilot.com")}
        self.rejected(group(changed, self.info), self.after)

    def test_both_sides_require_one_named_disabled_proxy_shard_and_exact_bytes(self):
        changes = (("enabled", True), ("policy", "direct"), ("part", "ranges"), ("choices", ["default"]),
                   ("shards", []), ("shards.0.id", "ai-copilot-002"), ("shards.0.part", "ranges"),
                   ("shards.0.count", 8), ("shards.0.files.sing-box.path", "sing-box/other.json"),
                   ("shards.0.files.sing-box.bytes", 0), ("shards.0.files.sing-box.sha256", "0" * 64))
        for side in (0, 1):
            for name, value in changes:
                pair = deepcopy((self.before, self.after))
                obj = pair[side]
                *keys, final = name.split(".")
                for k in keys:
                    obj = obj[int(k) if k.isdigit() else k]
                obj[final] = value
                with self.subTest(side=side, field=name):
                    self.rejected(*pair)
            pair = deepcopy((self.before, self.after))
            pair[side]["shards"] *= 2
            self.rejected(*pair)


class CopilotProtection(TestCase):
    specs = {s["id"]: s for s in protection.LOCK["blocklists"]}

    def guard(self, services):
        core = MagicMock()
        core.rows.return_value = set()
        with (patch.object(protection, "game_keys", return_value=[]),
              patch.object(protection, "tags", return_value={}), patch.object(protection, "SHARED", ())):
            return protection.Protect(core, services, None)

    def block(self, guard, key, *hosts):
        spec = {**self.specs[key], "count": len(hosts)}
        return protection.parse_list(spec, ["||" + h + "^" for h in hosts], guard)[0]

    def test_missing_or_minimized_exact_hosts_stop_before_filter_subtraction(self):
        rows, info = projection()
        for host in ADDED:
            changed = rows - {("domain", host)}
            for terms in (changed, catalog.minimized(changed | {("domain_suffix", host.split(".", 1)[1])})):
                with self.subTest(host=host), self.assertRaisesRegex(ValueError, "Copilot endpoint scope"):
                    self.guard({KEY: (terms, info)})

    def test_no_new_ad_exemption_or_subdomain_protection(self):
        rows, info = projection()
        before = self.guard({"legacy": (BASE, info)})
        after = self.guard({KEY: (rows, info)})
        self.assertEqual(after.reviewed_exact, ADDED)
        for field in ("exact", "suffix", "locked_suffix", "ancestors", "tenant_anchors", "tenant_zones"):
            self.assertEqual(getattr(before, field), getattr(after, field), field)
        for host in ADDED:
            self.assertFalse(after.overlaps(host))
            for key in ("global-pro", "global-pro-plus", "cn-app-lite"):
                with self.subTest(key=key, host=host):
                    with self.assertRaisesRegex(ValueError, "covers an exact app host"):
                        self.block(after, key, host, "other.example.org")
                    child = "child." + host
                    self.assertEqual(self.block(after, key, child), {("domain_suffix", child)})

    def test_independent_threats_stop_even_with_an_existing_parent_exemption(self):
        prior = {("domain_suffix", h) for h in ("github.com", "githubusercontent.com", AZURE)}
        combined = {KEY: projection(), "legacy": (prior, {"family": "development"})}
        for services in ({}, combined):
            guard = self.guard(services)
            for host in ADDED:
                for key in ("threat-mini", "threat-medium", "fraud", "badware-hoster"):
                    for name in (p for p in suffixes(host) if "." in p):
                        with self.subTest(key=key, name=name), self.assertRaisesRegex(ValueError, "exact app host"):
                            self.block(guard, key, name, "other.example.org")
                spec = {**self.specs["phishing-active"], "count": 4, "exceptions": {"count": 1}}
                with self.subTest(host=host), self.assertRaisesRegex(ValueError, "exact app host"):
                    protection.active_phishing(spec, [host, "a.example.org", "b.example.org", "c.example.org"],
                                               ["unused.example.org"], guard)
