# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_noise_phase import BIN, LONG, RATE, add_pair, pair_errors, review, summarize


class PhaseTests(unittest.TestCase):
    def test_phase_reference_and_wrap(self):
        tones = [7000,7000+BIN]
        # A one-bin separation adds 180 degrees at the window center.
        z = -0.5*complex(math.cos(math.radians(-89)),math.sin(math.radians(-89)))
        pair = dict(hz=tones,coefficients=[[1,0],[z.real,z.imag]])
        errors = pair_errors(pair,tones,0.5,270)
        self.assertAlmostEqual(errors["phaseDeg"],1)
        self.assertAlmostEqual(errors["ratioDb"],0)
        self.assertIsNone(pair_errors(None,tones,0.5,270))
        self.assertIsNone(pair_errors(pair,[tones[0],tones[1]+BIN],0.5,270))
        self.assertIsNone(summarize([])["medianAbsolute"]["phaseDeg"])

    def test_review(self):
        obs = dict(previous=dict(hz=220),estimate=dict(hz=440),
                   pair=dict(coefficients=[[1,0],[0,0.25]]))
        self.assertTrue(review(obs))
        obs["estimate"]["hz"] = 330
        self.assertFalse(review(obs))
        obs["estimate"]["hz"] = 440
        obs["pair"]["coefficients"][1] = [0,0.5]
        self.assertFalse(review(obs))
        obs["pair"] = None
        self.assertFalse(review(obs))

    def test_fixture(self):
        base = [0.0]*LONG
        x,tones = add_pair(base,220,2,0.25,90)
        self.assertEqual(base,[0.0]*LONG)
        self.assertAlmostEqual(x[0],0.015)
        self.assertAlmostEqual(tones[1]-tones[0],2*BIN)
        with self.assertRaises(ValueError):
            add_pair(base,220,2,0.25,45)

    @unittest.skipUnless(os.getenv("OSTF_PHASE_GRID") and os.getenv("OSTF_JOINT_REPORT"),"needs both reports")
    def test_controls(self):
        old,new = [json.loads(Path(os.environ[k]).read_text()) for k in ("OSTF_JOINT_REPORT","OSTF_PHASE_GRID")]
        def key(r):
            return (r["expectedHz"],r["shape"],r["fundamental"],tuple(r["tonesHz"]))
        controls = {key(r):r for r in old["rows"] if r["seed"]==7 and r["noiseDb"]==-20
                    and r["case"] in ("oneBin","twoBins")}
        self.assertEqual(len(controls),36)
        for r in new["rows"]:
            if r["ratio"]==1 and r["phaseDeg"]==0:
                p = controls.pop(key(r))
                for field in ("baseline","trial","previous","estimate","pair"):
                    self.assertEqual(r[field],p[field])
        self.assertFalse(controls)

    @unittest.skipUnless(os.getenv("OSTF_PHASE_GRID"),"run onset_noise_phase.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_PHASE_GRID"]).read_text())
        rows = d["rows"]
        self.assertEqual(len(rows),576)
        self.assertEqual(d["overall"],summarize(rows))
        self.assertEqual(len(d["cells"]),16)
        for c in d["cells"]:
            subset = [r for r in rows if (r["ratio"],r["phaseDeg"])==(c["ratio"],c["phaseDeg"])]
            self.assertEqual(len(subset),36)
            self.assertEqual(c,dict(ratio=c["ratio"],phaseDeg=c["phaseDeg"],**summarize(subset)))
        self.assertEqual(d["overall"]["trial"]["within25"],438)
        self.assertEqual((d["overall"]["gained"],d["overall"]["lost"]),(127,2))
        for block in (d,d["additional"]):
            self.assertEqual(summarize(block["rows"]),block["overall"])
            self.assertEqual(len(block["rows"]),576)
            for r in block["rows"]:
                self.assertEqual(r["review"],review(r))
                self.assertEqual(r["pairErrors"],pair_errors(r["pair"],r["tonesHz"],r["ratio"],r["phaseDeg"]))
                if r["pair"] is None:
                    self.assertEqual(r["trial"],r["baseline"])
        extra = d["additional"]["overall"]
        self.assertEqual((extra["trial"]["within25"],extra["gained"],extra["lost"]),(395,109,0))
        self.assertEqual((d["overall"]["review"],extra["review"]),(9,10))
        self.assertEqual((d["overall"]["matched"],extra["matched"]),(222,236))
