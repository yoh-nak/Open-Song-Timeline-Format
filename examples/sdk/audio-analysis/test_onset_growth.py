# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import unittest

from onset_growth import growth, separation, study


class GrowthTests(unittest.TestCase):
    def test_two_tones(self):
        for gains, expected in [((1,1),0), ((2,1),1), ((2,2),2)]:
            samples = [sum(0.1*(g if i >= 2000 else 1)*math.sin(2*math.pi*i*k/1024)
                           for g,k in zip(gains,(10,20))) for i in range(4000)]
            data = growth(samples, 9000, [10,20], start=7000)
            self.assertEqual(data["windows"][0], [7165,8189])
            self.assertEqual(data["rising"], expected)
            for g,b in zip(gains, data["bands"]):
                self.assertAlmostEqual(b["changeDb"], 20*math.log10(g), places=6)

    def test_missing_or_invalid(self):
        samples = [0.0]*4000
        self.assertEqual(growth(samples,2000,[10,20])["rising"],0)
        for pos,bins in [(1834,[10,20]),(2166,[10,20]),(2000,[10,12]),(2000,[1,10])]:
            with self.assertRaises(ValueError):
                growth(samples,pos,bins)
        samples[500] = math.nan
        with self.assertRaises(ValueError):
            growth(samples,2000,[10,20])

    def test_rank(self):
        def row(keys):
            return dict(audit50=[dict(frame=i,category=k) for i,k in enumerate(keys)],
                        candidates=[dict(frame=i,growth=dict(bands=[dict(changeDb=1)]*2))
                                    for i in range(len(keys))])
        a,b = "matched","inside-note"
        self.assertIsNone(separation([row([a]),row([b])])["rankFraction"])
        result = separation([row([a,b,"outside-note"])])
        self.assertEqual((result["pairs"],result["ties"],result["rankFraction"]),(1,1,0.5))

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "needs 13 pinned piano pairs")
    def test_replay(self):
        for baseline, expected in [(True,(220,103,15,28,75)),(False,(469,44,7,9,21))]:
            report = study(Path(os.environ["OSTF_GROWTH_MUSICNET"]), baseline=baseline)
            scores = report["overall"][1]["joint"]
            rank = report["separation50"]
            self.assertEqual((scores["tp"],scores["fp"],scores["matches"],
                              rank["wins"],rank["pairs"]),expected)
            for row in report["recordings"]:
                self.assertTrue(set(row["additions"]["joint"]) <= set(row["additions"]["phase"]))
                self.assertEqual(row["additions"]["joint"],row["additions"]["combined"])
