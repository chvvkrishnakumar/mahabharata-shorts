"""Offline foreground comparisons. Do not count animated scenery or captions."""
import unittest
from hashlib import blake2b
from unittest.mock import patch

import daily
import cinema
import direction
import staging


class MotionTests(unittest.TestCase):
    def test_cue_coverage(self):
        styles = {}
        for arc,numbers in direction.ARCS.items():
            module,rows = direction.sheet(arc)
            self.assertEqual(set(rows), set(numbers)-direction.SPECIAL)
            for name,spec in module.EXTRA.items():
                self.assertEqual(styles.setdefault(name,spec),spec,name)
        for n,story in daily.episodes().items():
            beats=daily.parse(story)[1]
            shots=staging.plan(beats,n)
            for beat,shot in zip(beats,shots,strict=True):
                if beat[1]!='narrator':
                    self.assertIn(beat[1],shot.people,(n,shot.index))
            self.assertTrue(all(a.action != b.action for a,b in zip(shots,shots[1:])),n)
            if n not in direction.SPECIAL:
                self.assertTrue(all(s.arc for s in shots),n)
                self.assertTrue(any(s.action not in direction.SHARED for s in shots),n)

    def test_distinct_foregrounds(self):
        seen={}
        with patch.multiple(cinema,landscape=lambda *args:None,atmosphere=lambda *args:None,
                            veil=lambda *args:None):
            for n,story in daily.episodes().items():
                beats=daily.parse(story)[1]
                for q,beat in zip(staging.plan(beats,n),beats,strict=True):
                    for w,h in [(720,1280),(1280,720)]:
                        key=n,q.index,q.action,w,h
                        samples=[]
                        for u in (.17,.51,.86):
                            surface,pen=cinema.canvas(w//5,h//5)
                            pen.c.scale(.2,.2)
                            cinema.stage(pen,q,1+2*u,u,.44,beat[1],w,h)
                            samples.append(blake2b(surface.get_data(),digest_size=16).digest())
                        self.assertGreater(len(set(samples)),1,key)
                        seq=tuple(samples)
                        self.assertNotIn(seq,seen,f"Repeated shot {key} matches {seen.get(seq)}")
                        seen[seq]=key
