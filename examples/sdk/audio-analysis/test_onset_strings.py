# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_compare import END, FIRST, HOP, LAST
from onset_instruments import advance
from onset_strings import STARTS, PREVIOUS, changes
from onset_timing import timing
from test_onset_instruments import match_count


EXPECTED = {"Solo Violin":[(229,255,2,1),(484,522,0,0)],
            "Solo Cello":[(203,258,0,0),(500,530,0,0)]}


def example(refs, detections):
    row = dict(processed=[0,END],scored=[FIRST,LAST],reference=refs,repeats=refs,
               methods={"guarded":timing(refs,detections,0)})
    advance(row)
    return row


class StringTests(unittest.TestCase):
    def test_windows(self):
        self.assertEqual(len(STARTS),5)
        for i,start in enumerate(STARTS):
            for prior in (0,*PREVIOUS,*STARTS[:i]):
                self.assertGreaterEqual(abs(start-prior),END)

    def test_left_boundary(self):
        row = example([FIRST,FIRST+1000],[FIRST,FIRST+1000])
        self.assertEqual(row["advanceHeld"],[FIRST])
        items = changes(row,0)["starts"]
        self.assertEqual([i["shiftedOriginalErrorFrames"] for i in items],[0,-HOP])

    def test_tolerance_and_competition(self):
        row = example([10000,10500,20000],[10400,19200])
        gained,competing,early = changes(row,0)["starts"]
        self.assertEqual(gained["originalOfMatch"],10400)
        self.assertEqual(competing["lossReason"],"competing-start")
        self.assertEqual(competing["newReference"],10000)
        self.assertEqual(early["lossReason"],"outside-tolerance")
        self.assertEqual(early["shiftedOriginalErrorFrames"],-1241)
        self.assertIsNone(early["matchedAfterErrorFrames"])

    @unittest.skipUnless(os.getenv("OSTF_STRING_REPORT"),"run onset_strings.py first")
    def test_report(self):
        report = json.loads(Path(os.environ["OSTF_STRING_REPORT"]).read_text())
        self.assertEqual(report["contract"],"onset-strings/1")
        rows = report["recordings"]
        self.assertEqual(len(rows),20)
        self.assertEqual({(r["take"]["id"],r["processed"][0]) for r in rows},
                         {(key,f) for key in ("2191","2659","2298","2217") for f in STARTS})
        for row in rows:
            left = row["scored"][0]
            old,new = (row["methods"][k] for k in ("guarded","advance"))
            self.assertEqual([f-HOP if f-HOP>=left else f for f in old["detected"]],new["detected"])
            for i,entry in enumerate(row["shiftAudit"]):
                for result in (old,new):
                    score = result["scores"][i]
                    self.assertEqual(match_count(row["reference"],result["detected"],
                                                 score["toleranceFrames"]),score["tp"])
                prev,post = (set(r["scores"][i]["repeatMatches"]) for r in (old,new))
                for state,expected in (("gained",post-prev),("lost",prev-post)):
                    self.assertEqual({e["reference"] for e in entry["starts"]
                                      if e["repeated"] and e["status"]==state},expected)
        losses = [(r["take"]["id"],e["reference"],e["originalErrorFrames"],
                   e["shiftedOriginalErrorFrames"]) for r in rows
                  for e in r["shiftAudit"][0]["starts"] if e["repeated"] and e["status"]=="lost"]
        self.assertEqual(losses,[("2659",2549214,-604,-1045)])
        self.assertEqual(report["overall"]["fixed50"]["advance"]["worsened"],351)
        for name,expected in EXPECTED.items():
            scores = report["instruments"][name]["combined"]["scores"]
            self.assertEqual([(s["guarded"]["tp"],s["advance"]["tp"],
                               s["advance"]["gained"],s["advance"]["lost"]) for s in scores],expected)
