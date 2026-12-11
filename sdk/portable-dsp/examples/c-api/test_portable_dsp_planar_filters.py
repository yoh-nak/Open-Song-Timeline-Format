# SPDX-License-Identifier: MIT
"""Check planar filter bindings against installed current and historical libraries."""

import argparse
from array import array
from math import sqrt
import sys
import unittest

from portable_dsp_biquad import Biquad
from portable_dsp_fir import Fir
from portable_dsp_low_pass import OnePoleLowPass


ALPHA = sqrt(3) - 1
FILTERS = (
    (OnePoleLowPass, {"cutoff_hz": 12000}, (ALPHA, ALPHA * (1 - ALPHA), ALPHA * (1 - ALPHA) ** 2)),
    (Biquad, {"coefficients": (.25, .5, .25, -.5, .25)}, (.25, .625, .5)),
    (Fir, {"coefficients": (.5, .25, -.125)}, (.5, .25, -.125)),
)


class PlanarFilterTests(unittest.TestCase):
    def test_readonly_inputs_require_separate_writable_outputs(self):
        for processor, settings, response in FILTERS:
            with self.subTest(processor=processor.__name__), processor(
                current_library, sample_rate_hz=48000, max_block_frames=2, channels=2, **settings,
            ) as filter_:
                left = memoryview(array("f", [1, 0]).tobytes()).cast("f")
                right = memoryview(array("f", [-2, 0]).tobytes()).cast("f")
                inputs = left, right
                outputs = array("f", [99, 98]), array("f", [97, 96])
                with self.assertRaises(TypeError):
                    filter_.process_planar(inputs)
                with self.assertRaises(TypeError):
                    filter_.process_planar(inputs, (outputs[0], right))
                with self.assertRaisesRegex(ValueError, "maximum frame count"):
                    too_long = memoryview(array("f", [0, 0, 0]).tobytes()).cast("f")
                    filter_.process_planar((too_long, too_long), (array("f", [0] * 3), array("f", [0] * 3)))
                self.assertEqual((list(outputs[0]), list(outputs[1])), ([99, 98], [97, 96]))
                filter_.process_planar(inputs, outputs)
                self.assertEqual((list(left), list(right)), ([1, 0], [-2, 0]))
                for actual, expected in zip((*outputs[0], *outputs[1]),
                                            (*response[:2], -2 * response[0], -2 * response[1]), strict=True):
                    self.assertAlmostEqual(actual, expected, delta=1e-7)
                tail = array("f", [0, 0])
                filter_.process(tail)
                self.assertAlmostEqual(tail[0], response[2], delta=1e-7)
                self.assertAlmostEqual(tail[1], -2 * response[2], delta=1e-7)

    def test_switching_layouts_keeps_each_filter_history(self):
        for processor, settings, response in FILTERS:
            with self.subTest(processor=processor.__name__), processor(
                current_library, sample_rate_hz=48000, max_block_frames=2, channels=2, **settings,
            ) as filter_:
                self.assertTrue(filter_.supports_planar)
                first = array("f", [1, -2])
                filter_.process(first)
                self.assertAlmostEqual(first[0], response[0], delta=1e-7)
                self.assertAlmostEqual(first[1], -2 * response[0], delta=1e-7)

                left, right = array("f", [0]), array("f", [0])
                right_output = array("f", [99])
                with self.assertRaises(ValueError):
                    filter_.process_planar((left, right), (right_output, right_output))
                self.assertEqual(list(right_output), [99])
                with self.assertRaises(ValueError):
                    filter_.process_planar((left, array("f")))
                filter_.process_planar((left, right), (left, right_output))
                self.assertAlmostEqual(left[0], response[1], delta=1e-7)
                self.assertAlmostEqual(right_output[0], -2 * response[1], delta=1e-7)
                self.assertEqual(right[0], 0)

                last = array("f", [0, 0])
                filter_.process(last)
                self.assertAlmostEqual(last[0], response[2], delta=1e-7)
                self.assertAlmostEqual(last[1], -2 * response[2], delta=1e-7)
                filter_.reset()
                filter_.process_planar((left, right))
                self.assertAlmostEqual(left[0], response[1] * response[0], delta=1e-7)
                self.assertEqual(right[0], 0)

    def test_numeric_failure_keeps_biquad_and_fir_state(self):
        for processor, settings, response in FILTERS[1:]:
            with self.subTest(processor=processor.__name__), processor(
                current_library, sample_rate_hz=48000, max_block_frames=2, channels=2, **settings,
            ) as filter_:
                filter_.process(array("f", [1, -2]))
                inputs = array("f", [8, 8]), array("f", [8, float("nan")])
                outputs = array("f", [99, 98]), array("f", [97, 96])
                with self.assertRaises(ArithmeticError):
                    filter_.process_planar(inputs, outputs)
                self.assertEqual((list(outputs[0]), list(outputs[1])), ([99, 98], [97, 96]))
                tail = array("f", [0, 0, 0, 0])
                filter_.process(tail)
                self.assertEqual(list(tail), [response[1], -2 * response[1], response[2], -2 * response[2]])

    def test_older_library_can_still_process_interleaved_filters(self):
        if legacy_library is None:
            self.skipTest("Pass an older ABI 1 library without planar filters.")
        for processor, settings, response in FILTERS:
            with self.subTest(processor=processor.__name__), processor(
                legacy_library, sample_rate_hz=48000, max_block_frames=2, channels=2, **settings,
            ) as filter_:
                self.assertFalse(filter_.supports_planar)
                with self.assertRaisesRegex(RuntimeError, "does not expose planar"):
                    filter_.process_planar((array("f", [1]), array("f", [-2])))
                block = array("f", [1, -2, 0, 0])
                filter_.process(block)
                expected = [response[0], -2 * response[0], response[1], -2 * response[1]]
                for value, reference in zip(block, expected, strict=True):
                    self.assertAlmostEqual(value, reference, delta=1e-7)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current_library")
    parser.add_argument("legacy_library", nargs="?")
    args = parser.parse_args()
    current_library, legacy_library = args.current_library, args.legacy_library
    unittest.main(argv=[sys.argv[0]])
