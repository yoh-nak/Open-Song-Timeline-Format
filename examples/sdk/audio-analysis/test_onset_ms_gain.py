# SPDX-License-Identifier: MIT
import cmath
import math
import unittest

from onset_causal_noise import LONG, RATE, StereoBlockTracker
from onset_ms_delay import fold_down
from onset_ms_gain import compare, signals


class GainNoise(unittest.TestCase):
    def test_floor(self):
        x, y = signals(1, 0, 8130)
        row, = StereoBlockTracker(20 * RATE / LONG, basis="MS").process(x, y, 123)
        raw = fold_down(row)
        band = raw["bands"][1]
        self.assertNotIn("status", band)
        floor = band["channelMeanPower"]
        self.assertGreater(floor, 0)
        at = fold_down(row, min_power=floor)
        self.assertEqual(at["bands"][1]["status"], "measured")
        self.assertEqual(at["bands"][1]["retained"], 0)
        above = math.nextafter(floor, math.inf)
        low = fold_down(row, min_power=above)["bands"][1]
        self.assertEqual(low["minPower"], above)
        self.assertEqual(low["channelMeanPower"], floor)
        self.assertEqual(low["status"], "belowFloor")
        self.assertIsNone(low["retained"])
        self.assertEqual(fold_down(row), raw)

    def test_quiet_and_silent(self):
        x, y = signals(.5, 0, 8130)
        t = StereoBlockTracker(20 * RATE / LONG, basis="MS")
        row, = t.process([v * 1e-8 for v in x], [v * 1e-8 for v in y], 0)
        self.assertAlmostEqual(fold_down(row)["bands"][1]["retained"], .1)
        self.assertEqual(fold_down(row, min_power=1e-12)["bands"][1]["status"], "belowFloor")
        row, = t.process([0.] * LONG, [0.] * LONG, LONG)
        for b in fold_down(row, min_power=0)["bands"]:
            self.assertEqual(b["status"], "silent")
            self.assertIsNone(b["retained"])
        for bad in (-1, math.inf, math.nan, True, "0"):
            with self.assertRaises(ValueError):
                fold_down(row, min_power=bad)

    def test_independent_dft(self):
        # Direct periodic Hann projections of L, R and arithmetic mono.
        kernels = [[math.sin(math.pi * i / LONG)**2 * cmath.exp(-2j * math.pi * k * i / LONG)
                    for i in range(LONG)] for k in (55, 56, 57, 63, 64, 65)]

        def energy(samples):
            return sum(abs(sum(x * w for x, w in zip(samples, kernel)))**2
                       for kernel in kernels)

        for gain in (1., .5, 0.):
            for sigma in (0., .05, .25):
                mono = stereo = 0.
                for seed in range(8130, 8146):
                    l, r = signals(gain, sigma, seed)
                    mono += energy([(a+b)/2 for a, b in zip(l, r)])
                    stereo += (energy(l) + energy(r)) / 2
                result = compare(gain, sigma)
                self.assertAlmostEqual(result["pooledRetained"], mono / stereo, places=12)
                if sigma == 0:
                    self.assertAlmostEqual(result["ratioOfExpectedPowers"], mono / stereo)
