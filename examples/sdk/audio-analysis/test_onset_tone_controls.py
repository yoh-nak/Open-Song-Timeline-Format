# SPDX-License-Identifier: MIT
import math
import unittest

from onset_tone_controls import LONG, RATE, RAMP, analyze, study, synthesize


class ToneControls(unittest.TestCase):
    def test_grid(self):
        d = study()
        self.assertEqual(len(d["rows"]),75)
        self.assertEqual(len({(r["initialHz"],r["expectedCents"],r["level"]) for r in d["rows"]}),75)
        for key,s in d["summary"].items():
            self.assertEqual(s["rawWithin25"],2 if key=="weak" else 15)
            self.assertEqual((s["within25"],s["missing"]),(15,0))
        for r in d["rows"]:
            e = r["estimate"]
            hz = r["initialHz"]
            for p,target in zip(e["checked"],(hz,hz*2**(r["expectedCents"]/1200))):
                self.assertLess(abs(1200*math.log2(p["hz"]/target)),25)
            if r["level"] in ("swap","weak") and not r["expectedCents"]:
                self.assertEqual(e["rank"]["kind"],"reversal")

    def test_silent_and_invalid(self):
        x = [0.0]*(2*LONG+RAMP)
        self.assertIsNone(analyze(x)["shiftCents"])
        self.assertIsNone(analyze(x)["rank"])
        with self.assertRaises(ValueError):
            analyze(x[:-1])
        x[-1] = float("nan")
        with self.assertRaises(ValueError):
            analyze(x)

    def test_transition_excluded(self):
        x = synthesize(220,100,(0.2,0.6))
        original = analyze(x)
        x[LONG:LONG+RAMP] = [0.9]*RAMP
        self.assertEqual(analyze(x),original)

    def test_independent_phase_and_gain(self):
        # Direct cosine synthesis at three other pitches, with a perfect fifth.
        def tone(hz,a,b):
            return [a*math.cos(math.tau*hz*i/RATE+0.8)+b*math.cos(2*math.tau*hz*i/RATE-0.4)
                    for i in range(LONG)]
        for hz in (132,196,293):
            for gain in (1.0,0.01):
                x = tone(hz,0.5,0.1)+[0.0]*RAMP+tone(1.5*hz,0.025*gain,0.5*gain)
                self.assertAlmostEqual(analyze(x)["shiftCents"],1200*math.log2(1.5),delta=25)

    def test_extremely_weak_fundamental_limit(self):
        e = analyze(synthesize(220,0,(0.002,0.6)))
        self.assertAlmostEqual(e["shiftCents"],1200,delta=25)
        self.assertFalse(e["checked"][1]["usedDouble"])
