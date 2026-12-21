"""Offline staging and render checks. Never invoke a publisher."""
import unittest
import daily
import cinema
import staging
from performers import STAGE_CAST


class Staging(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book=daily.episodes()

    def story(self,n):
        beats=daily.parse(self.book[n])[1]
        return beats,staging.plan(beats,n)

    def test_all_chapters(self):
        self.assertGreaterEqual(len(self.book),175)
        for n in self.book:
            beats,shots=self.story(n)
            self.assertEqual(len(shots),len(beats))
            for shot in shots:
                self.assertIn(shot.realm,cinema.ATLAS)
                self.assertTrue(all(name in STAGE_CAST for name in shot.people))
                if not shot.people:self.assertIn(shot.action,['vista','dice','wheel','lotus','crown'])

    def test_hunt(self):
        _,q=self.story(25)
        self.assertEqual([x.action for x in q[4:9]],['stags','aim','release','reveal','curse'])
        self.assertEqual(q[-1].realm,'hall')
        self.assertEqual(q[7].people[1],'hermit')

    def test_wooden_bird(self):
        _,q=self.story(39)
        self.assertEqual({x.realm for x in q},{'forest'})
        self.assertEqual(q[-1].action,'strike')
        self.assertEqual(q[-1].people,('arjuna',))

    def test_paired_short(self):
        first=self.story(31)[1]
        second=self.story(32)[1]
        self.assertEqual(first[0].action,'homecoming')
        self.assertEqual(second[0].action,'race')
        self.assertEqual(second[2].action,'tree')
        self.assertEqual(second[-1].realm,'night')

    def test_water_sequences(self):
        for n in (24,26,27,30,33,34):
            beats,shots=self.story(n)
            for b,q in zip(beats,shots):
                for wide in [False,True]:
                    im=cinema.render(q,b,.6,2.4,.7,wide)
                    self.assertEqual(im.size,(1280,720) if wide else (720,1280))

    def test_framing_and_movement(self):
        beats,shots=self.story(25)
        for wide,size in [(False,(720,1280)),(True,(1280,720))]:
            for i in (0,2,3,4,5,6,7,8,9,10):
                early=cinema.render(shots[i],beats[i],.12,1,.4,wide)
                late=cinema.render(shots[i],beats[i],.84,2,.6,wide)
                self.assertEqual(early.size,size)
                self.assertNotEqual(early.tobytes(),late.tobytes())
