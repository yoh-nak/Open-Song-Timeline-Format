# SPDX-License-Identifier: MIT
import math
import unittest

from onset_causal_noise import LONG, METHODS, StereoBlockTracker
from onset_ms_delay import fold_down, probe


class FoldDown(unittest.TestCase):
    def test_delay_sweep(self):
        for offset in (-4, 4):
            for delay in (0, 1, 8, 16, 32, 64, -16):
                bins, rows = probe(delay, offset)
                self.assertEqual(len(rows), 3)
                for i, row in enumerate(rows):
                    for method in METHODS:
                        result = fold_down(row, method)
                        start = 9000 + i * LONG
                        self.assertEqual(result["frames"], [start, start + LONG])
                        self.assertEqual(result["availableAtFrame"], start + LONG)
                        for k, band in zip(bins, result["bands"], strict=True):
                            expected = math.cos(math.pi * k * delay / LONG) ** 2
                            self.assertAlmostEqual(band["retained"], expected, places=12)
                            # Tone amplitude 1/4, mean square 1/32, one of two bands.
                            self.assertAlmostEqual(band["channelMeanPower"], 1/64, places=12)
                            self.assertAlmostEqual(band["monoPower"], expected/64, places=12)

    def test_direct_mono(self):
        from onset_causal_noise import Tracker
        a = [math.sin(i*i) for i in range(LONG)]
        b = [math.cos(i/9) for i in range(LONG)]
        t = StereoBlockTracker(500, basis="MS")
        mono = Tracker(500)
        for i, (x, y) in enumerate(((a, b), (a, a), (b, a), (a, [-v for v in a]))):
            row, = t.process(x, y, i * LONG)
            ref = mono.process([(l+r)/2 for l, r in zip(x, y)], i * LONG)
            for method in METHODS:
                for band, value in zip(fold_down(row, method)["bands"],
                                       ref["power"][method], strict=True):
                    self.assertAlmostEqual(band["monoPower"], value, places=14)

    def test_undefined_and_invalid(self):
        x = [0.] * LONG
        row, = StereoBlockTracker(500, basis="MS").process(x, x, 0)
        for band in fold_down(row)["bands"]:
            self.assertIsNone(band["retained"])
        with self.assertRaises(ValueError):
            fold_down(row, "unknown")
        with self.assertRaises(ValueError):
            fold_down(StereoBlockTracker(500).process(x, x, 0)[0])
        row["power"]["S"]["single"] = (math.nan,) * 4
        with self.assertRaises(ValueError):
            fold_down(row)
