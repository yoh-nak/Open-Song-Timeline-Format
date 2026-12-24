# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest
from unittest.mock import patch

from onset_half_period import LONG, END, RATE, evidence, evaluate, manifest, read_take, study
from onset_tone_controls import period


class HalfPeriod(unittest.TestCase):
    def test_invalid_and_silent(self):
        for samples,hz in (([0]*LONG,79),([0]*LONG,701),([0]*LONG,math.nan),
                           ([0],100),([math.inf]*LONG,100)):
            with self.assertRaises(ValueError):
                evidence(samples,hz)
        d = evidence([0.0]*LONG,100)
        self.assertFalse(any(d["flags"].values()))
        self.assertIsNone(d["nearHalf"])

    def test_half_period(self):
        # Two identical halves per proposed period, then a polarity inversion.
        for samples, expected in (([1,-1]* (LONG//2),True),([1]*64+[-1]*64,False)):
            x = (samples*16)[:LONG]
            obs = evidence(x,RATE/128)
            self.assertEqual(obs["flags"]["half"],expected)
            self.assertAlmostEqual(obs["halfResidual"],0 if expected else 2)
            self.assertFalse(any(evidence(x,351)["flags"].values()))

    def test_binding(self):
        take = dict(id="a",instrument="A",wavSha256="wav",csvSha256="csv")
        for key in take:
            clip = dict(take,requested=[0,END])
            clip[key] = "different"
            with self.assertRaises(ValueError):
                evaluate(None,take,clip,(0,),True)

    @unittest.skipUnless(os.getenv("OSTF_HALF_PERIOD"),"needs measured report")
    def test_decisions(self):
        d = json.loads(Path(os.environ["OSTF_HALF_PERIOD"]).read_bytes())
        for name,total,eligible,correct,recovered in (("focus",345,75,45,2),("comparison",786,188,90,3)):
            g = d["groups"][name]
            self.assertEqual(g["summary"]["total"],total)
            rows = []
            for c in g["clips"]:
                a,b = c["requested"]
                for start,end in sorted(c["processed"]+c["unprocessed"]):
                    self.assertEqual(start,a)
                    self.assertLess(start,end)
                    a = end
                self.assertEqual(a,b)
                rows.extend(r for r in c["rows"] if r.get("doubled"))
            self.assertEqual(len(rows),eligible)
            controls = [r for r in rows if r["baseline"]["outcome"]=="within25"]
            self.assertEqual(len(controls),correct)
            self.assertFalse(any(r["evidence"]["flags"]["both"] for r in controls))
            self.assertEqual(g["summary"]["both"]["octaveLow->within25"],recovered)

    @unittest.skipUnless(os.getenv("OSTF_GROWTH_MUSICNET"),"needs MusicNet")
    def test_upper_bound_only(self):
        take, = [t for m in ("musicnet","strings","transients","balanced")
                 for t in manifest(m+".json") if t["id"]=="2204"]
        samples,_ = read_take(Path(os.environ["OSTF_GROWTH_MUSICNET"]),take,start=4*END)
        for center in (2350558,2455006):
            x = samples[center-4*END:center-4*END+LONG]
            baseline = period(x)
            near = evidence(x,baseline["hz"])["nearHalf"]
            self.assertTrue(near["belowLimit"] and near["scanned"])
            self.assertFalse(near["inRange"])
            with patch("onset_tone_controls.MAX_HZ",710):
                self.assertAlmostEqual(period(x)["hz"],near["hz"],places=7)
            self.assertEqual(period(x),baseline)

    @unittest.skipUnless(all(os.getenv(k) for k in ("OSTF_GROWTH_MUSICNET","OSTF_HALF_PERIOD",
                         "OSTF_SIGNED_OFFSETS","OSTF_PERIOD_CONTEXT")),"needs reports and recordings")
    def test_replay(self):
        a,b,d = [json.loads(Path(os.environ[k]).read_bytes()) for k in
                 ("OSTF_SIGNED_OFFSETS","OSTF_PERIOD_CONTEXT","OSTF_HALF_PERIOD")]
        self.assertEqual(study(Path(os.environ["OSTF_GROWTH_MUSICNET"]),a,b),d)
