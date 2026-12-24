# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_octave_context import LONG, SCENES, evidence, guard, study, summarize, vote


class ContextTests(unittest.TestCase):
    def test_vote(self):
        lo,hi = dict(hz=220),dict(hz=440)
        c = dict(previous=hi,estimate=lo,pair=dict(coefficients=[[1,0],[0.2,0]]))
        self.assertEqual(vote(c,lo,lo),"estimate")
        self.assertEqual(vote(c,hi,hi),"previous")
        self.assertIsNone(vote(c,lo,hi))
        self.assertIsNone(vote(c,None,lo))
        self.assertIsNone(evidence([0.0]*LONG,c))
        with self.assertRaises(ValueError):
            evidence([0.0],c)

    def test_guard(self):
        local = dict(lower="estimate",ratioDb=-40)
        self.assertIsNone(guard("previous",local))
        self.assertEqual(guard("estimate",local),"estimate")
        self.assertIsNone(guard(None,local))
        self.assertIsNone(guard("estimate",None))
        self.assertEqual(guard("previous",dict(lower="estimate",ratioDb=-41)),"previous")
        with self.assertRaises(ValueError):
            study(dict(contract="wrong"))

    @unittest.skipUnless(os.getenv("OSTF_OCTAVE_CONTEXT"),"run onset_octave_context.py first")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_OCTAVE_CONTEXT"]).read_text())
        rows = d["rows"]
        self.assertEqual(len(rows),152)
        self.assertEqual(len({(r["seed"],r["index"]) for r in rows}),19)
        for r in rows:
            self.assertEqual(vote(r["center"],r["left"],r["right"]),r["vote"])
            self.assertEqual(guard(r["vote"],r["local"]),r["selected"])
            self.assertGreater(r["local"]["ratioDb"],-40)
            self.assertLess(r["control"]["ratioDb"],-40)
        for strength in ("same","strong"):
            for scene in SCENES:
                part = [r for r in rows if r["strength"]==strength and r["scene"]==scene]
                self.assertEqual(len(part),19)
                self.assertEqual(summarize(part),d["groups"][strength][scene])
                if scene!="steady":
                    self.assertTrue(all(r["selected"] is None for r in part))
        self.assertEqual(d["groups"]["strong"]["steady"]["guarded"],{"within25":19})
        self.assertEqual(d["groups"]["same"]["steady"]["guarded"],{"within25":8,"missing":11})
