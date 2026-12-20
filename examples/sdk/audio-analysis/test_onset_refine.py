# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_compare import END, FIRST, HOP, LAST, SIZE, read_take
from onset_refine import START, evaluate, refine, study


class TestRefinement(unittest.TestCase):
    def test_impulses_and_clock(self):
        samples = [0.0]*END
        peaks = [20*HOP+17, 51*HOP+190, 90*HOP-15]
        for frame in peaks:
            samples[frame] = 0.7
        labels = [START+p for p in peaks]
        result = evaluate(samples, labels, START)
        self.assertEqual([e["frame"] for e in result["events"]], labels)
        self.assertTrue(all(e["method"] == "energy-step" for e in result["events"]))
        self.assertEqual(result["methods"]["local"]["scores"][0]["medianAbsFrames"], 0)
        self.assertEqual(result["localVsFixedOnRawPairs"]["better"], 3)

    def test_spectral_foot(self):
        scores = [0.0]*20+[1, 3, 5, 8]
        peak = 24*HOP+SIZE//2
        event = refine([0.2]*(30*HOP), scores, peak, START)
        self.assertEqual(event["method"], "spectral-foot")
        self.assertEqual(event["evidence"]["spectralFoot"], START+peak-3*HOP)
        self.assertEqual(event["frame"], event["evidence"]["lowCell"][1])
        self.assertIsNone(event["confidence"])

    def test_invalid_range(self):
        for start in (True, -1, 0.5):
            with self.assertRaises(ValueError):
                read_take(None, None, start=start)
        with self.assertRaises(ValueError):
            evaluate([], [], START)
        for frame in (FIRST, START+LAST):
            with self.assertRaises(ValueError):
                evaluate([0.0]*END, [frame], START)

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires six MusicNet pairs")
    def test_passages(self):
        result = study(Path(os.environ["OSTF_MUSICNET"]))
        self.assertEqual(result["processed"], [529200, 1058400])
        self.assertEqual(len(result["recordings"]), 6)
        overall = result["overall"]
        self.assertEqual(overall["starts"], 405)
        self.assertEqual(overall["localVsFixedOnRawPairs"], dict(better=129, worse=124, equal=1))
        for name, expected in (("raw", [116, 254]), ("fixed", [147, 286]), ("local", [137, 281])):
            for i, tp in enumerate(expected):
                score = overall["methods"][name][i]
                self.assertEqual((score["tp"], score["fp"], score["fn"]), (tp, 371-tp, 405-tp))
                self.assertAlmostEqual(score["f1"], 2*tp/776)
                self.assertEqual(sum(g["methods"][name][i]["tp"]
                                     for g in result["byInstrument"].values()), tp)
        for row in result["recordings"]:
            events = row["events"]
            local = [e["frame"] for e in events]
            self.assertEqual(local, sorted(set(local)))
            self.assertTrue(all(START <= f < START+END for f in local))
            raw_pairs = row["methods"]["raw"]["scores"][1]["tp"]
            self.assertEqual(sum(row["localVsFixedOnRawPairs"].values()), raw_pairs)
            for method in row["methods"].values():
                for score in method["scores"]:
                    self.assertEqual(score["tp"]+score["fp"], len(method["detected"]))
                    self.assertEqual(score["tp"]+score["fn"], len(row["reference"]))
