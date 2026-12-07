# SPDX-License-Identifier: MIT
import argparse
from array import array
import ctypes
from pathlib import Path
import sys
import unittest

from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter, SamplePeakLimiter, max_lookahead_frames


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

    def test_planar_zero_lookahead_matches_interleaved_release(self):
        with self.create(release_frames=2) as limiter, self.create(release_frames=2) as control:
            self.assertTrue(limiter.supports_planar)
            left, right = array("f", [2]), array("f", [-4])
            output_left = array("f", [99])
            limiter.process_planar((left, right), (output_left, right))
            self.assertEqual((left[0], output_left[0], right[0]), (2, .5, -1))
            invalid = array("f", [16, 0]), array("f", [-16, float("inf")])
            output = array("f", [99, 98]), array("f", [97, 96])
            with self.assertRaises(ArithmeticError):
                limiter.process_planar(invalid, output)
            self.assertEqual((list(output[0]), list(output[1])), ([99, 98], [97, 96]))
            quiet = array("f", [.25, -.5])
            expected = array("f", [2, -4, .25, -.5])
            control.process(expected)
            limiter.process(quiet)
            self.assertEqual(quiet, expected[2:])

    def test_missing_limiter_symbols_in_older_abi_version_one(self):
        if legacy_library is None:
            self.skipTest("Requires an older library with no limiter.")
        with self.assertRaisesRegex(RuntimeError, "does not expose the sample-peak limiter API"):
            SamplePeakLimiter(legacy_library, sample_rate_hz=48000, max_block_frames=2, channels=2)


