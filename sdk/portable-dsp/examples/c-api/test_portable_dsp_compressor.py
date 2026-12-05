# SPDX-License-Identifier: MIT
from array import array
from copy import copy
import math
import sys
import unittest

from portable_dsp_compressor import Compressor
from portable_dsp_native import load_library


class CompressorTests(unittest.TestCase):
    def test_linked_release_survives_block_boundaries_and_reset(self):
        with Compressor(library_path, sample_rate_hz=48000, max_block_frames=2, channels=2,
                        ratio=2, release_frames=3) as compressor:
            loud = array("f", [4, -2])
            quiet = array("f", [0.25, 0.125])
            compressor.process(loud)
            compressor.process(array("f"))
            compressor.process(quiet)
            self.assertEqual(list(loud), [2, -1])
            self.assertAlmostEqual(quiet[0], 0.14587759550284152, places=7)
            self.assertEqual(quiet[0], 2 * quiet[1])
            compressor.reset()
            quiet = array("f", [0.25, 0.125])
            compressor.process(quiet)
            self.assertEqual(list(quiet), [0.25, 0.125])

    def test_bad_block_preserves_buffer_and_envelope(self):
        with Compressor(library_path, sample_rate_hz=48000, max_block_frames=2, channels=2,
                        ratio=2, release_frames=3) as compressor:
            compressor.process(array("f", [4, -2]))
            bad = array("f", [16, 0, 1, math.nan])
            original = bad.tobytes()
            with self.assertRaises(ArithmeticError):
                compressor.process(bad)
            self.assertEqual(bad.tobytes(), original)
            for incomplete in (array("f", [1]), array("f", [0]) * 6):
                before = incomplete.tobytes()
                with self.assertRaises(ValueError):
                    compressor.process(incomplete)
                self.assertEqual(incomplete.tobytes(), before)
            with self.assertRaises(TypeError):
                compressor.process(memoryview(bytes(8)).cast("f"))
            quiet = array("f", [0.25, 0.125])
            compressor.process(quiet)
            self.assertAlmostEqual(quiet[0], 0.14587759550284152, places=7)

    def test_rejects_invalid_settings_before_native_size_wrap(self):
        options = dict(sample_rate_hz=48000, max_block_frames=2, channels=2)
        for invalid in (dict(ratio=0), dict(threshold_db=math.nan), dict(attack_frames=-1),
                        dict(release_frames=1 << 128)):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                Compressor(library_path, **options, **invalid)
        with self.assertRaises(TypeError):
            Compressor(library_path, **options, attack_frames=0.5)

    def test_handle_closes_on_exception_and_cannot_be_copied(self):
        compressor = Compressor(library_path, sample_rate_hz=48000, max_block_frames=1, channels=1)
        with self.assertRaisesRegex(ValueError, "caller"):
            with compressor:
                with self.assertRaises(TypeError):
                    copy(compressor)
                raise ValueError("caller")
        compressor.close()
        with self.assertRaisesRegex(RuntimeError, "closed"):
            compressor.reset()

    def test_reports_version_one_library_without_compressor_symbols(self):
        if legacy_library_path is None:
            self.skipTest("Pass an older ABI version 1 library to exercise missing symbols.")
        self.assertFalse(hasattr(load_library(legacy_library_path), "portable_dsp_c_compressor_create"))
        with self.assertRaisesRegex(RuntimeError, "does not expose the compressor API"):
            Compressor(legacy_library_path, sample_rate_hz=48000, max_block_frames=1, channels=1)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [LEGACY_SHARED_LIBRARY]")
    legacy_library_path = sys.argv.pop() if len(sys.argv) == 3 else None
    library_path = sys.argv.pop()
    unittest.main()
