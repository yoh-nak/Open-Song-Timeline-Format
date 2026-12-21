# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import unittest

from onset_compare import END, HOP, RATE
from onset_envelope import WINDOWS
from onset_prelevel import evidence, prelevel, proposals, separate_start, study
from onset_shift import interval


EXPECTED = [(True,[(403,466,466,17),(736,760,760,31)]),
            (False,[(389,440,439,12),(717,732,733,30)])]
RANKS = {True:0.5088869495083814, False:0.5229985138135836}


class PrelevelTests(unittest.TestCase):
    def test_causal_and_scale(self):
        pcm = [0.1]*HOP + [-0.2]*HOP
        result = prelevel(pcm,1882,start=1000)
        self.assertEqual(result["frames"],[1000,1882])
        self.assertAlmostEqual(result["riseDb"],20*math.log10(2))
        self.assertTrue(result["hold"])
        self.assertIsNone(result["confidence"])
        self.assertEqual(result,prelevel(pcm+[math.nan],1882,start=1000))
        self.assertAlmostEqual(result["riseDb"],prelevel([x/3 for x in pcm],882)["riseDb"])

    def test_bounds(self):
        pcm = [0.0]*882
        self.assertFalse(prelevel(pcm,882)["hold"])
        for f in (True,881,883):
            with self.assertRaises(ValueError):
                prelevel(pcm,f)
        with self.assertRaises(ValueError):
            prelevel([math.inf]+pcm[1:],882)

    def test_proposals(self):
        pcm = [0.01]*441 + [0.1]*3000
        rows = proposals(pcm,[882,1800,2800],0,3500)
        self.assertEqual([e["selective"] for e in rows],[882,2241,2800])
        self.assertEqual([e["midpoint"] for e in rows],[1323,2241,2800])
        self.assertTrue(rows[-1]["boundary"])
        with self.assertRaises(ValueError):
            proposals(pcm,[900,900],0,3500)
        self.assertIsNone(evidence([])["errors"]["selective"]["medianAbsFrames"])

    def test_rank(self):
        def row(name, late_rise):
            events = [dict(frame=f,guarded=f,midpoint=f+441,selective=f+441,
                           riseDb=gain,hold=False,boundary=False)
                      for f,gain in [(1000,1),(5000,late_rise)]]
            score = dict(pairs=[(1100,1000),(4800,5000)])
            return dict(take=dict(id=name),events=events,methods=dict(guarded=dict(scores=[{},score])))
        result = evidence([row("up",2),row("tie",1)])
        self.assertEqual(result["meanLateRank"],0.75)
        self.assertEqual(result["lateRanks"][1]["ties"],1)
        self.assertIsNone(evidence([])["meanLateRank"])

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "needs 13 pinned piano pairs")
    def test_recordings(self):
        for replay,expected in EXPECTED:
            report = study(Path(os.environ["OSTF_GROWTH_MUSICNET"]),replay=replay)
            self.assertAlmostEqual(report["fixed50"]["meanLateRank"],RANKS[replay])
            for row in report["recordings"]:
                take = row["take"]
                if not replay:
                    pos = separate_start(take)
                    self.assertEqual(pos,row["processed"][0])
                    prior = [interval(take),WINDOWS.get(take["id"],36)*RATE]
                    if "startSeconds" in take:
                        prior.append(take["startSeconds"]*RATE)
                    self.assertTrue(all(abs(pos-other)>=END for other in prior))
                for event in row["events"]:
                    self.assertEqual(event["selective"],event["frame"] if event["hold"]
                                     else event["midpoint"])
            self.assertEqual([(s["guarded"]["tp"],s["midpoint"]["tp"],s["selective"]["tp"],
                               s["selective"]["matches"]) for s in report["overall"]],expected)
