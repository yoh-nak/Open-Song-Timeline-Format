# SPDX-License-Identifier: MIT
import itertools
import math
import unittest

from onset_ms_correlation import LONG, RollingStereo, RollingStereoBlocks, matched


class RollingBlockTests(unittest.TestCase):
    def test_partition_parity(self):
        _, x, y = list(matched(8130))[1]
        z = [0.] * LONG
        a = x + y + x + z + x + y[:137]
        b = x + y + [-v for v in x] + y + z + x[:137]
        start = 9000
        for hz in (330, 500, 700):
            for depth in (1, 3, 8):
                ref = RollingStereo(hz, depth, min_power=1e-12)
                expected = [ref.process(a[i:i+LONG], b[i:i+LONG], start+i)
                            for i in range(0, 5*LONG, LONG)]
                for sizes in ((1,), (64,), (127,), (2048,), (4097,),
                              (0, 7, 2041, 319, 8192, 1), (len(a),)):
                    with self.subTest(hz=hz, depth=depth, sizes=sizes):
                        t = RollingStereoBlocks(hz, depth, min_power=1e-12)
                        rows = []
                        i = 0
                        for size in itertools.cycle(sizes):
                            j = min(i+size, len(a))
                            rows.extend(t.process(a[i:j], b[i:j], start+i))
                            self.assertEqual(len(rows), j//LONG)
                            tail = [start+j-j%LONG, start+j] if j%LONG else None
                            self.assertEqual(t.pending_frames(), tail)
                            i = j
                            if i == len(a):
                                break
                        self.assertEqual(rows, expected)
                        self.assertEqual(t.reset(), [19240, 19377])
                        self.assertIsNone(t.reset())

    def test_seek_and_ownership(self):
        t = RollingStereoBlocks(440, 3)
        self.assertEqual(t.process([], [], 77), [])
        x = [0.] * (LONG-1)
        t.process(x, x, 9000)
        x[500] = 1.
        t.pending_frames()[0] = 0
        self.assertEqual(t.pending_frames(), [9000, 9000+LONG-1])
        row, = t.process([0.]*2, [0.]*2, 9000+LONG-1)
        self.assertEqual(row["bands"][0]["leftPower"], 0.)
        self.assertEqual(t.reset(), [9000+LONG, 9001+LONG])
        y = x + [0.]
        self.assertEqual(t.process(y, y, 15), [RollingStereo(440, 3).process(y, y, 15)])
        self.assertIsNone(t.pending_frames())

    def test_atomic_retry(self):
        t = RollingStereoBlocks(500, 3)
        ref = RollingStereoBlocks(500, 3)
        x = [math.sin(i) for i in range(LONG+1)]
        for obj in (t, ref):
            obj.process(x, x, 0)
        i = len(x)
        for bad in (True, -1, i-1, i+1, float(i)):
            with self.assertRaises(ValueError):
                t.process(x, x, bad)
        for a, b in ((x, x[:-1]), (x, x[:-1]+[math.nan]),
                     ([1.]*(2*LONG-1), x[:LONG-1]+[1e180]*LONG)):
            with self.assertRaises((ValueError, OverflowError)):
                t.process(a, b, i)
            self.assertEqual(t.pending_frames(), [LONG, i])
        self.assertEqual(t.process(x, x, i), ref.process(x, x, i))
