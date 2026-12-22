# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_string_harmonics import END, FIRST, HOP, LAST, RATE, measure, study, summarize


class HarmonicTests(unittest.TestCase):
    def test_silence_and_range(self):
        samples = [0.0]*END
        h = measure(samples, FIRST+500, 500)
        self.assertIsNone(h["shiftCents"])
        self.assertEqual(h["unavailable"], "missing-dominant")
        self.assertEqual(h["centers"], [FIRST+500+i*HOP for i in (-4,-2,2,4)])
        for f in (FIRST-1,LAST):
            with self.assertRaises(ValueError):
                measure(samples,f,0)

    def test_tones(self):
        samples = [0.0]*END
        center = END//2
        for ratio in (1,2,0.5):
            for j in range(-3000,3000):
                angle = 2*math.pi*440*j/RATE*(ratio if j >= 0 else 1)
                samples[center+j] = 0.6*math.sin(angle)+0.2*math.sin(2*angle)
            h = measure(samples,center,0)
            self.assertIn(2,h["common"])
            self.assertEqual(h["state"],"continuous" if ratio == 1 else "pitch-change")
            self.assertAlmostEqual(h["shiftCents"],1200*math.log2(ratio),delta=5)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            study(Path("."),dict(contract="onset-string-audit/1",sampleRateHz=48000,channels=1))

    @unittest.skipUnless(os.getenv("OSTF_HARMONIC_REPORT"),"run onset_string_harmonics.py first")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_HARMONIC_REPORT"]).read_text())
        rows = d["recordings"]
        self.assertEqual(len(rows),24)
        self.assertEqual(summarize(rows),d["overall"])
        for g in ("balanced","tail"):
            self.assertEqual(summarize([r for r in rows if r["group"]==g]),d["groups"][g])
        for key,n,missing,common,steady,change in (
                ("matched",16,10,1,2,3),("inside-note",44,25,8,1,10),("within-50ms",17,10,3,0,4)):
            x = d["overall"][key]
            self.assertEqual(x["count"],n)
            self.assertEqual(x["unavailable"],{"missing-dominant":missing,"no-common-multiple":common})
            self.assertEqual(x["states"].get("continuous",0),steady)
            self.assertEqual(x["states"]["pitch-change"],change)
            self.assertEqual(x["complete"],n-missing)
