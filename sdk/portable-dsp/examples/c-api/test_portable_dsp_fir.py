# SPDX-License-Identifier: MIT
from array import array
import sys
import unittest

from portable_dsp_fir import Fir
from portable_dsp_native import load_library


class FirTests(unittest.TestCase):
    def test_stereo_history_across_blocks_and_reset(self):
        coefficients = [0.5, 0.25, -0.125]
        with Fir(library_path, sample_rate_hz=48000, max_block_frames=3, channels=2,
                 coefficients=iter(coefficients)) as fir:
            coefficients[0] = 1
            impulse = array("f", [1, 0, 0, -1])
            tail = array("f", [0, 0, 0, 0])
            fir.process(impulse)
            fir.process(array("f"))
            fir.process(tail)
            self.assertEqual([*impulse, *tail], [0.5, 0, 0.25, -0.5, -0.125, -0.25, 0, 0.125])
            fir.reset()
            quiet = array("f", [0, 0])
            fir.process(quiet)
            self.assertEqual(list(quiet), [0, 0])

    def test_bad_size_and_numeric_error_preserve_the_stream(self):
        with Fir(library_path, sample_rate_hz=48000, max_block_frames=2, channels=1,
                 coefficients=(1, 2)) as fir:
            fir.process(array("f", [1]))
            too_large = array("f", [3, 0, 0])
            with self.assertRaises(ValueError):
                fir.process(too_large)
            self.assertEqual(list(too_large), [3, 0, 0])
            for block in (array("f", [4, float("nan")]), array("f", [float.fromhex("0x1.fffffep+127"), 0])):
                original = block.tobytes()
                with self.assertRaises(ArithmeticError):
                    fir.process(block)
                self.assertEqual(block.tobytes(), original)
            tail = array("f", [0])
            fir.process(tail)
            self.assertEqual(list(tail), [2])

    def test_rejects_empty_and_non_finite_kernels(self):
        for coefficients in ((), [1, float("inf")]):
            with self.assertRaises(ValueError):
                Fir(library_path, sample_rate_hz=48000, max_block_frames=2, channels=1, coefficients=coefficients)

    def test_reports_an_older_library_without_fir(self):
        if legacy_library_path is None:
            self.skipTest("Pass an older ABI version 1 library without FIR to exercise this check.")
        self.assertFalse(hasattr(load_library(legacy_library_path), "portable_dsp_c_fir_create"))
        with self.assertRaisesRegex(RuntimeError, "does not expose the FIR API"):
            Fir(legacy_library_path, sample_rate_hz=48000, max_block_frames=2, channels=1, coefficients=(1,))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [LEGACY_SHARED_LIBRARY]")
    legacy_library_path = sys.argv.pop() if len(sys.argv) == 3 else None
    library_path = sys.argv.pop()
    unittest.main()
