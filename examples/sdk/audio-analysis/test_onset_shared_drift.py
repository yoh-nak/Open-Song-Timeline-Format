# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_shared_drift import ANCHORS, LONG, decisions, shared, summarize


class SharedDrift(unittest.TestCase):
    def test_bounds(self):
        x = [0.0]*LONG
        side = dict(frames=[100,100+LONG],comparable=False)
        for obs in shared(x,400,200,side).values():
            self.assertEqual(obs["reason"],"missingMinimum")
            self.assertFalse(any(obs["votes"].values()))
        side.update(comparable=True,original=dict(driftCents=40),lower=dict(driftCents=-40))
        for high,low,key in [(699,350,"original"),(160,80,"lower")]:
            obs = shared(x,high,low,side)
            self.assertEqual(obs[key]["reason"],"outOfRange")
            self.assertFalse(any(obs[key]["votes"].values()))
            self.assertEqual(obs["midpoint"]["originalHz"],high)
            self.assertEqual(obs["midpoint"]["lowerHz"],low)
        for samples in (x[:-1],[math.nan]*LONG):
            with self.assertRaises(ValueError):
                shared(samples,400,200,side)
        side["original"]["driftCents"] = 51
        with self.assertRaises(ValueError):
            shared(x,400,200,side)

    @unittest.skipUnless(os.getenv("OSTF_SHARED_DRIFT") and os.getenv("OSTF_PERIOD_DRIFT"),
                         "requires shared and local reports")
    def test_paired_reports(self):
        old,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_PERIOD_DRIFT","OSTF_SHARED_DRIFT")]
        self.assertEqual(new["contract"],"onset-shared-drift/1")
        self.assertEqual(new["localContract"],old["contract"])
        self.assertEqual(new["sharedComparable"],dict(midpoint=12,original=12,lower=12))
        for k in old.keys()-{"contract","excerpts"}:
            self.assertEqual(new[k],old[k])
        rows = []
        for c,prev in zip(new["excerpts"],old["excerpts"],strict=True):
            for k in prev.keys()-{"selected"}:
                self.assertEqual(c[k],prev[k])
            for r,p in zip(c["selected"],prev["selected"],strict=True):
                rows.append(r)
                for k in p:
                    self.assertEqual(r[k],p[k])
                for group,side in zip(r["sharedNeighbors"],p["neighbors"],strict=True):
                    for k in ANCHORS:
                        obs = group[k]
                        self.assertEqual(obs["frames"],side["frames"])
                        ratios = {v:side[v]["hz"]/r[v+"Hz"] for v in ("original","lower")}
                        ratios["midpoint"] = math.sqrt(ratios["original"]*ratios["lower"])
                        for key in ("originalHz","lowerHz"):
                            self.assertAlmostEqual(obs[key]/r[key],ratios[k],places=12)
                        self.assertAlmostEqual(obs["shiftCents"],1200*math.log2(ratios[k]))
                for k in ANCHORS:
                    choices = decisions([side[k] for side in r["sharedNeighbors"]])
                    self.assertEqual(choices,r["sharedChooseLow"][k])
                    self.assertEqual(choices,p["chooseLow"])
        for k in ANCHORS:
            result = summarize([dict(r,chooseLow=r["sharedChooseLow"][k]) for r in rows])
            self.assertEqual(new["sharedModes"][k],result)
            m = result["both-better"]
            self.assertEqual((m["changed"],m["gained"],m["lost"]),(5,1,3))
        self.assertEqual(new["fixedModes"]["both-better"]["lost"],2)

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET") and os.getenv("OSTF_SHARED_DRIFT"),
                         "requires recordings and shared report")
    def test_waveform(self):
        from onset_balanced import manifest
        from onset_compare import read_take
        takes = {t["id"]:t for name in ("musicnet","strings","transients","balanced")
                 for t in manifest(name+".json")}
        report = json.loads(Path(os.environ["OSTF_SHARED_DRIFT"]).read_bytes())
        count = 0
        for clip in report["excerpts"]:
            if not clip["selected"]:
                continue
            start = clip["requested"][0]
            pcm,_ = read_take(Path(os.environ["OSTF_GROWTH_MUSICNET"]),takes[clip["id"]],start=start)
            for row in clip["selected"]:
                for group in row["sharedNeighbors"]:
                    for obs in group.values():
                        a,b = obs["frames"]
                        x = pcm[a-start:b-start]
                        for key in ("original","lower"):
                            lag = 44100/obs[key+"Hz"]
                            numerator = denominator = 0
                            for i in range(1495):
                                pos = i+lag
                                j = int(pos)
                                y = x[j]+(pos-j)*(x[j+1]-x[j])
                                numerator += (x[i]-y)**2
                                denominator += x[i]**2+y**2
                            self.assertAlmostEqual(numerator/denominator,obs[key+"Residual"],places=10)
                            count += 1
        self.assertEqual(count,72)
