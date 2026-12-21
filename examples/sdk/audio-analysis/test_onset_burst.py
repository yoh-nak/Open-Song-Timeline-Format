# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import random
import unittest

from onset_burst import burst, study


EXPECTED = [
    (True, [[(111,213,10),(111,212,10),(111,213,10),(111,213,10),(111,216,10)],
            [(220,104,15),(220,103,15),(220,104,15),(220,104,15),(221,106,15)]]),
    (False, [[(265,247,5)]*5, [(468,44,7)]*5]),
]


class BurstTests(unittest.TestCase):
    def test_coordinates_and_edges(self):
        for i in (370,740,1109):
            pcm = [0.0]*1480
            pcm[i] = 0.25
            result = burst(pcm,10740,start=10000)
            self.assertEqual(result["gap"],[10370,11110])
            a,b = result["strongest"]
            self.assertEqual(b-a,89)
            self.assertTrue(10370 <= a <= 10000+i < b <= 11110)
            self.assertTrue(result["passes"])
        for i in (369,1110):
            pcm = [0.0]*1480
            pcm[i] = 1.0
            self.assertFalse(burst(pcm,740)["passes"])

    def test_controls(self):
        quiet = burst([0.0]*1480,740)
        self.assertIsNone(quiet["strongest"])
        self.assertEqual(quiet["contrastDb"],0)
        tone = [0.3*math.sin(2*math.pi*i/100) for i in range(1480)]
        self.assertFalse(burst(tone,740)["passes"])
        attack = burst([0.0]*740+tone[740:],740)
        self.assertFalse(attack["passes"])
        self.assertTrue(attack["rises"])

    def test_against_exhaustive_windows(self):
        rng = random.Random(19)
        pcm = [rng.uniform(-0.2,0.2) for _ in range(1480)]
        energies = [sum((pcm[j+1]-pcm[j])**2 for j in range(i,i+88))
                    for i in range(370,1110-88)]
        r = burst(pcm,740)
        self.assertEqual(r["strongest"][0],370+energies.index(max(energies)))
        self.assertAlmostEqual(r["burstRms"], math.sqrt(max(energies)/88))
        self.assertAlmostEqual(r["contrastDb"],burst([v/2 for v in pcm],740)["contrastDb"])

    def test_bounds(self):
        for frame in (739,741,True):
            with self.assertRaises(ValueError):
                burst([0.0]*1480,frame)
        with self.assertRaises(ValueError):
            burst([math.nan]+[0.0]*1479,740)

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "needs 13 pinned piano pairs")
    def test_replay(self):
        for baseline,expected in EXPECTED:
            result = study(Path(os.environ["OSTF_GROWTH_MUSICNET"]),baseline=baseline)
            for row in result["recordings"]:
                a = row["additions"]
                self.assertEqual(set(a["eitherBurst"]),set(a["atFrame"]) | set(a["atPeak"]))
                self.assertTrue(set(a["eitherBurst"]) <= set(a["phase"]))
                for item in row["candidates"]:
                    self.assertEqual(item["atFrame"]["frame"],item["frame"])
                    self.assertEqual(item["atPeak"]["frame"],item["peak"])
                    windows = item["growth"]["windows"]
                    self.assertEqual(item["atFrame"]["gap"],[windows[1][1],windows[2][0]])
            for scores,counts in zip(result["overall"],expected):
                self.assertEqual([(scores[k]["tp"],scores[k]["fp"],scores[k]["matches"])
                                  for k in ("atFrame","atPeak","eitherBurst","riseFrame","risePeak")],counts)
