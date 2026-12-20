# SPDX-License-Identifier: MIT
import cmath
import math
import os
from pathlib import Path
import unittest

from onset_phase import (HOP, MIN_RADIANS, RATE, SIZE, SPACING, additions, evidence,
                         residual, study)


class TestPhase(unittest.TestCase):
    def test_wrapping_and_constant_advance(self):
        a, b, c = (cmath.exp(1j*(2.9+2.7*i)) for i in range(3))
        self.assertAlmostEqual(residual(a, b, c), 0)
        self.assertAlmostEqual(residual(a, b, c*cmath.exp(1j*(2*math.pi-0.7))), 0.7)

    def test_harmonic_jump(self):
        peak = 4*HOP
        def signal(jump):
            data = []
            for i in range(8*HOP):
                angle = 2*math.pi*10*i/SIZE + (jump if i >= peak else 0)
                data.append(0.5*math.cos(angle)+0.2*math.cos(2*angle))
            return data
        steady = evidence(signal(0), peak)
        self.assertLess(steady["radians"], 1e-6)
        changed = evidence(signal(1.2), peak)
        self.assertGreater(changed["radians"], MIN_RADIANS)
        self.assertEqual([p["order"] for p in changed["partials"]], [1, 2])
        self.assertIsNone(changed["confidence"])
        self.assertIsNone(evidence([0.0]*(8*HOP), peak)["radians"])
        with self.assertRaises(ValueError):
            evidence(signal(0), 0)

    def test_control_budget_and_spacing(self):
        def candidate(frame, height, value):
            return dict(frame=frame, relativeHeight=height, evidence=dict(radians=value))
        data = [candidate(0, 0.8, MIN_RADIANS), candidate(SPACING-1, 0.7, 1.0),
                candidate(3*SPACING, 0.9, None)]
        result = additions(data)
        self.assertEqual(result["phase"], [SPACING-1])
        self.assertEqual(result["height"], [3*SPACING])
        self.assertEqual(additions(data[2:])["phase"], [])

    @unittest.skipUnless(os.getenv("OSTF_MUSICNET"), "requires four MusicNet pairs")
    def test_recordings(self):
        report = study(Path(os.environ["OSTF_MUSICNET"]))
        summary = report["overall"][1]
        self.assertEqual(summary["repeats"], 27)
        for name, expected in (("guarded", (195, 43, 20)), ("height", (202, 63, 20)),
                               ("phase", (206, 59, 22))):
            self.assertEqual(tuple(summary[name][k] for k in ("tp", "fp", "matches")), expected)
        for row in report["recordings"]:
            self.assertEqual([e["frame"] for e in row["repeatLevels"]], row["repeats"])
            self.assertTrue(set(row["shallow"]) <= set(row["repeats"]))
            self.assertGreaterEqual(row["processed"][0], 60*RATE)
            self.assertEqual(len(row["additions"]["height"]), len(row["additions"]["phase"]))
            for name, result in row["methods"].items():
                self.assertEqual(result["detected"], sorted(row["base"]+row["additions"][name]))
                for score in result["scores"]:
                    self.assertEqual(score["tp"]+score["fn"], len(row["reference"]))
                    self.assertEqual(score["tp"]+score["fp"], len(result["detected"]))
