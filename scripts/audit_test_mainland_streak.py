from contextlib import redirect_stdout
from datetime import date, datetime, timedelta, timezone
from io import BytesIO, StringIO
from unittest import TestCase
from unittest.mock import patch

from mainland_streak import history, main, recent_success, streak


TODAY = date(2027, 1, 3)


def run(days, **overrides):
    day = TODAY - timedelta(days=days)
    return {"event": "schedule", "head_branch": "main", "status": "completed",
            "conclusion": "success", "id": 50 - days, "created_at": f"{day}T01:27:00Z",
            "run_attempt": 1, **overrides}


class ObservationDays(TestCase):
    def test_recovery_and_freshness_across_midnight(self):
        now = datetime(2027, 1, 3, 0, 0, tzinfo=timezone.utc)
        self.assertTrue(recent_success([run(1, event="workflow_dispatch")], now))
        self.assertTrue(recent_success([run(1, event="workflow_run")], now))
        self.assertFalse(recent_success([run(3), run(1, conclusion="failure")], now))
        self.assertFalse(recent_success([run(1, head_branch="another"), run(-1)], now))

    def test_calendar_boundaries_pending_and_cap(self):
        self.assertEqual(streak([], TODAY), 0)
        self.assertEqual(streak([run(0), run(2)], TODAY), 0)
        self.assertEqual(streak([run(i) for i in range(10)], TODAY), 7)
        prior = run(1, created_at="2027-01-02T15:59:59Z")
        current = run(1, created_at="2027-01-02T16:00:00Z", status="in_progress")
        self.assertEqual(streak([run(3), prior, current, run(2)], TODAY), 3)

    def test_invalid_or_missing_days_interrupt_the_streak(self):
        for bad in ({"event": "push"}, {"event": "workflow_dispatch"},
                    {"head_branch": "other"}, {"status": "in_progress"},
                    {"conclusion": "failure"}, {"conclusion": "cancelled"}):
            with self.subTest(bad=bad):
                self.assertEqual(streak([run(1), run(2, **bad), run(3)], TODAY), 1)

    def test_latest_attempt_only_and_latest_run_for_day(self):
        retry = run(1, run_attempt=2, conclusion="failure")
        self.assertEqual(streak([retry, run(1), run(2)], TODAY), 0)
        self.assertEqual(streak([run(1), retry, run(1, run_attempt=3)], TODAY), 1)
        later = run(1, id=100, created_at="2027-01-02T10:27:00Z", conclusion="failure")
        self.assertEqual(streak([later, run(1), run(1, run_attempt=4)], TODAY), 0)

    @patch.dict("os.environ", {"GITHUB_API_READ_TOKEN": "unit-test"})
    @patch("mainland_streak.urlopen")
    def test_workflow_specific_query(self, fetch):
        fetch.return_value = BytesIO(b'{"workflow_runs":[]}')
        self.assertEqual(history("Ghostdehole/routing-rules"), [])
        request = fetch.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.github.com/repos/Ghostdehole/routing-rules/"
                         "actions/workflows/mainland-audit.yml/runs?branch=main&event=schedule&per_page=100")
        self.assertEqual(request.get_header("Authorization"), "Bearer unit-test")

    @patch.dict("os.environ", {"GITHUB_REPOSITORY": "example/test"})
    @patch("mainland_streak.history")
    def test_failure_is_informational_and_seven_days_still_requires_review(self, fetch):
        fetch.side_effect = OSError("private details")
        with redirect_stdout(StringIO()) as summary:
            main()
        self.assertNotIn("private details", summary.getvalue())
        self.assertIn("无法核实", summary.getvalue())
        self.assertIn("今日验证尚未计入", summary.getvalue())
        fetch.side_effect = None
        with patch("mainland_streak.streak", return_value=7), redirect_stdout(StringIO()) as summary:
            main()
        self.assertIn("7/7", summary.getvalue())
        self.assertIn("仍不自动发布", summary.getvalue())
