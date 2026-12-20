# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_persistence import END, FIRST, GATE, HOP, SHIFT, aggregate, compare, persistence, quiet_starts, study


class TestPersistence(unittest.TestCase):
    def test_same_bins_across_time(self):
        before = [[1, 0], [0, 1]]
        self.assertEqual(persistence(before, [[3, 1], [1, 3], [3, 1]]), 0)
        self.assertEqual(persistence(before, [[3, 1]]*3), 0.5)
        self.assertEqual(persistence(before, [[0, 0]]*3), 0)
        with self.assertRaises(ValueError):
            persistence(before, [[1, 2], [3], [4, 5]])

    def test_quiet_reference_uses_source_clock(self):
        labels = [END+FIRST+i*6*HOP for i in range(8)]
        samples = [0.0]*END
        for frame, value in zip(labels, [1, 1, 1, 0.25, 1, 0.5, 0.25, 1]):
            pos = frame-END
            samples[pos:pos+5*HOP] = [value]*(5*HOP)
        quiet = quiet_starts(samples, labels, END)
        self.assertEqual(quiet, [dict(frame=labels[i], rms=0.25) for i in (3, 6)])

    def test_threshold_and_separate_recordings(self):
        frame = END+FIRST
        def row(value):
            return compare(dict(reference=[frame], quiet=[dict(frame=frame, rms=0.1)],
                                events=[dict(peak=frame-SHIFT, persistence=value)]), END)
        a, b = row(GATE), row(GATE/2)
        summary = aggregate([a, b])[1]
        self.assertEqual(summary["quietStarts"], 2)
        self.assertEqual(summary["quietLost"], 1)
        self.assertEqual(summary["persistent"]["quietRecall"], 0.5)
        self.assertIsNone(aggregate([])[0]["persistent"]["quietRecall"])
        self.assertIsNone(aggregate([])[0]["ranked"]["f1"])

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires six MusicNet pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        self.assertEqual(report["processed"], [1587600, 2116800])
        self.assertEqual(report["scored"], [1592010, 2112390])
        overall = report["overall"][1]
        self.assertEqual((overall["quietStarts"], overall["quietLost"], overall["quietGained"]),
                         (115, 0, 0))
        for key, expected in (("ranked", (326, 89, 143, 81)), ("persistent", (314, 70, 155, 81))):
            self.assertEqual(tuple(overall[key][k] for k in ("tp", "fp", "fn", "quietMatched")), expected)
        flute = report["byInstrument"]["Solo Flute"][1]
        self.assertEqual((flute["ranked"]["fp"], flute["persistent"]["fp"]), (18, 12))
        for row in report["recordings"]:
            self.assertEqual(len(row["quiet"]), len(row["reference"])//4)
            methods = row["methods"]
            self.assertTrue(set(methods["persistent"]["detected"]) <= set(methods["ranked"]["detected"]))
            for event in row["events"]:
                self.assertTrue(0 <= event["persistence"] <= 1)
                self.assertIsNone(event["confidence"])
        for i, score in enumerate(report["overall"]):
            self.assertEqual(score["ranked"]["quietMatched"]-score["quietLost"]+score["quietGained"],
                             score["persistent"]["quietMatched"])
            for method in ("ranked", "persistent"):
                for key in ("tp", "fp", "fn", "quietMatched"):
                    self.assertEqual(sum(group[i][method][key] for group in report["byInstrument"].values()),
                                     score[method][key])
