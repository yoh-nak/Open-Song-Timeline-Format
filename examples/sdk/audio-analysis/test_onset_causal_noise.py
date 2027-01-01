# SPDX-License-Identifier: MIT
import cmath
import json
import math
import os
from pathlib import Path
from statistics import median
import unittest

from onset_causal_noise import LONG, Tracker, confirmation, expected_power, metrics, trial


class CausalNoise(unittest.TestCase):
    def test_continuity_and_reset(self):
        x = [math.cos(i/7) for i in range(LONG)]
        zero = [0.0]*LONG
        t = Tracker(500)
        a = t.process(x,123)
        self.assertEqual(a["availableAtFrame"],123+LONG)
        self.assertEqual(a["historyWindows"],1)
        self.assertEqual(a["power"]["single"],a["power"]["ema"])
        for samples,start in ((x,124),(x,123),(x,123+2*LONG),(x[:-1],123+LONG),
                              ([math.nan]*LONG,123+LONG)):
            with self.assertRaises(ValueError):
                t.process(samples,start)
        b = t.process(zero,123+LONG)
        self.assertEqual(b["power"]["trailing"],tuple(v/2 for v in a["power"]["single"]))
        self.assertEqual(b["power"]["trailing"],b["power"]["ema"])
        t.process(zero,123+2*LONG)
        d = t.process(zero,123+3*LONG)
        self.assertEqual(d["power"]["trailing"],(0,)*4)
        self.assertEqual(d["power"]["ema"],tuple(v/8 for v in a["power"]["single"]))
        t.reset()
        self.assertEqual(t.process(x,123),a)
        t.reset()
        self.assertFalse(any(t.process(zero,0)["power"]["ema"]))

    def test_confirmation(self):
        self.assertEqual(confirmation([3,0,-3]),3*LONG)
        self.assertEqual(confirmation([0,1,None,0,0,0]),6*LONG)
        self.assertIsNone(confirmation([0,3,3.01,0,0]))

    def test_reference_from_circular_filter_coefficients(self):
        for k in (27,83,194):
            total = 0
            for j in (k-1,k,k+1):
                w = [math.sin(math.pi*i/LONG)**2*cmath.exp(-2j*math.pi*i*j/LONG)
                     for i in range(LONG)]
                total += sum(abs(x-w[(i+1)%LONG])**2/2 for i,x in enumerate(w))
            ref = 2*total/(LONG**2*0.375)
            self.assertTrue(math.isclose(expected_power(k,1,"difference"),ref,rel_tol=1e-12))
            self.assertEqual(expected_power(k,1,"white"),6/LONG)

    @unittest.skipUnless(os.getenv("OSTF_CAUSAL_NOISE"),"requires measured grid")
    def test_grid(self):
        data = json.loads(Path(os.environ["OSTF_CAUSAL_NOISE"]).read_bytes())
        self.assertEqual(data["contract"],"onset-causal-noise/1")
        self.assertEqual(data["lookaheadFrames"],0)
        self.assertEqual(set(data["groups"]),{"white","difference"})
        for color,g in data["groups"].items():
            self.assertEqual(len(g["trials"]),64)
            self.assertEqual(metrics(g["trials"]),g["metrics"])
            first = g["trials"][0]
            self.assertEqual(json.loads(json.dumps(trial(first["hz"],0,color))),first)
            for t in g["trials"]:
                rows = t["windows"]
                self.assertEqual(len(rows),60)
                for i,w in enumerate(rows):
                    self.assertEqual(w["frames"],[i*LONG,(i+1)*LONG])
                    self.assertEqual(w["availableAtFrame"],(i+1)*LONG)
                    self.assertEqual(w["historyWindows"],min(i+1,3))
                    for j in range(4):
                        values = [s["power"]["single"][j] for s in rows[max(0,i-2):i+1]]
                        self.assertTrue(math.isclose(w["power"]["trailing"][j],sum(values)/len(values)))
                        prev = rows[i-1]["power"]["ema"][j] if i else values[-1]
                        self.assertEqual(w["power"]["ema"][j],(prev+values[-1])/2)
            for method,stages in g["metrics"].items():
                for start,key in ((20,"rise"),(40,"fall")):
                    times = []
                    for t in g["trials"]:
                        for j in range(4):
                            errors = [abs(10*math.log10(w["power"][method][j]/w["referencePower"][j]))
                                      for w in t["windows"][start:start+20]]
                            for n in range(3,21):
                                if max(errors[n-3:n])<=3:
                                    times.append(n*LONG)
                                    break
                    s = stages[key]
                    self.assertEqual((s["confirmed"],s["unconfirmed"]),(len(times),256-len(times)))
                    self.assertEqual(s["medianFrames"],median(times))
                    self.assertEqual(s["p90Frames"],sorted(times)[math.ceil(.9*len(times))-1])
                for i,key in enumerate(("initial","rise","fall")):
                    spreads = []
                    for t in g["trials"]:
                        for j in range(4):
                            db = [10*math.log10(w["power"][method][j])
                                  for w in t["windows"][20*i+10:20*i+20]]
                            mean = sum(db)/10
                            spreads.append(math.sqrt(sum((x-mean)**2 for x in db)/9))
                    self.assertEqual(stages[key]["steadyCount"],256)
                    self.assertAlmostEqual(median(spreads),stages[key]["medianSteadyStdDb"])
