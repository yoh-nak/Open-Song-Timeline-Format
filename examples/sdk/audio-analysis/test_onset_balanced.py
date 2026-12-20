# SPDX-License-Identifier: MIT
from copy import deepcopy
import os
from pathlib import Path
import unittest
from unittest.mock import patch

from onset_balanced import METHODS, check_takes, check_window, manifest, study
from onset_compare import FIRST, HOP, RATE


class TestBalanced(unittest.TestCase):
    def test_disjoint_assets(self):
        takes = manifest("balanced.json")
        check_takes(takes, manifest("musicnet.json"))
        for key in ("id", "wavSha256", "csvSha256"):
            other = dict(id="old", wavSha256="old", csvSha256="old")
            other[key] = takes[0][key]
            with self.assertRaises(ValueError):
                check_takes(takes, [other])
            duplicate = deepcopy(takes)
            duplicate[0][key] = takes[1][key]
            with self.assertRaises(ValueError):
                check_takes(duplicate, [])

    def test_balance_and_clock(self):
        takes = manifest("balanced.json")
        with self.assertRaises(ValueError):
            check_takes(takes[:-1], [])
        for bad in (-1, True, 0.5):
            with self.assertRaises(ValueError):
                check_takes([dict(takes[0], startSeconds=bad)]+takes[1:], [])

    def test_earliest_window(self):
        notes = [(f, f+10*HOP, 60) for f in (RATE+FIRST+i*10*HOP for i in range(5))]
        with patch("onset_balanced.read_notes", return_value=notes):
            check_window(None, {"startSeconds": 0})
            with self.assertRaisesRegex(ValueError, "earlier"):
                check_window(None, {"startSeconds": 1})
        with patch("onset_balanced.read_notes", return_value=notes[:-1]):
            with self.assertRaisesRegex(ValueError, "exactly four"):
                check_window(None, {"startSeconds": 0})

    @unittest.skipUnless(os.getenv("OSTF_BALANCED_MUSICNET"), "requires six balanced piano pairs")
    def test_replay(self):
        report = study(Path(os.environ["OSTF_BALANCED_MUSICNET"]))
        self.assertEqual(len(report["recordings"]), 6)
        self.assertEqual(len(report["byPerformer"]), 2)
        summary = report["overall"][1]
        for name, counts in (("guarded", (222, 76, 102, 12)), ("phase", (234, 116, 90, 13)),
                             ("strict", (231, 107, 93, 13)), ("relaxed", (232, 114, 92, 13))):
            self.assertEqual(tuple(summary[name][k] for k in ("tp", "fp", "fn", "matches")), counts)
        self.assertEqual(report["leaveOneOut"]["2307"][1]["phase"]["gained"], 0)
        for i, summary in enumerate(report["overall"]):
            self.assertEqual(summary["repeats"], 24)
            for name in METHODS:
                values = [r["methods"][name]["scores"][i]["f1"] for r in report["recordings"]]
                self.assertAlmostEqual(summary[name]["meanTakeF1"], sum(values)/6)
                self.assertEqual(sum(v[i][name]["matches"] for v in report["byPerformer"].values()),
                                 summary[name]["matches"])
                for row in report["recordings"]:
                    omitted = report["leaveOneOut"][row["take"]["id"]][i]
                    self.assertEqual(omitted["repeats"], 20)
                    self.assertEqual(omitted[name]["tp"]+row["methods"][name]["scores"][i]["tp"],
                                     summary[name]["tp"])
