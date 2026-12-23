# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_noise_covariance import LONG, RATE, correct, fit, select, summarize
from onset_noise_shapes import background


class CovarianceTests(unittest.TestCase):
    def test_covariance(self):
        for shape,expected in (("white",0),("sum",0.5),("difference",-0.5)):
            for seed in (7,19,43):
                x = background(seed,-20,shape)
                m = fit(x)
                self.assertAlmostEqual(m["covariance"]/m["variance"],expected,delta=0.2)
                self.assertAlmostEqual(m["variance"],sum(v*v for v in x)/LONG,delta=0.0005)

    def test_selector(self):
        old = dict(hz=440)
        for cov in (-0.25,0.25,0.249,0):
            new = dict(variance=1,covariance=cov,hz=220)
            self.assertIs(select(old,new),new if abs(cov)>=0.25 else old)
        self.assertIsNone(correct([0.0]*LONG,None))
        self.assertIs(select(old,fit([0.0]*LONG)),old)
        for x in ([0.0], [math.nan]*LONG):
            with self.assertRaises(ValueError):
                fit(x)

    def test_high_band_limit(self):
        # A deterministic in-band partial can be mistaken for noise.
        x = [math.sin(math.tau*6000*i/RATE) for i in range(LONG)]
        self.assertGreater(fit(x)["variance"],0.1)

    @unittest.skipUnless(os.getenv("OSTF_COVARIANCE"),"run onset_noise_covariance.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_COVARIANCE"]).read_text())
        for group,seeds in ((d,{7,19,43}),(d["additional"],{101,211,307})):
            rows = group["rows"]
            self.assertEqual(len(rows),324)
            self.assertEqual({r["seed"] for r in rows},seeds)
            self.assertEqual(group["overall"],summarize(rows))
            for c in group["cells"]:
                subset = [r for r in rows if (r["order"],r["shape"])==(c["order"],c["shape"])]
                self.assertEqual(len(subset),36)
                self.assertEqual(c,dict(shape=c["shape"],order=c["order"],**summarize(subset)))
        self.assertEqual(d["overall"]["unconditional"]["within25"],294)
        for group,n in ((d,292),(d["additional"],293)):
            self.assertEqual(group["overall"]["trial"],dict(within25=n,octaveHigh=324-n))
            self.assertEqual(group["overall"]["lost"],0)

    @unittest.skipUnless(os.getenv("OSTF_COVARIANCE") and os.getenv("OSTF_NOISE_SHAPES"),"needs both reports")
    def test_baseline(self):
        old,new = [json.loads(Path(os.environ[k]).read_text()) for k in ("OSTF_NOISE_SHAPES","OSTF_COVARIANCE")]
        for a,b in zip(old["rows"],new["rows"],strict=True):
            for key in ("expectedHz","fundamental","shape","order","noiseDb","seed","initial"):
                self.assertEqual(a[key],b[key])
            self.assertEqual(a["compensated"],b["previous"])
            self.assertEqual(a["trial"],b["baseline"])
