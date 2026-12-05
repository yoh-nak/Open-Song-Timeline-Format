# SPDX-License-Identifier: MIT
from array import array
from pathlib import Path
import sys
import unittest

from portable_dsp_sample_peak_limiter import SamplePeakLimiter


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

    @unittest.skipUnless(len(sys.argv) == 3, "Requires an older library with no limiter.")
    def test_missing_limiter_symbols_in_older_abi_version_one(self):
        with self.assertRaisesRegex(RuntimeError, "does not expose the sample-peak limiter API"):
            SamplePeakLimiter(legacy_library, sample_rate_hz=48000, max_block_frames=2, channels=2)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [OLDER_LIBRARY]")
    library = Path(sys.argv[1]).resolve(strict=True)
    legacy_library = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
