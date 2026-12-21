# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import random
import unittest

from onset_attack import WIDTH, attack, fixed, positions, study


EXPECTED = [(True,(129,224,102,79)), (False,(291,477,197,201))]


class AttackTests(unittest.TestCase):
    def test_edges_and_gain(self):
        for split in (300,603,1182):
            pcm = [0.0]*split + [(i%2 == 0)*0.25 for i in range(1500-split)]
            item = attack(pcm,10300,start=10000)
            self.assertEqual(item["proposal"],10000+split)
            self.assertEqual(item["frames"],[10123,11358])
            self.assertIsNone(item["confidence"])
        for pcm in ([0.0]*1500,[0.1*(-1)**i for i in range(1500)]):
            self.assertEqual(attack(pcm,300)["proposal"],300)

    def test_exhaustive(self):
        rng = random.Random(42)
        pcm = [rng.uniform(-1,1) for _ in range(1500)]
        def energy(i):
            return math.fsum((pcm[j]-pcm[j-1])**2 for j in range(i,i+WIDTH))
        expected = max(range(300,1183),key=lambda i:energy(i)-energy(i-WIDTH))
        item = attack(pcm,300)
        self.assertEqual(item["split"],expected)
        self.assertAlmostEqual(item["gainDb"],10*math.log10(energy(expected)/energy(expected-WIDTH)))

    def test_invalid(self):
        for frame in (176,443,False):
            with self.assertRaises(ValueError):
                attack([0.0]*1500,frame)
        with self.assertRaises(ValueError):
            attack([0.0]*299+[math.inf]+[0.0]*1200,300)

    def test_boundary_and_fixed(self):
        item = dict(frame=300,fluxPeak=1182,proposal=900)
        self.assertTrue(all(v == [300] for v in positions([item],1182).values()))
        with self.assertRaises(ValueError):
            positions([item,item],1200)
        self.assertIsNone(fixed([])["attack"]["medianAbsFrames"])
        methods = {k:dict(detected=[x+4000 for x in v]) for k,v in positions([item],1200).items()}
        methods["guarded"]["scores"] = [{},dict(pairs=[(2200,4300)])]
        stats = fixed([dict(methods=methods)])
        self.assertEqual(stats["attack"]["outside50"],1)
        self.assertEqual(stats["attack"]["worsened"],1)

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "needs 13 pinned piano pairs")
    def test_replay(self):
        for baseline,expected in EXPECTED:
            result = study(Path(os.environ["OSTF_GROWTH_MUSICNET"]),baseline=baseline)
            for row in result["recordings"]:
                self.assertTrue(all(len(v["detected"]) == len(row["events"])
                                    for v in row["methods"].values()))
            stats = result["fixed50"]["attack"]
            self.assertEqual(tuple(s["attack"]["tp"] for s in result["overall"]) +
                             (stats["improved"],stats["worsened"]),expected)
