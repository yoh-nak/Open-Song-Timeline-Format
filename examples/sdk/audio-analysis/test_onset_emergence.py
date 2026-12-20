# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import unittest

from onset_emergence import emergence, study


def signal(before, after):
    return [sum(a*math.sin(2*math.pi*k*i/1024) for k,a in (before if i < 2000 else after))
            for i in range(4000)]


EXPECTED = [(True, [(111,212,257,10),(220,103,148,15)]),
            (False, [(265,247,426,5),(468,44,223,7)])]


class EmergenceTests(unittest.TestCase):
    def test_new_component(self):
        old = [(10,0.2)]
        pcm = signal(old, old+[(25,0.1)])
        result = emergence(pcm, 9000, start=7000)
        self.assertEqual(result["windows"], [[7165,8189],[7606,8630],[9370,10394],[9811,10835]])
        self.assertEqual([p["bin"] for p in result["peaks"]], [25])
        self.assertAlmostEqual(result["peaks"][0]["after"], 0.1)
        self.assertEqual(emergence([x/2 for x in pcm],2000)["peaks"][0]["bin"],25)

    def test_controls(self):
        old = [(10,0.2)]
        for after in (old, [(11,0.2)], [(10,0.4)], old+[(25,0.001)], []):
            self.assertEqual(emergence(signal(old,after),2000)["peaks"],[])
        pcm = [0.0]*4000
        self.assertEqual(emergence(pcm,2000)["peaks"],[])
        pcm[3500] = 1
        self.assertEqual(emergence(pcm,2000)["peaks"],[])

    def test_context(self):
        pcm = [0.0]*4000
        for frame in (1834,2166,True):
            with self.assertRaises(ValueError):
                emergence(pcm,frame)
        pcm[500] = math.inf
        with self.assertRaises(ValueError):
            emergence(pcm,2000)

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "needs 13 pinned piano pairs")
    def test_replay(self):
        for baseline, expected in EXPECTED:
            result = study(Path(os.environ["OSTF_GROWTH_MUSICNET"]),baseline=baseline)
            for row in result["recordings"]:
                self.assertEqual([c["frame"] for c in row["controls"]], row["base"])
                self.assertEqual(sum(c["matched50"] for c in row["controls"]),
                                 row["methods"]["guarded"]["scores"][1]["tp"])
                added = row["additions"]
                self.assertEqual(set(added["either"]), set(added["joint"]) | set(added["emerging"]))
                self.assertTrue(set(added["either"]) <= set(added["phase"]))
                for item in row["candidates"]:
                    self.assertEqual(item["growth"]["windows"],item["emergence"]["windows"])
            for score, counts in zip(result["overall"],expected):
                new = score["emerging"]
                self.assertEqual((new["tp"],new["fp"],new["fn"],new["matches"]),counts)
