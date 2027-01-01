# SPDX-License-Identifier: MIT
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import unittest

from onset_odd_capped import CAPS, METHODS, capped, compare, replay
from onset_odd_limits import ORDERS
from onset_odd_normalized import normalize
from onset_odd_sum import pool


def triplet(powers):
    return [dict(frames=[i*2048,(i+1)*2048],totalPower=p,
                 bands=[dict(order=o,bin=o*25,main=p/16,left=p/32,right=p/64) for o in ORDERS])
            for i,p in enumerate(powers)]


class Capped(unittest.TestCase):
    def test_limits_and_scale(self):
        x = triplet([0,0.01,1])
        saved = copy.deepcopy(x)
        self.assertEqual(capped(x,0),pool(x))
        self.assertEqual(capped(x,24),pool([normalize(s) for s in x]))
        self.assertAlmostEqual(capped(x,10)["totalPower"],1.1)
        self.assertAlmostEqual(capped(x,10)["bands"][0]["main"],1.1/16)
        self.assertEqual(capped(x,12),capped(triplet([0,0.08,8]),12))
        self.assertEqual(x,saved)
        self.assertFalse(any(compare(triplet([0,0,0]),1.25).values()))

    def test_invalid(self):
        x = triplet([1,0.5,0.1])
        for db in (-1,math.inf,math.nan):
            with self.assertRaises(ValueError):
                capped(x,db)
            with self.assertRaises(ValueError):
                normalize(x[0],minimum_power=db)
        with self.assertRaises(ValueError):
            capped(x[:2],6)
        x[2]["bands"][0]["main"] = 0.2
        with self.assertRaises(ValueError):
            capped(x,6)

    @unittest.skipUnless(os.getenv("OSTF_ODD_CAPPED") and os.getenv("OSTF_ODD_NORMALIZED"),
                         "requires both synthetic reports")
    def test_paired_profiles(self):
        ref,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_ODD_NORMALIZED","OSTF_ODD_CAPPED")]
        self.assertEqual(new["contract"],"onset-odd-capped/1")
        self.assertEqual(new["capsDb"],[6,12,18])
        self.assertIsNone(new["confidence"])
        self.assertEqual(len(new["groups"]),5)
        for g,p in zip(new["groups"],ref["groups"],strict=True):
            for key in ("profile","gainDb","fixedNoise"):
                self.assertEqual(g[key],p[key])
            self.assertEqual(len(g["cells"]),8)
            for a,b in zip(g["cells"],p["cells"],strict=True):
                for key in ("hz","snrDb","levelsDb"):
                    self.assertEqual(a[key],b[key])
                for ratio,modes in a["stats"].items():
                    self.assertEqual(set(modes),set(METHODS))
                    for mode,values in b["stats"][ratio].items():
                        self.assertEqual(modes[mode],values)
                    for db in CAPS:
                        m = modes[f"cap{db}"]
                        if g["profile"]=="flat":
                            self.assertEqual(m,modes["normalized"])
                        self.assertTrue(0<=m["falseTriplets"]<=m["falseOrders"]<=64)
                        for hits,new_hits in zip(m["hits"],m["newHits"],strict=True):
                            self.assertTrue(0<=new_hits<=hits<=64)

    @unittest.skipUnless(os.getenv("OSTF_ODD_CAPPED") and os.getenv("OSTF_ODD_BANDS"),
                         "requires measured spectra and replay")
    def test_recordings(self):
        raw = Path(os.environ["OSTF_ODD_BANDS"]).read_bytes()
        source = json.loads(raw)
        r = json.loads(Path(os.environ["OSTF_ODD_CAPPED"]).read_bytes())["recordings"]
        self.assertEqual(r.pop("sha256"),hashlib.sha256(raw).hexdigest())
        self.assertEqual(r,replay(source,evaluate=compare,rules=METHODS))
        rows = [row for group in source["groups"].values() for c in group["excerpts"]
                for row in c["selected"] if row["relaxed"]]
        self.assertEqual(len(rows),24)
        for row,obs in zip(rows,r["rows"],strict=True):
            windows = row["oddWindows"]
            peak = max(w["totalPower"] for w in windows)
            for db in CAPS:
                weights = [min(peak/w["totalPower"],10**(db/10)) for w in windows]
                total = sum(w["totalPower"]*v for w,v in zip(windows,weights))
                for ratio,orders in obs["orders"].items():
                    expected = []
                    for i,n in enumerate(ORDERS):
                        left,main,right = [sum(w["bands"][i][key]*v for w,v in zip(windows,weights))
                                           for key in ("left","main","right")]
                        if main>max(total*1e-12,float(ratio)*max(left,right)):
                            expected.append(n)
                    self.assertEqual(orders[f"cap{db}"],expected)
        for k,losses in (("1.25",[5,5,5]),("2",[3,2,2]),("4",[2,2,2])):
            for db,lost in zip(CAPS,losses):
                m = r["stats"][k][f"cap{db}"]
                self.assertEqual((m["gained"],m["lost"]),(0,lost))
                self.assertEqual(sum(row["original"]=="within25" and row["lower"]=="octaveLow"
                                     for row in rows_from_report(r,k,db)),lost)


def rows_from_report(report,ratio,db):
    return (row for row in report["rows"] if row["orders"][ratio][f"cap{db}"])
