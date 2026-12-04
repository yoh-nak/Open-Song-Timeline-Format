# SPDX-License-Identifier: MIT
from array import array
import math
import sys
import unittest

from portable_dsp_low_pass import OnePoleLowPass


class LowPassTests(unittest.TestCase):
    def open_filter(self, **overrides):
        options = {"sample_rate_hz": 48000, "max_block_frames": 2, "channels": 2, "cutoff_hz": 12000}
        return OnePoleLowPass(library_path, **(options | overrides))

    def test_impulse_split_between_blocks(self):
        with self.open_filter() as low_pass:
            first = array("f", [1, 0])
            tail = array("f", [0, 0, 0, 0])
            low_pass.process(first)
            low_pass.process(tail)
            alpha = math.sqrt(3) - 1
            expected = [alpha, 0, alpha * (1 - alpha), 0, alpha * (1 - alpha) ** 2, 0]
            for actual, reference in zip([*first, *tail], expected, strict=True):
                self.assertAlmostEqual(actual, reference, places=7)

    def test_rejected_block_preserves_audio_and_history(self):
        with self.open_filter() as low_pass:
            low_pass.process(array("f", [1, 0]))
            oversized = array("f", [1, 0, 2, 0, 3, 0])
            before = oversized.tobytes()
            with self.assertRaises(ValueError):
                low_pass.process(oversized)
            self.assertEqual(oversized.tobytes(), before)
            tail = array("f", [0, 0])
            low_pass.process(tail)
            self.assertAlmostEqual(tail[0], (math.sqrt(3) - 1) * (2 - math.sqrt(3)), places=7)

    def test_reset_and_close(self):
        with self.open_filter() as low_pass:
            low_pass.process(array("f", [1, 0]))
            low_pass.reset()
            quiet = array("f", [0, 0])
            low_pass.process(quiet)
            self.assertEqual(list(quiet), [0, 0])
        with self.assertRaisesRegex(RuntimeError, "closed"):
            low_pass.process(quiet)

    def test_invalid_cutoffs(self):
        for cutoff in (0, 24000, -100, float("inf")):
            with self.subTest(cutoff=cutoff), self.assertRaises(ValueError):
                self.open_filter(cutoff_hz=cutoff)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
