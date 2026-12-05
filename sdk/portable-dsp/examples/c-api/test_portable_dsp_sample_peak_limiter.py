# SPDX-License-Identifier: MIT
from array import array
from pathlib import Path
import sys
import unittest

from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter, SamplePeakLimiter


class SamplePeakLimiterTests(unittest.TestCase):
    def create(self, **settings):
        return SamplePeakLimiter(library, sample_rate_hz=48000, max_block_frames=2, channels=2, **settings)

    def test_release_carries_across_calls_and_reset(self):
        with self.create(release_frames=2) as limiter:
            continuous = array("f", [2, -4, 0.25, -0.5])
            limiter.process(continuous)
            self.assertEqual(continuous[:2], array("f", [0.5, -1]))
            self.assertAlmostEqual(continuous[2], 0.1362755, places=6)
            self.assertAlmostEqual(continuous[3], -0.2725510, places=6)
            limiter.reset()
            split = array("f", [2, -4, 0.25, -0.5])
            limiter.process(memoryview(split)[:2])
            limiter.process(array("f"))
            limiter.process(memoryview(split)[2:])
            self.assertEqual(split, continuous)
            limiter.reset()
            quiet = array("f", [0.25, -0.5])
            limiter.process(quiet)
            self.assertEqual(quiet, array("f", [0.25, -0.5]))

    def test_numeric_failure_preserves_the_entire_block_and_gain(self):
        with self.create(release_frames=2) as limiter, self.create(release_frames=2) as control:
            for processor in (limiter, control):
                processor.process(array("f", [2, -4]))
            invalid = array("f", [16, -16, 0, float("inf")])
            original = invalid.tobytes()
            with self.assertRaises(ArithmeticError):
                limiter.process(invalid)
            self.assertEqual(invalid.tobytes(), original)
            actual = array("f", [0.25, -0.5])
            expected = array("f", actual)
            limiter.process(actual)
            control.process(expected)
            self.assertEqual(actual, expected)

    def test_invalid_parameters_and_buffers(self):
        for settings in ({"ceiling_db": 1}, {"ceiling_db": float("nan")},
                         {"release_frames": -1}, {"release_frames": 1 << 100}):
            with self.subTest(settings=settings), self.assertRaises(ValueError):
                self.create(**settings)
        with self.create() as limiter:
            with self.assertRaises(ValueError):
                limiter.process(array("f", [1]))
            with self.assertRaises(ValueError):
                limiter.process(array("f", [1] * 6))
            with self.assertRaises(TypeError):
                limiter.process(memoryview(array("f", [1, 1])).toreadonly())
        with self.assertRaises(RuntimeError):
            limiter.reset()

    @unittest.skipUnless(len(sys.argv) >= 3 and sys.argv[2] != "-", "Requires an older library with no limiter.")
    def test_missing_limiter_symbols_in_older_abi_version_one(self):
        with self.assertRaisesRegex(RuntimeError, "does not expose the sample-peak limiter API"):
            SamplePeakLimiter(legacy_library, sample_rate_hz=48000, max_block_frames=2, channels=2)


class LookaheadLimiterTests(unittest.TestCase):
    def create(self, path=None, **settings):
        return LookaheadSamplePeakLimiter(
            library if path is None else path, sample_rate_hz=48000, max_block_frames=3, channels=2,
            **({"lookahead_frames": 2, "max_history_bytes": 1024} | settings),
        )

    def test_process_drain_and_reset(self):
        with self.create() as limiter:
            self.assertEqual(limiter.latency_frames, 2)
            tail = array("f", [99] * 6)
            self.assertEqual(limiter.drain(tail), 0)
            samples = array("f", [0.5, 0.25, 0.5, -0.25, 4, 2])
            limiter.process(memoryview(samples)[:4])
            limiter.process(memoryview(samples)[4:])
            self.assertEqual(samples, array("f", [0, 0, 0, 0, 0.125, 0.0625]))
            self.assertEqual(limiter.drain(array("f")), 0)
            self.assertEqual(limiter.drain(memoryview(tail)[:2]), 1)
            with self.assertRaises(ValueError):
                limiter.process(array("f", [1, 1]))
            self.assertEqual(limiter.drain(memoryview(tail)[2:]), 1)
            self.assertEqual(limiter.drain(memoryview(tail)[4:]), 0)
            self.assertEqual(tail, array("f", [0.125, -0.0625, 1, 0.5, 99, 99]))
            limiter.reset()
            limiter.process(memoryview(samples)[4:])
            self.assertEqual(samples[4:], array("f", [0, 0]))
        with self.assertRaises(RuntimeError):
            limiter.drain(tail)

    def test_reject_out_of_range_preparation_or_output(self):
        for settings in ({"lookahead_frames": 0}, {"lookahead_frames": 1 << 100},
                         {"max_history_bytes": 1}, {"max_history_bytes": 1 << 100}):
            with self.subTest(settings=settings), self.assertRaises(ValueError):
                self.create(**settings)
        with self.create() as limiter:
            limiter.process(array("f", [1, 0.5]))
            for count in (3, 8):
                tail = array("f", [99] * count)
                with self.subTest(count=count), self.assertRaises(ValueError):
                    limiter.drain(tail)
                self.assertEqual(tail, array("f", [99] * count))
            valid = array("f", [99] * 4)
            self.assertEqual(limiter.drain(valid), 2)
            self.assertEqual(valid, array("f", [0, 0, 1, 0.5]))

    @unittest.skipUnless(len(sys.argv) == 4, "Requires an older zero-lookahead limiter library.")
    def test_older_abi_version_one_can_still_process_without_lookahead(self):
        with SamplePeakLimiter(zero_lookahead_library, sample_rate_hz=48000, max_block_frames=1, channels=2) as old:
            samples = array("f", [2, -4])
            old.process(samples)
            self.assertEqual(samples, array("f", [0.5, -1]))
        with self.assertRaisesRegex(RuntimeError, "does not expose the lookahead sample-peak limiter API"):
            self.create(zero_lookahead_library)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3, 4):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [NO_LIMITER_LIBRARY|- [ZERO_LOOKAHEAD_LIBRARY]]")
    library = Path(sys.argv[1]).resolve(strict=True)
    legacy_library = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) >= 3 and sys.argv[2] != "-" else None
    zero_lookahead_library = Path(sys.argv[3]).resolve(strict=True) if len(sys.argv) == 4 else None
    unittest.main(argv=[sys.argv[0]])
