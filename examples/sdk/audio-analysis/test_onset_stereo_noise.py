# SPDX-License-Identifier: MIT
import itertools
import math
import random
import unittest

from onset_causal_noise import LONG, StereoBlockTracker, Tracker


class StereoNoise(unittest.TestCase):
    def test_mono_parity(self):
        rng = random.Random(8130)
        n = 4 * LONG + 137
        x = [rng.uniform(-1, 1) for _ in range(n)]
        y = [rng.uniform(-1, 1) for _ in range(n)]
        zero = [0.] * n
        for hz in (330, 500, 700):
            for left, right in ((x, y), (x, zero), (zero, y), (zero, zero),
                                (x, [-v for v in x]), (x, [v / 10 for v in x])):
                expected = []
                for channel in (left, right):
                    mono = Tracker(hz)
                    expected.append([mono.process(channel[i:i + LONG], 9000 + i)
                                     for i in range(0, 4 * LONG, LONG)])
                for sizes in ((64,), (0, 127, 4097, 9), (n,)):
                    t = StereoBlockTracker(hz)
                    rows = []
                    i = 0
                    for size in itertools.cycle(sizes):
                        j = min(i + size, n)
                        rows.extend(t.process(left[i:j], right[i:j], 9000 + i))
                        self.assertEqual(len(rows), j // LONG)
                        i = j
                        if i == n:
                            break
                    for row, a, b in zip(rows, *expected, strict=True):
                        self.assertEqual(row, dict(a, power={"L": a["power"], "R": b["power"]}))
                    self.assertEqual(t.reset(), [9000 + 4 * LONG, 9000 + n])

    def test_power_ratio_and_silent_seek(self):
        t = StereoBlockTracker(440)
        x = [math.sin(i / 9) for i in range(3 * LONG + 7)]
        for row in t.process(x, [v / 10 for v in x], 80):
            for method, values in row["power"]["L"].items():
                for lval, rval in zip(values, row["power"]["R"][method], strict=True):
                    self.assertAlmostEqual(10 * math.log10(lval / rval), 20, places=6)
        self.assertEqual(t.reset(), [80 + 3 * LONG, 87 + 3 * LONG])
        row, = t.process([0.] * LONG, x[:LONG], 5)
        self.assertEqual(row["historyWindows"], 1)
        self.assertEqual(row["frames"], [5, 5 + LONG])
        self.assertEqual(row["power"]["R"], Tracker(440).process(x[:LONG], 5)["power"])
        for values in row["power"]["L"].values():
            self.assertEqual(values, (0.,) * 4)
        self.assertIsNone(t.reset())

    def test_atomic_retry(self):
        t = StereoBlockTracker(500)
        ref = StereoBlockTracker(500)
        for tracker in (t, ref):
            tracker.process([.1] * (LONG + 1), [.2] * (LONG + 1), 0)
        pos = LONG + 1
        x = [math.sin(i) for i in range(2 * LONG - 1)]
        for left, right, start in ((x, x[:-1], pos), (x, x, pos + 1),
                                   ([math.nan], [0.], pos), (x, x[:-1] + [math.inf], pos),
                                   (x, x[:LONG - 1] + [1e180] * LONG, pos)):
            with self.assertRaises((ValueError, OverflowError)):
                t.process(left, right, start)
        self.assertEqual(t.process(x, x, pos), ref.process(x, x, pos))
