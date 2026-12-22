# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_string_ranks import compare, ranked, summarize


class RankTests(unittest.TestCase):
    def test_local_peaks(self):
        self.assertEqual(ranked([9,0,2,2,0,9]),[])
        peaks = ranked([0,2,0,1,0])
        self.assertEqual([p["bin"] for p in peaks],[2,4])
        self.assertAlmostEqual(peaks[1]["relativeDb"],-6.0206,places=4)
        with self.assertRaises(ValueError):
            compare([],peaks)

    def test_separation_and_ties(self):
        a = ranked([0,3,0,0,2,0])
        b = ranked([0,2,0,0,3,0])
        self.assertEqual(compare(a,b)["kind"],"reversal")
        for other in ([0,0,0,0,3,0],[0,1,0,2,0]):
            self.assertEqual(compare(a,ranked(other))["kind"],"unresolved")
        self.assertEqual(compare(ranked([0,3,0,0,3,0]),b)["kind"],"unresolved")
        self.assertEqual(compare(a,ranked([0,0,3,0]))["kind"],"nearby")

    @unittest.skipUnless(os.getenv("OSTF_RANK_REPORT"),"run onset_string_ranks.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_RANK_REPORT"]).read_text())
        rows = d["recordings"]
        self.assertEqual(len(rows),24)
        self.assertEqual(sum(len(r["unpaired"]) for r in rows),24)
        pairs = [p for r in rows for p in r["pairs"]]
        self.assertEqual(summarize(pairs),d["overall"])
        self.assertEqual(d["overall"],dict(over50=dict(nearby=4,reversal=3),atMost50=dict(nearby=123)))
        swaps = [p for p in pairs if p["kind"]=="reversal"]
        self.assertEqual([p["frame"] for p in swaps],[3666545,5570783,6355763])
        self.assertEqual([p["splitRivalInCross"]["rank"] for p in swaps],[2,2,3])
        for p in swaps:
            self.assertEqual(p["crossRivalInSplit"]["rank"],2)
            self.assertEqual((p["reason"],p["side"]),("matched","after"))
