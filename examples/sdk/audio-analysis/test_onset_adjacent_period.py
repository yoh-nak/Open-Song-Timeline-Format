# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_adjacent_period import LONG, decisions, gaps, inspect, measure, summarize


class AdjacentPeriod(unittest.TestCase):
    def test_invalid_and_silent(self):
        silence = [0.0]*LONG
        for x,start,hz,low in [(silence,-1,400,200), (silence,0,300,300),
                               (silence[:-1],0,400,200), ([math.nan]*LONG,0,400,200)]:
            with self.assertRaises(ValueError):
                measure(x,start,hz,low)
        side = measure(silence,0,400,200)
        self.assertFalse(any(decisions([side,side]).values()))
        with self.assertRaises(ValueError):
            decisions([side])
        self.assertEqual(summarize([])["both-better"]["changed"],0)

    def test_incomplete(self):
        for a in (LONG-1,LONG+1):
            row = dict(processed=[a,a+LONG], alternative=dict(choose=dict(supported=True)))
            with self.assertRaisesRegex(ValueError,"Incomplete"):
                inspect(None,dict(requested=[0,3*LONG],rows=[row]))

    @unittest.skipUnless(os.getenv("OSTF_ADJACENT") and os.getenv("OSTF_DOUBLE_PERIOD"),
                         "requires adjacent and center reports")
    def test_replay(self):
        base, report = [json.loads(Path(os.environ[k]).read_bytes())
                        for k in ("OSTF_DOUBLE_PERIOD","OSTF_ADJACENT")]
        self.assertEqual(report["contract"],"onset-adjacent-period/1")
        self.assertEqual(report["baseline"],base["overall"])
        self.assertIsNone(report["confidence"])
        originals = [c for g in base["groups"].values() for c in g["excerpts"]]
        rows = []
        for clip, old in zip(report["excerpts"],originals,strict=True):
            for k in ("id","instrument","wavSha256","csvSha256","requested"):
                self.assertEqual(clip[k],old[k])
            spans = [r["processed"] for r in old["rows"]]
            self.assertEqual(clip["centers"],spans)
            selected = [r for r in old["rows"] if r["alternative"] and r["alternative"]["choose"]["supported"]]
            for r, prev in zip(clip["selected"],selected,strict=True):
                rows.append(r)
                self.assertEqual(r["center"],prev["processed"])
                self.assertEqual(r["originalHz"],prev["wide"]["hz"])
                self.assertEqual(r["lowerHz"],prev["alternative"]["estimate"]["hz"])
                self.assertEqual(r["original"],prev["results"]["1400"])
                self.assertEqual(r["lower"],prev["results"]["supported"])
                a,b = r["center"]
                for side,frames in zip(r["neighbors"],([a-2048,a],[b,b+2048]),strict=True):
                    self.assertEqual(side["frames"],frames)
                    spans.append(frames)
                    x,y = side["originalResidual"],side["lowerResidual"]
                    self.assertEqual(side["votes"],dict(better=y<x,strong=2*y<x,
                        harmonic=2*y<x and 100*side["odd"]>side["even"]))
                self.assertEqual(decisions(r["neighbors"]),r["chooseLow"])
            self.assertEqual(clip["unprocessed"],gaps(*clip["requested"],spans))
        self.assertEqual(summarize(rows),report["modes"])
        for key,m in report["modes"].items():
            expected = {"both-better":(4,1,2),"both-strong":(2,0,1),"both-harmonic":(2,0,1)}
            self.assertEqual((m["changed"],m["gained"],m["lost"]),expected.get(key,(6,1,4)))
        self.assertEqual([r["center"][0] for r in rows if r["chooseLow"]["both-better"]],
                         [760798,1935837,2834910,3382494])

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET") and os.getenv("OSTF_ADJACENT"),
                         "requires recordings and adjacent report")
    def test_fixed_lags(self):
        from onset_balanced import manifest
        from onset_compare import read_take
        folder = Path(os.environ["OSTF_GROWTH_MUSICNET"])
        takes = {t["id"]:t for name in ("musicnet","strings","transients","balanced")
                 for t in manifest(name+".json")}
        report = json.loads(Path(os.environ["OSTF_ADJACENT"]).read_bytes())
        count = 0
        for clip in report["excerpts"]:
            if not clip["selected"]:
                continue
            start = clip["requested"][0]
            pcm,_ = read_take(folder,takes[clip["id"]],start=start)
            for row in clip["selected"]:
                for side in row["neighbors"]:
                    a,b = side["frames"]
                    x = pcm[a-start:b-start]
                    for key in ("original","lower"):
                        lag = 44100/row[key+"Hz"]
                        numerator = denominator = 0
                        for i in range(1495):
                            pos = i+lag
                            j = int(pos)
                            y = x[j]+(pos-j)*(x[j+1]-x[j])
                            numerator += (x[i]-y)**2
                            denominator += x[i]**2+y**2
                        self.assertAlmostEqual(numerator/denominator,side[key+"Residual"],places=10)
                        count += 1
        self.assertEqual(count,24)
