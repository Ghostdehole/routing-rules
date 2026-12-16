from copy import deepcopy
from http.client import IncompleteRead
import json
from unittest import TestCase
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError

from routing_rules.mainland.education import _homepages
from routing_rules.education.crosscheck import baseline, checked_state, classify, check_result, download, refresh

CODE = "4111112345"
OTHER = "4111154321"
NOW = "2026-12-12"
DAY = "2026-12-11"
HOST = "www.demo.net"


def vote(publisher, url, domain=HOST):
    return dict(publisher=publisher, source=url, checked=DAY, domain=domain, sha256="a" * 64)


def reply(host=HOST, code=CODE, name="示例大学", item="Q1"):
    return dict(code={"value": code}, itemLabel={"value": name},
                institution={"value": "http://www.wikidata.org/entity/" + item},
                homepage={"value": "https://" + host + "/"})


def body(*items):
    return json.dumps({"results": {"bindings": items}}).encode()


class ReviewedSources(TestCase):
    def setUp(self):
        self.roster = [{"code": CODE, "name": "示例大学", "province": "甲省"}]
        self.item = dict(domain=HOST, name="示例大学", province="甲省", uses_lead=True, references=[
            vote("wikidata", "https://www.wikidata.org/wiki/Q1"),
            vote("haedu", "https://12345.gaokao.haedu.cn/")])
        self.facts = dict(schema=1, wikidata=dict(checked=DAY, sha256="a" * 64), schools={CODE: self.item})
        self.leads = dict(source="https://example.org/directory", schools={
            CODE: {"hosts": [HOST], "name": "示例大学"}})
        self.state = baseline(self.facts)

    def output(self):
        return classify(self.facts, self.state, self.roster, self.leads)

    @patch("routing_rules.education.crosscheck.time.sleep")
    @patch("routing_rules.education.crosscheck.open_publisher")
    def test_retry_transient_failure_but_respect_limits(self, request, pause):
        reply_stream = MagicMock()
        reply_stream.__enter__.return_value.read.return_value = body(reply())
        for exc in (TimeoutError(), IncompleteRead(b"part"), HTTPError("", 503, "", {}, None)):
            request.side_effect = [exc, reply_stream]
            self.assertEqual(download(), body(reply()))
        self.assertEqual(pause.call_count, 3)
        for status in (403, 404, 429):
            request.side_effect = [HTTPError("", status, "", {}, None)]
            with self.assertRaises(HTTPError):
                download()
        self.assertEqual(pause.call_count, 3)

    @patch("routing_rules.education.crosscheck.print")
    @patch("routing_rules.education.crosscheck.time.sleep")
    @patch("routing_rules.education.crosscheck.open_publisher", side_effect=IncompleteRead(b"truncated"))
    def test_repeated_truncation_retains_reviewed_exclusions(self, request, pause, notice):
        excluded = check_result(body(reply(host="www.changed.cn")), self.facts, DAY)
        self.assertIs(refresh(self.facts, excluded, download, NOW), excluded)
        self.assertEqual(excluded["withheld"], [CODE])
        self.assertEqual(request.call_count, 2)
        self.assertEqual(pause.call_count, 1)
        self.assertIn(DAY, notice.call_args.args[0])

    def test_evidence_exact_replay_and_non_cn_requires_three(self):
        active, withheld = self.output()
        self.assertEqual(withheld, set())
        ref = active[CODE]
        school = {"code": CODE, "homepage_leads": [HOST],
                  "services": {"official": {"status": "corroborated", "corroboration": ref}}}
        self.assertEqual(_homepages(school, set()), {HOST})
        ref.pop("directory")
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            _homepages(school, set())
        self.item["uses_lead"] = False
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            self.output()

    def test_two_named_cn_sources_without_candidate(self):
        self.item["uses_lead"] = False
        self.item["domain"] = "www.demo.edu.cn"
        for v in self.item["references"]:
            v["domain"] = self.item["domain"]
        self.state = baseline(self.facts)
        self.leads["schools"].clear()
        ref = self.output()[0][CODE]
        self.assertNotIn("directory", ref)
        school = {"code": CODE, "services": {"official": {"status": "corroborated", "corroboration": ref}}}
        self.assertEqual(_homepages(school, set()), {"www.demo.edu.cn"})

    def test_duplicate_publishers_wrong_institution_or_competing_owner(self):
        self.leads["schools"][OTHER] = {"name": "乙学院", "hosts": [HOST]}
        self.assertEqual(self.output(), ({}, {CODE}))
        del self.leads["schools"][OTHER]
        a = self.item["references"][1]
        a["source"] = "https://54321.gaokao.haedu.cn/"
        with self.assertRaises(ValueError):
            self.output()
        self.item["references"][1] = deepcopy(self.item["references"][0])
        with self.assertRaisesRegex(ValueError, "Duplicated"):
            self.output()

    def test_lead_changes_never_authorize_other_domains(self):
        for change in ({"name": "同码异名"}, {"hosts": [HOST, "www.somewhere.edu.cn"]}, {"hosts": []}):
            old = deepcopy(self.leads["schools"][CODE])
            self.leads["schools"][CODE].update(change)
            self.assertEqual(self.output(), ({}, {CODE}))
            self.leads["schools"][CODE] = old
        self.item["references"][1]["domain"] = "demo.net"
        with self.assertRaisesRegex(ValueError, "exact same host"):
            self.output()

    @patch("routing_rules.education.crosscheck.print")
    def test_recheck_fails_closed_without_reauthorizing_revoked_votes(self, notice):
        self.state = check_result(body(reply()), self.facts, NOW)
        self.assertEqual(self.output()[0][CODE]["references"][0]["checked"], NOW)
        for rows in ([reply(host="www.somewhere.net")], [reply(name="外校")], [reply(item="Q2")],
                     [reply(), reply(code=OTHER)], [reply(), reply(host="www.other.cn")]):
            self.state = check_result(body(*rows), self.facts, NOW)
            self.assertEqual(self.output(), ({}, {CODE}))
            for missing in (b"temporarily unavailable", body(), body(reply(code=OTHER))):
                self.assertIs(refresh(self.facts, self.state, lambda: missing, NOW), self.state)
        self.assertEqual(notice.call_count, 15)
        with self.assertRaises(ValueError):
            checked_state(dict(self.state, withheld=[OTHER]), self.facts)
        with self.assertRaises(ValueError):
            checked_state(dict(self.state, reviewed="0" * 64), self.facts)
