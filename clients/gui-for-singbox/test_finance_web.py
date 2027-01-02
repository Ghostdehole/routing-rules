"""Offline desktop replay across the OCBC move and the iFAST asset addition."""
from copy import deepcopy
import re
import unittest
from unittest.mock import patch

from domain_replay import first_hits, load_cases, verify_reviewed_entries, verify_web_slots
from edition import check_web_inventory
from routing_rules.policy import public_web as web
from routing_rules.policy.protected_services import FINANCE_ENTRIES, as_passwall, reviewed_entries, terms
from test_reviewed_desktop import data, names


FINANCE, REGION = "PfFinanceWeb", "PfOverseasRegion"


def profile(decoded, *, manual=False, dns_shadow=None):
    """Use a different exit for the hand-picked financial selector on both planes."""
    config = {"outbounds": [dict(tag="proxy", type="socks"), dict(tag="direct", type="direct")],
              "route": dict(final="proxy", rules=[]), "dns": dict(final="Remote-DNS", rules=[])}
    for key in decoded:
        direct = web.SLOTS.get(key) == "direct" or (manual and key == FINANCE)
        rule = dict(action="route", clash_mode="rule", rule_set=[names(key)])
        config["route"]["rules"].append(dict(rule, outbound="direct" if direct else "proxy"))
        config["dns"]["rules"].append(dict(rule, server="Local-DNS" if direct else "Remote-DNS"))
    if dns_shadow:
        config["dns"]["rules"].insert(0, dict(action="route", clash_mode="rule", server="Remote-DNS",
                                               rule_set=[names(dns_shadow)]))
    return first_hits(config, decoded)


def snapshot(previous):
    services = deepcopy(web.SERVICES)
    cases = load_cases()
    region = reviewed_entries()
    if previous:
        row = next(r for r in services if r["id"] == FINANCE)
        row["host"] = sorted(set(row["host"]) - web.FINANCE_PAIR)
        row["sources"].remove("https://" + web.OCBC + "/")
        cases = [r for r in cases if r["host"] != web.IFAST_ASSET]
        region |= {web.OCBC}
    decoded = {r["id"]: data(*r.get("suffix", ()), exact=r.get("host", ())) for r in services}
    decoded[REGION] = data(exact=region)
    return services, cases, decoded


