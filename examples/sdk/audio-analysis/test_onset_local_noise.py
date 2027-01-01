# SPDX-License-Identifier: MIT
import cmath
import json
import math
import os
from pathlib import Path
from statistics import median
import unittest

from onset_local_noise import (COLORS, LONG, ORDERS, RATE, error_db, estimate, inspect,
                               metrics, rms, sources, windows)


class LocalNoise(unittest.TestCase):
    def test_silence_and_bounds(self):
        silent = estimate([0.0]*LONG,10,500)
        self.assertEqual(silent["frames"],[10,2058])
        self.assertEqual(silent["pooledPower"],0)
        self.assertIsNone(error_db(0,1))
        self.assertIsNone(error_db(1,0))
        self.assertIsNone(metrics([])["local"]["p90AbsDb"])
        for x,hz in (([math.nan]*LONG,500),([0.0]*(LONG-1),500),([0.0]*LONG,710)):
            with self.assertRaises(ValueError):
                estimate(x,0,hz)
        with self.assertRaises(ValueError):
            list(sources(500,20,0,"unknown"))

    def test_noise_pair(self):
        for snr in (40,20):
            white = list(sources(582.18,snr,7,"white"))
            shaped = list(sources(582.18,snr,7,"difference"))
            for (t,n),(u,m),x in zip(white,shaped,windows(582.18,snr,7),strict=True):
                self.assertEqual(t,u)
                self.assertLess(max(abs(a+b-c) for a,b,c in zip(t,n,x)),1e-14)
                self.assertAlmostEqual(20*math.log10(rms(t)/rms(n)),snr)
                self.assertAlmostEqual(rms(n),rms(m))
                self.assertAlmostEqual(sum(m),0,places=10)
                self.assertNotEqual(n,m)

    def test_direct_dft(self):
        hz = 582.18
        for color in COLORS:
            data = list(sources(hz,40,3,color))
            trace = inspect(hz,data,(-24,-12,0),True)
            for i,((t,n),obs) in enumerate(zip(data,trace,strict=True)):
                mixture = [10**((i-2)*12/20)*a+b for a,b in zip(t,n)]
                def power(x,k):
                    total = 0
                    for j in range(k-1,k+2):
                        z = sum(v*math.sin(math.pi*p/LONG)**2*cmath.exp(-2j*math.pi*j*p/LONG)
                                for p,v in enumerate(x))
                        total += abs(z)**2
                    return total*2/(LONG*LONG*0.375)
                sides = []
                for order,b in zip(ORDERS,obs["local"],strict=True):
                    k = round(order*hz*LONG/RATE)
                    self.assertEqual(k,b["bin"])
                    a,c = power(mixture,k-4),power(mixture,k+4)
                    sides.extend((a,c))
                    for value,ref in [(b["power"],(a+c)/2),(b["referencePower"],power(n,k))]:
                        self.assertTrue(math.isclose(value,ref,rel_tol=1e-7,abs_tol=1e-21))
                self.assertTrue(math.isclose(sum(sides)/8,obs["pooledPower"],rel_tol=1e-7))

    @unittest.skipUnless(os.getenv("OSTF_LOCAL_NOISE"),"requires the generated grid")
    def test_grid(self):
        d = json.loads(Path(os.environ["OSTF_LOCAL_NOISE"]).read_bytes())
        self.assertEqual(d["contract"],"onset-local-noise/1")
        self.assertIsNone(d["confidence"])
        self.assertEqual(len(d["groups"]),20)
        self.assertEqual(len({(g["profile"],g["fixedNoise"],g["snrDb"],g["color"])
                              for g in d["groups"]}),20)
        for g in d["groups"]:
            self.assertEqual(len(g["trials"]),64)
            for method in ("local","pooled"):
                errors,spans = [],[]
                for t in g["trials"]:
                    by_order = [[] for _ in ORDERS]
                    for i,w in enumerate(t["windows"]):
                        self.assertEqual(w["frames"],[i*LONG,(i+1)*LONG])
                        for seq,b in zip(by_order,w["local"],strict=True):
                            value = b["power"] if method=="local" else w["pooledPower"]
                            seq.append(10*math.log10(value/b["referencePower"]))
                    for seq in by_order:
                        errors.extend(seq)
                        spans.append(max(seq)-min(seq))
                m = g["metrics"][method]
                self.assertEqual((m["count"],m["spanCount"]),(768,256))
                self.assertAlmostEqual(median(map(abs,errors)),m["medianAbsDb"])
                self.assertAlmostEqual(sorted(map(abs,errors))[691],m["p90AbsDb"])
                self.assertAlmostEqual(median(spans),m["medianErrorSpanDb"])
                for i,n in enumerate(ORDERS):
                    observed = [w["local"][i][method+"ErrorDb"] for t in g["trials"] for w in t["windows"]]
                    self.assertAlmostEqual(m["signedByOrderDb"][str(n)],median(observed))
        white,tilted = [next(g for g in d["groups"] if g["profile"]=="flat" and
                              g["color"]==color and g["snrDb"]==40) for color in COLORS]
        self.assertLess(white["metrics"]["pooled"]["medianAbsDb"],white["metrics"]["local"]["medianAbsDb"])
        self.assertGreater(tilted["metrics"]["pooled"]["signedByOrderDb"]["1"],13)
        self.assertLess(abs(tilted["metrics"]["local"]["signedByOrderDb"]["1"]),1)
