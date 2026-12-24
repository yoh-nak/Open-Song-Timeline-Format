# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_signed_offsets import LONG, gaps, relation, review, summarize


class SignedOffsets(unittest.TestCase):
    def test_boundary_groups(self):
        def group(*labels):
            return [dict(gapFrames=0,notes=[dict(midi=m) for m in labels])]
        self.assertEqual(relation([],60),"detached")
        self.assertEqual(relation([dict(gapFrames=1)],60),"detached")
        self.assertEqual(relation(group(60,60),60),"repeat")
        self.assertEqual(relation(group(60,62),60),"ambiguous")
        self.assertEqual(relation(group(62),60),"change")

    def test_sides_independent(self):
        def group(m):
            return [dict(gapFrames=0,notes=[dict(midi=m,deltaCents=0,frames=[0,LONG])])]
        sides = dict(before=group(60),after=group(61))
        w = dict(deltaCents=0,frames=[0,LONG])
        result = review(sides,60,[w,w])
        self.assertEqual(result["original"],["before","after"])
        self.assertEqual(result["changeOnly"],["after"])
        self.assertIsNone(review(sides,60,[])["changeOnly"])

    def test_sign_and_magnitude(self):
        def row(c):
            return dict(estimate=dict(hz=220), errorCents=c, outcome="other", spanCents=None,
                        relations=dict(before="repeat"), original=[],changeOnly=[])
        s = summarize([row(-60),row(40)])
        self.assertEqual(s["medianCents"],-10)
        self.assertEqual(s["medianAbsoluteCents"],50)
        self.assertIsNone(s["medianSpanCents"])
        self.assertIsNone(summarize([])["medianCents"])

    @unittest.skipUnless(os.getenv("OSTF_BOUNDARY_VALIDATION"),"needs earlier validation")
    def test_previous_repeat(self):
        d = json.loads(Path(os.environ["OSTF_BOUNDARY_VALIDATION"]).read_bytes())
        reviewed = []
        for clip in d["excerpts"]:
            for r in clip["rows"]:
                audit = r.get("continuousAudit") or r.get("audit")
                if audit:
                    result = review(audit["neighbors"],r["midi"],audit["windows"])
                    self.assertEqual(result["original"],audit["reviewSides"])
                    self.assertFalse(result["changeOnly"])
                    reviewed.append(result)
        self.assertEqual(len(reviewed),8)
        self.assertEqual(sum(bool(r["original"]) for r in reviewed),1)

    @unittest.skipUnless(os.getenv("OSTF_SIGNED_OFFSETS"),"needs signed report")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_SIGNED_OFFSETS"]).read_bytes())
        self.assertEqual(len({c["wavSha256"] for c in d["clips"]}),4)
        all_rows = []
        for clip in d["clips"]:
            self.assertEqual(clip["summary"],summarize(clip["rows"]))
            spans = []
            for r in clip["rows"]:
                all_rows.append(r)
                spans.append(r["processed"])
                spans.extend(w["frames"] for w in r["outer"])
                self.assertEqual(r["offsetsCents"][1],r["errorCents"])
                self.assertEqual(r["processed"][1]-r["processed"][0],3*LONG)
                if r["original"] is not None:
                    self.assertEqual(r["changeOnly"],[s for s in r["original"]
                                                     if r["relations"][s]=="change"])
            self.assertEqual(gaps(*clip["requested"],spans),clip["unprocessed"])
        self.assertEqual(d["total"],summarize(all_rows))
        self.assertEqual(d["retries"],summarize([r for r in all_rows if r["retry"]]))
