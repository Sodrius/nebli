import importlib.util
import unittest
from datetime import datetime, timedelta
from pathlib import Path

spec = importlib.util.spec_from_file_location("tabs_supervisor", Path(__file__).with_name("ate_terminar.py"))
supervisor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(supervisor)


class QuotaResetTests(unittest.TestCase):
    def test_hour_already_passed_does_not_wait_until_tomorrow(self):
        now = datetime(2026, 11, 18, 13, 26, tzinfo=supervisor.TZ)
        actual = supervisor.proxima_tentativa(["try again at 1:25 PM."], now)
        self.assertEqual(actual, now + timedelta(minutes=2))

    def test_explicit_future_date_is_respected(self):
        now = datetime(2026, 11, 18, 5, 30, tzinfo=supervisor.TZ)
        actual = supervisor.proxima_tentativa(["try again at Nov 18th, 2026 8:42 AM."], now)
        self.assertEqual(actual, datetime(2026, 11, 18, 8, 44, tzinfo=supervisor.TZ))

    def test_past_explicit_date_and_unknown_reset(self):
        now = datetime(2026, 11, 18, 5, 30, tzinfo=supervisor.TZ)
        self.assertEqual(supervisor.proxima_tentativa(["try again at Nov 18th, 2026 12:42 AM."], now),
                         now + timedelta(minutes=2))
        self.assertEqual(supervisor.proxima_tentativa(["usage limit"], now),
                         now + timedelta(minutes=30))


if __name__ == "__main__":
    unittest.main()
