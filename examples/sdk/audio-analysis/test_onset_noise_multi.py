# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_noise_multi import BIN, LIMIT, LONG, RATE, project, summarize


class MultiPeakTests(unittest.TestCase):
    def test_three_tones(self):
        tones = [6200,8800,10550]
        samples = [sum(0.1*math.cos(math.tau*f*i/RATE+0.23) for f in tones)
                   for i in range(LONG)]
        original = samples.copy()
        d = project(samples)
        self.assertEqual(samples,original)
        self.assertEqual(d["stop"],"limit")
        self.assertEqual(len(d["removedHz"]),LIMIT)
        for a,b in zip(sorted(d["removedHz"]),tones):
            self.assertAlmostEqual(a,b,delta=0.1)

    def test_silence_and_input(self):
        d = project([0.0]*LONG)
        self.assertEqual(d["removedHz"],[])
        self.assertIsNone(d["multi"])
        self.assertEqual(d["stop"],"no-peak")
        for bad in ([0.0],[math.nan]*LONG):
            with self.assertRaises(ValueError):
                project(bad)

    @unittest.skipUnless(os.getenv("OSTF_MULTI_REPORT") and os.getenv("OSTF_PEAK_REPORT"),"needs both reports")
    def test_shared_controls(self):
        old,new = [json.loads(Path(os.environ[k]).read_text()) for k in ("OSTF_PEAK_REPORT","OSTF_MULTI_REPORT")]
        def key(r):
            return tuple(r[k] for k in ("shape","seed","noiseDb","fundamental","expectedHz"))
        previous = {(key(r),r["order"]):r for r in old["rows"] if r["order"] in (0,32)}
        self.assertEqual(len(previous),216)
        for r in new["rows"]:
            if r["case"] in ("control","single"):
                p = previous.pop((key(r),32 if r["case"]=="single" else 0))
                self.assertEqual(r["single"],p["projected"])
                self.assertEqual(r["baseline"],p["projection"])
        self.assertFalse(previous)

    @unittest.skipUnless(os.getenv("OSTF_MULTI_REPORT"),"run onset_noise_multi.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_MULTI_REPORT"]).read_text())
        rows = d["rows"]
        self.assertEqual(len(rows),756)
        self.assertEqual(d["overall"],summarize(rows))
        for r in rows:
            peaks = sorted(r["removedHz"])
            self.assertLessEqual(len(peaks),LIMIT)
            self.assertTrue(all(b-a>=1.5*BIN for a,b in zip(peaks,peaks[1:])))
            self.assertLess(r["peak"],1)
            self.assertEqual(r["resolved"],len(peaks)==len(r["tonesHz"]) and all(
                abs(x-y)<=BIN/2 for x,y in zip(peaks,r["tonesHz"])))
        for k,v in d["cases"].items():
            subset = [r for r in rows if r["case"]==k]
            self.assertEqual(len(subset),108)
            self.assertEqual(summarize(subset),v)
        self.assertEqual(d["overall"]["trial"],dict(within25=493,octaveHigh=227,other=36))
        self.assertEqual((d["overall"]["gained"],d["overall"]["lost"]),(301,0))
        self.assertEqual([d["cases"][k]["trial"]["within25"] for k in
                          ("wide","adjacent","triple","twoBins","oneBin")],[96,95,94,2,14])
