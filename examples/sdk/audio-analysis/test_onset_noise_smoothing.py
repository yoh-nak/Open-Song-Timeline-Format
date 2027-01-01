# SPDX-License-Identifier: MIT
import copy
import json
import math
import os
from pathlib import Path
from statistics import median
import unittest

from onset_noise_smoothing import METHODS, ORDERS, RATIO, analyze, evaluate, metrics, smooth


class NoiseSmoothing(unittest.TestCase):
    def test_limits(self):
        values,n = smooth([1,2,9])
        self.assertEqual(n,1)
        self.assertEqual(values,dict(single=2,mean=4,triangular=3.5,limited=1.5))
        self.assertEqual(smooth([1/RATIO,1,RATIO])[1],2)
        self.assertEqual(smooth([0,0,0])[0],dict.fromkeys(METHODS,0))
        self.assertEqual(smooth([1,0,1])[0]["limited"],0)
        self.assertIsNone(metrics([])["mean"]["medianAbsDb"])
        for bad in ([1,2],[1,2,3,4],[1,-1,1],[0,math.nan,0],[math.inf,1,1]):
            with self.assertRaises(ValueError):
                smooth(bad)

    def test_frames_and_reference_isolation(self):
        trial = dict(hz=500,trial=0,windows=[dict(frames=[i*2048,(i+1)*2048],local=[
            dict(order=n,bin=n*23,power=i+1,referencePower=0) for n in ORDERS]) for i in range(3)])
        result = evaluate(trial)
        for band in result["bands"]:
            self.assertTrue(all(v is None for v in band["errorsDb"].values()))
        changed = copy.deepcopy(trial)
        changed["windows"][1]["local"][0]["referencePower"] = 10
        self.assertEqual(evaluate(changed)["bands"][0]["estimates"],result["bands"][0]["estimates"])
        for key in ("bin","order"):
            bad = copy.deepcopy(trial)
            bad["windows"][2]["local"][0][key] += 1
            with self.assertRaises(ValueError):
                evaluate(bad)
        trial["windows"][0]["frames"][0] += 1
        with self.assertRaises(ValueError):
            evaluate(trial)

    @unittest.skipUnless(os.getenv("OSTF_LOCAL_NOISE") and os.getenv("OSTF_NOISE_SMOOTHING"),
                         "requires local and smoothed reports")
    def test_grid(self):
        old,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_LOCAL_NOISE","OSTF_NOISE_SMOOTHING")]
        self.assertEqual(analyze(old),new)
        self.assertEqual(new["processedCenter"],[2048,4096])
        self.assertEqual(new["lookaheadFrames"],2048)
        self.assertIsNone(new["confidence"])
        self.assertEqual(len(new["groups"]),20)
        for g,p in zip(new["groups"],old["groups"],strict=True):
            errors = {key:[] for key in METHODS}
            powers = {key:{} for key in METHODS}
            for t,prev in zip(g["trials"],p["trials"],strict=True):
                for i,b in enumerate(t["bands"]):
                    a,y,c = [w["local"][i]["power"] for w in prev["windows"]]
                    ref = prev["windows"][1]["local"][i]["referencePower"]
                    near = [v for v in (a,y,c) if abs(10*math.log10(v/y))<=6]
                    self.assertEqual(len(near),b["acceptedNeighbors"]+1)
                    estimates = dict(single=y,mean=(a+y+c)/3,triangular=(a+2*y+c)/4,
                                     limited=sum(near)/len(near))
                    for key,v in estimates.items():
                        self.assertTrue(math.isclose(v,b["estimates"][key],rel_tol=1e-12))
                        error = 10*math.log10(v/ref)
                        self.assertAlmostEqual(error,b["errorsDb"][key])
                        errors[key].append(error)
                        powers[key].setdefault((t["hz"],i),[]).append(10*math.log10(v))
            for key,m in g["metrics"].items():
                self.assertEqual((m["count"],m["spreadCount"]),(256,16))
                absolute = sorted(map(abs,errors[key]))
                self.assertAlmostEqual(median(absolute),m["medianAbsDb"])
                self.assertAlmostEqual(median(errors[key]),m["medianSignedDb"])
                self.assertAlmostEqual(absolute[230],m["p90AbsDb"])
                deviations = []
                for sample in powers[key].values():
                    self.assertEqual(len(sample),16)
                    mean = sum(sample)/16
                    deviations.append(math.sqrt(sum((x-mean)**2 for x in sample)/15))
                self.assertAlmostEqual(median(deviations),m["medianTrialStdDb"])
