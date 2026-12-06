# SPDX-License-Identifier: MIT
from array import array
from math import sin, sqrt, tau
import sys
import unittest

from portable_dsp_biquad import Biquad, design_band_pass, design_first_order_high_pass, design_notch, design_peaking_eq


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

    def test_high_pass_design_and_streaming(self):
        if without_high_pass_design:
            with self.assertRaisesRegex(RuntimeError, "does not expose high-pass design"):
                design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)
            return

        coefficients = design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)
        self.assertEqual(len(coefficients), 5)
        self.assertEqual(coefficients[0] + coefficients[1], 0)
        rendered = []
        with self.open_filter(coefficients=coefficients, max_block_frames=1024, channels=2) as biquad:
            for block_size in (257, 1024):
                biquad.reset()
                samples = array("f")
                for start in range(0, 4800, block_size):
                    block = array("f", [.25, -.125]) * min(block_size, 4800 - start)
                    biquad.process(block)
                    samples.extend(block)
                self.assertGreater(samples[0], 0.24)
                self.assertLess(abs(samples[-2]), 1e-6)
                self.assertEqual(samples[-1], -0.5 * samples[-2])
                rendered.append(samples.tobytes())
        self.assertEqual(rendered[0], rendered[1])

    def test_high_pass_rejects_invalid_frequencies(self):
        if without_high_pass_design:
            self.skipTest("Library predates the optional high-pass design symbol.")
        for rate, cutoff in ((48000, 0), (48000, 24000), (48000, float("nan")), (0, 20)):
            with self.subTest(rate=rate, cutoff=cutoff), self.assertRaises(ValueError):
                design_first_order_high_pass(library_path, sample_rate_hz=rate, cutoff_hz=cutoff)

    def test_peaking_eq_center_gain_and_block_invariance(self):
        if without_high_pass_design:
            with self.assertRaisesRegex(RuntimeError, "does not expose peaking EQ design"):
                design_peaking_eq(library_path, sample_rate_hz=48000, center_hz=1200, quality_factor=1, gain_db=6)
            return
        tone = array("f", (.125 * sin(tau * frame / 40) for frame in range(4800)))
        rendered = []
        coefficients = design_peaking_eq(library_path, sample_rate_hz=48000, center_hz=1200, quality_factor=1, gain_db=6)
        with self.open_filter(coefficients=coefficients, max_block_frames=1024) as biquad:
            for width in (257, 1024):
                biquad.reset()
                samples = array("f")
                for frame in range(0, len(tone), width):
                    block = tone[frame:frame + width]
                    biquad.process(block)
                    samples.extend(block)
                measured = sqrt(sum(value * value for value in samples[-480:]) / sum(value * value for value in tone[-480:]))
                self.assertAlmostEqual(measured, 10 ** (6 / 20), places=6)
                rendered.append(samples.tobytes())
        self.assertEqual(rendered[0], rendered[1])

    def test_notch_rejects_hum_across_blocks(self):
        settings = {"sample_rate_hz": 48000, "center_hz": 60, "quality_factor": 5}
        if without_notch_design:
            with self.assertRaisesRegex(RuntimeError, "does not expose notch design"):
                design_notch(library_path, **settings)
            return
        coefficients = design_notch(library_path, **settings)
        signal = array("f", (.125 * sin(tau * frame * hz / 48000)
                             for frame in range(48000) for hz in (60, 120)))
        outputs = []
        with self.open_filter(coefficients=coefficients, max_block_frames=1024, channels=2) as biquad:
            for block_frames in (257, 1024):
                width = 2 * block_frames
                biquad.reset()
                output = array("f")
                for start in range(0, len(signal), width):
                    block = signal[start:start + width]
                    biquad.process(block)
                    output.extend(block)
                outputs.append(output)
        self.assertEqual(outputs[0].tobytes(), outputs[1].tobytes())
        tail_start = len(signal) - 9600
        gains = [sqrt(sum(x * x for x in outputs[0][tail_start + channel::2]) /
                      sum(x * x for x in signal[tail_start + channel::2])) for channel in range(2)]
        self.assertLess(gains[0], 1e-6)
        self.assertGreater(gains[1], .99)


    def test_band_pass_response(self):
        settings = {"sample_rate_hz": 48000, "center_hz": 1200, "quality_factor": 5}
        if without_band_pass_design:
            with self.assertRaisesRegex(RuntimeError, "does not expose band-pass design"):
                design_band_pass(library_path, **settings)
            return
        coefficients = design_band_pass(library_path, **settings)
        source = array("f", (.125 * sin(tau * frame * hz / 48000)
                             for frame in range(4800) for hz in (1200, 6000)))
        with self.open_filter(coefficients=coefficients, max_block_frames=1024, channels=2) as biquad:
            output = []
            for frames in (257, 1024):
                biquad.reset()
                rendered = source[:]
                for start in range(0, len(rendered), frames * 2):
                    biquad.process(memoryview(rendered)[start:start + frames * 2])
                output.append(rendered)
        self.assertEqual(output[0].tobytes(), output[1].tobytes())
        gains = [sqrt(sum(x * x for x in output[0][-960 + channel::2]) /
                      sum(x * x for x in source[-960 + channel::2])) for channel in range(2)]
        self.assertAlmostEqual(gains[0], 1, places=5)
        self.assertLess(gains[1], .05)
        with self.assertRaises(ValueError):
            design_band_pass(library_path, **(settings | {"center_hz": 24000}))


if __name__ == "__main__":
    without_high_pass_design = "--without-high-pass-design" in sys.argv
    if without_high_pass_design:
        sys.argv.remove("--without-high-pass-design")
    without_notch_design = without_high_pass_design or "--without-notch-design" in sys.argv
    if "--without-notch-design" in sys.argv:
        sys.argv.remove("--without-notch-design")
    without_band_pass_design = without_notch_design or "--without-band-pass-design" in sys.argv
    if "--without-band-pass-design" in sys.argv:
        sys.argv.remove("--without-band-pass-design")
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [--without-high-pass-design] "
                         "[--without-notch-design] [--without-band-pass-design]")
    library_path = sys.argv.pop()
    unittest.main()
