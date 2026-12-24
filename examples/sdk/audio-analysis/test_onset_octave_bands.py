# SPDX-License-Identifier: MIT
import cmath
import json
import math
import os
from pathlib import Path
import random
import unittest

from onset_octave_bands import LONG, MODES, RATE, SIZE, STEP, column, compare_votes, flanks, gaps, majority, summarize, trace


class OctaveBands(unittest.TestCase):
    def test_direct_dft(self):
        rng = random.Random(112)
        samples = [rng.uniform(-1,1) for _ in range(SIZE)]
        saved = samples.copy()
        for hz in (300,434.43,700):
            obs = column(samples,0,hz)
            for order, power in enumerate(obs["powers"],1):
                center = round(hz*order*SIZE/RATE)
                expected = 0
                for k in range(center-1,center+2):
                    coeff = sum(x*math.sin(math.pi*i/SIZE)**2*cmath.exp(-2j*math.pi*k*i/SIZE)
                                for i,x in enumerate(samples))
                    expected += abs(coeff)**2
                self.assertAlmostEqual(power,expected*16/(3*SIZE**2),places=12)
        self.assertEqual(samples,saved)

    def test_silence_and_bounds(self):
        x = [0.0]*(3*LONG)
        d = trace(x,41,400)
        self.assertEqual(len(d["columns"]),21)
        self.assertTrue(all(c["lowEvidence"] is None for c in d["columns"]))
        self.assertFalse(any(d["chooseLow"].values()))
        for samples,start,hz in ((x[:-1],0,440),(x,-1,440),(x,0,701),(x,0,299),
                                 (x,0,math.nan),([math.inf]*len(x),0,440)):
            with self.assertRaises(ValueError):
                trace(samples,start,hz)

    def test_outer_thirds(self):
        low = dict(odd=2,even=1)
        equal = dict(odd=1,even=1)
        with self.assertRaises(ValueError):
            flanks([])
        self.assertTrue(flanks([low]*4+[equal]*13+[low]*4))
        self.assertFalse(flanks([low]*3+[equal]*4+[low]*14))
        self.assertFalse(flanks([low]*14+[equal]*7))

    def test_majority(self):
        self.assertFalse(majority([dict(lowEvidence=v) for v in (True,None,False)]))
        self.assertTrue(majority([dict(lowEvidence=v) for v in (True,None,True)]))

    @unittest.skipUnless(os.getenv("OSTF_OCTAVE_BANDS") and os.getenv("OSTF_CEILING_CONTEXT"),
                         "needs both reports")
    def test_replay(self):
        old,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_CEILING_CONTEXT","OSTF_OCTAVE_BANDS")]
        variants = compare_votes(new)
        for name in variants:
            self.assertEqual(variants[name]["all-1.0"],{})
            self.assertEqual(variants[name]["outer-1.0"],
                             {"octaveHigh->within25":1} if name=="prior" else {})
            for rule in ("all","outer"):
                self.assertEqual(variants[name][rule+"-0.01"]["within25->octaveLow"],
                                 4 if name=="prior" else 1)
        for name,total,count in (("prior",519,74),("extra",124,30)):
            group = new["groups"][name]
            rows = []
            for prev,clip in zip(old["groups"][name]["excerpts"],group["excerpts"],strict=True):
                for key in ("requested","id","wavSha256","csvSha256"):
                    self.assertEqual(clip[key],prev[key])
                for p,r in zip(prev["rows"],clip["rows"],strict=True):
                    rows.append(r)
                    for key in ("processed","center","midi","expectedHz","conflict"):
                        self.assertEqual(r[key],p[key])
                    for k in ("700","1400"):
                        self.assertEqual(r["results"][k],p["results"][k])
                    self.assertEqual("trace" in r,"context" in p)
                    if "trace" in r:
                        t = r["trace"]
                        a,b = r["processed"]
                        self.assertEqual([v["frames"] for v in t["columns"]],
                                         [[i,i+SIZE] for i in range(a,b-SIZE+1,STEP)])
                        self.assertEqual(t["chooseLow"]["dense"],t["lowVotes"]>=11)
                    for k in MODES:
                        flag = "trace" in r and r["trace"]["chooseLow"][k]
                        self.assertEqual(r["results"][k],p["results"]["700" if flag else "1400"])
                self.assertEqual(gaps(*clip["requested"],[r["processed"] for r in clip["rows"]]),
                                 clip["unprocessed"])
            self.assertEqual(len(rows),total)
            self.assertEqual(group["overall"]["conflicts"],count)
            self.assertEqual(summarize(rows),group["overall"])
            self.assertEqual(summarize([r for r in rows if r["expectedHz"]>700]),group["high"])
