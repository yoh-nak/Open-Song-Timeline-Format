# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_period_harmonics import LONG, boundary_flags, common, measure, neighbors, study


class PeriodHarmonics(unittest.TestCase):
    def test_boundary_rules(self):
        notes = [(0, LONG, 69), (12, LONG, 68), (3*LONG+1, 4*LONG+1, 69)]
        adj = neighbors(notes, LONG, 3*LONG, 440)
        self.assertEqual(len(adj["before"][0]["notes"]), 2)
        left = dict(frames=[0,LONG], deltaCents=50)
        right = dict(frames=[3*LONG,4*LONG], deltaCents=0)
        self.assertEqual(boundary_flags(adj,[left,right]), ["before"])
        for delta in (None, -50.01):
            self.assertEqual(boundary_flags(adj,[dict(left,deltaCents=delta),right]), [])
        adj = neighbors([(1,LONG,69)],LONG,3*LONG,440)
        self.assertEqual(boundary_flags(adj,[left,right]), [])

    def test_common(self):
        def win(delta, orders):
            return dict(deltaCents=delta,peak=dict(multiples=orders))
        x = win(0,[2,3,4])
        self.assertEqual(common([x,win(-50,[3,4]),win(50,[2,4])]), [4])
        self.assertEqual(common([x,x,win(50.01,[2])]), [])
        silent = measure([0.0]*LONG,0,100,440)
        self.assertEqual(common([x,x,silent]), [])
        with self.assertRaises(ValueError):
            measure([0.0]*LONG,1,100,440)

    @unittest.skipUnless(os.getenv("OSTF_HARMONICS_RETRY") and os.getenv("OSTF_PERIOD_CONTEXT"),
                         "run both studies")
    def test_selection(self):
        old, report = [json.loads(Path(os.environ[k]).read_bytes())
                       for k in ("OSTF_PERIOD_CONTEXT","OSTF_HARMONICS_RETRY")]
        prior = {(c["wavSha256"], c["csvSha256"], r["center"][0]):r
                 for s in old["splits"].values() for c in s["excerpts"] for r in c["rows"]
                 if not r["results"]["default"]["estimate"] and r["results"]["combined"]["estimate"]}
        self.assertEqual(len(prior),12)
        for clip in report["excerpts"]:
            start,end = clip["requested"]
            spans = list(clip["unprocessed"])
            for r in clip["rows"]:
                p = prior.pop((clip["wavSha256"],clip["csvSha256"],r["center"]))
                self.assertEqual(r["estimatedHz"],p["results"]["combined"]["estimate"]["hz"])
                self.assertEqual(r["score"]["errorCents"],p["results"]["combined"]["errorCents"])
                self.assertEqual(r["windows"][2]["frames"],p["center"])
                spans.extend(w["frames"] for w in r["windows"])
            for a,b in sorted(spans):
                self.assertLessEqual(a,start)
                start = max(start,b)
            self.assertEqual(start,end)
        self.assertFalse(prior)
        self.assertEqual(report["counts"]["2"], dict(retained=4,matches=3))

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET") and os.getenv("OSTF_HARMONICS_RETRY"),
                         "needs local WAV and CSV pairs")
    def test_replay(self):
        report = json.loads(Path(os.environ["OSTF_HARMONICS_RETRY"]).read_bytes())
        self.assertEqual(study(Path(os.environ["OSTF_GROWTH_MUSICNET"])),report)
