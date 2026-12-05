# SPDX-License-Identifier: MIT
from array import array
from pathlib import Path
import sys
import unittest

from portable_dsp_hard_clip import HardClip
from portable_dsp_tanh_saturator import TanhSaturator


class TanhSaturatorTests(unittest.TestCase):
    def test_saturates_in_place_at_the_expected_points(self):
        effect = TanhSaturator(library)
        samples = array("f", [99, -1, 1, -.25, .25, 99])
        effect.apply(memoryview(samples)[1:5], drive=2, ceiling=.5, mix=.5)
        for actual, expected in zip(samples, (99, -.7498323, .7498323, -.3153985, .3153985, 99), strict=True):
            self.assertAlmostEqual(actual, expected, places=6)

    def test_bad_input_does_not_change_any_sample(self):
        effect = TanhSaturator(library)
        samples = array("f", [1, -1, float("nan")])
        original = samples.tobytes()
        with self.assertRaises(ValueError):
            effect.apply(samples)
        self.assertEqual(samples.tobytes(), original)
        with self.assertRaises(ValueError):
            effect.apply(array("f"), drive=65)
        with self.assertRaises(TypeError):
            effect.apply(memoryview(samples).toreadonly())

    def test_old_library_continues_to_process_hard_clipping(self):
        if previous is None:
            self.skipTest("Requires an ABI 1 library predating tanh saturation.")
        with self.assertRaisesRegex(RuntimeError, "does not expose the tanh saturation API"):
            TanhSaturator(previous)
        samples = array("f", [1, -1])
        HardClip(previous).apply(samples, ceiling=.5)
        self.assertEqual(samples.tolist(), [.5, -.5])


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY [LIBRARY_WITHOUT_TANH]")
    library = Path(sys.argv[1]).resolve(strict=True)
    previous = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
