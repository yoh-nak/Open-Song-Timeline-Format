# SPDX-License-Identifier: MIT
import math
import unittest

from onset_ms_correlation import LONG, RollingStereo, RollingStereoBlocks, matched, stereo_measurement


class StereoDuration(unittest.TestCase):
    def test_full_and_startup(self):
        _, x, y = list(matched(8130))[1]
        for rate, depth in ((44100, 6), (48000, 7)):
            timed = RollingStereo(500, duration_ms=300, sample_rate=rate)
            fixed = RollingStereo(500, depth, sample_rate=rate)
            for i in range(depth + 2):
                right = y if i % 2 else x
                pos = 1000 + i*LONG
                row = timed.process(x, right, pos)
                ref = fixed.process(x, right, pos)
                self.assertNotIn("requestedMs", ref)
                self.assertEqual({k: row[k] for k in ref}, ref)
                self.assertEqual(row["requestedMs"], 300)
                self.assertEqual(row["plannedFrames"], depth*LONG)
                self.assertEqual(row["plannedMs"], depth*LONG*1000/rate)
                self.assertAlmostEqual(row["roundingErrorMs"], row["plannedMs"]-300)
                self.assertEqual(row["measuredMs"], min(i+1, depth)*LONG*1000/rate)
                self.assertEqual(row["historyComplete"], i+1 >= depth)
                self.assertAlmostEqual(stereo_measurement(row)["durationSeconds"]*1000,
                                       row["measuredMs"])
            timed.reset()
            self.assertFalse(timed.process(x, x, 0)["historyComplete"])

    def test_boundary(self):
        x = [0.]*LONG
        for ms, count in ((.1, 1), (math.nextafter(64., 0.), 1), (64, 2),
                          (math.nextafter(64., 65.), 2), (128., 3)):
            t = RollingStereo(500, sample_rate=48000, duration_ms=ms)
            row = t.process(x, x, 0)
            self.assertEqual(row["requestedWindows"], count)
            if ms == 128:
                self.assertEqual(row["roundingErrorMs"], 0.)

    def test_blocks(self):
        _, x, y = list(matched(8120))[1]
        for rate in (44100, 48000):
            for ms in (1, 64, 100.5, 300):
                t = RollingStereoBlocks(500, duration_ms=ms, sample_rate=rate)
                direct = RollingStereo(500, duration_ms=ms, sample_rate=rate)
                a, b = x*8 + x[:13], y*8 + y[:13]
                rows = []
                for i in range(0, len(a), 127):
                    rows.extend(t.process(a[i:i+127], b[i:i+127], 9000+i))
                self.assertEqual(rows, [direct.process(x, y, 9000+i*LONG) for i in range(8)])
                self.assertEqual(t.reset(), [9000+8*LONG, 9013+8*LONG])
                self.assertEqual(t.process(x, y, 9000), rows[:1])

    def test_bad_spec(self):
        for cls in (RollingStereo, RollingStereoBlocks):
            for ms in (None, 0, -1, True, math.nan, math.inf, "300", 10**400):
                with self.assertRaises(ValueError):
                    cls(500, duration_ms=ms)
            with self.assertRaises(ValueError):
                cls(500, 2, duration_ms=100)
