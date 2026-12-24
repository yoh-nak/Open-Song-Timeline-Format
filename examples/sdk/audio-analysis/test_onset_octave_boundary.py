# SPDX-License-Identifier: MIT
import json
import os
from pathlib import Path
import unittest

from onset_noise_peaks import masked_fit
from onset_octave_boundary import FIRST, LIMITS, LONG, SHAPES, analyze, measure, windows


class BoundaryTests(unittest.TestCase):
    def test_search_limit(self):
        for value in (0, -1, FIRST+1, True, 4.5):
            with self.assertRaises(ValueError):
                masked_fit([0.0]*LONG, search_bin=value)

    def test_paired_search(self):
        blocks = windows(37, next(iter(SHAPES)), 4704, 1, 90)
        before = [x.copy() for x in blocks]
        old = measure(blocks, FIRST)
        self.assertEqual(old["steady"]["outcome"], "missing")
        new = measure(blocks, LIMITS["extended"])
        self.assertEqual(new["native"]["outcome"], "within25")
        self.assertEqual(new["steady"]["outcome"], "within25")
        self.assertEqual(blocks, before)
        self.assertEqual(analyze(blocks[1]), analyze(blocks[1], search_bin=FIRST))

    @unittest.skipUnless(os.getenv("OSTF_BOUNDARY"), "run onset_octave_boundary.py first")
    def test_grid(self):
        report = json.loads(Path(os.environ["OSTF_BOUNDARY"]).read_text())
        groups = {g["carrierHz"]: g for g in report["groups"]}
        self.assertEqual(set(groups), {4704, None, 4950, 5000, 5020, 5050, 5292})
        for carrier, group in groups.items():
            rows = group["rows"]
            size = 72 if carrier else 9
            self.assertEqual(len(rows), size)
            self.assertEqual(len({(r["seed"], r["shape"], r["gapBins"], r["phaseDeg"])
                                  for r in rows}), size)
            for metric in ("native", "steady"):
                for mode in LIMITS:
                    outcomes = [r[mode][metric]["outcome"] for r in rows]
                    self.assertEqual(group["counts"][mode][metric],
                                     {k: outcomes.count(k) for k in set(outcomes)})
                self.assertEqual(group["counts"]["extended"][metric], {"within25": size})
                expected = "within25"
                if carrier in (4704, 4950, 5000, 5020):
                    expected = "other" if metric == "native" else "missing"
                self.assertEqual(group["counts"]["default"][metric], {expected: size})

    @unittest.skipUnless(os.getenv("OSTF_BOUNDARY") and os.getenv("OSTF_OCTAVE_PROBE"),
                         "needs both reports")
    def test_prior_observations(self):
        old = json.loads(Path(os.environ["OSTF_OCTAVE_PROBE"]).read_text())
        report = json.loads(Path(os.environ["OSTF_BOUNDARY"]).read_text())
        def key(row):
            return tuple(row[k] for k in ("seed", "shape", "gapBins", "phaseDeg"))
        lookup = {key(r): r for r in old["centers"] if r["expectedHz"] == 294}
        self.assertEqual(len(lookup), 72)
        for r in report["groups"][0]["rows"]:
            previous = lookup[key(r)]
            steady = previous["scenes"]["steady"]
            self.assertEqual(r["default"]["native"], previous["native"])
            self.assertEqual(r["default"]["steady"], steady["symmetric"])
            for side in ("left", "right"):
                self.assertEqual(r["default"][side], steady[side])
