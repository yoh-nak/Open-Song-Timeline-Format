# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_boundary_validation import gaps
from onset_period_transfer import summarize_clips


class PeriodTransfer(unittest.TestCase):
    def test_no_opportunities(self):
        s = summarize_clips([])
        self.assertEqual((s["recoverable"],s["excludedByDisagreement"],s["selected"]),(0,0,0))
        self.assertEqual(s["modes"]["fixed"]["both-better"]["matches"],0)

    @unittest.skipUnless(os.getenv("OSTF_PERIOD_TRANSFER") and os.getenv("OSTF_OCTAVE_BANDS")
                         and os.getenv("OSTF_SHARED_DRIFT"), "requires three local reports")
    def test_recordings(self):
        old, earlier, report = [json.loads(Path(os.environ[k]).read_bytes()) for k in
                                ("OSTF_OCTAVE_BANDS","OSTF_SHARED_DRIFT","OSTF_PERIOD_TRANSFER")]
        self.assertEqual(report["sourceSelection"],old["contract"])
        self.assertEqual(report["comparison"],earlier["contract"])
        self.assertIsNone(report["confidence"])
        seen = [(c["wavSha256"],*c["requested"]) for c in earlier["excerpts"]]
        originals = [(g,c) for g,group in old["groups"].items() for c in group["excerpts"]]
        for (group,p),c in zip(originals,report["excerpts"],strict=True):
            self.assertEqual(c["group"],group)
            for key in ("id","wavSha256","csvSha256","requested","instrument"):
                self.assertEqual(c[key],p[key])
            start,end = c["requested"]
            for digest,a,b in seen:
                if c["wavSha256"]==digest:
                    self.assertTrue(end<=a or start>=b)
            seen.append((c["wavSha256"],start,end))
            spans = []
            selected = []
            for r,prev in zip(c["rows"],p["rows"],strict=True):
                self.assertEqual(r["processed"],prev["center"])
                self.assertEqual(r["midi"],prev["midi"])
                self.assertEqual(r["results"]["1400"]["outcome"],prev["results"]["1400"]["outcome"])
                self.assertEqual(r["wide"],prev["results"]["1400"]["estimate"])
                self.assertEqual(r["narrow"],prev["results"]["700"]["estimate"])
                spans.append(r["processed"])
                if r["alternative"] and r["alternative"]["choose"]["supported"]:
                    selected.append(r["processed"])
                    a,b = r["processed"]
                    spans.extend([[a-2048,a],[b,b+2048]])
            self.assertEqual([r["center"] for r in c["selected"]],selected)
            self.assertEqual(c["unprocessed"],gaps(start,end,spans))
        self.assertEqual(report["overall"],summarize_clips(report["excerpts"]))
        self.assertEqual(set(report["instruments"]),{"Solo Flute","Solo Cello"})
        for name,s in report["instruments"].items():
            clips = [c for c in report["excerpts"] if c["instrument"]==name]
            rows = [r for c in clips for r in c["rows"]]
            self.assertEqual(s,summarize_clips(clips))
            def match(r,p):
                return p is not None and abs(1200*math.log2(p["hz"]/440)-100*(r["midi"]-69))<=25
            misses = [r for r in rows if not match(r,r["wide"])]
            self.assertEqual(s["recoverable"],sum(match(r,r["alternative"]["estimate"])
                                                 for r in misses if r["alternative"]))
            self.assertEqual(s["excludedByDisagreement"],sum(match(r,r["narrow"]) for r in misses))
            for method,modes in s["modes"].items():
                changed = gained = lost = 0
                for c in clips:
                    for r in c["selected"]:
                        if method=="fixed":
                            sides = r["fixedNeighbors"]
                        elif method=="independent":
                            sides = r["neighbors"]
                        else:
                            sides = [side[method] for side in r["sharedNeighbors"]]
                        if all(side.get("comparable",True) and
                               side["lowerResidual"] < side["originalResidual"] for side in sides):
                            changed += 1
                            gained += abs(1200*math.log2(r["lowerHz"]/r["expectedHz"]))<=25
                            lost += abs(1200*math.log2(r["originalHz"]/r["expectedHz"]))<=25
                m = modes["both-better"]
                self.assertEqual((m["changed"],m["gained"],m["lost"]),(changed,gained,lost))
                self.assertEqual(m["matches"],len(rows)-len(misses)+gained-lost)

    @unittest.skipUnless(os.getenv("OSTF_PERIOD_TRANSFER"), "requires instrument report")
    def test_scope_and_false_drop(self):
        report = json.loads(Path(os.environ["OSTF_PERIOD_TRANSFER"]).read_bytes())
        for name,s in report["instruments"].items():
            b = s["baseline"]
            expected = {"Solo Flute":(544,313,346,329,0,2,3), "Solo Cello":(99,13,28,19,0,0,0)}
            self.assertEqual((b["total"],b["matches"],b["agreed"],b["minima"],s["recoverable"],
                              s["excludedByDisagreement"],s["selected"]),expected[name])
        missed = [(c["id"],r["processed"][0],r["narrow"] is None)
                  for c in report["excerpts"] for r in c["rows"]
                  if r["results"]["1400"]["outcome"]=="octaveHigh"]
        self.assertEqual(missed,[("2203",1341918,False),("2203",6216669,True),("2203",6223070,False)])
        rows = [r for c in report["excerpts"] for r in c["selected"]]
        for r in rows:
            choices = [r["fixedChooseLow"],r["chooseLow"],*r["sharedChooseLow"].values()]
            self.assertEqual(len(choices),5)
            for choice in choices:
                self.assertEqual(choice["both-better"],r["center"][0]==4438494)
                self.assertFalse(choice["both-strong"])
                self.assertFalse(choice["both-harmonic"])
