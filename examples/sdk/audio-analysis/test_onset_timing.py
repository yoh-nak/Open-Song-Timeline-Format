# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_compare import FIRST, LAST, HOP
from onset_timing import SHIFT, compare_timing, study


class TestTiming(unittest.TestCase):
    def test_direction_and_fixed_pairs(self):
        refs = [FIRST+5000*i for i in range(1, 5)]
        hits = [r+d for r, d in zip(refs, [-100, 0, HOP, 2*HOP])]
        report = compare_timing(refs, hits)
        score = report["raw"]["scores"][0]
        self.assertEqual((score["early"], score["exact"], score["late"]), (1, 1, 2))
        self.assertEqual(score["medianSignedFrames"], HOP/2)
        self.assertEqual(report["shifted"]["scores"][0]["tp"], 3)
        self.assertEqual(report["fixedPairs"], dict(count=4, shiftedMedianAbsFrames=661.5,
                                                    improved=1, worsened=2))

    def test_crop_after_shift(self):
        report = compare_timing([FIRST-1, FIRST, LAST-1, LAST], [FIRST, LAST])
        self.assertEqual(report["reference"], [FIRST, LAST-1])
        self.assertEqual(report["raw"]["detected"], [FIRST])
        self.assertEqual(report["shifted"]["detected"], [LAST+SHIFT])
        self.assertEqual(report["shifted"]["scores"][0]["medianSignedFrames"], SHIFT+1)

    def test_unmatched(self):
        report = compare_timing([FIRST], [LAST-1])
        self.assertIsNone(report["fixedPairs"]["shiftedMedianAbsFrames"])
        for key in ("raw", "shifted"):
            for score in report[key]["scores"]:
                self.assertIsNone(score["medianSignedFrames"])
                self.assertEqual(score["early"]+score["exact"]+score["late"], 0)

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires pinned MusicNet pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        summary = {row["take"]["id"]: [row["role"], len(row["reference"]),
                   [[s["tp"], s["fp"], s["fn"], s["medianSignedFrames"], s["medianAbsFrames"]]
                    for method in ("raw", "shifted") for s in row[method]["scores"]],
                   row["fixedPairs"]] for row in report["recordings"]}
        expected = Path(__file__).with_name("timing_expected.json")
        self.assertEqual(summary, json.loads(expected.read_text(encoding="utf8")))