class LookaheadLimiterTests(unittest.TestCase):
    def create(self, path=None, **settings):
        return LookaheadSamplePeakLimiter(
            library if path is None else path, sample_rate_hz=48000, max_block_frames=3, channels=2,
            **({"lookahead_frames": 2, "max_history_bytes": 1024} | settings),
        )

    def test_budget_query_matches_creation_and_accepts_zero(self):
        stream = {"sample_rate_hz": 48000, "max_block_frames": 3, "channels": 2}
        budget = 256
        maximum = max_lookahead_frames(library, **stream, max_history_bytes=budget)
        self.assertGreater(maximum, 0)
        with LookaheadSamplePeakLimiter(library, **stream, lookahead_frames=maximum, max_history_bytes=budget) as limiter:
            self.assertEqual(limiter.latency_frames, maximum)
        with self.assertRaises(ValueError):
            LookaheadSamplePeakLimiter(library, **stream, lookahead_frames=maximum + 1, max_history_bytes=budget)
        self.assertEqual(max_lookahead_frames(library, **stream, max_history_bytes=0), 0)
        for overrides in ({"sample_rate_hz": float("nan")}, {"max_block_frames": 0}, {"channels": 0}):
            with self.subTest(overrides=overrides):
                self.assertEqual(max_lookahead_frames(library, **(stream | overrides), max_history_bytes=budget), 0)

    def test_budget_query_rejects_integers_that_would_wrap(self):
        valid = {"sample_rate_hz": 48000, "max_block_frames": 3, "channels": 2, "max_history_bytes": 256}
        too_large = ctypes.c_size_t(-1).value + 1
        for name in ("max_block_frames", "channels", "max_history_bytes"):
            for value in (-1, too_large):
                with self.subTest(name=name, value=value), self.assertRaises(ValueError):
                    max_lookahead_frames(library, **(valid | {name: value}))

    def test_older_abi_one_without_budget_query_still_creates_a_limiter(self):
        path = budgetless_library or interleaved_library
        if path is None:
            self.skipTest("Requires an older ABI 1 library without the budget query.")
        self.assertIsNone(max_lookahead_frames(path, sample_rate_hz=48000, max_block_frames=3, channels=2,
                                               max_history_bytes=256))
        with self.create(path) as limiter:
            self.assertEqual(limiter.latency_frames, 2)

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

    def test_planar_and_interleaved_share_the_lookahead_tail(self):
        with self.create() as limiter:
            self.assertTrue(limiter.supports_planar)
            self.assertTrue(limiter.supports_planar_drain)
            left, right = array("f", [.5, .5, 4]), array("f", [.25, -.25, 2])
            limiter.process_planar((left, right))
            self.assertEqual((list(left), list(right)), ([0, 0, .125], [0, 0, .0625]))
            tail_left, tail_right = array("f", [99, 98]), array("f", [97, 96])
            self.assertEqual(limiter.drain_planar((array("f"), array("f"))), 0)
            with self.assertRaises(ValueError):
                limiter.drain_planar((tail_left, tail_left))
            self.assertEqual((list(tail_left), list(tail_right)), ([99, 98], [97, 96]))
            tail_first = array("f", [99, 99])
            self.assertEqual(limiter.drain(tail_first), 1)
            self.assertEqual(list(tail_first), [.125, -.0625])
            self.assertEqual(limiter.drain_planar((tail_left, tail_right)), 1)
            self.assertEqual((list(tail_left), list(tail_right)), ([1, 98], [.5, 96]))
            self.assertEqual(limiter.drain_planar((tail_left, tail_right)), 0)
            self.assertEqual((list(tail_left), list(tail_right)), ([1, 98], [.5, 96]))
            block = array("f", [1]), array("f", [.5])
            with self.assertRaises(ValueError):
                limiter.process_planar(block)
            limiter.reset()
            limiter.process_planar(block)
            self.assertEqual((list(block[0]), list(block[1])), ([0], [0]))
        with self.assertRaisesRegex(RuntimeError, "closed"):
            limiter.drain_planar((tail_left, tail_right))

    def test_older_abi_version_one_can_still_process_without_lookahead(self):
        if zero_lookahead_library is None:
            self.skipTest("Requires an older zero-lookahead limiter library.")
        with SamplePeakLimiter(zero_lookahead_library, sample_rate_hz=48000, max_block_frames=1, channels=2) as old:
            samples = array("f", [2, -4])
            old.process(samples)
            self.assertEqual(samples, array("f", [0.5, -1]))
        with self.assertRaisesRegex(RuntimeError, "does not expose the lookahead sample-peak limiter API"):
            self.create(zero_lookahead_library)

    def test_older_lookahead_library_can_still_process_and_drain_interleaved(self):
        if interleaved_library is None:
            self.skipTest("Requires an older lookahead library without planar processing.")
        with self.create(interleaved_library) as limiter:
            self.assertFalse(limiter.supports_planar)
            self.assertFalse(limiter.supports_planar_drain)
            planes = array("f", [99, 99]), array("f", [99, 99])
            with self.assertRaisesRegex(RuntimeError, "does not expose planar"):
                limiter.process_planar(planes)
            with self.assertRaisesRegex(RuntimeError, "does not expose planar limiter draining"):
                limiter.drain_planar(planes)
            self.assertEqual((list(planes[0]), list(planes[1])), ([99, 99], [99, 99]))
            block = array("f", [.5, .25, .5, -.25, 4, 2])
            limiter.process(block)
            tail = array("f", [99] * 4)
            self.assertEqual(limiter.drain(tail), 2)
            self.assertEqual(list(tail), [.125, -.0625, 1, .5])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check installed Portable DSP limiter libraries.")
    parser.add_argument("library")
    parser.add_argument("legacy_library", nargs="?", help="ABI 1 library without a limiter, or -")
    parser.add_argument("zero_lookahead_library", nargs="?", help="ABI 1 library without the lookahead limiter")
    parser.add_argument("--without-planar", help="ABI 1 lookahead limiter without separate-channel processing")
    parser.add_argument("--without-budget-query", help="ABI 1 lookahead limiter without the memory-budget query")
    args = parser.parse_args()
    library = Path(args.library).resolve(strict=True)
    legacy_library = Path(args.legacy_library).resolve(strict=True) if args.legacy_library not in (None, "-") else None
    zero_lookahead_library = Path(args.zero_lookahead_library).resolve(strict=True) if args.zero_lookahead_library else None
    interleaved_library = Path(args.without_planar).resolve(strict=True) if args.without_planar else None
    budgetless_library = Path(args.without_budget_query).resolve(strict=True) if args.without_budget_query else None
    unittest.main(argv=[sys.argv[0]])
