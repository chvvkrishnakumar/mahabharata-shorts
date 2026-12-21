import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import Mock, patch

from automate import upload_to_youtube
from publish_schedule import IST, plan, reel_due


class ScheduleTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 18, 15, 10, tzinfo=IST)
        self.state = {"shorts": {}, "compilations": []}

    def upcoming(self):
        return plan(self.state, range(1, 21), self.now)

    def test_rolling_window_and_deduplication(self):
        for n, expected in enumerate(["18 15:30", "19 07:00", "19 10:00", "19 13:00", "19 14:15"], 1):
            mode, at = self.upcoming()
            self.assertEqual(mode, "short")
            self.assertEqual(at.strftime("%d %H:%M"), expected)
            self.state["shorts"][str(n)] = dict(youtube_id=str(n), publish_at=at.astimezone(timezone.utc).isoformat())
        self.assertEqual(self.upcoming(), ("idle", None))
        self.now += timedelta(hours=2)
        mode, at = self.upcoming()
        self.assertEqual(at.hour, 15)
        self.state["shorts"]["6"] = dict(youtube_id="6", publish_at=at.isoformat())
        mode, at = self.upcoming()
        self.assertEqual((mode, at.strftime("%d %H:%M")), ("compilation", "19 16:45"))
        self.state["compilations"].append(dict(youtube_id="c", episodes=list(range(1,6)), publish_at=at.isoformat()))
        self.assertEqual(self.upcoming(), ("idle", None))

    def test_fresh_edition_reserves_prior_slots_only(self):
        from automate import next_pending_episode, pending_groups
        old = dict(youtube_id="previous", publish_at="2026-12-19T07:00:00+05:30")
        self.state["original"] = dict(shorts={"1":old, "2":old}, compilations=[])
        episodes = range(1,21)
        self.assertEqual(next_pending_episode(episodes, self.state), 1)
        self.assertEqual(pending_groups(episodes, self.state), [])
        self.assertEqual(self.upcoming(), ("short", datetime(2026,12,19,10,tzinfo=IST)))
        self.state["original"]["shorts_private"] = True
        self.assertEqual(self.upcoming(), ("short", self.now.replace(minute=30)))
        self.state["original"]["shorts_private"] = False
        self.state["shorts"]["1"] = dict(youtube_id="new", publish_at=self.upcoming()[1].isoformat())
        self.assertEqual(next_pending_episode(episodes, self.state), 2)
        self.assertEqual(pending_groups(episodes, self.state), [[1]])
        self.assertEqual(self.upcoming()[1].hour, 13)

    def test_hidden_compilations_release_their_slots(self):
        self.state["shorts"] = {str(n):dict(youtube_id=str(n), uploaded_at=self.now.isoformat())
                                 for n in range(1,6)}
        old = dict(youtube_id="original", publish_at=self.now.replace(hour=16,minute=45).isoformat())
        self.state["original"] = dict(compilations=[old])
        self.assertEqual(self.upcoming()[1].day,19)
        self.state["original"]["compilations_private"] = True
        self.assertEqual(self.upcoming(),("compilation", self.now.replace(hour=16, minute=45)))

    def test_lead_time_and_pending_confirmation(self):
        self.now += timedelta(minutes=11)
        self.assertEqual(self.upcoming()[1].hour, 7)
        self.state["shorts"]["1"] = dict(youtube_id="x", schedule_confirmed=False)
        self.assertEqual(self.upcoming(), ("idle", None))

    def test_existing_uploads_and_reels(self):
        self.now = self.now.replace(hour=9)
        self.state["shorts"] = {str(n):dict(youtube_id=str(n), uploaded_at=self.now.isoformat())
                                for n in range(1,6)}
        self.assertEqual(self.upcoming()[0], "compilation")
        self.assertTrue(reel_due(self.state, self.now))
        self.state["reels"] = {"1": {"date": "2026-12-18"}}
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
        state = dict(shorts={str(n):dict(youtube_id=str(n), uploaded_at="2026-12-17T00:00:00Z")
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
        self.assertEqual(plan(state, episodes, datetime(2026,12,19,6,tzinfo=IST))[1].hour, 10)
