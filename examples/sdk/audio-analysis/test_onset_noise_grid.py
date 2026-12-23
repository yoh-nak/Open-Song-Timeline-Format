# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_noise_grid import (LONG, SECOND, compensated, noise, period, rms,
                              score, signal, summarize)


class NoiseTests(unittest.TestCase):
    def test_noise_scale(self):
        self.assertEqual(noise(None,None),[0.0]*LONG)
        x = noise(7,-20)
        self.assertAlmostEqual(rms(x),SECOND/math.sqrt(2)*0.1)
        self.assertEqual(x,noise(7,-20))
        self.assertNotEqual(x,noise(19,-20))
        for amp in (0.002,0.18):
            noisy = signal(220,amp,x)
            clean = signal(220,amp,noise(None,None))
            self.assertAlmostEqual(rms([a-b for a,b in zip(noisy,clean)]),0.5*rms(x))
        with self.assertRaises(ValueError):
            signal(220,0.02,[])

    def test_outcomes(self):
        self.assertIsNone(compensated([0.0]*LONG,None))
        self.assertEqual(score(220,None)["outcome"],"missing")
        for hz,expected in ((220,"within25"),(440,"octaveHigh"),(110,"octaveLow"),(330,"other")):
            self.assertEqual(score(220,dict(hz=hz))["outcome"],expected)

    def test_clean_sines(self):
        for hz in (110,196,392,659):
            x = [0.3*math.cos(math.tau*hz*i/44100) for i in range(LONG)]
            result = compensated(x,period(x))
            self.assertFalse(result["usedDouble"])
            self.assertEqual(score(hz,result)["outcome"],"within25")

    @unittest.skipUnless(os.getenv("OSTF_NOISE_GRID"),"run onset_noise_grid.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_NOISE_GRID"]).read_text())
        rows = d["rows"]
        self.assertEqual(len(rows),285)
        self.assertEqual(len({(r["expectedHz"],r["seed"],r["noiseDb"],r["fundamental"]) for r in rows}),285)
        self.assertTrue(all(r["peak"]<1 for r in rows))
        self.assertEqual(d["overall"],summarize(rows))
        self.assertEqual(len(d["cells"]),35)
        for c in d["cells"]:
            group = [r for r in rows if r["noiseDb"]==c["noiseDb"] and r["fundamental"]==c["fundamental"]]
            self.assertEqual(len(group),3 if c["noiseDb"] is None else 9)
            self.assertEqual(c,dict(noiseDb=c["noiseDb"],fundamental=c["fundamental"],**summarize(group)))
        self.assertEqual(d["overall"]["checked"],dict(within25=108,octaveHigh=129,other=3,missing=45))
        self.assertEqual(d["overall"]["trial"],dict(within25=129,octaveHigh=108,other=3,missing=45))
        self.assertEqual((d["overall"]["trialGained"],d["overall"]["trialLost"]),(21,0))
        for r in rows:
            for key,estimate in (("raw","initial"),("checked","estimate"),("trial","compensated")):
                self.assertEqual(r[key],score(r["expectedHz"],r[estimate]))
