# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_pitch_ceiling import (CEILINGS, LONG, compare, guarded, isolated, manifest,
                                 period_minima, read_take, select, summarize)
from onset_tone_controls import period


class PitchCeiling(unittest.TestCase):
    def test_selection(self):
        note = [(0,3*LONG,81)]
        self.assertEqual(list(isolated(note,0)),[])
        self.assertEqual(list(isolated(note,0,upper_hz=880)),[(0,81,880)])
        for hz in (79,1401,math.inf,math.nan):
            with self.assertRaises(ValueError):
                list(period_minima([0]*LONG,upper_hz=hz))
            with self.assertRaises(ValueError):
                list(isolated(note,0,upper_hz=hz))

    def test_missing(self):
        x = [0.0]*LONG
        hits = compare(x)
        self.assertTrue(all(p is None for p in hits.values()))
        self.assertEqual(guarded(x,hits),(None,None))
        with self.assertRaises(ValueError):
            compare(x[:-1])

    def test_no_octave_conflict(self):
        for low,high in ((None,dict(hz=830)),(dict(hz=430),dict(hz=1200))):
            self.assertEqual(guarded([],{"700":low,"1400":high}),(high,None))

    @unittest.skipUnless(os.getenv("OSTF_CEILING"),"needs ceiling report")
    def test_report(self):
        d = json.loads(Path(os.environ["OSTF_CEILING"]).read_bytes())
        rows = []
        self.assertEqual(len(d["excerpts"]),14)
        for clip in d["excerpts"]:
            start,end = clip["requested"]
            for a,b in sorted(clip["unprocessed"]+[r["processed"] for r in clip["rows"]]):
                self.assertEqual(start,a)
                self.assertGreater(b,a)
                start = b
            self.assertEqual(start,end)
            rows.extend(clip["rows"])
        self.assertEqual(d["overall"],summarize(rows))
        self.assertEqual(len(rows),519)
        for row in rows:
            res = row["results"]
            for k in CEILINGS:
                p = res[str(k)]["estimate"]
                if p:
                    self.assertLessEqual(p["hz"],k)
            mode = "700" if row["conflict"] and not row["conflict"]["supported"] else "1400"
            self.assertEqual(res["guarded"],res[mode])
        self.assertEqual(d["groups"]["midi77"]["710"]["gained"],4)
        self.assertEqual(d["overall"]["1400"]["lost"],1)

    @unittest.skipUnless(os.getenv("OSTF_CEILING") and os.getenv("OSTF_GROWTH_MUSICNET"),
                         "needs report and recordings")
    def test_independent_scans(self):
        folder = Path(os.environ["OSTF_GROWTH_MUSICNET"])
        d = json.loads(Path(os.environ["OSTF_CEILING"]).read_bytes())
        takes = select([t for name in ("musicnet","strings","transients","balanced")
                        for t in manifest(name+".json")])
        for c in d["excerpts"]:
            t, = [t for t in takes if t["id"]==c["id"]]
            start = c["requested"][0]
            pcm,_ = read_take(folder,t,start=start)
            for r in c["rows"]:
                a,b = r["processed"]
                x = pcm[a-start:b-start]
                self.assertEqual(period(x),r["results"]["700"]["estimate"])
                if r["results"]["700"] != r["results"]["1400"]:
                    for limit in CEILINGS[1:]:
                        minima = period_minima(x,upper_hz=limit)
                        expected = next((p for p in minima if p["difference"] < 0.1),None)
                        self.assertEqual(expected,r["results"][str(limit)]["estimate"])
