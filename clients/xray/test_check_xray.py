"""Exercise the fragment boundary and the offline Xray invocation."""
import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import check_xray
else:
    import check_xray


EXE = Path(sys.executable)
BANNER = b"Xray 26.11.9 (Xray, Penetrates Everything.)\n"
OK = b"Configuration OK.\r\n"


def result(code=0, log=BANNER + OK):
    return subprocess.CompletedProcess([], code, log, b"")


def rule(*domains):
    return {"type": "field", "domain": list(domains), "outboundTag": "SELECT_OUTBOUND"}


def document(*rules):
    return {"routing": {"rules": list(rules)}}


class XrayChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.directory = self.out / "v2ray-routing"
        self.directory.mkdir()
        self.first = self.directory / "one.json"
        self.last = self.directory / "two.json"
        self.row = rule("full:ads.example.org", "domain:tracker.example.org")
        self.good = document(self.row)
        self.run_xray = self.enterContext(patch.object(subprocess, "run", return_value=result()))

    def check(self):
        return check_xray.check(EXE, self.out)

    def test_complete_shards_are_passed_one_at_a_time(self):
        mixed = document(rule("domain:ads.test", r"regexp:(?i)^(?:[^.]+[.])+ads[.]test$",
                              r"regexp:^cdn[0-9]+[.]example[.]org$"))
        self.first.write_text(json.dumps(self.good), encoding="utf-8")
        self.last.write_text(json.dumps(mixed), encoding="utf-8")
        (self.out / "other.json").write_text("outside fragment directory", encoding="utf-8")
        before = {p: p.read_bytes() for p in self.directory.iterdir()}
        with patch.dict(os.environ, XRAY_LOCATION_CONFDIR=str(self.out), SECRET="unused"):
            self.assertEqual(self.check(), {"files": 2, "entries": 5, "regexp": 2,
                                            "regexp_files": 1, "version": "26.11.9"})
        self.assertEqual(before, {p: p.read_bytes() for p in self.directory.iterdir()})
        for call, source in zip(self.run_xray.call_args_list, [self.good, mixed], strict=True):
            self.assertEqual(call.args, ([str(EXE.resolve()), "run", "-test", "-c", "stdin:"],))
            config = json.loads(call.kwargs["input"])
            self.assertEqual(config, {**source, "outbounds": [
                {"protocol": "blackhole", "tag": "SELECT_OUTBOUND"}]})
            self.assertNotIn("XRAY_LOCATION_CONFDIR", call.kwargs["env"])
            self.assertNotIn("SECRET", call.kwargs["env"])
            self.assertGreater(call.kwargs["timeout"], 0)

    def test_no_shards_or_nonregular_input(self):
        with self.assertRaises(ValueError):
            self.check()
        self.first.mkdir()
        with self.assertRaisesRegex(ValueError, "one.json"):
            self.check()
        self.run_xray.assert_not_called()

    def test_reject_extra_configuration_and_misplaced_tags(self):
        invalid = [
            {**self.good, "inbounds": []}, {**self.good, "outbounds": []},
            {**self.good, "dns": {}},
            {"routing": {**self.good["routing"], "domainStrategy": "AsIs"}},
            document(), document(self.row, self.row),
            document({**self.row, "outboundTag": "direct"}),
            document({**self.row, "type": "other"}),
            document({**self.row, "ip": ["192.0.2.1"]}),
            document({**self.row, "balancerTag": "SELECT_OUTBOUND"}),
            document({**self.row, "domain": "full:ads.example.org"}),
            document(rule()), None, [], {"routing": None},
        ]
        for obj in invalid:
            with self.subTest(obj=obj), self.assertRaisesRegex(ValueError, "one.json"):
                self.first.write_text(json.dumps(obj), encoding="utf-8")
                self.check()
        self.run_xray.assert_not_called()

    def test_reject_duplicate_keys_or_terms_and_unknown_matchers(self):
        raw = json.dumps(self.good)
        cases = [raw.replace('"domain":', '"domain": [], "domain":'),
                 raw.replace('"routing":', '"routing": null, "routing":'), raw[:-1],
                 json.dumps(document(rule("full:a.test", "full:a.test")))]
        for item in (None, {}, "ext:other.dat:name", "geosite:cn", "keyword:ads",
                     "domain:", "full:.test", "domain:*.test", "regexp:", "regexp:a\nb"):
            cases.append(json.dumps(document(rule("domain:good.test", item))))
        for text in cases:
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "one.json"):
                self.first.write_text(text, encoding="utf-8")
                self.check()
        self.run_xray.assert_not_called()

    def test_fail_on_bad_exit_missing_proof_timeout_or_changed_binary(self):
        self.first.write_text(json.dumps(self.good), encoding="utf-8")
        self.last.write_text(json.dumps(self.good), encoding="utf-8")
        for failure in (result(23), result(0, BANNER), result(0, OK),
                        result(0, BANNER + b"Not Configuration OK.\n"),
                        result(0, BANNER.replace(b"26.", b"25.") + OK),
                        subprocess.TimeoutExpired("xray", 90)):
            self.run_xray.side_effect = [result(), failure]
            with self.subTest(failure=failure), self.assertRaisesRegex(ValueError, "two.json"):
                self.check()

    def test_cli_reports_rejected_regexp_without_a_success_summary(self):
        self.first.write_text(json.dumps(document(rule("regexp:("))), encoding="utf-8")
        self.run_xray.return_value = result(23, BANNER + b"error parsing regexp")
        args = ["check_xray.py", "--xray", str(EXE), "--dir", str(self.out)]
        out, err = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", args), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            with self.assertRaises(SystemExit) as status:
                check_xray.main()
        self.assertNotEqual(status.exception.code, 0)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("one.json", err.getvalue())
        self.assertIn("error parsing regexp", err.getvalue())


if __name__ == "__main__":
    unittest.main()
