# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest
from unittest.mock import patch

from onset_boundary_validation import END, LONG, STARTS, check, classify, continuous, gaps, summarize
from onset_period_harmonics import boundary_flags


class BoundaryValidation(unittest.TestCase):
    def test_classification(self):
        for flags in (["before"], ["after"], ["before","after"]):
            self.assertEqual(classify("within25", flags), "falseFlag")
            for miss in ("other","octaveLow","octaveHigh"):
                self.assertEqual(classify(miss, flags), "flaggedMiss")
        self.assertEqual(classify("within25", []), "clearMatch")
        self.assertEqual(classify("other", []), "missedError")
        self.assertEqual(classify("other", None), "unavailable")
        with self.assertRaises(ValueError):
            classify("missing", [])

    def test_union(self):
        self.assertEqual(gaps(0,12,[(4,7),(1,5),(4,5),(9,12)]), [[0,1],[7,9]])
        self.assertEqual(gaps(0,12,[]), [[0,12]])
        with self.assertRaises(ValueError):
            gaps(0,12,[(10,13)])

    def test_overlap_rejected_before_read(self):
        for start in (END,2*END,3*END-1,6*END,7*END):
            with self.assertRaises(ValueError):
                check(None,None,start)

    def test_outer_window_absent(self):
        a = STARTS[0]
        result = dict(default=dict(estimate=None), combined=dict(estimate=dict(hz=220), outcome="other"))
        row = dict(center=[a+LONG,a+2*LONG],processed=[a,a+3*LONG],results=result)
        with patch("onset_boundary_validation.excerpt", return_value=dict(rows=[row])), \
                patch("onset_boundary_validation.read_notes", return_value=[(a,a+3*LONG,57)]):
            clip = check(None,None,a)
        self.assertEqual(summarize([clip])["unavailable"],1)
        self.assertEqual(clip["unprocessed"],[[a+3*LONG,a+END]])

    def test_selection_edges_and_identity(self):
        take = dict(id="test",wavSha256="pcm",csvSha256="notes")
        clips = [dict(take, requested=[s,s+END], unprocessed=[[s,s+END]],rows=[]) for s in STARTS]
        a = STARTS[0]
        clips[0]["rows"].append(dict(center=[a+LONG,a+2*LONG],classification="unavailable"))
        with patch("onset_boundary_validation.read_notes",return_value=[(a,a+3*LONG,57)]):
            result = continuous(None,take,clips)
        self.assertEqual(result["unprocessed"],[[a,a+3*END]])
        self.assertNotIn("continuousClass",clips[0]["rows"][0])
        clips[1]["csvSha256"] = "different"
        with self.assertRaises(ValueError):
            continuous(None,take,clips)

    @unittest.skipUnless(os.getenv("OSTF_BOUNDARY_VALIDATION") and os.getenv("OSTF_PERIOD_CONTEXT"),
                         "needs frozen and new reports")
    def test_report(self):
        old, new = [json.loads(Path(os.environ[k]).read_bytes())
                    for k in ("OSTF_PERIOD_CONTEXT","OSTF_BOUNDARY_VALIDATION")]
        previous = [c for s in old["splits"].values() for c in s["excerpts"]]
        clips = new["excerpts"]
        self.assertEqual(len(clips),12)
        self.assertEqual(len({(c["id"],c["requested"][0]) for c in clips}),12)
        self.assertEqual(new["totals"],summarize(clips))
        self.assertEqual(new["continuousTotals"],summarize(clips,joined=True))
        self.assertEqual(new["totals"]["unavailable"],1)
        self.assertEqual(new["continuousTotals"],dict(centers=571,missingDefault=343,
                         additions=8,flaggedMiss=0,missedError=2,falseFlag=1,clearMatch=5,unavailable=0))
        for selection in new["selections"]:
            spans = []
            for c in clips:
                if selection["id"] != c["id"]:
                    continue
                for r in c["rows"]:
                    spans.append(r["processed"])
                    for key in ("audit","continuousAudit"):
                        if key in r:
                            spans.extend(w["frames"] for w in r[key]["windows"])
                    if "continuousAudit" in r:
                        self.assertEqual(r["classification"],"unavailable")
                        self.assertEqual(r["continuousAudit"]["center"],r["center"][0])
                        self.assertEqual(r["continuousAudit"]["estimatedHz"],
                                         r["results"]["combined"]["estimate"]["hz"])
            self.assertEqual(selection["unprocessed"],gaps(*selection["requested"],spans))
        for clip in clips:
            start,end = clip["requested"]
            self.assertIn(start,STARTS)
            self.assertEqual(end-start,END)
            prior = [p for p in previous if p["id"]==clip["id"]]
            self.assertEqual(len(prior),4)
            for p in prior:
                for k in ("wavSha256","csvSha256"):
                    self.assertEqual(clip[k],p[k])
                a,b = p["requested"]
                self.assertTrue(end<=a or start>=b)
            spans = []
            for r in clip["rows"]:
                spans.append(r["processed"])
                d = r["results"]
                self.assertEqual("classification" in r, d["default"]["estimate"] is None
                                 and d["combined"]["estimate"] is not None)
                if "audit" in r:
                    audit = r["audit"]
                    flags = boundary_flags(audit["neighbors"],audit["windows"])
                    self.assertEqual(flags,audit["reviewSides"])
                    self.assertEqual(classify(d["combined"]["outcome"],flags),r["classification"])
                    self.assertEqual(audit["score"]["errorCents"],d["combined"]["errorCents"])
                    spans.extend(w["frames"] for w in audit["windows"])
            self.assertEqual(clip["unprocessed"],gaps(start,end,spans))
