# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_string_boundary import HALF, HOP, RATE, measure, summarize


class BoundaryTests(unittest.TestCase):
    def test_ranges_and_missing_context(self):
        origin = 99999
        n = HALF+4*HOP
        f = origin+n
        data = [0.0]*(2*n)
        m = measure(data,f,origin)
        self.assertEqual(m["cross"]["windows"][1]["used"][1],f+142)
        self.assertEqual(m["masked"]["windows"][1]["used"][1],f)
        self.assertEqual(m["split"]["windows"][2]["window"],[f,f+2*HALF])
        for mode in m.values():
            self.assertFalse(mode["complete"])
        self.assertIsNone(summarize([dict(methods=m)])["split"]["medianAbsCents"])
        for shift in (-1,1):
            with self.assertRaises(ValueError):
                measure(data,f+shift,origin)

    def test_isolation(self):
        tone = [math.sin(2*math.pi*440*i/RATE) for i in range(3000)]
        quiet = [0.0]*3000
        full = measure(tone+tone,3000,0)
        for signal,i in ((tone+quiet,1),(quiet+tone,2)):
            m = measure(signal,3000,0)
            for key in ("masked","split"):
                self.assertEqual(m[key]["windows"][i],full[key]["windows"][i])
                self.assertIsNone(m[key]["windows"][3-i]["peak"])
            self.assertNotEqual(m["cross"]["windows"][i],full["cross"]["windows"][i])

    @unittest.skipUnless(os.getenv("OSTF_BOUNDARY_REPORT"),"run onset_string_boundary.py first")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_BOUNDARY_REPORT"]).read_text())
        items = [c for row in d["recordings"] for c in row["candidates"]]
        self.assertEqual(len(items),77)
        self.assertEqual(summarize(items),d["overall"])
        for mode in ("cross","masked","split"):
            s = d["overall"][mode]
            self.assertEqual(s["complete"],dict(count=58,gained=0,lost=0))
            lost = 4 if mode=="split" else 0
            self.assertEqual(s["common"],dict(count=39-lost,gained=0,lost=lost))
        for reason,loss in (("matched",2),("inside-note",2),("within-50ms",0)):
            self.assertEqual(d["byReason"][reason]["split"]["common"]["lost"],loss)
        for mode,n,outliers in (("masked",131,0),("split",130,7)):
            s = d["overall"][mode]
            self.assertEqual((s["pairedInnerWindows"],s["over50Cents"]),(n,outliers))
