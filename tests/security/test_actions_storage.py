"""Offline checks for the reviewed Actions hosts and the two V2Fly encodings."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock

from routing_rules.extensions import catalog, reports
from routing_rules.policy import github_actions as actions


# Keep the approved ranges and literal upstream syntax independent of the parser.
REGEX = r"regexp:^productionresultssa\d+\.blob\.core\.windows\.net$"
ZONE = "blob.core.windows.net"
PARENTS = (ZONE, "core.windows.net", "windows.net")
SHARED_REGEX = r"^.*\.blob\.core\.windows\.net$"


def host(number):
    return f"productionresultssa{number}.blob.core.windows.net"


LEGACY = frozenset(host(i) for i in range(20))
APPROVED = LEGACY | {host(i) for i in (*range(30, 50), *range(100, 200))}


def legacy_rows():
    return [["full:" + host(i)] for i in range(20)]


def other_rows():
    # Model the 38 unaffected records, including includes and flagged telemetry.
    return [["include:github-copilot"], ["github.com"], ["full:github-cloud.s3.amazonaws.com"],
            *[[f"site{i}.example.org"] for i in range(33)],
            ["cafe.github.com", "@telemetry"], ["collector.github.com", "@telemetry"]]


def meta(names):
    return {"domains": {"actions": names, "packages": ["unrelated.example.org"]}}


class ActionsMetadata(TestCase):
    def test_approved_identifiers_and_legacy_subset(self):
        self.assertIsInstance(actions.HOSTS, frozenset)
        self.assertIsInstance(actions.LEGACY, frozenset)
        self.assertEqual(len(APPROVED), 140)
        self.assertEqual(actions.HOSTS, APPROVED)
        self.assertEqual(actions.LEGACY, LEGACY)
        self.assertEqual(actions.DLC_REGEX, REGEX)

    def test_unrelated_and_future_entries_do_not_expand_the_inventory(self):
        names = sorted(APPROVED, reverse=True)
        extra = ["*.actions.githubusercontent.com", "github.com", "unrelated.blob.core.windows.net",
                 host(20), host(29), host(50), host(99), host(200), host(999)]
        for entries in (names, extra + names):
            with self.subTest(count=len(entries)):
                result = actions.check_meta(meta(entries))
                self.assertIsInstance(result, frozenset)
                self.assertEqual(result, APPROVED)

    def test_one_missing_or_duplicated_host_fails_even_if_total_size_looks_right(self):
        for name in APPROVED:
            rest = sorted(APPROVED - {name})
            for entries in (rest, rest + [host(200)], rest + [name, name]):
                with self.subTest(name=name, count=len(entries)), self.assertRaises(ValueError):
                    actions.check_meta(meta(entries))

    def test_wildcards_and_lookalikes_cannot_replace_a_missing_owner(self):
        rest = sorted(APPROVED - {host(0)})
        for item in ("*.blob.core.windows.net", "productionresultssa*.blob.core.windows.net",
                     REGEX, host("00"), host(0) + ".example.org", "child." + host(0),
                     "https://" + host(0) + "/", "full:" + host(0)):
            with self.subTest(item=item), self.assertRaises(ValueError):
                actions.check_meta(meta(rest + [item]))

    def test_metadata_requires_the_actions_list(self):
        for doc in (None, [], {}, {"domains": []}, {"actions": sorted(APPROVED)},
                    {"domains": {"packages": sorted(APPROVED)}}, meta(None), meta(" ".join(APPROVED)),
                    meta(dict.fromkeys(APPROVED)), meta(tuple(APPROVED)), meta([None, *APPROVED])):
            with self.subTest(kind=type(doc)), self.assertRaises(ValueError):
                actions.check_meta(doc)


class ActionsCommunity(TestCase):
    def test_both_encodings_keep_only_twenty_legacy_literals_and_unrelated_rows(self):
        original = other_rows() + legacy_rows()
        self.assertEqual(actions.normalize(original), other_rows() + legacy_rows())
        ordinary = other_rows()
        rows = actions.normalize(ordinary[:-2] + [[REGEX]] + ordinary[-2:])
        self.assertCountEqual(rows, other_rows() + legacy_rows())
        self.assertEqual([r for r in rows if r not in legacy_rows()], other_rows())

    def test_ambiguous_partial_and_flagged_inputs_fail(self):
        old = legacy_rows()
        invalid = [
            old[:-1], old + old[:1], old[:-1] + old[:1], old + [[REGEX]],
            old[:-1] + [[*old[-1], "@cn"]], old + [["full:" + host(30)]],
            [[REGEX], [REGEX]], [[REGEX, "@!cn"]], [[REGEX, "@ads"]],
            [[REGEX], ["full:" + host(0)]],
        ]
        for rows in invalid:
            with self.subTest(rows=rows[-2:]), self.assertRaises(ValueError):
                actions.normalize(other_rows() + rows)

    def test_a_valid_storage_block_does_not_authorize_an_extra_shared_suffix(self):
        for storage in (legacy_rows(), [[REGEX]]):
            for zone in PARENTS:
                for token in (zone, "domain:" + zone):
                    with self.subTest(token=token, version=len(storage)), self.assertRaises(ValueError):
                        actions.normalize(other_rows() + storage + [[token]])

    def test_only_the_reviewed_regex_is_accepted(self):
        for item in (REGEX.replace(r"\d+", ".*"), REGEX.replace(r"\d+", "[0-9]+"),
                     REGEX.replace(r"\d+", r"\D+"), REGEX.replace(r"\.", "."),
                     REGEX.replace("^", ""), REGEX[:-1], "domain:blob.core.windows.net",
                     "blob.core.windows.net", "domain:" + host(0)):
            with self.subTest(item=item), self.assertRaises(ValueError):
                actions.normalize(other_rows() + [[item]])

    def read_fixture(self, rows, key="github"):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "dlc" / "data" / key
            path.parent.mkdir(parents=True)
            body = "\n".join(" ".join(row) + " # fixture" for row in rows)
            path.write_text("# GitHub\n\n" + body + "\n", encoding="utf-8-sig")
            return catalog.dlc_lines(root, key)

    def test_normalize_before_size_check_without_weakening_it(self):
        expected = other_rows() + legacy_rows()
        for version in (legacy_rows(), [[REGEX]]):
            with self.subTest(version=len(version)):
                self.assertCountEqual(self.read_fixture(other_rows() + version), expected)
                with self.assertRaisesRegex(ValueError, "Review upstream size"):
                    self.read_fixture(other_rows()[:20] + version)

    def test_case_folding_must_not_change_a_regex_escape_into_the_approved_one(self):
        with self.assertRaises(ValueError):
            self.read_fixture(other_rows() + [[REGEX.replace(r"\d", r"\D")]])

    def test_other_community_keys_keep_their_own_size_and_syntax(self):
        rows = [[REGEX], ["gitlab.com"], ["host.example"], ["docs.example"], ["images.example"]]
        self.assertEqual(self.read_fixture(rows, "gitlab"), rows)

    def test_github_selector_requires_a_matching_core_and_keeps_unrelated_terms(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "dlc/data/github"
            source.parent.mkdir(parents=True)
            for version in (legacy_rows(), [[REGEX]]):
                source.write_text("\n".join(" ".join(r) for r in other_rows() + version), encoding="utf-8")
                core = Mock()
                core.rows.return_value = {("domain", h) for h in APPROVED}
                result, info = catalog.service_terms(core, root, catalog.SERVICES["dev-github"])
                core.rows.assert_called_once_with("PfGithub")
                self.assertEqual(info["policy"], "proxy")
                self.assertIn(("domain_suffix", "github.com"), result)
                self.assertIn(("domain", "github-cloud.s3.amazonaws.com"), result)
                self.assertEqual({pair for pair in result if pair[1].endswith(ZONE)},
                                 {("domain", h) for h in APPROVED})
                core.rows.return_value = {("domain", h) for h in LEGACY}
                with self.assertRaises(ValueError):
                    catalog.service_terms(core, root, catalog.SERVICES["dev-github"])


class ActionsProjection(TestCase):
    pattern = (1, REGEX.removeprefix("regexp:"))
    prior = {(3, name) for name in LEGACY}
    ordinary = {(2, "github.com"), (3, "github-cloud.s3.amazonaws.com")}
    projected = {("domain", name) for name in APPROVED}

    def test_source_weight_preserves_legacy_size_and_tracks_unrelated_terms(self):
        for ordinary in (set(), self.ordinary, self.ordinary | {(2, "another.example.org")}):
            expected = len(ordinary | self.prior)
            for storage in (self.prior, {self.pattern}):
                entries = frozenset(ordinary | storage)
                with self.subTest(ordinary=ordinary, storage_count=len(storage)):
                    self.assertEqual(actions.source_weight(entries), expected)
                    self.assertEqual(entries, ordinary | storage)

    def test_legacy_tag_gets_only_the_missing_approved_accounts(self):
        render = Mock()
        result = actions.project(self.ordinary | self.prior, render)
        self.assertCountEqual(result, ["geosite:github", *["full:" + name for name in APPROVED - LEGACY]])
        render.assert_not_called()

    def test_regex_is_replaced_by_exact_accounts_before_rendering(self):
        expected = self.ordinary | {(3, name) for name in APPROVED}

        def render(entries):
            self.assertEqual(entries, expected)
            return sorted({2: "domain:", 3: "full:"}[kind] + name for kind, name in entries)

        original = frozenset(self.ordinary | {self.pattern})
        result = actions.project(original, render)
        self.assertEqual(result, render(expected))
        self.assertIn(self.pattern, original)

    def test_wrong_kind_missing_mixed_and_wider_geosite_terms_fail(self):
        invalid = [set(), self.prior - {(3, host(0))}, self.prior | {self.pattern},
                   self.prior | {(3, host(30))}, {(2, host(0))}, {(3, self.pattern[1])},
                   {(1, self.pattern[1].replace(r"\d+", ".*"))},
                   {(1, self.pattern[1].replace(r"\d", r"\D"))}]
        for storage in (self.prior, {self.pattern}):
            invalid.extend(storage | {term} for term in
                           [(2, v) for v in PARENTS] + [(0, ZONE), (1, SHARED_REGEX)])
        for entries in invalid:
            render = Mock()
            with self.subTest(entries=entries), self.assertRaises(ValueError):
                actions.project(self.ordinary | entries, render)
            with self.subTest(entries=entries), self.assertRaises(ValueError):
                actions.source_weight(self.ordinary | entries)
            render.assert_not_called()

    def test_projected_matches_are_exact_without_a_second_wider_predicate(self):
        actions.validate_projection(self.projected | {("domain_suffix", "github.com"),
                                                      ("domain", "another.blob.core.windows.net")})
        for name in APPROVED:
            with self.subTest(missing=name), self.assertRaises(ValueError):
                actions.validate_projection(self.projected - {("domain", name)})
        extra = [("domain", host(20)), ("domain_suffix", host(0)), ("domain_regex", self.pattern[1]),
                 ("domain_keyword", "productionresultssa"), ("domain_keyword", ZONE),
                 ("domain_regex", SHARED_REGEX)]
        extra.extend(("domain_suffix", p + z) for z in PARENTS for p in ("", "."))
        for term in extra:
            with self.subTest(term=term), self.assertRaises(ValueError):
                actions.validate_projection(self.projected | {term})


def archive_group(new):
    # Recomputed from the previous published JSON and just the 120 approved additions.
    size, digest = ((174, "70d7108f3471d3437c04fc4fac058dc66545e130a1aa222980a5fef70ccde549") if new else
                    (54, "630504794caf2d5ab2a8b46fa54ab9da4032c6816368132f8d699f7a0555c835"))
    part = {"id": "dev-github-001", "part": "names", "count": size,
            "files": {"sing-box": {"sha256": digest}, "srs": {"sha256": str(int(new)) * 64}}}
    return {"count": size, "part": "names", "choices": ["default", "hy2"], "shards": [part], "srs_bytes": 100}


class ActionsGrowth(TestCase):
    def test_only_the_reviewed_forward_transition_receives_growth_credit(self):
        previous, current = archive_group(False), archive_group(True)
        self.assertEqual(actions.approved_growth(previous, current), 120)
        for pair in ((current, previous), (previous, previous), (current, current)):
            self.assertEqual(actions.approved_growth(*pair), 0)
        label = "dev-github"
        report = reports.previous({label: current}, {"groups": {label: previous}})
        self.assertEqual(report["changes"][label]["delta"], 120)
        with self.assertRaisesRegex(ValueError, "Review upstream size"):
            reports.previous({"another": current}, {"groups": {"another": previous}})

    def test_each_side_requires_one_exact_shard_and_both_counts_and_hashes(self):
        for side in (0, 1):
            for field in ("group count", "part count", "id", "extra", "missing", "sha256", "files"):
                before, after = pair = [archive_group(False), archive_group(True)]
                group = pair[side]
                part = group["shards"][0]
                if field == "group count":
                    group["count"] += 1
                elif field == "part count":
                    part["count"] += 1
                elif field == "id":
                    part["id"] = "dev-github-002"
                elif field == "extra":
                    group["shards"].append(part.copy())
                elif field == "missing":
                    group["shards"] = []
                elif field == "sha256":
                    part["files"]["sing-box"]["sha256"] = "a" * 64
                else:
                    part["files"].pop("sing-box")
                with self.subTest(side=side, field=field):
                    self.assertEqual(actions.approved_growth(before, after), 0)
                    with self.assertRaisesRegex(ValueError, "Review upstream size"):
                        reports.previous({"dev-github": after}, {"groups": {"dev-github": before}})
