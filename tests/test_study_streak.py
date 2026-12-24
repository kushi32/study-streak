import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from study_streak import current_streak, weekly_summary


def s(d):
    return {"date": d, "subject": "X", "minutes": 25}


class TestStreak(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(current_streak([], today=date(2026, 12, 23)), 0)

    def test_consecutive(self):
        sessions = [s("2026-12-21"), s("2026-12-22"), s("2026-12-23")]
        self.assertEqual(current_streak(sessions, today=date(2026, 12, 23)), 3)

    def test_alive_from_yesterday(self):
        sessions = [s("2026-12-22")]
        self.assertEqual(current_streak(sessions, today=date(2026, 12, 23)), 1)

    def test_broken(self):
        sessions = [s("2026-12-20")]
        self.assertEqual(current_streak(sessions, today=date(2026, 12, 23)), 0)


class TestWeeklySummary(unittest.TestCase):
    def test_empty_week_is_all_zero(self):
        week = weekly_summary([], today=date(2026, 12, 24))
        self.assertEqual(len(week), 7)
        self.assertTrue(all(mins == 0 for _, mins in week))

    def test_same_day_sessions_add_up(self):
        sessions = [s("2026-12-24"), s("2026-12-24")]
        week = weekly_summary(sessions, today=date(2026, 12, 24))
        self.assertEqual(week[-1], (date(2026, 12, 24), 50))

    def test_old_session_ignored(self):
        week = weekly_summary([s("2026-12-14")], today=date(2026, 12, 24))
        self.assertTrue(all(mins == 0 for _, mins in week))


if __name__ == "__main__":
    unittest.main()
