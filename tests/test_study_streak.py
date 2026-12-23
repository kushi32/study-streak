import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from study_streak import current_streak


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


if __name__ == "__main__":
    unittest.main()
