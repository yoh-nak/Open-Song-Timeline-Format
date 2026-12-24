# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_band_validation import evaluate, schedule
from onset_boundary_validation import gaps


class BandValidation(unittest.TestCase):
    def test_overlap(self):
        take = dict(id="2203", instrument="Solo Flute", wavSha256="a")
        for block in (0, 10, -1, True):
            with self.assertRaises(ValueError):
                schedule([take], {"one": (["2203"], [block])})
        with self.assertRaises(ValueError):
            schedule([take, dict(take, id="copy")],
                     {"one": (["2203"], [3]), "two": (["copy"], [3])})

    def test_tradeoff_and_rule_drift(self):
        def row(low, high):
            a, b = dict(outcome=low), dict(outcome=high)
            return dict(results={"700":a, "1400":b, "center":b, "dense":b, "sparse":b, "flanks":a},
                        trace=dict(columns=[dict(odd=2, even=1)]*21, chooseLow=dict(flanks=True)))
        rows = [row("within25","octaveHigh"), row("octaveLow","within25"), row("other","other")]
        s = evaluate(rows)
        self.assertEqual((s["recoverable"],s["atRisk"],s["changed"]), (1,1,3))
        self.assertEqual((s["modes"]["flanks"]["gained"],s["modes"]["flanks"]["lost"]), (1,1))
        self.assertEqual(evaluate([])["weakerSideVotes"], {})
        rows[0]["trace"]["chooseLow"]["flanks"] = False
        with self.assertRaises(ValueError):
            evaluate(rows)
        rows[0]["trace"]["columns"].pop()
        with self.assertRaises(ValueError):
            evaluate(rows)

    @unittest.skipUnless(os.getenv("OSTF_BAND_VALIDATION") and os.getenv("OSTF_OCTAVE_BANDS"),
                         "requires original and validation reports")
    def test_recordings(self):
        original, report = [json.loads(Path(os.environ[key]).read_bytes())
                            for key in ("OSTF_OCTAVE_BANDS","OSTF_BAND_VALIDATION")]
        self.assertEqual(report["contract"], "onset-band-validation/1")
        self.assertIsNone(report["confidence"])
        seen = [(c["wavSha256"], *c["requested"]) for group in original["groups"].values()
                for c in group["excerpts"]]
        for name, group in report["groups"].items():
            rows = []
            for clip in group["excerpts"]:
                start, end = clip["requested"]
                self.assertEqual(end-start, 12*44100)
                for digest, a, b in seen:
                    if digest == clip["wavSha256"]:
                        self.assertTrue(end <= a or start >= b)
                seen.append((clip["wavSha256"], start, end))
                spans = []
                for row in clip["rows"]:
                    rows.append(row)
                    lo, hi = row["processed"]
                    self.assertTrue(start <= lo < hi <= end)
                    spans.append([lo, hi])
                    low = False
                    if row["conflict"] is not None:
                        cols = row["trace"]["columns"]
                        self.assertEqual(len(cols), 21)
                        votes = [sum(c["powers"][::2]) > sum(c["powers"][1::2]) for c in cols]
                        low = sum(votes[:7]) >= 4 and sum(votes[14:]) >= 4
                    r = row["results"]
                    self.assertEqual(r["flanks"], r["700" if low else "1400"])
                self.assertEqual(clip["unprocessed"], gaps(start,end,spans))
            for key in ("overall","high","lower"):
                selected = [r for r in rows if key=="overall" or (key=="high") == (r["expectedHz"]>700)]
                self.assertEqual(group[key], evaluate(selected))
            s = group["overall"]
            expected = {"flute36":(120,19,16,87,15), "flute72":(117,20,17,92,16),
                        "violin":(850,96,55,249,65)}
            self.assertEqual((s["total"],s["conflicts"],s["atRisk"],s["modes"]["flanks"]["matches"],
                              group["high"]["modes"]["flanks"]["matches"]), expected[name])
            self.assertEqual((s["recoverable"],s["changed"]), (0,0))
        self.assertEqual(set(report["groups"]), {"flute36","flute72","violin"})
        all_rows = [(c["id"], r) for g in report["groups"].values()
                    for c in g["excerpts"] for r in c["rows"]]
        high = [(key,r) for key,r in all_rows if r["results"]["flanks"]["outcome"]=="octaveHigh"]
        self.assertEqual(len(high), 1)
        key, row = high[0]
        self.assertEqual((key,row["center"],row["midi"]), ("2659",[760798,762846],62))
        self.assertEqual(row["results"]["700"],row["results"]["1400"])
        self.assertIsNone(row["conflict"])
        self.assertEqual(sum(r["results"]["flanks"]["outcome"]=="octaveLow" for _,r in all_rows), 30)
