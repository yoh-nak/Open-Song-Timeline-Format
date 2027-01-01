# SPDX-License-Identifier: MIT
import math
import unittest

from onset_ms_correlation import LONG, RollingStereo, local_stereo, matched


class RollingTests(unittest.TestCase):
    def test_gain_polarity_silence(self):
        _, x, _ = next(matched(8130))
        gains = [(1, 1), (.5, -.5), (1, 0), (0, 1), (0, 0), (1, -1), (1, 1)]
        for hz in (330, 500, 700):
            for depth in (1, 2, 3, 8):
                t = RollingStereo(hz, depth)
                for i, (l, r) in enumerate(gains):
                    start = 9000 + i * LONG
                    row = t.process([v*l for v in x], [v*r for v in x], start)
                    pairs = gains[max(0, i+1-depth):i+1]
                    n = len(pairs)
                    self.assertEqual(row["historyWindows"], n)
                    self.assertEqual(row["requestedWindows"], depth)
                    self.assertEqual(row["frames"], [start-(n-1)*LONG, start+LONG])
                    self.assertEqual(row["availableAtFrame"], start+LONG)
                    a = sum(u*u for u,v in pairs)
                    b = sum(v*v for u,v in pairs)
                    c = sum(u*v for u,v in pairs)
                    for band in row["bands"]:
                        if a*b:
                            self.assertAlmostEqual(band["correlation"], c/math.sqrt(a*b))
                        else:
                            self.assertIsNone(band["correlation"])
                        if a+b:
                            self.assertAlmostEqual(band["retained"], .5+c/(a+b))
                        else:
                            self.assertIsNone(band["retained"])

    def test_floor_after_pooling(self):
        _, x, _ = next(matched(8150))
        p = local_stereo(x, x, 0, 500)["bands"][0]["leftPower"]
        t = RollingStereo(500, 2, min_power=.5*p)
        y = [v/2 for v in x]
        first = t.process(y, [-v for v in y], 0)
        self.assertEqual(first["bands"][0]["correlationStatus"], "belowFloor")
        second = t.process(x, x, LONG)
        self.assertAlmostEqual(second["bands"][0]["correlation"], .6)
        self.assertAlmostEqual(second["bands"][0]["leftPower"], .625*p)
        third = t.process([0.]*LONG, [0.]*LONG, 2*LONG)
        self.assertEqual(third["bands"][0]["correlationStatus"], "measured")

    def test_single_retry_seek(self):
        _, x, y = list(matched(1))[1]
        t = RollingStereo(440, 2)
        first = t.process(x, y, 42)
        self.assertEqual(first["bands"], local_stereo(x, y, 42, 440)["bands"])
        first["bands"].clear()
        for pos, a in ((42, x), (43+LONG, x), (42+LONG, x[:-1]),
                       (42+LONG, [math.nan]*LONG)):
            with self.assertRaises(ValueError):
                t.process(a, y, pos)
        self.assertEqual(t.process(x, y, 42+LONG)["bands"], local_stereo(x,y,42,440)["bands"])
        t.reset()
        self.assertEqual(t.process(y, x, 0)["bands"], local_stereo(y,x,0,440)["bands"])
        for depth in (0, -1, 1.5, True):
            with self.assertRaises(ValueError):
                RollingStereo(500, depth)
