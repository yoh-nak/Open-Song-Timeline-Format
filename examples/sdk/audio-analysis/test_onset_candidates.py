# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import unittest

from onset_candidates import END, HOP, SIZE, SHIFT, aggregate, errors, evaluate, select, study
from onset_compare import match


class TestCandidates(unittest.TestCase):
    def test_order_spacing_and_gate(self):
        scores = [0.0]*55
        for index, value in ((9, 3), (13, 8), (22, 8), (26, 8), (33, 1)):
            scores[index] = value
        peaks = select(scores, END, "ranked")
        self.assertEqual([p["decision"] for p in peaks],
                         ["spacing", "selected", "selected", "spacing", "below-threshold"])
        self.assertEqual(peaks[0]["blockedBy"], END+14*HOP+SIZE//2)
        self.assertEqual(peaks[3]["blockedBy"], peaks[2]["peak"])
        self.assertEqual(peaks[2]["frame"], peaks[2]["peak"]+SHIFT)
        self.assertEqual(select(scores, END, "baseline")[0]["decision"], "selected")

    def test_unmatched(self):
        labels = [10000, 10100, 20000, 30000, 40000]
        detected = [10000, 21000, 60000]
        peaks = [dict(frame=f, peak=f-SHIFT, decision="selected") for f in detected]
        peaks.extend([dict(frame=20000, peak=20000-SHIFT, decision="below-threshold"),
                      dict(frame=30000, peak=30000-SHIFT, decision="spacing")])
        score = match(labels, detected, 882)
        result = errors(labels, detected, peaks, score)
        self.assertEqual([e["reason"] for e in result["missed"]],
                         ["competing-match", "below-threshold", "spacing", "no-local-peak"])
        self.assertEqual([e["reason"] for e in result["extra"]], ["nearby-label", "isolated"])
        score = match([10000], [10000, 10882], 882)
        extra = errors([10000], [10000, 10882], [], score)["extra"]
        self.assertEqual(extra[0]["reason"], "competing-match")

    def test_bounds_and_empty(self):
        with self.assertRaises(ValueError):
            evaluate([0.0]*END, [1], END)
        with self.assertRaises(ValueError):
            evaluate([], [], END)
        self.assertIsNone(aggregate([])["ranked"][0]["f1"])

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires six MusicNet pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        self.assertEqual(report["processed"], [1058400, 1587600])
        self.assertEqual(report["scored"], [1062810, 1583190])
        expected = {"baseline": [(143, 233, 290), (285, 91, 148)],
                    "ranked": [(153, 273, 280), (313, 113, 120)]}
        self.assertEqual(report["overall"]["ranked"][1]["missed"],
                         {"spacing": 19, "below-threshold": 79, "competing-match": 13,
                          "no-local-peak": 9})
        for row in report["recordings"]:
            for method in row["methods"].values():
                for score in method["scores"]:
                    self.assertEqual(score["fp"], len(score["extra"]))
                    self.assertEqual(score["fn"], len(score["missed"]))
                    self.assertEqual(score["tp"]+score["fn"], len(row["reference"]))
                    self.assertEqual(score["tp"]+score["fp"], len(method["detected"]))
        for name, scores in report["overall"].items():
            for i, score in enumerate(scores):
                self.assertEqual((score["tp"], score["fp"], score["fn"]), expected[name][i])
                self.assertEqual(score["fp"], sum(score["extra"].values()))
                self.assertEqual(score["fn"], sum(score["missed"].values()))
                self.assertEqual(score["tp"], sum(v[name][i]["tp"]
                                                   for v in report["byInstrument"].values()))
