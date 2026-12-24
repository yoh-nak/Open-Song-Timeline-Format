# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_search_transfer import LONG, SCENES, audit, isolated, counts, study, recordings, check_missing, END
from unittest.mock import patch


class TransferTests(unittest.TestCase):
    def test_boundaries_and_conflicts(self):
        end = 3*LONG
        note = (0, end, 69)
        self.assertEqual(list(isolated([note, (end, end+5, 60)], 0)), [(0, 69, 440)])
        for other in (note, (end-1, end+5, 60), (0, 1, 65)):
            self.assertEqual(list(isolated([note, other], 0)), [])
        self.assertEqual(list(isolated([note], 1)), [])
        for n in ((0, end-1, 69), (0, end, 32), (0, end, 90)):
            self.assertEqual(list(isolated([n], 0)), [])

    def test_gaps_and_harmonics(self):
        take = dict(requested=[0, 4*LONG], rows=[])
        audit([take])
        self.assertEqual(take["unprocessed"], [[0, 4*LONG]])
        obs = dict(native=dict(errorCents=4, outcome="within25"), removedHz=[])
        row = dict(processed=[3, 3+3*LONG], expectedHz=294, default=obs,
                   extended=dict(obs, removedHz=[4704, 4716, 5292]))
        take["rows"].append(row)
        self.assertEqual(audit([take])["nearHarmonics"], 1)
        self.assertEqual(take["unprocessed"], [[0, 3], [3+3*LONG, 4*LONG]])
        self.assertEqual(row["nearHarmonics"], [dict(hz=4704, order=16, offsetHz=0)])
        take["rows"].append(row)
        with self.assertRaises(ValueError):
            audit([take])

    def test_study(self):
        take = dict(requested=[0, 4*LONG], rows=[], instrument="control")
        with patch("onset_search_transfer.recordings", return_value=[take]), \
                patch("onset_search_transfer.transitions", return_value=[]), \
                patch("builtins.print"):
            report = study(Path("."))
        self.assertEqual(report["contract"], "onset-search-transfer/1")
        self.assertEqual(report["audit"]["total"], 0)
        self.assertEqual(report["recordings"][0]["unprocessed"], [[0, 4*LONG]])
        self.assertEqual(report["counts"]["control"], dict(native={}, candidate={}))

    @unittest.skipUnless(os.getenv("OSTF_TRANSFER") and os.getenv("OSTF_GROWTH_MUSICNET"),
                         "needs local recordings and transfer report")
    def test_first_nonempty_excerpt(self):
        report = json.loads(Path(os.environ["OSTF_TRANSFER"]).read_text())
        expected = next(t for t in report["recordings"] if t["rows"])
        actual = next(t for t in recordings(Path(os.environ["OSTF_GROWTH_MUSICNET"])) if t["rows"])
        audit([actual])
        self.assertEqual(actual, expected)

    def test_replay_binding(self):
        take = dict(wavSha256="wav", csvSha256="csv", instrument="test")
        row = dict(processed=[0, 3*LONG], default=dict(native=dict(outcome="missing")))
        entry = dict(take, requested=[0, END], rows=[row])
        report = dict(recordings=[entry])
        with patch("onset_search_transfer.passages", return_value=[(take, 0, [0]*END, None)]):
            self.assertEqual(check_missing(None, report)["test"]["flat"], 1)
            entry["csvSha256"] = "changed"
            with self.assertRaises(ValueError):
                check_missing(None, report)

    def test_pair_direction(self):
        def row(a, b):
            return dict(default=dict(native=dict(outcome=a)), extended=dict(native=dict(outcome=b)))
        rows = [row("within25", "missing"), row("other", "within25")]
        self.assertEqual(counts(rows, "native"), {"within25->missing": 1, "other->within25": 1})

    @unittest.skipUnless(os.getenv("OSTF_TRANSFER") and os.getenv("OSTF_OCTAVE_PROBE"),
                         "needs both reports")
    def test_old_controls(self):
        report = json.loads(Path(os.environ["OSTF_TRANSFER"]).read_text())
        old = json.loads(Path(os.environ["OSTF_OCTAVE_PROBE"]).read_text())
        prior = [r for r in old["centers"] if r["expectedHz"] in (147, 294)]
        self.assertEqual(len(prior), 144)
        for r, p in zip(report["controls"], prior, strict=True):
            for key in ("seed", "expectedHz", "phaseDeg", "gapBins", "shape"):
                self.assertEqual(r[key], p[key])
            for scene in SCENES:
                original = r["scenes"][scene]["default"]
                self.assertEqual(original["native"], p["native"])
                self.assertEqual(original["candidate"], p["scenes"][scene]["symmetric"])

    @unittest.skipUnless(os.getenv("OSTF_TRANSFER"), "run onset_search_transfer.py first")
    def test_recordings(self):
        report = json.loads(Path(os.environ["OSTF_TRANSFER"]).read_text())
        takes = report["recordings"]
        self.assertEqual(report["audit"], audit(takes))
        self.assertEqual(report["audit"]["total"], 458)
        self.assertEqual(report["audit"]["nearHarmonics"], 7)
        self.assertEqual(report["counts"]["steady"]["candidate"],
                         {"missing->within25": 112, "within25->within25": 32})
        for scene in ("enter", "leave", "brief"):
            self.assertEqual(report["counts"][scene]["candidate"], {"missing->missing": 144})
        self.assertEqual(len(takes), 16)
        self.assertEqual(len({t["wavSha256"] for t in takes}), 8)
        for t in takes:
            start, end = t["requested"]
            for row in t["rows"]:
                a, b = row["processed"]
                self.assertTrue(start <= a < b <= end)
                self.assertEqual(b-a, 3*LONG)
                start = b
        for inst in {t["instrument"] for t in takes}:
            rows = [r for t in takes if t["instrument"] == inst for r in t["rows"]]
            for metric in ("native", "candidate"):
                self.assertEqual(counts(rows, metric), report["counts"][inst][metric])
