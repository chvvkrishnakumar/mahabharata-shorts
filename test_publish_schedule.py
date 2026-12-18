import unittest
from datetime import datetime

from publish_schedule import IST, plan


class ScheduleTests(unittest.TestCase):
    def check_slot(self, hour, minute, count, compiled=False):
        entry = dict(youtube_id="id", uploaded_at="2026-12-17T23:30:00+00:00")
        state = dict(shorts={str(i): entry for i in range(count)},
                     compilations=[dict(entry, episodes=list(range(5)))] if compiled else [])
        return plan(state, range(20), datetime(2026, 12, 18, hour, minute, tzinfo=IST))

    def test_slots_and_retries(self):
        for count, (h, m) in enumerate([(7, 0), (10, 0), (13, 0), (14, 15), (15, 30)]):
            self.assertEqual(self.check_slot(h, m, count), ("short", count < 3))
            self.assertEqual(self.check_slot(h, m+1, count+1)[0], "idle")

    def test_delays(self):
        self.assertEqual(self.check_slot(6, 59, 0), ("idle", False))
        self.assertEqual(self.check_slot(14, 47, 2), ("short", False))
        self.assertEqual(self.check_slot(16, 44, 5)[0], "idle")
        self.assertEqual(self.check_slot(16, 45, 4)[0], "short")
        self.assertEqual(self.check_slot(17, 17, 5)[0], "compilation")
        self.assertEqual(self.check_slot(17, 47, 10, True)[0], "idle")
        self.assertEqual(self.check_slot(18, 0, 2), ("idle", False))
