# SPDX-License-Identifier: MIT
import json
import math
import os
from pathlib import Path
import unittest

from onset_period_limits import LIMITS, LONG, choices, dominant, excerpt, manifest, summarize
from onset_tone_controls import period, period_minima


class PeriodLimits(unittest.TestCase):
    def test_strict_first_and_fallback(self):
        early, late = dict(difference=0.2), dict(difference=0.09)
        r = choices([early, late])
        self.assertIs(r["default"], late)
        self.assertIs(r["direct0.2"], late)
        self.assertIs(r["direct0.3"], early)
        self.assertIs(r["fallback0.3"], late)
        self.assertIsNone(choices([dict(difference=0.1)])["default"])
        self.assertIs(choices([early])["fallback0.3"], early)

    def test_peak_guard(self):
        weak, strong = dict(difference=0.18, hz=220), dict(difference=0.07, hz=110)
        self.assertIs(choices([weak], 221)["guard0.2"], weak)
        self.assertIsNone(choices([weak], 440)["guard0.2"])
        self.assertIsNone(choices([weak])["guard0.2"])
        self.assertIs(choices([weak, strong], 220)["guard0.2"], strong)
        self.assertIsNone(dominant([0.0]*LONG))
        with self.assertRaises(ValueError):
            dominant([0.0])

    def test_inputs(self):
        for x in ([0.0], [math.nan]*LONG, [math.inf]*LONG):
            with self.assertRaises(ValueError):
                period(x)
        self.assertTrue(all(v is None for v in choices(list(period_minima([0.0]*LONG))).values()))

    def test_direction(self):
        def row(a, b):
            return dict(results={k: dict(outcome=a if k=="default" else b) for k in choices([])})
        s = summarize([row("within25","octaveHigh"), row("missing","within25"),
                       row("octaveLow","octaveLow"), row("missing","other")])["direct0.2"]
        self.assertEqual((s["lost"], s["newOctaves"], s["recovered"]), (1, 1, 1))

    @unittest.skipUnless(os.getenv("OSTF_PERIOD_LIMITS"), "needs measured limits")
    def test_paired_counts(self):
        d = json.loads(Path(os.environ["OSTF_PERIOD_LIMITS"]).read_bytes())
        seen = set()
        for split in d["splits"].values():
            rows = []
            for c in split["excerpts"]:
                a,b = c["requested"]
                key = c["wavSha256"], a
                self.assertNotIn(key, seen)
                seen.add(key)
                for start, end in sorted(c["unprocessed"]+[r["processed"] for r in c["rows"]]):
                    self.assertEqual(start, a)
                    self.assertGreater(end, start)
                    a = end
                self.assertEqual(a,b)
                rows.extend(c["rows"])
            self.assertEqual(len(rows), split["total"])
            self.assertEqual(summarize(rows), split["summary"])
            for r in rows:
                results = r["results"]
                for limit in LIMITS:
                    expected = results["default"]
                    if expected["estimate"] is None:
                        expected = results[f"direct{limit}"]
                    self.assertEqual(results[f"fallback{limit}"], expected)
                    guarded = results[f"guard{limit}"]
                    if results["default"]["estimate"] is not None:
                        self.assertEqual(guarded, results["default"])
                    elif guarded["estimate"]:
                        self.assertEqual(guarded, expected)
                        ratio = guarded["estimate"]["hz"]/r["dominantHz"]
                        self.assertLessEqual(abs(1200*math.log2(ratio)), 50)
        self.assertEqual(len(seen), 16)
        for name, expected in (("prior", 22), ("separate", 30)):
            guard = d["splits"][name]["summary"]["guard0.3"]
            self.assertEqual((guard["recovered"], guard["lost"], guard["newOctaves"]),
                             (expected, 0, 0))
        self.assertEqual(d["splits"]["separate"]["total"], 416)
        self.assertEqual(d["splits"]["prior"]["total"], 370)

    @unittest.skipUnless(os.getenv("OSTF_PERIOD_LIMITS") and os.getenv("OSTF_GROWTH_MUSICNET"),
                         "needs local WAV and CSV pairs")
    def test_replay(self):
        d = json.loads(Path(os.environ["OSTF_PERIOD_LIMITS"]).read_bytes())
        c = d["splits"]["separate"]["excerpts"][0]
        take, = [t for name in ("musicnet","strings","transients","balanced")
                 for t in manifest(name+".json") if t["id"] == c["id"]]
        self.assertEqual(excerpt(Path(os.environ["OSTF_GROWTH_MUSICNET"]), take, c["requested"][0]), c)
