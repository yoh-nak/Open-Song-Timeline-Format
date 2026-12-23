# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_noise_grid import noise, rms, summarize
from onset_noise_shapes import LONG, SHAPES, background, measure


class ShapeTests(unittest.TestCase):
    def test_noise(self):
        for seed in (7,19,43):
            white = noise(seed,-20)
            for key,sign in SHAPES.items():
                bg = background(seed,-20,key)
                self.assertAlmostEqual(rms(bg),rms(white))
                self.assertEqual(len(bg),LONG)
                corr = sum(x*y for x,y in zip(bg,bg[1:]))/sum(x*x for x in bg)
                self.assertAlmostEqual(corr,0.5*sign,delta=0.08)
                if not sign:
                    self.assertEqual(bg,white)

    def test_fifth(self):
        row = measure(220,0.02,background(7,-20,"sum"),5)
        self.assertEqual(row["trial"]["outcome"],"within25")
        self.assertLess(row["peak"],1)

    @unittest.skipUnless(os.getenv("OSTF_NOISE_SHAPES"),"run onset_noise_shapes.py first")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_NOISE_SHAPES"]).read_text())
        rows = d["rows"]
        keys = ("shape","order","noiseDb","seed","fundamental","expectedHz")
        self.assertEqual(len(rows),324)
        self.assertEqual(len({tuple(r[k] for k in keys) for r in rows}),324)
        self.assertTrue(all(r["peak"]<1 for r in rows))
        self.assertEqual(d["overall"],summarize(rows))
        self.assertEqual(d["overall"]["trial"],dict(within25=237,octaveHigh=87))
        self.assertEqual((d["overall"]["trialGained"],d["overall"]["trialLost"]),(75,0))
        self.assertEqual(len(d["cells"]),9)
        for cell in d["cells"]:
            group = [r for r in rows if (r["shape"],r["order"])==(cell["shape"],cell["order"])]
            self.assertEqual(len(group),36)
            self.assertEqual(cell,dict(shape=cell["shape"],order=cell["order"],**summarize(group)))
        self.assertEqual([c["trial"]["within25"] for c in d["cells"]],[30,36,30,9,36,9,27,36,24])

    @unittest.skipUnless(os.getenv("OSTF_NOISE_SHAPES") and os.getenv("OSTF_NOISE_GRID"),"needs both reports")
    def test_white_reference(self):
        old,new = [json.loads(Path(os.environ[k]).read_text()) for k in ("OSTF_NOISE_GRID","OSTF_NOISE_SHAPES")]
        def key(r):
            return r["seed"],r["expectedHz"],r["noiseDb"],r["fundamental"]
        prior = {key(r):r for r in old["rows"]}
        cases = [r for r in new["rows"] if r["shape"]=="white" and r["order"]==0]
        self.assertEqual(len(cases),36)
        for r in cases:
            self.assertEqual(prior[key(r)],{k:v for k,v in r.items() if k not in ("order","shape")})
