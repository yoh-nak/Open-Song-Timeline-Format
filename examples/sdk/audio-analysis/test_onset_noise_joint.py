# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_noise_joint import BIN, LONG, RATE, analyze, fit_pair, summarize


class JointTests(unittest.TestCase):
    def test_fractional_spacing(self):
        for gap in (1.25,1.8,2.4):
            tones = (7193.5,7193.5+gap*BIN)
            samples = [0.12*math.cos(math.tau*i*tones[0]/RATE+0.8)
                       +0.08*math.cos(math.tau*i*tones[1]/RATE-0.3) for i in range(LONG)]
            original = samples.copy()
            result = fit_pair(samples,tones[0])
            for expected,found in zip(tones,result["hz"],strict=True):
                self.assertAlmostEqual(expected,found,delta=0.5)
            self.assertEqual(samples,original)

    def test_silence_and_invalid(self):
        d = analyze([0.0]*LONG)
        self.assertIsNone(d["pair"])
        self.assertIsNone(d["estimate"])
        self.assertIsNone(fit_pair([0.0]*LONG,7000))
        for bad in ([0.0],[math.nan]*LONG):
            with self.assertRaises(ValueError):
                analyze(bad)

    @unittest.skipUnless(os.getenv("OSTF_JOINT_REPORT") and os.getenv("OSTF_MULTI_REPORT"),"needs both reports")
    def test_controls(self):
        old,new = [json.loads(Path(os.environ[k]).read_text()) for k in ("OSTF_MULTI_REPORT","OSTF_JOINT_REPORT")]
        for a,b in zip(old["rows"],new["rows"],strict=True):
            for key in ("case","shape","fundamental","expectedHz","tonesHz","seed","noiseDb","stop"):
                self.assertEqual(a[key],b[key])
            self.assertEqual(a["multi"],b["previous"])
            self.assertEqual(a["trial"],b["baseline"])
            if a["stop"]!="too-close":
                self.assertIsNone(b["pair"])
                self.assertEqual(a["multi"],b["estimate"])

    @unittest.skipUnless(os.getenv("OSTF_JOINT_REPORT"),"run onset_noise_joint.py first")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_JOINT_REPORT"]).read_text())
        rows = d["rows"]
        self.assertEqual(len(rows),756)
        self.assertEqual(summarize(rows),d["overall"])
        for k,v in d["cases"].items():
            group = [r for r in rows if r["case"]==k]
            self.assertEqual(len(group),108)
            self.assertEqual(summarize(group),v)
        self.assertEqual(d["overall"]["trial"],dict(within25=660,octaveHigh=96))
        self.assertEqual((d["overall"]["gained"],d["overall"]["lost"]),(167,0))
        self.assertEqual(sum(r["pair"] is not None for r in rows),206)
        self.assertEqual([d["cases"][k]["trial"]["within25"] for k in ("oneBin","twoBins")],[87,96])
