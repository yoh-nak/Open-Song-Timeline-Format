# SPDX-License-Identifier: MIT
import hashlib
import json
import math
import os
from pathlib import Path
import unittest

from onset_odd_sum import LONG, METHODS, ORDERS, RULES, compare, pool, replay


def triplet():
    return [dict(frames=[i*LONG,(i+1)*LONG],totalPower=10,
                 bands=[dict(order=o,bin=25*o,left=0,main=0,right=0) for o in ORDERS])
            for i in range(3)]


class OddSum(unittest.TestCase):
    def test_sum_before_comparison(self):
        x = triplet()
        self.assertFalse(compare(x,4)["summed"])
        x[0]["bands"][0].update(left=1,main=3)
        x[2]["bands"][0].update(right=1,main=3)
        s = compare(x,4)
        self.assertEqual(s["summed"],{1})
        self.assertFalse(s["centerAndSum"])
        x[1]["bands"][0]["main"] = 1
        self.assertEqual(compare(x,4)["centerAndSum"],{1})
        x[1]["bands"][0]["main"] = 2
        x[2]["bands"][0]["main"] = 0
        x[0]["bands"][0]["main"] = 2
        self.assertFalse(compare(x,4)["summed"])
        self.assertEqual(pool(x)["totalPower"],30)

    def test_reject_misaligned(self):
        with self.assertRaises(ValueError):
            pool(triplet()[:2])
        for key,value in (("order",3),("bin",26),("main",-1),("right",math.nan)):
            x = triplet()
            x[1]["bands"][0][key] = value
            with self.assertRaises(ValueError):
                pool(x)
        x = triplet()
        x[2]["frames"][0] -= 1
        with self.assertRaises(ValueError):
            pool(x)

    @unittest.skipUnless(os.getenv("OSTF_ODD_SUM") and os.getenv("OSTF_ODD_REPEAT"),
                         "requires synthetic reports")
    def test_matched_trials(self):
        old,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_ODD_REPEAT","OSTF_ODD_SUM")]
        self.assertEqual(new["contract"],"onset-odd-sum/1")
        self.assertIsNone(new["confidence"])
        self.assertEqual(len(new["cells"]),8)
        for c,p in zip(new["cells"],old["cells"],strict=True):
            for field in ("hz","snrDb","levelsDb"):
                self.assertEqual(c[field],p[field])
            for k,stats in c["stats"].items():
                self.assertEqual({r:stats[r] for r in RULES},p["stats"][k])
                for key in ("falseOrders","falseTriplets"):
                    self.assertLessEqual(stats["centerAndSum"][key],stats["summed"][key])
        for snr in (20,40):
            cells = [c for c in new["cells"] if c["snrDb"]==snr]
            for k,expected in {"1.25":(54,250,197),"2":(13,235,222),"4":(0,105,105)}.items():
                stats = [c["stats"][k]["summed"] for c in cells]
                self.assertEqual((sum(s["falseOrders"] for s in stats),sum(s["hits"][1] for s in stats),
                                  sum(s["newHits"][1] for s in stats)),expected)

    @unittest.skipUnless(os.getenv("OSTF_ODD_SUM") and os.getenv("OSTF_ODD_BANDS"),
                         "requires recorded spectra and pooled report")
    def test_recording_powers(self):
        raw = Path(os.environ["OSTF_ODD_BANDS"]).read_bytes()
        base = json.loads(raw)
        result = json.loads(Path(os.environ["OSTF_ODD_SUM"]).read_bytes())["recordings"]
        self.assertEqual(result.pop("sha256"),hashlib.sha256(raw).hexdigest())
        self.assertEqual(result,replay(base,evaluate=compare,rules=METHODS))
        selected = [r for g in base["groups"].values() for c in g["excerpts"]
                    for r in c["selected"] if r["relaxed"]]
        self.assertEqual(len(selected),24)
        for old,row in zip(selected,result["rows"],strict=True):
            self.assertEqual(old["center"],row["center"])
            for k,orders in row["orders"].items():
                expected = []
                for i,n in enumerate(ORDERS):
                    windows = old["oddWindows"]
                    main,left,right = [sum(w["bands"][i][side] for w in windows)
                                       for side in ("main","left","right")]
                    if (main>1e-12*sum(w["totalPower"] for w in windows)
                            and main>float(k)*left and main>float(k)*right):
                        expected.append(n)
                self.assertEqual(orders["summed"],expected)
                self.assertEqual(orders["centerAndSum"],sorted(set(expected)&set(orders["center"])))
        for k,loss in (("1.25",5),("2",3),("4",2)):
            stats = result["stats"][k]["summed"]
            self.assertEqual((stats["gained"],stats["lost"]),(0,loss))
            self.assertEqual(sum(r["original"]=="within25" and r["lower"]=="octaveLow"
                                 for r in result["rows"] if r["orders"][k]["summed"]),loss)
