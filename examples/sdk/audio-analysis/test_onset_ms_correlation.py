# SPDX-License-Identifier: MIT
import cmath
import math
import unittest

from onset_causal_noise import LONG, RATE, StereoBlockTracker
from onset_ms_correlation import comparison, local_stereo, matched
from onset_ms_delay import fold_down


class Correlation(unittest.TestCase):
    def test_direct_projection_and_tracker(self):
        _, a, b = list(matched(17))[1]
        for hz in (330, 500, 700):
            result = local_stereo(a, b, 123, hz)
            row, = StereoBlockTracker(hz, basis="MS").process(a, b, 123)
            self.assertEqual(result["frames"], [123, 123 + LONG])
            self.assertEqual(result["availableAtFrame"], 123 + LONG)
            for band, ref in zip(result["bands"], fold_down(row)["bands"], strict=True):
                k = round(band["order"] * hz * LONG / RATE)
                cross = left = right = 0.
                for d in (-5, -4, -3, 3, 4, 5):
                    kernel = [math.sin(math.pi*i/LONG)**2 * cmath.exp(-2j*math.pi*(k+d)*i/LONG)
                              for i in range(LONG)]
                    x, y = [sum(z*w for z, w in zip(v, kernel)) for v in (a, b)]
                    cross += (x*y.conjugate()).real
                    left += abs(x)**2
                    right += abs(y)**2
                self.assertAlmostEqual(band["correlation"], cross/math.sqrt(left*right), places=11)
                self.assertAlmostEqual(band["retained"], ref["retained"], places=12)

    def test_channel_floor(self):
        _, x, _ = next(matched(5))
        for gain, state in ((0., "silentChannel"), (1e-8, "belowFloor"), (.5, "measured")):
            for b in local_stereo(x, [v*gain for v in x], 0, 440, min_power=1e-12)["bands"]:
                self.assertEqual(b["status"], "measured")
                self.assertEqual(b["correlationStatus"], state)
                if gain == .5:
                    self.assertAlmostEqual(b["correlation"], 1.)
                    self.assertAlmostEqual(b["retained"], .9)
                else:
                    self.assertIsNone(b["correlation"])

    def test_matched_power(self):
        rows = list(comparison())
        self.assertEqual(len(rows), 6)
        for mixed in (False, True):
            group = {r["mode"]: r for r in rows if r["invertedTone"] == mixed}
            for row in group.values():
                self.assertAlmostEqual(row["meanPower"], group["shared"]["meanPower"], places=15)
                self.assertEqual(row["windows"], 64 if mixed else 32)
            self.assertEqual(group["inverted"]["pooledRetained"], 0.)
            self.assertAlmostEqual(group["inverted"]["meanCorrelation"], -1.)
            if not mixed:
                self.assertEqual(group["shared"]["pooledRetained"], 1.)
                self.assertLess(abs(group["independent"]["meanCorrelation"]), .1)

    def test_bad_inputs(self):
        x = [0.] * LONG
        for a, b, start, hz, floor in ((x, x[:-1], 0, 500, 0), (x, x, -1, 500, 0),
                                       (x, x, 0, 720, 0), (x, x, 0, 500, math.nan),
                                       (x, [math.inf]*LONG, 0, 500, 0)):
            with self.assertRaises(ValueError):
                local_stereo(a, b, start, hz, min_power=floor)
