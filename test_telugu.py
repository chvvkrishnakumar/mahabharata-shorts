"""Validate the entire Telugu release without contacting YouTube."""
import unittest
from datetime import datetime

import automate
import bhaagalu
import daily
import telugu
from publish_schedule import IST, plan, reel_due


class TeluguEdition(unittest.TestCase):
    def test_each_shot_has_spoken_telugu(self):
        book = daily.episodes()
        self.assertEqual(set(book), set(map(int, telugu.script())))
        for n, story in book.items():
            beats = daily.parse(story)[1]
            self.assertEqual(len(beats), len(telugu.lines(n, beats)))
            self.assertTrue((daily.ROOT / 'title_audio' / f'{n:03}.mp3').is_file())
        beats = daily.parse(book[1])[1]
        with self.assertRaises(ValueError):
            telugu.lines(1, beats[::-1])

    def test_discovery(self):
        book = automate.parse_episodes()
        self.assertEqual(list(book.values()), list(bhaagalu.TOPICS))
        self.assertEqual(len(book), len(bhaagalu.NAMES_TELUGU))
        for n in book:
            for paired in [False, True] if n+1 in book else [False]:
                title, desc, tags = bhaagalu.short_metadata(n, paired)
                self.assertLessEqual(len(title), 100)
                self.assertLess(sum(len(t)+3 for t in tags), 500)
                self.assertIn('MahabharatamChinnaKathalu', tags)
                self.assertIn('#మహాభారతం', desc)
                self.assertIn('#TeluguShorts', desc)
                self.assertIn(bhaagalu.spoken_name(n), desc)
        self.assertIn('#Ganga', bhaagalu.short_metadata(1, False)[1])
        self.assertIn('#Bhishma', bhaagalu.short_metadata(7, True)[1])
        title, desc, tags = bhaagalu.chapters_metadata([('0:00',1,book[1]), ('0:42',2,book[2])])
        self.assertIn('MahabharatamBhaagalu', tags)
        self.assertNotIn('#Shorts', desc)
        self.assertIn('#TeluguStories', desc)

    def test_restart(self):
        state = dict(shorts={}, compilations=[], start_at='2026-12-22T07:00:00+05:30',
                     english_cinematic={'shorts': {'1': {'youtube_id': 'old'}}})
        now = datetime(2026,12,21,12,0,tzinfo=IST)
        book = automate.parse_episodes()
        self.assertFalse(reel_due(state, now.replace(hour=10)))
        for n, (h,m) in enumerate([(7,0),(10,0),(13,0),(14,15),(15,30)],1):
            mode, at = plan(state, book, now)
            self.assertEqual(automate.next_pending_episode(book,state), n)
            self.assertEqual((mode, at), ('short',datetime(2026,12,22,h,m,tzinfo=IST)))
            state['shorts'][str(n)] = dict(youtube_id=str(n), publish_at=at.isoformat())
        self.assertEqual(plan(state, book, now), ("idle",None))
        self.assertEqual(plan(state, book, now.replace(hour=17)), ('compilation',datetime(2026,12,22,16,45,tzinfo=IST)))
