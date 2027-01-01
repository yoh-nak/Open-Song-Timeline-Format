# SPDX-License-Identifier: MIT
import hashlib
import json
import math
import os
from pathlib import Path
import unittest

from onset_odd_repeat import (FREQUENCIES, LEVELS, LONG, RATE, RATIOS, RULES, background,
                              cell, confirm, replay, rms, windows)


class Repeat(unittest.TestCase):
    def test_same_order(self):
        def window(*orders):
            return dict(totalPower=1,bands=[dict(order=k,main=0.1,left=0,right=0) for k in orders])
        self.assertEqual(confirm([window(1,3),window(1,3,5),window(3,7)],4),
                         dict(center={1,3,5},either={1,3},both={3}))
        with self.assertRaises(ValueError):
            confirm([window(1)],4)

    def test_paired_windows(self):
        for hz in FREQUENCIES:
            for snr in LEVELS:
                noisy = windows(hz,snr,1)
                self.assertEqual(noisy[1],background(hz,snr,1))
                # Infer the center phase from two successive noiseless samples.
                ref = background(hz,None,1)
                omega = math.tau*2*hz/RATE
                phase = math.atan2((ref[0]*math.cos(omega)-ref[1])/math.sin(omega),ref[0])
                noise = []
                for i,x in enumerate(noisy):
                    signal = [0.5*math.cos(phase+omega*(n+(i-1)*LONG)) for n in range(LONG)]
                    err = [a-b for a,b in zip(x,signal)]
                    self.assertAlmostEqual(20*math.log10(rms(signal)/rms(err)),snr)
                    noise.append(err)
                for i,j in ((0,1),(1,2),(0,2)):
                    corr = sum(a*b for a,b in zip(noise[i],noise[j]))/LONG/rms(noise[i])/rms(noise[j])
                    self.assertLess(abs(corr),0.1)

    @unittest.skipUnless(os.getenv("OSTF_ODD_REPEAT") and os.getenv("OSTF_ODD_LIMITS"),
                         "requires synthetic reports")
    def test_previous_centers(self):
        data,old = [json.loads(Path(os.environ[k]).read_bytes())
                    for k in ("OSTF_ODD_REPEAT","OSTF_ODD_LIMITS")]
        self.assertEqual(data["contract"],"onset-odd-repeat/1")
        self.assertIsNone(data["confidence"])
        prior = {(c["hz"],c["snrDb"]):c for c in old["cells"]}
        self.assertEqual(len(data["cells"]),8)
        self.assertEqual(data["cells"][0],cell(FREQUENCIES[0],40))
        for c in data["cells"]:
            p = prior[c["hz"],c["snrDb"]]
            for ratio in map(str,RATIOS):
                s = c["stats"][ratio]
                self.assertEqual(s["center"]["falseOrders"],p["falseByRatio"][ratio])
                for key in ("falseOrders","falseTriplets"):
                    counts = [s[k][key] for k in RULES]
                    self.assertEqual(counts,sorted(counts,reverse=True))
                for j,db in enumerate(c["levelsDb"]):
                    hits = [s[k]["hits"][j] for k in RULES]
                    self.assertEqual(hits,sorted(hits,reverse=True))
                    if ratio=="4":
                        for key in ("hits","newHits"):
                            self.assertEqual(s["center"][key][j],p[key][old["levelsDb"].index(db)])
        for snr in LEVELS:
            subset = [c for c in data["cells"] if c["snrDb"]==snr]
            for ratio,fp,weak in (("1.25",[57,31,5],[228,226,190]),("2",[31,5,0],[186,177,115]),
                                  ("4",[7,0,0],[97,60,9])):
                self.assertEqual([sum(c["stats"][ratio][k]["falseOrders"] for c in subset)
                                  for k in RULES],fp)
                self.assertEqual([sum(c["stats"][ratio][k]["hits"][1] for c in subset)
                                  for k in RULES],weak)

    @unittest.skipUnless(os.getenv("OSTF_ODD_REPEAT") and os.getenv("OSTF_ODD_BANDS"),
                         "requires recordings and report")
    def test_recorded(self):
        raw = Path(os.environ["OSTF_ODD_BANDS"]).read_bytes()
        base = json.loads(raw)
        r = json.loads(Path(os.environ["OSTF_ODD_REPEAT"]).read_bytes())["recordings"]
        self.assertEqual(r.pop("sha256"),hashlib.sha256(raw).hexdigest())
        self.assertEqual(r,replay(base))
        target, = [row for row in r["rows"] if row["lower"]=="within25"]
        self.assertEqual(target["center"][0],6216669)
        self.assertEqual(target["orders"]["1.25"],dict(center=[5],either=[],both=[]))
        self.assertEqual(r["stats"]["4"]["both"],dict(changed=6,gained=0,lost=0))
        self.assertEqual(r["stats"]["1.25"]["both"],dict(changed=12,gained=0,lost=2))
        row = next(r for g in base["groups"].values() for c in g["excerpts"]
                   for r in c["selected"] if r["relaxed"])
        row["oddWindows"][0]["frames"][0] += 1
        with self.assertRaises(ValueError):
            replay(base)
