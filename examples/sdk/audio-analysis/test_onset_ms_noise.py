# SPDX-License-Identifier: MIT
import math
import random
import unittest

from onset_causal_noise import LONG, StereoBlockTracker


class MidSideNoise(unittest.TestCase):
    def test_power_and_balance(self):
        rng = random.Random(8130)
        n = 4 * LONG + 137
        x = [rng.uniform(-1, 1) for _ in range(n)]
        y = [rng.uniform(-1, 1) for _ in range(n)]
        zero = [0.] * n
        for hz in (330, 500, 700):
            for left, right, share in ((x, x, 1.), (x, [-v for v in x], 0.),
                                       (x, zero, .5), (zero, y, .5),
                                       (x, [v / 2 for v in x], .9), (x, y, None)):
                lr = StereoBlockTracker(hz).process(left, right, 9000)
                for size in (127, n):
                    t = StereoBlockTracker(hz, basis="MS")
                    rows = []
                    for i in range(0, n, size):
                        rows.extend(t.process(left[i:i+size], right[i:i+size], 9000+i))
                    self.assertEqual(t.reset(), [9000 + 4 * LONG, 9000 + n])
                    for a, b in zip(lr, rows, strict=True):
                        self.assertEqual(dict(a, power=b["power"]), b)
                        for method in ("single", "trailing", "ema"):
                            for k in range(4):
                                total = sum(a["power"][c][method][k] for c in "LR")
                                m, s = (b["power"][c][method][k] for c in "MS")
                                self.assertGreater(total, 0)
                                self.assertTrue(math.isclose(m + s, total, rel_tol=1e-12))
                                if share is not None:
                                    self.assertAlmostEqual(m / total, share, places=12)
                                    if share in (0., 1.):
                                        self.assertEqual(min(m, s), 0.)

    def test_reset_and_retry(self):
        with self.assertRaises(ValueError):
            StereoBlockTracker(500, basis="unknown")
        t = StereoBlockTracker(500, basis="MS")
        t.process([1.] * 7, [0.] * 7, 5)
        with self.assertRaises(ValueError):
            t.process([0.], [], 12)
        with self.assertRaises(ValueError):
            t.process([0.], [math.nan], 12)
        x = [math.sin(i) for i in range(LONG - 7)]
        row, = t.process(x, x, 12)
        self.assertEqual(row["frames"], [5, 5 + LONG])
        self.assertIsNone(t.reset())
        row, = t.process([0.] * LONG, [0.] * LONG, 0)
        self.assertEqual(row["historyWindows"], 1)
        for c in "MS":
            for values in row["power"][c].values():
                self.assertEqual(values, (0.,) * 4)
