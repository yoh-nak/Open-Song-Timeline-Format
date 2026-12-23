# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_noise_peaks import LONG, RATE, analyze, masked_fit, suppress, summarize


class PeakTests(unittest.TestCase):
    def test_off_bin_tone(self):
        x = [0.2*math.cos(math.tau*6789*i/RATE+0.31) for i in range(LONG)]
        original = x.copy()
        _,excluded = masked_fit(x)
        y,hz = suppress(x,excluded)
        self.assertAlmostEqual(hz,6789,delta=0.1)
        self.assertLess(max(map(abs,y)),0.001)
        self.assertEqual(x,original)

    def test_silence_and_invalid(self):
        d = analyze([0.0]*LONG)
        self.assertIsNone(d["projected"])
        self.assertEqual(d["excludedBins"],[])
        self.assertIsNone(d["removedHz"])
        for x in ([0.0],[math.inf]*LONG):
            with self.assertRaises(ValueError):
                masked_fit(x)

    @unittest.skipUnless(os.getenv("OSTF_PEAK_REPORT"),"run onset_noise_peaks.py first")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_PEAK_REPORT"]).read_text())
        rows = d["rows"]
        self.assertEqual(len(rows),324)
        self.assertEqual(d["overall"],summarize(rows))
        for group in d["byOrder"]:
            subset = [r for r in rows if r["order"]==group["order"]]
            self.assertEqual(len(subset),108)
            self.assertEqual(group,dict(order=group["order"],**summarize(subset)))
            if group["order"]:
                self.assertLess(group["medianAbsoluteDb"]["afterDb"],0.2)
                self.assertGreater(group["medianAbsoluteDb"]["beforeDb"],12)
            else:
                self.assertEqual(group["maskedWindows"],0)
                self.assertTrue(all(r["before"]==r["projected"] for r in subset))
        self.assertEqual(d["overall"]["projection"],dict(within25=288,octaveHigh=36))
        self.assertEqual(d["overall"]["projectionLost"],0)
        self.assertEqual(d["overall"]["projectionGained"],192)

    @unittest.skipUnless(os.getenv("OSTF_PEAK_REPORT") and os.getenv("OSTF_COVARIANCE"),"requires both reports")
    def test_shared_controls(self):
        old,new = [json.loads(Path(os.environ[k]).read_text()) for k in ("OSTF_COVARIANCE","OSTF_PEAK_REPORT")]
        def key(r):
            return tuple(r[k] for k in ("shape","seed","noiseDb","fundamental","expectedHz"))
        previous = {key(r):r for r in old["rows"] if not r["order"]}
        for r in new["rows"]:
            if not r["order"]:
                p = previous.pop(key(r))
                self.assertEqual(r["initial"],p["initial"])
                self.assertEqual(r["baseline"],p["trial"])
        self.assertFalse(previous)
