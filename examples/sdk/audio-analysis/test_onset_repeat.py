# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_repeat import CELL, END, FIRST, HOP, aggregate, compare, diagnose, dip, study


class TestRepeat(unittest.TestCase):
    def test_dip(self):
        samples = [x for level in [0.1]*5+[0.02]+[0.1]*10 for x in [level]*CELL]
        result = dip(samples, END+12*CELL, END)
        self.assertTrue(result["passes"])
        self.assertEqual(result["frame"], END+5*CELL)
        for level in (0, 0.1):
            self.assertFalse(dip([level]*len(samples), 12*CELL, 0)["passes"])
        with self.assertRaises(ValueError):
            dip(samples, 12*CELL-1, 0)

    def test_timing_and_repeat_identity(self):
        f = END+FIRST
        peaks = [dict(peak=f+3000, frame=f+5*HOP+1, adjusted=f+5*HOP,
                      stage="kept", added=False),
                 dict(peak=f+21*HOP, frame=f+20*HOP, adjusted=f+20*HOP,
                      stage="below-threshold", relativeHeight=0.9, added=True)]
        labels = [f, f+20*HOP]
        row = compare(peaks, labels, labels, END)
        self.assertEqual([d["status"] for d in row["trace50"]], ["no-local-peak", "below-threshold"])
        self.assertEqual(row["trace50"][0]["nearestKeptDelta"], 2206)
        scores = aggregate([row, row])[1]
        self.assertEqual(scores["retimed"]["gained"], 2)
        self.assertEqual(scores["expanded"]["gained"], 4)
        self.assertEqual(scores["guarded"]["matches"], 0)

    def test_competing_assignment(self):
        peaks = [dict(peak=10000, frame=9118, stage="kept")]
        score = dict(toleranceFrames=2205, pairs=[(9118, 9118)])
        self.assertEqual(diagnose(9120, peaks, score)["status"], "competing-match")
        self.assertEqual(diagnose(9118, peaks, score)["status"], "matched")
        self.assertIsNone(diagnose(9000, [], score)["nearestKeptDelta"])

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires MusicNet pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        expected = {"guarded": (218, 46, 76), "retimed": (224, 40, 70), "expanded": (225, 42, 69)}
        for name, counts in expected.items():
            score = report["overall"][1][name]
            self.assertEqual((score["tp"], score["fp"], score["fn"]), counts)
            self.assertEqual((score["matches"], score["lost"]), (9, 0))
        self.assertEqual(report["overall"][0]["retimed"]["gained"], 1)
        for row in report["recordings"]:
            self.assertLessEqual(row["processed"][1], 4*END)
            self.assertEqual([r["frame"] for r in row["trace50"]], row["repeats"])
            for method in row["methods"].values():
                for score in method["scores"]:
                    self.assertEqual(len(row["reference"]), score["tp"]+score["fn"])
                    self.assertEqual(len(method["detected"]), score["tp"]+score["fp"])
        for entry in report["overall"]:
            for name in ("retimed", "expanded"):
                score = entry[name]
                self.assertEqual(score["matches"], entry["guarded"]["matches"]+
                                 score["gained"]-score["lost"])
