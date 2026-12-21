# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_compare import FIRST, HOP
from onset_string_ranking import BUDGETS, RANKINGS, evaluate, rank, summarize
from test_onset_instruments import match_count


EXPECTED = [[0,0,0,0],[0,0,0,1],[0,2,0,1]]


def peak(frame, height, flux, after):
    return dict(stage="below-threshold",frame=frame,relativeHeight=height,flux=flux,
                dip=dict(after=after,minimum=0.1))


class RankingTests(unittest.TestCase):
    def test_order_and_ties(self):
        peaks = [peak(8000,0.7,10,0.4),peak(9000,0.9,1,0.2),peak(10000,0.8,9,0.7)]
        _,_,top = rank(peaks[::-1],0)
        self.assertEqual([top[k][0]["frame"] for k in RANKINGS],[9000,8000,10000,10000])
        _,_,ties = rank([peak(9000,1,2,3),peak(8000,1,2,3)],0)
        self.assertTrue(all(v[0]["frame"]==8000 for v in ties.values()))

    def test_short_pool_boundary_and_labels(self):
        peaks = [peak(FIRST,0.6,1,0.1),dict(stage="kept",frame=9000)]
        a = evaluate({},0,[FIRST],peaks,[FIRST])
        b = evaluate({},0,[10000],peaks,[])
        self.assertEqual(a["top"],b["top"])
        self.assertEqual(a["baseline"]["detected"],[9000-HOP])
        for trial in a["trials"]:
            self.assertEqual(trial["added"],1)
            for method in trial["methods"].values():
                self.assertEqual(method["added"],[FIRST])
        self.assertEqual(summarize([a,b])[0]["scores"][0]["methods"]["flux"]["repeatsGained"],1)

    def test_invalid_and_empty(self):
        for peaks in ([peak(7000,1,2,math.nan)],[peak(7000,1,2,3)]*2,[peak(0,1,2,3)]):
            with self.assertRaises(ValueError):
                rank(peaks,0)
        self.assertEqual(evaluate({},0,[],[],[])["trials"][2]["added"],0)

    @unittest.skipUnless(os.getenv("OSTF_RANKING_REPORT"),"run onset_string_ranking.py first")
    def test_replay(self):
        report = json.loads(Path(os.environ["OSTF_RANKING_REPORT"]).read_text())
        rows = report["recordings"]
        self.assertEqual(len(rows),20)
        self.assertEqual(summarize(rows),report["overall"])
        for r in rows:
            base = set(r["baseline"]["detected"])
            for budget,t in zip(BUDGETS,r["trials"]):
                for key in RANKINGS:
                    m = t["methods"][key]
                    self.assertEqual(len(set(m["added"])),budget)
                    self.assertFalse(base.intersection(m["added"]))
                    self.assertEqual(sorted(base.union(m["added"])),m["detected"])
                    for s in m["scores"]:
                        self.assertEqual(match_count(r["reference"],m["detected"],s["toleranceFrames"]),s["tp"])
        for t,expected in zip(report["overall"],EXPECTED):
            self.assertEqual(t["added"],20*t["budget"])
            for score in t["scores"]:
                for m in score["methods"].values():
                    self.assertEqual(m["extraMatches"]+m["extraFp"],t["added"])
            self.assertEqual([t["scores"][0]["methods"][k]["repeatsGained"] for k in RANKINGS],expected)
