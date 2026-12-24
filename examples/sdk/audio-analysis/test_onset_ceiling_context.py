# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_ceiling_context import LONG, MODES, decide, gaps, review_reason, summarize


class CeilingContext(unittest.TestCase):
    def test_confirmed(self):
        lo,hi = dict(hz=430),dict(hz=860)
        for target,key in ((lo,"previous"),(hi,"estimate")):
            modes,vote = decide(lo,hi,target,target)
            self.assertEqual(vote,key)
            self.assertTrue(all(p is target for p in modes.values()))

    def test_unsupported(self):
        lo,hi = dict(hz=430),dict(hz=860)
        for left,right in ((None,hi),(lo,None),(hi,lo),(None,None),
                           (dict(hz=845),dict(hz=875)),(dict(hz=500),dict(hz=500))):
            modes,vote = decide(lo,hi,left,right)
            self.assertIsNone(vote)
            self.assertEqual(modes,dict(keepLow=lo,keepHigh=hi,defer=None))

    def test_review_reasons(self):
        lo,hi = dict(hz=430),dict(hz=860)
        for left,right,reason in ((lo,lo,"bothLow"),(hi,hi,"bothHigh"),
                                  (None,lo,"lowEvidence"),(hi,None,"incomplete"),
                                  (hi,dict(hz=950),"disagreement")):
            _,vote = decide(lo,hi,left,right)
            self.assertEqual(review_reason(lo,left,right,vote),reason)

    def test_loss_includes_abstention(self):
        row = dict(results={k:dict(outcome="within25" if k=="1400" else "missing") for k in MODES})
        self.assertEqual(summarize([row])["modes"]["defer"]["lost"],1)

    @unittest.skipUnless(os.getenv("OSTF_CEILING_CONTEXT") and os.getenv("OSTF_CEILING"),
                         "needs both ceiling reports")
    def test_prior_and_extra(self):
        old,new = [json.loads(Path(os.environ[k]).read_bytes())
                   for k in ("OSTF_CEILING","OSTF_CEILING_CONTEXT")]
        groups = new["groups"]
        for a,b in zip(old["excerpts"],groups["prior"]["excerpts"],strict=True):
            for k in ("wavSha256","csvSha256","requested"):
                self.assertEqual(a[k],b[k])
            for original,current in zip(a["rows"],b["rows"],strict=True):
                self.assertEqual(original["processed"],current["center"])
                self.assertEqual(original["conflict"],current["conflict"])
                for k,v in original["results"].items():
                    self.assertEqual(v,current["results"][k])
        self.assertEqual(groups["prior"]["overall"]["total"],519)
        self.assertEqual(sum(groups["prior"]["overall"]["votes"].values()),74)
        seen = set()
        for group in groups.values():
            rows = []
            for c in group["excerpts"]:
                key = c["wavSha256"], c["requested"][0]
                self.assertNotIn(key,seen)
                seen.add(key)
                spans = []
                for r in c["rows"]:
                    rows.append(r)
                    d = r["results"]
                    lo,hi = r["center"]
                    self.assertEqual(hi-lo,LONG)
                    if r["conflict"] is None:
                        self.assertNotIn("context",r)
                        for mode in MODES[2:]:
                            self.assertEqual(d[mode],d["1400"])
                    else:
                        lo -= LONG
                        hi += LONG
                        ctx = r["context"]
                        expected,vote = decide(d["700"]["estimate"],d["1400"]["estimate"],
                                               ctx["left"],ctx["right"])
                        self.assertEqual(ctx["vote"],vote)
                        for k,p in expected.items():
                            self.assertEqual(d[k]["estimate"],p)
                    self.assertEqual(r["processed"],[lo,hi])
                    spans.append([lo,hi])
                self.assertEqual(c["unprocessed"],gaps(*c["requested"],spans))
            self.assertEqual(group["overall"],summarize(rows))
            self.assertEqual(group["high"]["total"]+group["lower"]["total"],len(rows))
        self.assertEqual(len(seen),18)
        self.assertEqual(groups["prior"]["overall"]["reviewOutcomes"],
                         {"within25":2,"other":1,"octaveHigh":1})
        self.assertEqual(groups["extra"]["overall"]["reviewOutcomes"],{"other":1})
        self.assertEqual(groups["prior"]["high"]["modes"]["keepLow"]["lost"],18)
        self.assertEqual(groups["extra"]["high"]["modes"]["keepLow"]["lost"],11)
