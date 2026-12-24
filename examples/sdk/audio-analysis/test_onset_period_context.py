# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_period_context import METHODS, deviations, LONG, agree, analyze, decide, summarize


class PeriodContext(unittest.TestCase):
    def test_full_span(self):
        p = dict(hz=220)
        lo, hi = (dict(hz=220*2**(c/1200)) for c in (-30,30))
        self.assertTrue(agree(lo,p,p))
        self.assertFalse(agree(lo,p,hi))
        self.assertFalse(agree(p,p,None))

    def test_preserve_and_reject(self):
        p = dict(hz=220)
        c = {"default":p, "fallback0.3":p, "guard0.3":p}
        self.assertTrue(all(v is p for v in decide(c,None,None).values()))
        c["default"] = None
        self.assertIsNone(decide(c,p,dict(hz=440))["temporal"])
        self.assertIsNone(decide(c,None,p)["combined"])
        self.assertIs(decide(c,p,p)["combined"], p)
        c["guard0.3"] = None
        self.assertIs(decide(c,p,p)["temporal"], p)
        self.assertIsNone(decide(c,p,p)["combined"])

    def test_deviation_bands(self):
        rows = []
        for cents, outcome in ((25,"within25"),(-50,"other"),(100,"other"),(101,"other"),
                               (-1200,"octaveLow"),(None,"missing")):
            values = dict.fromkeys(METHODS, dict(outcome=outcome,errorCents=cents))
            values["default"] = dict(estimate=None)
            rows.append(dict(results=values))
        d = deviations(dict(splits={"test":dict(excerpts=[dict(rows=rows)])}))
        self.assertEqual(d["test"]["temporal"],
                         dict(within25=1, over25To50=1, over50To100=1, over100=1, octaveLow=1))

    def test_pcm_bounds(self):
        for x, i in (([0.0]*(3*LONG-1), LONG), ([0.0]*(3*LONG), LONG-1),
                     ([math.inf]*(3*LONG), LONG)):
            with self.assertRaises(ValueError):
                analyze(x,i)
        values, context = analyze([0.0]*(3*LONG), LONG)
        self.assertFalse(context["checked"])
        self.assertFalse(any(values.values()))

    @unittest.skipUnless(os.getenv("OSTF_PERIOD_CONTEXT") and os.getenv("OSTF_PERIOD_LIMITS"),
                         "run both period studies")
    def test_replay(self):
        old, new = [json.loads(Path(os.environ[k]).read_bytes())
                    for k in ("OSTF_PERIOD_LIMITS","OSTF_PERIOD_CONTEXT")]
        for name, total in (("prior",370),("separate",416)):
            split = new["splits"][name]
            rows = []
            for prev, clip in zip(old["splits"][name]["excerpts"], split["excerpts"], strict=True):
                for key in ("requested","wavSha256","csvSha256","id"):
                    self.assertEqual(prev[key],clip[key])
                a,b = clip["requested"]
                for start,end in sorted(clip["unprocessed"]+[r["processed"] for r in clip["rows"]]):
                    self.assertEqual(start,a)
                    self.assertGreater(end,start)
                    a = end
                self.assertEqual(a,b)
                for p,r in zip(prev["rows"],clip["rows"],strict=True):
                    self.assertEqual(p["processed"],r["center"])
                    self.assertEqual(p["expectedHz"],r["expectedHz"])
                    d = r["results"]
                    for k,v in (("default","default"),("retry","fallback0.3"),("peak","guard0.3")):
                        self.assertEqual(d[k],p["results"][v])
                    if d["default"]["estimate"]:
                        self.assertTrue(all(x==d["default"] for x in d.values()))
                    ctx = r["context"]
                    self.assertEqual(ctx["checked"], not d["default"]["estimate"] and
                                     bool(d["retry"]["estimate"]))
                    pad = LONG if ctx["checked"] else 0
                    self.assertEqual(r["processed"],[r["center"][0]-pad,r["center"][1]+pad])
                    if ctx["checked"]:
                        ok = agree(ctx["left"],d["retry"]["estimate"],ctx["right"])
                        self.assertEqual(d["temporal"],d["retry"] if ok else d["default"])
                        self.assertEqual(d["combined"],d["peak"] if ok else d["default"])
                    rows.append(r)
            self.assertEqual(len(rows),total)
            self.assertEqual(summarize(rows),split["summary"])