class FinanceWebMigration(unittest.TestCase):
    def test_old_and_new_owners_and_unchanged_boundaries_on_both_planes(self):
        for previous in (True, False):
            services, cases, decoded = snapshot(previous)
            auto, manual = profile(decoded), profile(decoded, manual=True)
            with patch.object(web, "SERVICES", services):
                finance, expanded = verify_web_slots(cases, decoded, auto, manual)
            self.assertTrue(finance)
            self.assertEqual(expanded, not previous)
            verify_reviewed_entries(auto, manual, decoded, True, expanded=expanded)
            for lookup in (auto, manual):
                for host in web.FINANCE_PAIR:
                    if previous:
                        self.assertEqual(lookup(host), (REGION if host == web.OCBC else "Final", "proxy"))
                    else:
                        self.assertEqual(lookup(host), (FINANCE, "direct" if lookup is manual else "proxy"))
                        self.assertEqual(lookup(host, disabled=FINANCE), ("Final", "proxy"))
                for host in ("ocbc.com", "login.ocbc.com", "www.ocbc.com.hk", "child.www.ocbc.com",
                             "fundsupermart.com", "child.secure.fundsupermart.com", "fsm.global",
                             "www.fsm.global", "auth.fsm.global", "child.auth.fsm.global"):
                    self.assertEqual(lookup(host), ("Final", "proxy"))

    def test_prior_bank_entries_cannot_disappear_from_an_expanded_snapshot(self):
        for previous in (True, False):
            services, cases, decoded = snapshot(previous)
            cases = [r for r in cases if r["host"] not in FINANCE_ENTRIES]
            decoded[REGION]["d"] -= FINANCE_ENTRIES
            auto, manual = profile(decoded), profile(decoded, manual=True)
            with patch.object(web, "SERVICES", services):
                if previous:
                    self.assertEqual(verify_web_slots(cases, decoded, auto, manual), (False, False))
                    verify_reviewed_entries(auto, manual, decoded, True, finance=False, expanded=False)
                else:
                    with self.assertRaisesRegex(ValueError, "Regional bank witnesses"):
                        verify_web_slots(cases, decoded, auto, manual)

    def test_public_witnesses_web_table_and_binaries_must_be_one_edition(self):
        old, current = snapshot(True), snapshot(False)
        for services, cases, decoded in (old, current):
            other = current if services is old[0] else old
            with patch.object(web, "SERVICES", services):
                for sample, binary in ((other[1], decoded), (cases, other[2])):
                    with self.assertRaises(ValueError):
                        verify_web_slots(sample, binary, profile(binary), profile(binary, manual=True))
                for key in web.SLOTS:
                    partial = {name: row for name, row in decoded.items() if name != key}
                    with self.subTest(missing=key), self.assertRaisesRegex(ValueError, "Missing public web"):
                        verify_web_slots(cases, partial, profile(partial), profile(partial, manual=True))
        # A complete old regional binary needs the OCBC origin even though
        # earlier automatic and hand-picked selectors still work without it.
        with self.assertRaisesRegex(ValueError, "exact reviewed regional"):
            verify_reviewed_entries(profile(current[2]), profile(current[2]), current[2], True, expanded=False)

    def test_stale_hidden_rules_and_widened_finance_matches_are_rejected(self):
        _, cases, decoded = snapshot(False)
        for host in web.FINANCE_PAIR:
            for key, extra in ((REGION, {host}), (FINANCE, {"auth.fsm.global"})):
                stale = deepcopy(decoded)
                stale[key]["d"].update(extra)
                auto, manual = profile(stale), profile(stale, manual=True)
                self.assertEqual(auto(host), (FINANCE, "proxy"))
                with self.assertRaises(ValueError):
                    verify_web_slots(cases, stale, auto, manual)
                if key == REGION:
                    with self.assertRaisesRegex(ValueError, "Unexpected regional"):
                        verify_reviewed_entries(auto, manual, stale, True)
            for bad in (data(exact=decoded[FINANCE]["d"] - {host}),
                        data(host, exact=decoded[FINANCE]["d"]),
                        dict(decoded[FINANCE], r={re.compile("^" + re.escape(host) + "$")})):
                mixed = {**decoded, FINANCE: bad}
                with self.assertRaisesRegex(ValueError, "binary"):
                    verify_web_slots(cases, mixed, profile(mixed), profile(mixed, manual=True))
            shadow = {**decoded, "PfShadow": data(exact=[host])}
            for manual in (False, True):
                lookups = [profile(shadow, manual=p, dns_shadow="PfShadow" if p == manual else None)
                           for p in (False, True)]
                with self.assertRaisesRegex(ValueError, "first-hit mismatch"):
                    verify_web_slots(cases, shadow, *lookups)

    def test_policy_rows_must_match_the_same_snapshot_even_before_srs_replay(self):
        for previous in (False, True):
            services, _, decoded = snapshot(previous)
            rows = [dict(id=r["id"], outbound=r["outbound"], domains=as_passwall(terms(r))[0], ips=[])
                    for r in services]
            rows.append(dict(id=REGION, domains=["full:" + h for h in decoded[REGION]["d"]]))
            with patch.object(web, "SERVICES", services):
                check_web_inventory(rows, required=not previous)
                if previous:
                    with self.assertRaises(ValueError):
                        check_web_inventory(rows, required=True)
                for key in (FINANCE, REGION):
                    bad = deepcopy(rows)
                    domains = next(r["domains"] for r in bad if r["id"] == key)
                    term = "full:" + web.OCBC
                    if term in domains:
                        domains.remove(term)
                    else:
                        domains.append(term)
                    with self.subTest(previous=previous, key=key), self.assertRaises(ValueError):
                        check_web_inventory(bad)
                with self.assertRaises(ValueError):
                    check_web_inventory(rows + [rows[0]])
                with self.assertRaises(ValueError):
                    check_web_inventory(rows[1:])
