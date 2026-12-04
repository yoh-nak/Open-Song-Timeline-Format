# SPDX-License-Identifier: MIT
from array import array
import sys
import unittest

from portable_dsp_biquad import Biquad


class BiquadTests(unittest.TestCase):
    def open_filter(self, **overrides):
        config = {"sample_rate_hz": 48000, "max_block_frames": 4, "channels": 1,
                  "coefficients": (0.25, 0.5, 0.25, -0.5, 0.25)}
        return Biquad(library_path, **(config | overrides))

    def test_impulse_across_blocks_and_reset(self):
        with self.open_filter() as biquad:
            first = array("f", [1, 0])
            tail = array("f", [0, 0, 0, 0])
            biquad.process(first)
            biquad.process(tail)
            self.assertEqual([*first, *tail], [0.25, 0.625, 0.5, 0.09375, -0.078125, -0.0625])
            biquad.reset()
            quiet = array("f", [0])
            biquad.process(quiet)
            self.assertEqual(list(quiet), [0])

    def test_bad_block_and_numeric_failure_are_distinguishable(self):
        with self.open_filter(coefficients=(1, 2, 0, 0, 0)) as biquad:
            biquad.process(array("f", [1]))
            oversized = array("f", [1, 0, 0, 0, 0])
            with self.assertRaises(ValueError):
                biquad.process(oversized)
            self.assertEqual(list(oversized), [1, 0, 0, 0, 0])
            for block in (array("f", [4, float("nan")]), array("f", [float.fromhex("0x1.fffffep+127"), 0])):
                original = block.tobytes()
                with self.assertRaises(ArithmeticError):
                    biquad.process(block)
                self.assertEqual(block.tobytes(), original)
            following = array("f", [0])
            biquad.process(following)
            self.assertEqual(list(following), [2])

    def test_rejects_incomplete_or_unstable_coefficients(self):
        for coefficients in ((1, 0, 0, 0), (1, 0, 0, 0, 1), (float("inf"), 0, 0, 0, 0)):
            with self.subTest(coefficients=coefficients), self.assertRaises(ValueError):
                self.open_filter(coefficients=coefficients)

    def test_stability_close_to_the_unit_circle(self):
        with self.open_filter(coefficients=(1, 0, 0, 1, 1e-16)) as biquad:
            impulse = array("f", [1, 0])
            biquad.process(impulse)
            self.assertEqual(list(impulse), [1, -1])
        with self.assertRaises(ValueError):
            self.open_filter(coefficients=(1, 0, 0, 1, 0))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
