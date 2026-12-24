# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_double_period import LONG, MODES, RATE, alternative, summarize
from onset_boundary_validation import gaps


class DoublePeriod(unittest.TestCase):
    def test_abstain(self):
        p = dict(hz=120, lagFrames=RATE/120)
        for narrow, wide in [(None,None), (p,None), (None,p), (p,p), (p,dict(hz=800))]:
            self.assertIsNone(alternative([], {"700":narrow, "1400":wide}))
        p = dict(hz=410, lagFrames=RATE/410)
        self.assertIsNone(alternative([0.0]*LONG, {"700":p, "1400":p}))
        with self.assertRaises(ValueError):
            alternative([math.nan]*LONG, {"700":p, "1400":p})
        self.assertEqual(summarize([])["agreed"], 0)

    @unittest.skipUnless(os.getenv("OSTF_DOUBLE_PERIOD") and os.getenv("OSTF_BAND_VALIDATION"),
                         "requires both measured reports")
    def test_paired(self):
        old, new = [json.loads(Path(os.environ[k]).read_bytes())
                    for k in ("OSTF_BAND_VALIDATION","OSTF_DOUBLE_PERIOD")]
        self.assertEqual(new["contract"], "onset-double-period/1")
        self.assertEqual(set(new["groups"]), set(old["groups"]))
        rows = []
        for name, group in new["groups"].items():
            prior = old["groups"][name]["excerpts"]
            for clip, orig in zip(group["excerpts"], prior, strict=True):
                for field in ("id","wavSha256","csvSha256","requested"):
                    self.assertEqual(clip[field], orig[field])
                spans = []
                for r, before in zip(clip["rows"], orig["rows"], strict=True):
                    rows.append(r)
                    spans.append(r["processed"])
                    self.assertEqual(r["processed"],before["center"])
                    self.assertEqual(r["midi"],before["midi"])
                    for key, mode in [("narrow","700"),("wide","1400")]:
                        self.assertEqual(r[key],before["results"][mode]["estimate"])
                    self.assertEqual(r["results"]["1400"]["outcome"],before["results"]["1400"]["outcome"])
                    alt = r["alternative"]
                    if alt:
                        self.assertEqual(r["wide"],r["narrow"])
                        p = alt["estimate"]
                        self.assertAlmostEqual(p["hz"]*p["lagFrames"],44100)
                        self.assertLessEqual(abs(1200*math.log2(p["hz"]*2/r["wide"]["hz"])),50)
                        ok = p["difference"] < 0.1
                        a, b = alt["initialResidual"], alt["alternativeResidual"]
                        self.assertEqual(alt["choose"], dict(available=ok,better=ok and b<a,
                            strong=ok and 2*b<a,supported=ok and 2*b<a and alt["odd"]>0.01*alt["even"]))
                    for mode in MODES:
                        estimate = alt["estimate"] if alt and alt["choose"][mode] else r["wide"]
                        if not estimate:
                            self.assertEqual(r["results"][mode]["outcome"],"missing")
                        else:
                            error = 1200*math.log2(estimate["hz"]/440) - (r["midi"]-69)*100
                            self.assertAlmostEqual(r["results"][mode]["errorCents"], error)
                self.assertEqual(clip["unprocessed"],gaps(*clip["requested"],spans))
        self.assertEqual(new["overall"],summarize(rows))
        s = new["overall"]
        self.assertEqual((s["total"],s["matches"],s["agreed"],s["minima"]), (1087,428,596,545))
        for mode, changed, lost in zip(MODES, (426,78,14,6), (291,55,10,4), strict=True):
            m = s["modes"][mode]
            self.assertEqual((m["changed"],m["gained"],m["lost"]), (changed,1,lost))

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"), "requires verified WAV and CSV")
    def test_violin_residual(self):
        from onset_double_period import END, compare, manifest, read_take
        take = next(t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json") if t["id"]=="2659")
        pcm,_ = read_take(Path(os.environ["OSTF_GROWTH_MUSICNET"]),take,start=END)
        x = pcm[760798-END:762846-END]
        hits = compare(x)
        alt = alternative(x,hits)
        self.assertTrue(all(alt["choose"].values()))
        self.assertAlmostEqual(hits["1400"]["hz"],589.61155,places=4)
        self.assertAlmostEqual(alt["estimate"]["hz"],294.85982,places=4)
        for field, p in [("initialResidual",hits["1400"]),("alternativeResidual",alt["estimate"])]:
            numerator = denominator = 0
            for i in range(1495):
                pos = i+p["lagFrames"]
                j = int(pos)
                y = x[j]+(pos-j)*(x[j+1]-x[j])
                numerator += (x[i]-y)**2
                denominator += x[i]**2+y**2
            self.assertAlmostEqual(alt[field], numerator/denominator, places=10)
