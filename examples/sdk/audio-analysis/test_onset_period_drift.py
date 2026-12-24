# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_period_drift import LONG, nearest, track, summarize


class PeriodDrift(unittest.TestCase):
    def test_nearest_signed_and_bounded(self):
        def point(cents):
            hz = 400*2**(cents/1200)
            return dict(hz=hz,lagFrames=44100/hz)
        self.assertIsNone(nearest([point(-51),point(51)],400))
        for d in (-49,0,49):
            p = nearest([point(52),point(d),point(-53)],400)
            self.assertAlmostEqual(p["driftCents"],d)
        self.assertAlmostEqual(nearest([point(25),point(-11)],400)["driftCents"],-11)

    def test_missing_and_invalid(self):
        x = [0.0]*LONG
        s = track(x,123,440,220)
        self.assertEqual(s["frames"],[123,123+LONG])
        self.assertFalse(s["comparable"])
        self.assertIsNone(s["original"])
        self.assertIsNone(s["lower"])
        self.assertFalse(any(s["votes"].values()))
        for samples,start,hz,low in [(x,-1,440,220),(x,0,710,355),(x,0,440,439),
                                     (x,0,140,70),(x[:-1],0,440,220),([math.nan]*LONG,0,440,220)]:
            with self.assertRaises(ValueError):
                track(samples,start,hz,low)

    @unittest.skipUnless(os.getenv("OSTF_PERIOD_DRIFT") and os.getenv("OSTF_ADJACENT"),
                         "requires fixed and local reports")
    def test_pairing(self):
        old,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_ADJACENT","OSTF_PERIOD_DRIFT")]
        self.assertEqual(new["contract"],"onset-period-drift/1")
        self.assertEqual(new["fixedModes"],old["modes"])
        self.assertEqual(new["baseline"],old["baseline"])
        self.assertEqual((new["adjacentWindows"],new["comparable"]),(12,12))
        rows = []
        for c,prev in zip(new["excerpts"],old["excerpts"],strict=True):
            for k in prev.keys()-{"selected"}:
                self.assertEqual(c[k],prev[k])
            for r,p in zip(c["selected"],prev["selected"],strict=True):
                rows.append(r)
                self.assertEqual(r["fixedChooseLow"],p["chooseLow"])
                self.assertEqual(r["fixedNeighbors"],p["neighbors"])
                for key in p.keys()-{"neighbors","chooseLow"}:
                    self.assertEqual(r[key],p[key])
                for s,t in zip(r["neighbors"],p["neighbors"],strict=True):
                    self.assertEqual(s["frames"],t["frames"])
                    self.assertTrue(s["comparable"])
                    a,b = s["originalResidual"],s["lowerResidual"]
                    self.assertEqual(s["votes"],dict(better=b<a,strong=2*b<a,
                        harmonic=2*b<a and s["odd"]*100>s["even"]))
        self.assertEqual(summarize(rows),new["modes"])
        self.assertEqual([r["center"][0] for r in rows
                          if r["fixedChooseLow"]["both-better"]!=r["chooseLow"]["both-better"]],
                         [3585245])
        for key,m in new["modes"].items():
            expected = {"both-better":(5,1,3),"both-strong":(3,0,2),"both-harmonic":(2,0,1)}
            self.assertEqual((m["changed"],m["gained"],m["lost"]),expected.get(key,(6,1,4)))

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET") and os.getenv("OSTF_PERIOD_DRIFT"),
                         "requires WAV, CSV and local report")
    def test_waveform_minima(self):
        from onset_balanced import manifest
        from onset_compare import read_take
        takes = {t["id"]:t for name in ("musicnet","strings","transients","balanced")
                 for t in manifest(name+".json")}
        report = json.loads(Path(os.environ["OSTF_PERIOD_DRIFT"]).read_bytes())
        count = 0
        for clip in report["excerpts"]:
            if not clip["selected"]:
                continue
            start = clip["requested"][0]
            pcm,_ = read_take(Path(os.environ["OSTF_GROWTH_MUSICNET"]),takes[clip["id"]],start=start)
            for r in clip["selected"]:
                for s in r["neighbors"]:
                    a,b = s["frames"]
                    x = pcm[a-start:b-start]

                    def difference(lag):
                        i = int(lag)
                        f = lag-i
                        y = [x[j+i]+f*(x[j+i+1]-x[j+i]) for j in range(1495)]
                        return sum((u-v)**2 for u,v in zip(x,y))/sum(u*u+v*v for u,v in zip(x,y))

                    for key in ("original","lower"):
                        p = s[key]
                        lag = p["lagFrames"]
                        i = round(lag)
                        left,mid,right = map(difference,(i-1,i,i+1))
                        self.assertTrue(left>mid<=right)
                        self.assertAlmostEqual(mid,p["difference"],places=10)
                        self.assertAlmostEqual(i+(left-right)/(2*(left+right-2*mid)),lag,places=8)
                        self.assertAlmostEqual(difference(lag),s[key+"Residual"],places=10)
                        self.assertAlmostEqual(1200*math.log2(44100/lag/r[key+"Hz"]),p["driftCents"])
                        self.assertLessEqual(abs(p["driftCents"]),50)
                        count += 1
        self.assertEqual(count,24)
