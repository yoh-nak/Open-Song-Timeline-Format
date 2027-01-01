# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_balanced import manifest
from onset_wide_context import compare, gaps, inspect, measure, read_take


class WideContext(unittest.TestCase):
    def test_upper_bound_opt_in(self):
        x = [0.0]*2048
        for high,low,cap in [(1200,600,700),(1401,700,1400),(1200,701,1400),(1200,600,1500)]:
            with self.assertRaises(ValueError):
                measure(x,0,high,low,upper_hz=cap)
        with self.assertRaises(ValueError):
            measure(x,0,1200,600)
        self.assertFalse(any(measure(x,0,1400,700,upper_hz=1400)["votes"].values()))

    def test_no_minimum_or_context(self):
        row = dict(group="wideOnly",wide=dict(hz=1100),narrow=None,processed=[2048,4096],
                   alternative=None,expectedHz=550,results={"1400":dict(outcome="octaveHigh")})
        clip = dict(id="x",instrument="x",wavSha256="x",csvSha256="x",requested=[0,6144],rows=[row])
        out = inspect(None,clip)
        self.assertEqual(out["unprocessed"],[[0,2048],[4096,6144]])
        self.assertEqual(compare(out["selected"])["eligible"],0)
        with self.assertRaisesRegex(ValueError,"Incomplete"):
            inspect(None,dict(clip,requested=[0,6143]))

    @unittest.skipUnless(os.getenv("OSTF_CEILING_GROUPS") and os.getenv("OSTF_WIDE_CONTEXT"),
                         "requires center and neighboring reports")
    def test_pairing(self):
        base,report = [json.loads(Path(os.environ[key]).read_bytes())
                       for key in ("OSTF_CEILING_GROUPS","OSTF_WIDE_CONTEXT")]
        self.assertEqual(report["centerContract"],base["contract"])
        self.assertEqual(report["contract"],"onset-wide-context/1")
        self.assertIsNone(report["confidence"])
        rows = []
        for name,g in report["groups"].items():
            old = base["groups"][name]
            for c,p in zip(g["excerpts"],old["excerpts"],strict=True):
                for k in ("id","instrument","wavSha256","csvSha256","requested"):
                    self.assertEqual(c[k],p[k])
                spans = [r["processed"] for r in p["rows"]]
                self.assertEqual(c["centers"],spans)
                selected = [r for r in p["rows"] if r["group"]=="wideOnly"]
                for r,t in zip(c["selected"],selected,strict=True):
                    rows.append(r)
                    self.assertEqual(r["center"],t["processed"])
                    self.assertEqual(r["candidate"],t["alternative"]["estimate"])
                    self.assertEqual(r["originalHz"],t["wide"]["hz"])
                    self.assertEqual(r["original"],t["results"]["1400"])
                    self.assertEqual(r["lower"],t["results"]["anyMinimum"])
                    self.assertEqual(r["relaxed"],r["candidate"]["difference"]<0.2)
                    a,b = r["center"]
                    frames = [[a-2048,a],[b,b+2048]]
                    self.assertEqual([s["frames"] for s in r["neighbors"]],frames)
                    spans.extend(frames)
                    better = [s["lowerResidual"]<s["originalResidual"] for s in r["neighbors"]]
                    for label,op in (("both",all),("either",any)):
                        self.assertEqual(r["chooseLow"][label+"-better"],r["relaxed"] and op(better))
                self.assertEqual(c["unprocessed"],gaps(*c["requested"],spans))
        stats = report["overall"]
        self.assertEqual(stats,compare(rows))
        self.assertEqual((stats["total"],stats["matches"],stats["eligible"],stats["adjacentWindows"]),
                         (36,7,24,72))
        for key,m in stats["modes"].items():
            expected = {"center":(24,1,7,1),"either-better":(4,0,1,6)}
            self.assertEqual((m["changed"],m["gained"],m["falseDrops"],m["matches"]),
                             expected.get(key,(0,0,0,7)))
        target, = [r for r in rows if r["original"]["outcome"]=="octaveHigh"]
        self.assertEqual(target["center"][0],6216669)
        self.assertAlmostEqual(target["candidate"]["hz"],582.18,places=2)
        self.assertFalse(any(target["votes"].values()))

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET") and os.getenv("OSTF_WIDE_CONTEXT"),
                         "requires recordings and neighboring report")
    def test_waveforms(self):
        takes = {t["id"]:t for name in ("musicnet","strings","transients","balanced")
                 for t in manifest(name+".json")}
        report = json.loads(Path(os.environ["OSTF_WIDE_CONTEXT"]).read_bytes())
        count = 0
        for group in report["groups"].values():
            for c in group["excerpts"]:
                if not c["selected"]:
                    continue
                start = c["requested"][0]
                pcm,_ = read_take(Path(os.environ["OSTF_GROWTH_MUSICNET"]),takes[c["id"]],start=start)
                for r in c["selected"]:
                    for s in r["neighbors"]:
                        a,b = s["frames"]
                        x = pcm[a-start:b-start]
                        for key,hz in (("originalResidual",r["originalHz"]),("lowerResidual",r["candidate"]["hz"])):
                            lag = 44100/hz
                            numerator = denominator = 0
                            for i in range(1495):
                                pos = i+lag
                                j = int(pos)
                                y = x[j]+(pos-j)*(x[j+1]-x[j])
                                numerator += (x[i]-y)**2
                                denominator += x[i]**2+y**2
                            self.assertAlmostEqual(numerator/denominator,s[key],places=10)
                            count += 1
        self.assertEqual(count,144)
