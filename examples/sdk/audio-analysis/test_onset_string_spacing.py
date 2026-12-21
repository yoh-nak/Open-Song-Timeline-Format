# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_compare import HOP
from onset_string_spacing import DISTANCES, evaluate, select, summarize
from test_onset_instruments import match_count
from test_onset_string_ranking import peak


class SpacingTests(unittest.TestCase):
    def test_inclusive_edges(self):
        base = 20000
        events = [dict(frame=base,stage="kept")]
        for i,d in enumerate((5*HOP-1,5*HOP,9*HOP-1,9*HOP)):
            events.append(peak(base+d,0.8,10-i,0.5))
            events.append(peak(base-d,0.8,10-i,0.5))
        kept,pools = select(events,0)
        self.assertEqual(kept,[base-HOP])
        self.assertEqual([len(pool) for pool in pools],[8,6,2])
        self.assertTrue(all(e["distanceFrames"] == 9*HOP for e in pools[-1]))

    def test_short_pool(self):
        events = [dict(frame=12000,stage="kept"),peak(13000,0.6,20,0.1),peak(19000,0.7,10,0.2)]
        row = evaluate({},0,[12000],events,[])
        for t in row["trials"]:
            self.assertEqual(t["count"],1)
            self.assertEqual([m["added"][0]["frame"] for m in t["methods"]],[13000,19000,19000])
        self.assertEqual(summarize([row])[-1]["shortPassages"],1)

    def test_no_retained(self):
        peaks = [peak(10000,0.5,10,0.3),peak(12000,0.8,15,0.5)]
        a = evaluate({},0,[10000],peaks,[10000])
        b = evaluate({},0,[12000],peaks,[])
        for x,y in zip(a["trials"][-1]["methods"],b["trials"][-1]["methods"]):
            self.assertEqual(x["added"],y["added"])
            self.assertEqual(len(x["added"]),2)
            self.assertIsNone(x["added"][0]["distanceFrames"])

    @unittest.skipUnless(os.getenv("OSTF_SPACING_REPORT"),"run onset_string_spacing.py first")
    def test_report(self):
        report = json.loads(Path(os.environ["OSTF_SPACING_REPORT"]).read_text())
        rows = report["recordings"]
        self.assertEqual(len(rows),20)
        self.assertEqual(summarize(rows),report["overall"])
        for r in rows:
            base = set(r["baseline"]["detected"])
            for trial in r["trials"]:
                for gap,m in zip(DISTANCES,trial["methods"]):
                    self.assertEqual(m["gapFrames"],gap)
                    self.assertEqual(len(m["detected"]),len(base)+trial["budget"])
                    self.assertTrue(base.issubset(m["detected"]))
                    for e in m["added"]:
                        self.assertTrue(all(abs(e["position"]-b)>=gap for b in base))
                    for s in m["scores"]:
                        self.assertEqual(match_count(r["reference"],m["detected"],s["toleranceFrames"]),s["tp"])
        a,b = report["overall"][-1]["scores"]
        self.assertEqual([m["fp"] for m in a["methods"]],[893,893,895])
        self.assertEqual([m["fp"] for m in b["methods"]],[355,350,336])
        self.assertEqual([m["repeatsMatched"] for m in a["methods"]],[7,8,7])
