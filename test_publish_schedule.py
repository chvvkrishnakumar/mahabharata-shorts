import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import Mock, patch

from automate import upload_to_youtube
from publish_schedule import IST, plan, reel_due


class ScheduleTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026,12,21,15,10,tzinfo=IST)
        self.start = self.now.replace(hour=16, minute=0)
        self.state = dict(shorts={}, compilations=[], start_at=self.start.isoformat(),
                          short_interval_hours=2, shorts_per_compilation=6)

    def upcoming(self):
        return plan(self.state, range(1, 40), self.now)

    def test_rolling_window_and_deduplication(self):
        n = 1
        for i in range(12):
            mode, at = self.upcoming()
            self.assertEqual(mode, "short")
            self.assertEqual(at, self.start+timedelta(hours=2*i))
            item = dict(youtube_id=str(i), publish_at=at.astimezone(timezone.utc).isoformat())
            for _ in range(1 if n<=6 else 2):
                self.state["shorts"][str(n)] = item.copy()
                n += 1
            if i in (5,11):
                mode, comp = self.upcoming()
                self.assertEqual((mode,comp), ("compilation", at+timedelta(hours=1)))
                self.state["compilations"].append(dict(youtube_id=f"c{i}",episodes=list(range(1 if i==5 else 7,n)),publish_at=comp.isoformat()))
        self.assertEqual(self.upcoming(), ("idle", None))
        self.now += timedelta(hours=1)
        self.assertEqual(self.upcoming(), ("short", self.start+timedelta(days=1)))

    def test_late_runner_keeps_phase(self):
        self.now = self.start - timedelta(minutes=9)
        self.assertEqual(self.upcoming(), ("short", self.start+timedelta(hours=2)))
        self.now += timedelta(days=3)
        self.assertEqual(self.upcoming(), ("short", self.start+timedelta(days=3,hours=2)))

    def test_confirmation_pause(self):
        self.state["shorts"]["1"] = dict(youtube_id="x", schedule_confirmed=False)
        self.assertEqual(self.upcoming(), ("idle", None))

    def test_partial_and_late_compilation(self):
        book = range(1,7)
        self.state["shorts"] = {str(n):dict(youtube_id=str(n), publish_at=(self.start+timedelta(hours=2*(n-1))).isoformat()) for n in book}
        self.assertEqual(plan(self.state,range(1,6),self.now), ("idle",None))
        self.now = self.start+timedelta(hours=13)
        self.assertEqual(plan(self.state,book,self.now), ("compilation",self.start+timedelta(hours=15)))

    def test_existing_reels(self):
        self.now = self.start.replace(hour=9)+timedelta(days=1)
        self.assertTrue(reel_due(self.state, self.now))
        self.state["reels"] = {"1": {"date": self.now.date().isoformat()}}
        self.assertFalse(reel_due(self.state, self.now))

    def test_youtube_request_and_confirmation(self):
        api = Mock()
        insert = api.videos.return_value.insert
        target = (datetime.now(timezone.utc) + timedelta(hours=1)).replace(microsecond=0)
        for confirmed in [True, False]:
            status = {"privacyStatus": "private"}
            if confirmed:
                status["publishAt"] = target.isoformat().replace("+00:00", "Z")
            insert.return_value.next_chunk.return_value = None, {"id":"test", "status":status}
            with patch.dict(sys.modules, {"googleapiclient.http":Mock()}):
                result = upload_to_youtube(api, Path("test.mp4"), "Test", "", [],
                                           privacy="public", publish_at=target.isoformat())
            self.assertEqual(result, ("test", confirmed))
            snippet = insert.call_args.kwargs["body"]["snippet"]
            self.assertEqual(snippet["defaultAudioLanguage"], "te")
            self.assertEqual(snippet["defaultLanguage"], "te")
            sent = insert.call_args.kwargs["body"]["status"]
            self.assertEqual(sent["privacyStatus"], "private")
            self.assertEqual(sent["publishAt"], target.isoformat())
        with self.assertRaises(ValueError):
            upload_to_youtube(api, Path("test.mp4"), "Test", "", [], publish_at="2000-01-01T00:00:00Z")
        self.assertEqual(insert.call_count, 2)

class PairedShortTests(unittest.TestCase):
    def test_pair_is_one_upload_and_one_slot(self):
        import automate
        state = dict(start_at='2026-12-19T07:00:00+05:30',short_interval_hours=2,shorts_per_compilation=6,
                     shorts={str(n):dict(youtube_id=str(n), uploaded_at="2026-12-17T00:00:00Z")
                             for n in range(1,7)}, compilations=[dict(episodes=list(range(1,6)))])
        with patch.object(automate, "load_state", return_value=state), \
             patch.object(automate, "save_state"), patch.object(automate, "get_youtube_client"), \
             patch.object(automate, "run_daily", return_value=Path("test.mp4")) as render, \
             patch.object(automate, "upload_to_youtube", return_value=("paired",True)) as upload, \
             patch.object(sys, "argv", ["automate.py", "--stateless-landscape", "--skip-landscape",
                                        "--publish-at=2026-12-19T01:30:00Z"]):
            automate.main()
        render.assert_called_once_with(7, pair=True)
        upload.assert_called_once()
        self.assertIn("07–08", upload.call_args.kwargs["title"])
        self.assertIn("8. Bheeshma Pratigna", upload.call_args.kwargs["description"])
        self.assertIn("MahabharatamChinnaKathalu", upload.call_args.kwargs["tags"])
        episodes = automate.parse_episodes()
        self.assertEqual(automate.next_pending_episode(episodes, state), 9)
        self.assertEqual(automate.pending_groups(episodes, state), [[6], [7,8]])
        self.assertEqual(plan(state, episodes, datetime(2026,12,19,6,tzinfo=IST))[1].hour, 9)
