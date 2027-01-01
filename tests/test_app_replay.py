"""Exercise compiled policy order and DNS offline, without upstream downloads."""
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from routing_rules.checks import public_services as services
from routing_rules.extensions.policy import anchor
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy import app_endpoints as apps
from routing_rules.policy.replay import Matcher, check_app_selections
from routing_rules.policy.routing import STRICT_OPTIONS, policy, render
from routing_rules.policy.slots import insert, rule
from tests.delivery.test_delivery import fixture


COPILOT_UPSTREAM = {"copilot-proxy.githubusercontent.com", "production-copilot-host-westus.webpubsub.azure.com"}
COPILOT = COPILOT_UPSTREAM | apps.exact_hosts("PfGithubCopilot")
PACKS = {"cp4.cloudflare.com": "apple-intelligence", "open.tapapis.com": "games-taptap-global",
         "signalcaptchas.org": "im-signal", **dict.fromkeys(COPILOT, "ai-copilot")}
LOCAL = ("chatbox.run", "download-cdn.chatbox.run")


class AppReplay(TestCase):
    def setUp(self):
        from routing_rules.policy import public_web
        self.groups, self.scenes, self.transports = fixture()
        for group in self.groups:
            if group["id"] in public_web.SLOTS:
                group["outbound"] = public_web.SLOTS[group["id"]]
        children = {row["selector"] for _, row in apps.witnesses() if "selector" in row}
        early = {"PfAliyunIntl", "PfAlibabaIntl", "PfChinamobileIntl", "PfOverseasRegion", "PfBilibiliIntl"}
        keys = ["PfBilibiliIntl", "PfGithub", *sorted(apps.BASE, key=lambda key: key not in children)]
        for key in keys:
            row = next((g for g in self.groups if g["id"] == key), None)
            if row is None:
                row = dict(id=key, has_names=True, files={"srs": key + ".srs"})
                self.groups.append(row)
            row.update(outbound="inherit" if key in children else "default",
                       position="before_world" if key in early else "before_proxyfront")
        self.matcher = Matcher(Path(), self.groups)
        for group in self.groups:
            self.matcher.cache[group["id"], "names"] = DomainSet(())
        for host, row in apps.witnesses():
            for key in {row["default"], row.get("selector", row["default"])}:
                self.matcher.dataset(key, "names").exact.add(host)
        self.matcher.dataset("PfHkMobileWeb", "names").exact.update(public_web.MOBILE)
        self.matcher.dataset("PfGithubCopilot", "names").exact.update(COPILOT_UPSTREAM)
        self.matcher.dataset("PfGithub", "names").suffix.update(("github.com", "githubusercontent.com"))
        self.matcher.dataset("PfAzure", "names").suffix.add("azure.com")
        self.matcher.dataset("PfDomesticRegion", "names").exact.update(LOCAL)
        self.base = policy(self.groups, self.scenes, self.transports)
        self.packs = {}
        for key in sorted(set(PACKS.values())):
            part = {"id": key + "-001", "part": "names"}
            self.packs[key] = {"part": "names", "policy": "proxy", "shards": [part]}
            self.matcher.cache[part["id"], "names"] = DomainSet(
                ("domain", host) for host, pack in PACKS.items() if pack == key)

    def extended(self, base):
        additions = []
        for key, group in self.packs.items():
            name = group["shards"][0]["id"]
            row = rule(name, "names", name + ".srs", "default", base)
            additions.append(((anchor(key, group), "names"), row))
        return insert(base, additions)

    def selected(self):
        check_app_selections(self.matcher, self.groups, self.scenes, self.base)

    def test_oss_public_buckets_preserve_guards_and_manual_child_order(self):
        from routing_rules.policy import oss_regions as oss

        self.matcher.dataset("PfDomainsCn", "names").suffix.add("aliyuncs.com")
        for key in (oss.CHILD, oss.PARENT):
            self.matcher.dataset(key, "names").suffix.update(oss.ENDPOINTS)
        hidden = "blocked." + oss.ENDPOINTS[0]
        self.matcher.dataset("PfAdsSafe", "names").exact.add(hidden)
        for child in (None, "default", "direct", "reject"):
            # The generic fixture models most platforms with the default proxy.
            picks = {oss.PARENT: "hy2", "PfDomainsCn": "direct"}
            if child:
                picks[oss.CHILD] = child
            program = policy(self.groups, self.scenes, self.transports, overrides=picks)

            def witness(host):
                return services.first_hit(self.matcher, program, "oss", host)

            if child in (None, "default"):
                oss.check_owner(witness, selected=bool(child))
            for host in oss.witnesses():
                with self.subTest(child=child, host=host):
                    self.assertEqual(witness(host), (oss.CHILD if child else oss.PARENT,
                                                    child if child in ("direct", "reject") else "proxy"))
            self.assertEqual(witness(hidden), ("PfAdsSafe", "reject"))
            for other in ("cn-beijing.oss.aliyuncs.com", "bucket.cn-beijing.oss.aliyuncs.com",
                          "oss-cn-hongkong-internal.aliyuncs.com", "oss-eu-central-1-internal.aliyuncs.com",
                          "oss-accelerate-overseas.aliyuncs.com", "notcn-hongkong.oss.aliyuncs.com"):
                self.assertEqual(witness(other), ("PfDomainsCn", "direct"))
            self.assertEqual(witness(oss.ENDPOINTS[0] + ".invalid"), ("Final", "proxy"))

    def test_oss_both_copies_are_narrow_and_binding_is_atomic(self):
        from copy import deepcopy
        from routing_rules.policy import oss_regions as oss

        rows = [dict(id=key, domains=["geosite:" + source, "full:old.example.org"], rank=i,
                     position="before_world", outbound=action)
                for i, (key, source, action) in enumerate(((oss.CHILD, "aliyun@!cn", "inherit"),
                                                          (oss.PARENT, "alibaba@!cn", "default")))]
        original = deepcopy(rows)
        oss.bind(rows)
        self.assertEqual(set(oss.ENDPOINTS), {"cn-hongkong.oss.aliyuncs.com", "eu-central-1.oss.aliyuncs.com"})
        for new, old in zip(rows, original):
            self.assertEqual(new["domains"], old["domains"] + ["domain:" + h for h in oss.ENDPOINTS])
        for malformed in (rows, rows[::-1], rows[:1], [original[0], dict(original[1], position="before_cn")],
                          [original[0], dict(original[1], domains=["geosite:alibaba@!cn", "domain:oss.aliyuncs.com"])]):
            before = deepcopy(malformed)
            with self.assertRaises(ValueError):
                oss.bind(malformed)
            self.assertEqual(before, malformed)
        with self.assertRaises(ValueError):
            oss.check_owner(lambda host: (oss.PARENT, "proxy"), selected=True)

    def test_seven_profiles_and_manual_selections(self):
        services.check_app_cases(services.load_cases())
        for profile in ("baseline", "strict", "preset", "balanced", "balanced-cn", "balanced-strict", "heavy-strict"):
            with self.subTest(profile=profile):
                options = dict(STRICT_OPTIONS) if profile.endswith("strict") else {}
                options["extra_ads"] = profile in ("preset", "balanced-cn")
                program = policy(self.groups, self.scenes, self.transports, options)
                if profile.startswith(("balanced", "heavy")):
                    program = self.extended(program)
                services.check_app_profile(self.matcher, program, profile, self.packs)
        self.selected()

    def test_signal_owner_and_dns_follow_the_selected_layer_only_for_the_apex(self):
        host = "signalcaptchas.org"
        selected = policy(self.groups, self.scenes, self.transports, overrides={"PfSignal": "hy2"})
        extended = self.extended(self.base)
        for program, owner, outbound in ((self.base, "PfDomainsWorld", "default"),
                                         (selected, "PfSignal", "hy2"),
                                         (extended, "im-signal-001", "default")):
            with self.subTest(owner=owner):
                self.assertEqual(services.first_hit(self.matcher, program, owner, host), (owner, "proxy"))
                self.assertEqual([(r["outbound"], r["dns"]) for r in program["order"]
                                  if r["id"] == owner and r["part"] == "names"], [(outbound, "remote")])
                for other in ("www.signalcaptchas.org", "signalcaptchas.org.example.org", "notsignalcaptchas.org"):
                    self.assertEqual(services.first_hit(self.matcher, program, owner, other), ("Final", "proxy"))

    def test_copilot_exact_hosts_precede_github_and_azure_without_inheriting_neighbours(self):
        self.assertEqual(len(COPILOT), 10)
        selected = policy(self.groups, self.scenes, self.transports, overrides={"PfGithubCopilot": "hy2"})
        for program, owner, outbound in ((self.base, "PfGithubCopilot", "default"),
                                         (selected, "PfGithubCopilot", "hy2"),
                                         (self.extended(self.base), "ai-copilot-001", "default")):
            self.assertEqual([(r["outbound"], r["dns"]) for r in program["order"]
                              if r["id"] == owner and r["part"] == "names"], [(outbound, "remote")])
            for host in sorted(COPILOT):
                parent = "PfAzure" if host.endswith(".azure.com") else "PfGithub"
                with self.subTest(host=host, owner=owner, outbound=outbound):
                    self.assertEqual(services.first_hit(self.matcher, program, owner, host), (owner, "proxy"))
                    for other in ("sub." + host, "not-" + host):
                        self.assertEqual(services.first_hit(self.matcher, program, owner, other), (parent, "proxy"))
                    self.assertEqual(services.first_hit(self.matcher, program, owner, host + ".example.org"),
                                     ("Final", "proxy"))
            for other in ("webpubsub.azure.com", "other-tenant.webpubsub.azure.com",
                          "production-copilot-host-centralus-2.webpubsub.azure.com"):
                self.assertEqual(services.first_hit(self.matcher, program, owner, other), ("PfAzure", "proxy"))

    def test_copilot_generic_proxy_hits_cannot_replace_the_selected_group_or_pack(self):
        overlay = self.extended(self.base)
        pack = self.matcher.dataset("ai-copilot-001", "names").exact
        core = self.matcher.dataset("PfGithubCopilot", "names").exact
        for host in sorted(COPILOT - COPILOT_UPSTREAM):
            with self.subTest(host=host):
                pack.remove(host)
                with self.assertRaisesRegex(ValueError, host + ".*registered ai-copilot"):
                    services.check_app_profile(self.matcher, overlay, "balanced", self.packs)
                pack.add(host)
                core.remove(host)
                with self.assertRaisesRegex(ValueError, host + ".*PfGithubCopilot"):
                    self.selected()
                core.add(host)

    def test_signal_same_proxy_fallback_cannot_replace_registered_owner(self):
        host = "signalcaptchas.org"
        self.matcher.dataset("im-signal-001", "names").exact.remove(host)
        with self.assertRaisesRegex(ValueError, "signalcaptchas.*registered im-signal"):
            services.check_app_profile(self.matcher, self.extended(self.base), "balanced", self.packs)
        self.matcher.dataset("PfSignal", "names").exact.remove(host)
        with self.assertRaisesRegex(ValueError, "signalcaptchas.*PfSignal"):
            self.selected()
        self.matcher.dataset("PfDomainsWorld", "names").exact.remove(host)
        with self.assertRaisesRegex(ValueError, "signalcaptchas.*PfDomainsWorld"):
            services.check_app_profile(self.matcher, self.base, "baseline", self.packs)

    def test_old_desktop_origin_is_replayable_but_not_a_complete_candidate(self):
        old = [{"host": "ntfy.sh", "scope": "origin", "expect": "proxy", "evidence": "https://ntfy.sh/"}]
        self.matcher.dataset("PfOverseasRegion", "names").exact.remove("ntfy.sh")
        self.assertEqual(services.replay(self.matcher, self.base, "desktop", old), {"proxy": 1})
        with self.assertRaisesRegex(ValueError, "public app endpoint"):
            services.check_app_cases(old)
        cases = services.load_cases()
        for host in apps.exact_hosts() | set(LOCAL):
            with self.subTest(host=host), self.assertRaisesRegex(ValueError, host):
                services.check_app_cases([c for c in cases if c["host"] != host])
        for change in (old[0], {"expect": "observe"}, {"evidence": "https://example.org/source"}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "ntfy.sh"):
                services.check_app_cases([{**c, **change} if c["host"] == "ntfy.sh" else c for c in cases])
        partial = [(host, row) for host, row in apps.witnesses() if host != "ntfy.sh"]
        with patch.object(apps, "witnesses", return_value=partial), self.assertRaisesRegex(ValueError, "witnesses"):
            services.check_app_cases(cases)

    def test_same_action_wrong_owner_and_missing_shards(self):
        with self.assertRaisesRegex(ValueError, "registered"):
            services.check_app_profile(self.matcher, self.base, "balanced", self.packs)
        extended = self.extended(self.base)
        with self.assertRaisesRegex(ValueError, "first matched"):
            services.check_app_profile(self.matcher, extended, "preset", self.packs)
        for key in self.packs:
            host = next(h for h, _ in apps.witnesses() if PACKS.get(h) == key)
            for part in ({"id": key + "-002", "part": "names"}, {"id": key + "-001", "part": "ranges"}):
                packs = {**self.packs, key: {"shards": [part]}}
                with self.subTest(part=part), self.assertRaisesRegex(ValueError, host + ".*registered " + key):
                    services.check_app_profile(self.matcher, extended, "heavy-strict", packs)
        self.matcher.dataset("apple-intelligence-001", "names").exact.add("ntfy.sh")
        with self.assertRaisesRegex(ValueError, "ntfy.sh"):
            services.check_app_profile(self.matcher, extended, "balanced", self.packs)

    def test_wrong_domestic_owner_and_manual_spill(self):
        for host in LOCAL:
            with self.subTest(host=host), self.assertRaisesRegex(ValueError, "PfDomesticRegion"):
                services.accept({"host": host, "expect": "direct"}, "baseline", "PfDomainsCn", "direct")
        self.matcher.dataset("PfAliyunIntl", "names").exact.add(LOCAL[1])
        with self.assertRaisesRegex(ValueError, LOCAL[1]):
            self.selected()

    def test_proxy_parent_cannot_replace_selected_child(self):
        self.matcher.dataset("PfAliyunIntl", "names").exact.remove("trial.cn-hongkong.maas.aliyuncs.com")
        with self.assertRaisesRegex(ValueError, "PfAliyunIntl"):
            self.selected()

    def test_default_route_and_dns_must_agree_on_the_owning_selector(self):
        original = self.matcher.evaluate

        def split(program, host, dns=False):
            if dns and host == "login.minecrafteduservices.com":
                return "PfDomainsWorld", "remote"
            return original(program, host=host, dns=dns)

        with patch.object(self.matcher, "evaluate", split), self.assertRaisesRegex(ValueError, "disagrees"):
            services.check_app_profile(self.matcher, self.base, "baseline", self.packs)

    def test_only_simultaneous_selection_exposes_cross_service_shadow(self):
        self.matcher.dataset("PfAliyunIntl", "names").exact.add("login.minecrafteduservices.com")
        with self.assertRaisesRegex(ValueError, "PfMojang"):
            self.selected()

    def test_normalized_proxy_cannot_hide_default_route_or_local_dns(self):
        for field, wrong in (("outbound", "default"), ("dns", "adg")):
            def changed(*args, **kwargs):
                program = policy(*args, **kwargs)
                for row in program["order"]:
                    if row["outbound"] == "hy2" and row["part"] == "names":
                        row[field] = wrong
                return program

            with self.subTest(field=field), patch("routing_rules.policy.replay.policy", changed):
                with self.assertRaisesRegex(ValueError, "App override"):
                    self.selected()

    def test_rendered_hy2_and_dns_must_agree_with_source(self):
        for plane, field, before, after in (("route", "outbound", "hy2", "proxy"),
                                             ("dns", "server", "remote", "adg")):
            def changed(program):
                config = render(program)
                tags = {r["id"] + "-names" for r in program["order"] if r["outbound"] == "hy2"}
                row = next(r for r in config[plane]["rules"]
                           if r.get(field) == before and tags.intersection(r.get("rule_set", ())))
                row[field] = after
                return config

            with self.subTest(plane=plane), patch("routing_rules.policy.replay.render", changed):
                with self.assertRaises(ValueError):
                    self.selected()
