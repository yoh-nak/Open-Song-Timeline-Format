# SPDX-License-Identifier: MIT
import cmath
import json
import math
import os
from pathlib import Path
import unittest

from onset_balanced import manifest
from onset_odd_bands import LONG, RATE, read_take, spectrum, summarize, votes


class OddBands(unittest.TestCase):
    def test_bin_centers(self):
        hz = 25*RATE/LONG
        for orders in ((), (2,4), (1,), (3,7), (1,3,5,7)):
            x = [sum(0.2*math.cos(math.tau*i*hz*n/RATE) for n in orders) for i in range(LONG)]
            obs = spectrum(x,10,hz)
            self.assertEqual(obs["frames"],[10,2058])
            self.assertEqual([b["order"] for b in obs["bands"] if b["present"]],
                             [n for n in orders if n%2])
            for b in obs["bands"]:
                self.assertAlmostEqual(b["main"],0.02 if b["order"] in orders else 0,places=12)

    def test_missing_and_invalid(self):
        x = [0.0]*LONG
        for samples,start,hz in [(x[:-1],0,440),(x,-1,440),([math.nan]*LONG,0,440),
                                 (x,0,329),(x,0,701)]:
            with self.assertRaises(ValueError):
                spectrum(samples,start,hz)
        with self.assertRaises(ValueError):
            votes([],True)
        self.assertEqual(summarize([])["windows"],0)

    def test_repeat_same_order(self):
        def window(*orders):
            return dict(bands=[dict(order=n,present=True) for n in orders])
        windows = [window(3),window(1,7),window(7)]
        self.assertFalse(any(votes(windows,False).values()))
        self.assertEqual(votes(windows,True),dict(relaxed=True,centerOne=True,centerTwo=True,
                                                repeatOne=True,repeatTwo=False))
        windows[0] = window(1)
        self.assertTrue(votes(windows,True)["repeatTwo"])

    @unittest.skipUnless(os.getenv("OSTF_ODD_BANDS") and os.getenv("OSTF_WIDE_CONTEXT"),
                         "requires both reports")
    def test_pairing(self):
        base,report = [json.loads(Path(os.environ[k]).read_bytes())
                       for k in ("OSTF_WIDE_CONTEXT","OSTF_ODD_BANDS")]
        self.assertEqual(report["contextContract"],base["contract"])
        self.assertEqual(report["contract"],"onset-odd-bands/1")
        self.assertIsNone(report["confidence"])
        rows = []
        for name,group in report["groups"].items():
            for c,p in zip(group["excerpts"],base["groups"][name]["excerpts"],strict=True):
                for k in p.keys()-{"selected"}:
                    self.assertEqual(c[k],p[k])
                for r,old in zip(c["selected"],p["selected"],strict=True):
                    rows.append(r)
                    for key in old:
                        self.assertEqual(r[key],old[key])
                    a,b = r["center"]
                    self.assertEqual([s["frames"] for s in r["oddWindows"]],[[a-LONG,a],[a,b],[b,b+LONG]])
                    self.assertEqual(r["oddChooseLow"],votes(r["oddWindows"],r["relaxed"]))
        s = report["overall"]
        self.assertEqual(s,summarize(rows))
        self.assertEqual((s["total"],s["windows"],s["matches"]),(36,108,7))
        self.assertEqual(s["modes"]["relaxed"],base["overall"]["modes"]["center"])
        for key in ("centerOne","repeatOne"):
            m = s["modes"][key]
            self.assertEqual((m["changed"],m["gained"],m["lost"]),(12,0,2))
        for key in ("centerTwo","repeatTwo"):
            self.assertEqual(s["modes"][key]["changed"],0)
        target, = [r for r in rows if r["original"]["outcome"]=="octaveHigh"]
        self.assertEqual(target["center"][0],6216669)
        self.assertFalse(any(b["present"] for w in target["oddWindows"] for b in w["bands"]))

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET") and os.getenv("OSTF_ODD_BANDS"),
                         "requires recordings and report")
    def test_direct_dft(self):
        takes = {t["id"]:t for name in ("musicnet","strings","transients","balanced")
                 for t in manifest(name+".json")}
        report = json.loads(Path(os.environ["OSTF_ODD_BANDS"]).read_bytes())
        count = 0
        roots = [cmath.exp(-2j*math.pi*i/2048) for i in range(2048)]
        for group in report["groups"].values():
            for c in group["excerpts"]:
                if not c["selected"]:
                    continue
                start = c["requested"][0]
                pcm,_ = read_take(Path(os.environ["OSTF_GROWTH_MUSICNET"]),takes[c["id"]],start=start)
                for r in c["selected"]:
                    for w in r["oddWindows"]:
                        a,b = w["frames"]
                        x = [v*math.sin(math.pi*i/2048)**2 for i,v in enumerate(pcm[a-start:b-start])]
                        for band in w["bands"]:
                            k = round(band["order"]*r["candidate"]["hz"]*2048/44100)
                            self.assertEqual(band["bin"],k)
                            for key,d in (("left",-4),("main",0),("right",4)):
                                power = 0
                                for j in range(k+d-1,k+d+2):
                                    z = sum(v*roots[i*j%2048] for i,v in enumerate(x))
                                    power += abs(z)**2
                                ref = power*2/(2048**2*0.375)
                                self.assertTrue(math.isclose(band[key],ref,rel_tol=1e-8,abs_tol=1e-20))
                            self.assertEqual(band["present"],band["main"]>max(
                                4*band["left"],4*band["right"],1e-12*w["totalPower"]))
                            count += 1
        self.assertEqual(count,432)
