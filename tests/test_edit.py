import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from beats import RATE, cuts, hits, tempo  # noqa: E402
from check_film import judge  # noqa: E402


class Beats(unittest.TestCase):
    def song(self, bpm, first, long=30):
        """A low drum on every beat with quiet noise under it."""
        x = np.random.default_rng(1).normal(0, 0.01, long * RATE)
        t = np.arange(RATE // 8) / RATE
        drum = np.sin(2 * np.pi * 60 * t) * np.exp(-t * 30)
        for s in np.arange(first, long - 0.2, 60 / bpm):
            i = round(s * RATE)
            x[i:i + len(drum)] += drum
        return x.astype(np.float32)

    def test_tempo(self):
        for bpm, first in ((131, 0.2), (96, 0.4)):
            got, start = tempo(hits(self.song(bpm, first)))
            self.assertAlmostEqual(got, bpm, delta=0.15)
            self.assertAlmostEqual(start, first, delta=0.04)

    def test_cuts_do_not_drift(self):
        marks = cuts([1] * 131, 131, 0, 24)
        self.assertEqual((marks[0], marks[-1]), (0, 24 * 60))
        self.assertLessEqual(max(np.diff(marks)) - min(np.diff(marks)), 1)


class Film(unittest.TestCase):
    def pan(self, n=40, seed=1, speed=2):
        wall = np.random.default_rng(seed).integers(60, 160, (48, 400)).astype(np.float32)
        wall = (wall + np.roll(wall, 1, 1) + np.roll(wall, 2, 1) + np.roll(wall, 3, 1)) / 4
        return [wall[:, i * speed:i * speed + 96] for i in range(n)]

    def test_good_film(self):
        found = judge(self.pan() + [p * 0.4 for p in self.pan(seed=2)])
        self.assertEqual(found, {"cuts": [40], "frozen": [], "flash": [], "jerk": []})

    def test_frozen(self):
        pics = self.pan()
        pics[20] = pics[19]
        self.assertEqual(judge(pics)["frozen"], [20])

    def test_flash(self):
        pics = self.pan()
        pics[15] = pics[15] + 80
        found = judge(pics)
        self.assertEqual((found["flash"], found["cuts"]), ([15], []))

    def test_jerk(self):
        pics = self.pan(speed=1)
        del pics[20:23]
        self.assertEqual(judge(pics)["jerk"], [20])


if __name__ == "__main__":
    unittest.main()
