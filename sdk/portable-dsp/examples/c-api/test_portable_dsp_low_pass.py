# SPDX-License-Identifier: MIT
from array import array
from argparse import ArgumentParser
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

    def test_retune_preserves_history_across_layouts(self):
        with self.open_filter() as low_pass:
            self.assertTrue(low_pass.supports_retune)
            low_pass.process(array("f", [1, -0.5]))
            low_pass.set_cutoff(6000)
            for cutoff in (0, 24000, float("nan"), float("inf")):
                with self.subTest(cutoff=cutoff), self.assertRaises(ValueError):
                    low_pass.set_cutoff(cutoff)
            left, right = array("f", [0, 0]), array("f", [0, 0])
            low_pass.process_planar((left, right))
            alpha = math.sqrt(3) - 1
            cosine = math.sqrt(0.5)
            pole = 1 + (1 - cosine) - math.sqrt((1 - cosine) * (3 - cosine))
            for index, (first, second) in enumerate(zip(left, right, strict=True), start=1):
                self.assertAlmostEqual(first, alpha * pole ** index, places=7)
                self.assertAlmostEqual(second, -0.5 * alpha * pole ** index, places=7)
            low_pass.reset()
            impulse = array("f", [1, 0])
            low_pass.process(impulse)
            self.assertAlmostEqual(impulse[0], 1 - pole, places=7)
        with self.assertRaisesRegex(RuntimeError, "closed"):
            low_pass.set_cutoff(6000)

    def test_older_library_keeps_fixed_cutoff(self):
        if older_library is None:
            self.skipTest("Pass an older library to exercise missing retune.")
        with OnePoleLowPass(older_library, sample_rate_hz=48000, max_block_frames=2, channels=1,
                            cutoff_hz=12000) as low_pass:
            self.assertFalse(low_pass.supports_retune)
            impulse = array("f", [1, 0])
            low_pass.process(impulse)
            with self.assertRaisesRegex(RuntimeError, "does not expose low-pass retuning"):
                low_pass.set_cutoff(6000)
            next_sample = array("f", [0])
            low_pass.process(next_sample)
            self.assertAlmostEqual(next_sample[0], (math.sqrt(3) - 1) * (2 - math.sqrt(3)) ** 2, places=7)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("--without-retune")
    options = parser.parse_args()
    library_path, older_library = options.library, options.without_retune
    unittest.main(argv=[sys.argv[0]])
