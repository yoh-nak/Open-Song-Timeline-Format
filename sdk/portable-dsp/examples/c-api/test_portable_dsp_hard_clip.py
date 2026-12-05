# SPDX-License-Identifier: MIT
from array import array
from pathlib import Path
import sys
import unittest

from portable_dsp_gain import FixedGain
from portable_dsp_hard_clip import HardClip


class HardClipTests(unittest.TestCase):
    def test_in_place_mix_preserves_the_rest_of_the_buffer(self):
        clip = HardClip(library)
        samples = array("f", [12, -1, 1, -.25, .25, 24])
        clip.apply(memoryview(samples)[1:5], drive=2, ceiling=.5, mix=.5)
        self.assertEqual(samples.tolist(), [12, -.75, .75, -.375, .375, 24])
        clip.apply(array("f"), drive=2, ceiling=.5, mix=.5)

    def test_bad_parameters_and_samples_leave_input_bytes_intact(self):
        clip = HardClip(library)
        samples = array("f", [-1, 1])
        for settings in ({"drive": -1}, {"ceiling": 0}, {"mix": float("nan")}):
            with self.subTest(settings=settings), self.assertRaises(ValueError):
                clip.apply(samples, **settings)
        self.assertEqual(samples.tolist(), [-1, 1])
        samples.append(float("inf"))
        before = samples.tobytes()
        with self.assertRaises(ValueError):
            clip.apply(samples, ceiling=.25)
        self.assertEqual(samples.tobytes(), before)
        with self.assertRaises(TypeError):
            clip.apply(memoryview(samples).toreadonly())

    def test_old_library_remains_usable_for_existing_gain(self):
        if previous is None:
            self.skipTest("Requires an ABI 1 library predating hard clip.")
        with self.assertRaisesRegex(RuntimeError, "does not expose the hard clip API"):
            HardClip(previous)
        samples = array("f", [1, -1])
        FixedGain(previous).apply(samples, .5)
        self.assertEqual(samples.tolist(), [.5, -.5])


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY [LIBRARY_WITHOUT_HARD_CLIP]")
    library = Path(sys.argv[1]).resolve(strict=True)
    previous = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
