# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_octave_probe import LONG, RATE, SCENES, probe, summarize, symmetric
from onset_octave_context import guard


class OctaveProbeTests(unittest.TestCase):
    def test_measured_pair(self):
        samples = [math.cos(math.tau*392*i/RATE) for i in range(LONG)]
        pair = probe(samples)
        self.assertAlmostEqual(pair["estimate"]["hz"],392,delta=0.1)
        self.assertAlmostEqual(pair["previous"]["hz"],196,delta=0.1)
        self.assertIsNone(probe([0.0]*LONG))
        for x in ([0.0],[math.inf]*LONG):
            with self.assertRaises(ValueError):
                probe(x)

    def test_threshold(self):
        for lo,hi in (("previous","estimate"),("estimate","previous")):
            for db in (-40.1,-40,-39.9):
                local = dict(lower=lo,ratioDb=db)
                self.assertEqual(symmetric(hi,local),guard(hi,local))
                self.assertEqual(symmetric(lo,local),lo if db>=-40 else None)
                self.assertIsNone(symmetric(None,local))
        self.assertIsNone(symmetric("estimate",None))

    @unittest.skipUnless(os.getenv("OSTF_OCTAVE_PROBE"),"run onset_octave_probe.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_OCTAVE_PROBE"]).read_text())
        self.assertEqual(len(d["centers"]),432)
        for name,upper in (("upper",True),("lower",False)):
            rows = [r for r in d["centers"] if r["upper"]==upper]
            self.assertEqual(len(rows),216)
            for scene in SCENES:
                self.assertEqual(d["groups"][name]["scenes"][scene],
                                 summarize([r["scenes"][scene] for r in rows]))
            for r in rows:
                self.assertEqual(r["scenes"]["steady"]["left"],r["scenes"]["leave"]["left"])
                self.assertEqual(r["scenes"]["steady"]["right"],r["scenes"]["enter"]["right"])
                for s in r["scenes"].values():
                    if s["symmetric"]["outcome"]!="missing":
                        self.assertEqual(s["original"],s["symmetric"])
        high,low = d["groups"]["upper"],d["groups"]["lower"]
        self.assertEqual(high["review"],0)
        self.assertEqual(low["review"],17)
        self.assertEqual(high["scenes"]["brief"]["original"]["octaveLow"],176)
        for group,passes in ((high,144),(low,176)):
            self.assertEqual(group["scenes"]["steady"]["symmetric"]["within25"],passes)
            for scene in ("enter","leave","brief"):
                self.assertEqual(group["scenes"][scene]["symmetric"],{"missing":216})
        for r in d["centers"]:
            if r["upper"]:
                self.assertEqual(r["scenes"]["steady"]["symmetric"]["outcome"]=="missing",
                                 r["expectedHz"]==294)
