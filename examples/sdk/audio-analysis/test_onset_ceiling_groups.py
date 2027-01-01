# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_boundary_validation import gaps
from onset_ceiling_groups import breakdown, classify
from onset_double_period import alternative, lower_minimum


class CeilingGroups(unittest.TestCase):
    def test_partition(self):
        p = dict(hz=440)
        self.assertEqual(classify(None,None),"missing")
        self.assertEqual(classify(None,p),"wideOnly")
        self.assertEqual(classify(dict(p),p),"agreed")
        self.assertEqual(classify(p,dict(hz=880)),"different")
        with self.assertRaises(ValueError):
            classify(p,None)
        self.assertTrue(all(s["total"]==0 for s in breakdown([]).values()))

    def test_legacy_gate(self):
        hit = dict(hz=880,lagFrames=44100/880)
        x = [math.sin(math.tau*440*i/44100) for i in range(2048)]
        for narrow in (None,dict(hz=440)):
            self.assertIsNone(alternative(x,{"700":narrow,"1400":hit}))
        self.assertAlmostEqual(lower_minimum(x,hit)["estimate"]["hz"],440,delta=0.1)
        self.assertIsNone(lower_minimum([0.0]*2048,hit))

    @unittest.skipUnless(all(os.getenv(k) for k in ("OSTF_CEILING_GROUPS","OSTF_PERIOD_TRANSFER",
                                                   "OSTF_DOUBLE_PERIOD")), "requires paired reports")
    def test_all_centers(self):
        report,first,second = [json.loads(Path(os.environ[k]).read_bytes()) for k in
                               ("OSTF_CEILING_GROUPS","OSTF_PERIOD_TRANSFER","OSTF_DOUBLE_PERIOD")]
        self.assertEqual(report["contract"],"onset-ceiling-groups/1")
        self.assertIsNone(report["confidence"])
        previous = first["excerpts"]+[c for g in second["groups"].values() for c in g["excerpts"]]
        old = {(c["wavSha256"],*c["requested"]):c for c in previous}
        self.assertEqual(len(old),42)
        rows = []
        for g in report["groups"].values():
            for c in g["excerpts"]:
                prev = old.pop((c["wavSha256"],*c["requested"]))
                self.assertEqual(c["csvSha256"],prev["csvSha256"])
                self.assertEqual(c["unprocessed"],gaps(*c["requested"],[r["processed"] for r in c["rows"]]))
                for r,p in zip(c["rows"],prev["rows"],strict=True):
                    rows.append(r)
                    for k in ("processed","midi","expectedHz","narrow","wide"):
                        self.assertEqual(r[k],p[k])
                    self.assertEqual(r["results"]["1400"],p["results"]["1400"])
                    self.assertEqual(r["group"],classify(r["narrow"],r["wide"]))
                    if r["group"]=="agreed":
                        alt = r["alternative"]
                        self.assertEqual(bool(alt),bool(p["alternative"]))
                        if alt:
                            self.assertEqual(alt["estimate"],p["alternative"]["estimate"])
                            for mode,use in p["alternative"]["choose"].items():
                                self.assertEqual(alt["choose"][mode],use)
        self.assertFalse(old)
        self.assertEqual(report["overall"],breakdown(rows))
        expected = {"agreed":970,"different":271,"wideOnly":36,"missing":453}
        for name,count in expected.items():
            subset = [r for r in rows if r["group"]==name]
            self.assertEqual(len(subset),count)
            for mode,limit in [("available",0.1),("relaxed",0.2),("anyMinimum",math.inf)]:
                changed = gained = lost = 0
                for r in subset:
                    alt = r["alternative"]
                    if alt and alt["estimate"]["difference"] < limit:
                        def match(p):
                            return abs(1200*math.log2(p["hz"]/440)-100*(r["midi"]-69))<=25
                        changed += 1
                        gained += match(alt["estimate"]) and not match(r["wide"])
                        lost += match(r["wide"]) and not match(alt["estimate"])
                m = report["overall"][name]["modes"][mode]
                self.assertEqual((changed,gained,lost),(m["changed"],m["gained"],m["lost"]))

        high = [r for r in rows if r["results"]["1400"]["outcome"]=="octaveHigh"]
        self.assertEqual(sorted(r["processed"][0] for r in high),[760798,1341918,6216669,6223070])
        self.assertTrue(all(r["results"]["relaxed"]["outcome"]=="within25" for r in high))
        wide = report["overall"]["wideOnly"]["modes"]["relaxed"]
        self.assertEqual((wide["changed"],wide["gained"],wide["lost"]),(24,1,7))

    @unittest.skipUnless(os.getenv("OSTF_CEILING_GROUPS") and os.getenv("OSTF_GROWTH_MUSICNET"),
                         "requires recordings and audit")
    def test_expanded_search(self):
        from onset_balanced import manifest
        from onset_compare import read_take
        from onset_tone_controls import period_minima
        takes = {t["id"]:t for name in ("musicnet","strings","transients","balanced")
                 for t in manifest(name+".json")}
        data = json.loads(Path(os.environ["OSTF_CEILING_GROUPS"]).read_bytes())
        count = 0
        for group in data["groups"].values():
            for c in group["excerpts"]:
                start = c["requested"][0]
                for r in c["rows"]:
                    if r["results"]["1400"]["outcome"]!="octaveHigh":
                        continue
                    x,_ = read_take(Path(os.environ["OSTF_GROWTH_MUSICNET"]),takes[c["id"]],start=start)
                    a,b = r["processed"]
                    target = r["wide"]["hz"]/2
                    nearest = min(period_minima(x[a-start:b-start]),key=lambda p:abs(math.log(p["hz"]/target)))
                    self.assertEqual(nearest,r["alternative"]["estimate"])
                    self.assertTrue(target*2**(-50/1200)<=nearest["hz"]<=target*2**(50/1200))
                    count += 1
        self.assertEqual(count,4)
