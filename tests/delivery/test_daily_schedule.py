"""Keep the single UTC trigger aligned with the Beijing router batch."""
from datetime import datetime, timedelta, timezone
import re
import unittest

from routing_rules.checks.lifecycle import ROOT


class DailyScheduleTest(unittest.TestCase):
    def test_daily_utc_trigger_rolls_over_to_local_morning(self):
        workflow = (ROOT / ".github/workflows/rules.yml").read_text(encoding="utf-8")
        self.assertNotRegex(workflow, r"(?m)^\s*timezone:")
        triggers = re.findall(r"""(?m)^\s*-\s*cron:\s*['"]([^'"]+)['"]""", workflow)
        self.assertEqual(len(triggers), 1)
        minute, hour, *days = triggers[0].split()
        self.assertEqual(days, ["*", "*", "*"])
        scheduled = datetime(2026, 12, 31, int(hour), int(minute), tzinfo=timezone.utc)
        beijing = timezone(timedelta(hours=8))
        first_check = datetime(2027, 1, 1, 14, tzinfo=beijing)
        self.assertEqual(scheduled.astimezone(beijing).isoformat(), "2027-01-01T06:53:00+08:00")
        self.assertEqual(first_check - scheduled, timedelta(hours=7, minutes=7))
