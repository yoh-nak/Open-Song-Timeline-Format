# SPDX-License-Identifier: MIT
import hashlib
import json
import math
import os
from pathlib import Path
import unittest

from onset_odd_normalized import (LONG, METHODS, ORDERS, PROFILES, compare,
                                  normalize, replay, shape)
from onset_odd_repeat import windows


class Normalized(unittest.TestCase):
    def test_normalize(self):
        def frame(i,level):
            return dict(frames=[i*LONG,(i+1)*LONG],totalPower=level,
                        bands=[dict(bin=25*n,order=n,main=0.2*level,left=0,right=0) for n in ORDERS])
        silent = frame(0,0)
        self.assertEqual(normalize(silent)["totalPower"],0)
        self.assertEqual(normalize(frame(1,0.125)),normalize(frame(1,1)))
        self.assertEqual(compare([silent,frame(1,1),frame(2,0)],4)["normalized"],set(ORDERS))
        self.assertFalse(compare([frame(i,0) for i in range(3)],4)["normalized"])
        for v in (math.nan,-1,math.inf):
            with self.assertRaises(ValueError):
                normalize(frame(0,v))
        silent["bands"][0]["main"] = 1
        with self.assertRaises(ValueError):
            normalize(silent)

    def test_noise_and_tone_levels(self):
        hz = 582.18
        for trial in (0,7):
            base = windows(hz,20,trial)
            quiet = windows(hz,400,trial)
            for fixed in (False,True):
                shaped,gains = shape(hz,trial,base,levels=PROFILES["rise"],fixed_noise=fixed)
                self.assertEqual(gains,(10**(-24/20),10**(-12/20),1))
                for i,g in enumerate(gains):
                    for j in (0,17,743,LONG-1):
                        tone = quiet[i][j]
                        noise = base[i][j]-tone
                        self.assertAlmostEqual(shaped[i][j],g*tone+(1 if fixed else g)*noise,places=12)

    @unittest.skipUnless(os.getenv("OSTF_ODD_NORMALIZED") and os.getenv("OSTF_ODD_SUM"),
                         "requires matched synthetic reports")
    def test_grid(self):
        old,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_ODD_SUM","OSTF_ODD_NORMALIZED")]
        self.assertEqual(new["contract"],"onset-odd-normalized/1")
        self.assertEqual(len(new["groups"]),5)
        self.assertEqual({(g["profile"],g["fixedNoise"]) for g in new["groups"]},
                         {("flat",False),("accent",False),("rise",False),("accent",True),("rise",True)})
        for g in new["groups"]:
            self.assertEqual(g["gainDb"],list(PROFILES[g["profile"]]))
            for c,p,ref in zip(g["cells"],old["cells"],new["groups"][0]["cells"],strict=True):
                for k in ("hz","snrDb","levelsDb"):
                    self.assertEqual(c[k],p[k])
                for k,m in c["stats"].items():
                    if g["profile"]=="flat":
                        for method in ("center","summed"):
                            self.assertEqual(m[method],p["stats"][k][method])
                    if not g["fixedNoise"]:
                        self.assertEqual(m["normalized"],ref["stats"][k]["normalized"])
                        self.assertEqual(m["center"],p["stats"][k]["center"])

    @unittest.skipUnless(os.getenv("OSTF_ODD_NORMALIZED") and os.getenv("OSTF_ODD_BANDS"),
                         "requires recorded spectra and replay")
    def test_recordings(self):
        raw = Path(os.environ["OSTF_ODD_BANDS"]).read_bytes()
        data = json.loads(raw)
        result = json.loads(Path(os.environ["OSTF_ODD_NORMALIZED"]).read_bytes())["recordings"]
        self.assertEqual(result.pop("sha256"),hashlib.sha256(raw).hexdigest())
        self.assertEqual(result,replay(data,evaluate=compare,rules=METHODS))
        rows = [r for g in data["groups"].values() for c in g["excerpts"]
                for r in c["selected"] if r["relaxed"]]
        for r,out in zip(rows,result["rows"],strict=True):
            for k,orders in out["orders"].items():
                expected = []
                for i,n in enumerate(ORDERS):
                    left,main,right = [sum(w["bands"][i][key]/w["totalPower"] for w in r["oddWindows"])
                                       for key in ("left","main","right")]
                    if main>3e-12 and main>float(k)*max(left,right):
                        expected.append(n)
                self.assertEqual(orders["normalized"],expected)
        for k,changed,lost in (("1.25",19,5),("2",14,2),("4",12,2)):
            self.assertEqual(result["stats"][k]["normalized"],dict(changed=changed,gained=0,lost=lost))
            self.assertEqual(sum(r["original"]=="within25" and r["lower"]=="octaveLow"
                                 for r in result["rows"] if r["orders"][k]["normalized"]),lost)
