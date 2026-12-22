# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_string_audit import HOP, audit, context, summarize


def comparison(original, extra, old, new):
    def method(frames, added, pairs):
        score = dict(pairs=pairs, fp=len(frames)-len(pairs), toleranceFrames=2*HOP)
        return dict(detected=frames, added=added, scores=[score])
    return dict(methods=dict(none=method(original, [], old),
                             fixed=method(original+extra, extra, new)))


class AuditTests(unittest.TestCase):
    def test_nearest_and_boundaries(self):
        c = context(100, [110,90], [(80,100,60),(100,120,62)], {})
        self.assertEqual((c["nearestStart"],c["errorFrames"]), (90,10))
        self.assertEqual(c["activeNotes"], [(100,120,62)])
        self.assertIsNone(context(100, [], [], {})["errorFrames"])

    def test_reasons(self):
        frames = [2*HOP,5*HOP,5*HOP+1,6*HOP]
        row = comparison([0], frames, [(0,0)], [(0,0)])
        contexts = {f:context(f,[0],[(1,6*HOP,60)],dict(state="steady")) for f in frames}
        result = audit(row,"fixed",0,contexts)
        self.assertEqual([e["reason"] for e in result["entries"]],
                         ["competing-start","within-50ms","inside-note","outside-note"])
        row["methods"]["fixed"]["detected"].remove(0)
        with self.assertRaises(ValueError):
            audit(row,"fixed",0,contexts)

    def test_reassignment(self):
        row = comparison([10,20,30],[40],[(11,10),(21,20)],[(11,20),(21,30),(41,40)])
        contexts = {f:context(f,[11,21,41],[],dict(state="steady")) for f in (10,20,30,40)}
        result = audit(row,"fixed",0,contexts)
        self.assertEqual(result["netFp"],0)
        self.assertEqual([e["origin"] for e in result["entries"]],
                         ["displaced","reassigned","recovered","added"])
        row["methods"]["fixed"]["scores"][0]["fp"] += 1
        with self.assertRaises(ValueError):
            audit(row,"fixed",0,contexts)

    @unittest.skipUnless(os.getenv("OSTF_AUDIT_REPORT"),"run onset_string_audit.py first")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_AUDIT_REPORT"]).read_text())
        rows = d["recordings"]
        self.assertEqual(len(rows),24)
        self.assertEqual(d["overall"],summarize(rows))
        for group in ("balanced","tail"):
            self.assertEqual(d["groups"][group],summarize([r for r in rows if r["group"]==group]))
        for score, expected in zip(d["overall"],[(95,61,68,48),(92,57,65,42)]):
            methods = score["methods"]
            self.assertEqual(tuple(methods[k]["netFp"] for k in ("fixed","height","rebound","both")),expected)
            for m in methods.values():
                o = m["origins"]
                self.assertEqual(m["netFp"],sum(m["reasons"].values())+o.get("displaced",0)-o.get("recovered",0))
        a,b = [s["methods"]["height"] for s in d["overall"]]
        self.assertEqual(a["reasons"],{"inside-note":44,"within-50ms":17})
        self.assertEqual(b["reasons"],{"inside-note":44,"competing-start":8})
        self.assertEqual(b["origins"],{"added":77,"displaced":5})
