# SPDX-License-Identifier: MIT
import itertools
import math
import random
import unittest

from onset_causal_noise import BlockTracker, LONG, Tracker


class NoiseBlocks(unittest.TestCase):
    def test_partition_invariance(self):
        start = 12345
        rng = random.Random(8130)
        x = [rng.uniform(-1, 1) for _ in range(6 * LONG + 137)]
        for hz in (330, 500, 700):
            direct = Tracker(hz)
            expected = [direct.process(x[i:i + LONG], start + i)
                        for i in range(0, 6 * LONG, LONG)]
            for sizes in ((1,), (64,), (127,), (512,), (2048,), (4097,),
                          (0, 7, 2041, 319, 8192, 1), (len(x),)):
                with self.subTest(hz=hz, sizes=sizes):
                    t = BlockTracker(hz)
                    rows = []
                    pos = 0
                    for size in itertools.cycle(sizes):
                        block = x[pos:pos + size]
                        rows.extend(t.process(block, start + pos))
                        pos += len(block)
                        self.assertEqual(len(rows), pos // LONG)
                        if pos == len(x):
                            break
                    self.assertEqual(rows, expected)
                    self.assertEqual(t.reset(), [start + 6 * LONG, start + len(x)])
                    self.assertIsNone(t.reset())

    def test_seek_discards_history_and_tail(self):
        t = BlockTracker(440)
        t.process([math.sin(i) for i in range(3 * LONG + 1)], 300)
        self.assertEqual(t.reset(), [300 + 3 * LONG, 301 + 3 * LONG])
        self.assertEqual(t.process([0.] * LONG, 10), [Tracker(440).process([0.] * LONG, 10)])
        self.assertIsNone(t.reset())

    def test_short_empty_and_owned_samples(self):
        t = BlockTracker(440)
        self.assertEqual(t.process([], 42), [])
        x = [0.] * (LONG - 1)
        self.assertEqual(t.process(x, 0), [])
        x[500] = 1.
        self.assertEqual(t.process([0.], LONG - 1), [Tracker(440).process([0.] * LONG, 0)])
        t.process(x, LONG)
        self.assertEqual(t.reset(), [LONG, 2 * LONG - 1])

    def test_rejected_block_can_be_retried(self):
        t = BlockTracker(440)
        t.process([0.], 0)
        for bad in (-1, 0, 2, True, 1.0):
            with self.assertRaises(ValueError):
                t.process([1.], bad)
        for bad in (math.inf, math.nan, 1e180):
            with self.assertRaises((ValueError, OverflowError)):
                t.process([1.] * (LONG - 1) + [bad] * LONG, 1)
        self.assertEqual(t.process([0.] * (LONG - 1), 1),
                         [Tracker(440).process([0.] * LONG, 0)])
