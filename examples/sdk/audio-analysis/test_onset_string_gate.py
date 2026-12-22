# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_compare import END, HOP
from onset_string_gate import METHODS, STARTS, evaluate, proposals, summarize
from test_onset_instruments import match_count
from test_onset_string_ranking import peak


EXPECTED = {"balanced":[(260,272,270,268,267),(557,570,568,565,565)],
            "tail":[(229,242,235,237,232),(455,470,464,466,463)]}


class GateTests(unittest.TestCase):
    def test_skip_without_refill(self):
        peaks = [peak(9000+i*3000,0.8,10-i,0.2) for i in range(5)]
        peaks.append(peak(25000,0.99,1,0.3))
        base,top,adds = proposals(peaks,0)
        self.assertEqual(base,[])
        self.assertEqual(len(top),5)
        self.assertEqual(adds["fixed"],adds["rebound"])
        self.assertEqual(adds["height"],[])
        self.assertEqual(adds["both"],[])

    def test_edges(self):
        item = peak(12000,0.90,3,0.75)
        item["dip"]["minimum"] = 0.5
        kept = dict(frame=12000-5*HOP,stage="kept")
        close = peak(11999,1,4,0.3)
        base,top,adds = proposals([kept,item,close],0)
        self.assertEqual(base,[12000-6*HOP])
        self.assertEqual(adds["both"],[12000-HOP])
        self.assertIsNone(top[0]["confidence"])

    def test_labels_and_empty(self):
        peaks = [peak(10000,0.92,1,0.2)]
        a = evaluate({},0,[10000],peaks,[10000])
        b = evaluate({},0,[15000],peaks,[])
        for key in METHODS:
            self.assertEqual(a["methods"][key]["added"],b["methods"][key]["added"])
        self.assertEqual(summarize([a,b])["scores"][0]["methods"]["both"]["gained"],1)
        self.assertEqual(proposals([],0)[2]["both"],[])

    @unittest.skipUnless(os.getenv("OSTF_GATE_REPORT"),"run onset_string_gate.py first")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_GATE_REPORT"]).read_text())
        rows = d["recordings"]
        self.assertEqual(len(rows),24)
        self.assertEqual(d["overall"],summarize(rows))
        self.assertEqual(len({(r["take"]["id"],r["processed"][0]) for r in rows}),24)
        for r in rows:
            self.assertTrue(all(abs(r["processed"][0]-a)>=END for a in STARTS))
            m = r["methods"]
            self.assertEqual(set(m["both"]["added"]),set(m["height"]["added"]) & set(m["rebound"]["added"]))
            for method in m.values():
                self.assertEqual(method["detected"],sorted(m["none"]["detected"]+method["added"]))
                for score in method["scores"]:
                    self.assertEqual(match_count(r["reference"],method["detected"],score["toleranceFrames"]),score["tp"])
        for i,counts in enumerate(((984,1079,1045,1052,1032),(461,553,518,526,503))):
            methods = d["overall"]["scores"][i]["methods"]
            self.assertEqual(tuple(methods[k]["fp"] for k in METHODS),counts)
            self.assertEqual([methods[k]["gained"] for k in METHODS],[0,1,1,0,0])
        for group,expected in EXPECTED.items():
            g = d["groups"][group]
            self.assertEqual(g["passages"],12)
            self.assertEqual([tuple(s["methods"][k]["tp"] for k in METHODS) for s in g["scores"]],expected)
