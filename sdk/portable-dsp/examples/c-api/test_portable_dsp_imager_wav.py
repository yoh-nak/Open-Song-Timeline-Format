# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from imager_demo import measure
from pcm16_wav import PcmClippingError
from portable_dsp_imager_wav import render

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class ImagerTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_side_selectivity_and_mono(self):
        low, high, error = measure(LIBRARY, self.root)
        self.assertLess(low, -40)
        self.assertAlmostEqual(high, 3.522, delta=.01)
        self.assertLessEqual(error, 2**-23)

    def test_unity_short_input_and_last_frame(self):
        for rate, width in ((16000, 2), (44100, 3), (96000, 3)):
            src, dst = self.root / f"a{rate}.wav", self.root / f"b{rate}.wav"
            write(src, [.25, -.25, -1, 1-2**(1-width*8)], rate=rate, channels=2, width=width)
            result = render(LIBRARY, src, dst, block_frames=1)
            self.assertEqual(result["compensatedFrames"], round(.01*rate))
            self.assertEqual(src.read_bytes(), dst.read_bytes())

    def test_mono_collapse_and_center(self):
        write(self.src, [.5, -.5, .25, .25, .5, 0]*500, channels=2)
        render(LIBRARY, self.src, self.dst, low_width=0, high_width=0)
        self.assertEqual(samples(self.dst), [0, 0, .25, .25, .25, .25]*500)
        center = self.root / "center.wav"
        write(center, [.25, .25, -.5, -.5]*500, channels=2)
        out = self.root / "wide.wav"
        render(LIBRARY, center, out, low_width=0, high_width=2)
        self.assertEqual(center.read_bytes(), out.read_bytes())

    def test_block_invariance_and_preservation(self):
        write(self.src, [.15, -.25, 0, .3, -.15, .08]*1400, channels=2, width=3)
        original = self.src.read_bytes()
        other = self.root / "second.wav"
        for dst, size in ((self.dst, 37), (other, 4096)):
            render(LIBRARY, self.src, dst, crossover_hz=350, low_width=.2, high_width=1.7, block_frames=size)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        with self.assertRaises((ValueError, FileExistsError)):
            render(LIBRARY, self.src, self.dst)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        self.assertEqual(original, self.src.read_bytes())

    def test_overload_leaves_no_file(self):
        write(self.src, [0, 0]*1500 + [.8, -.8], channels=2)
        with self.assertRaises(PcmClippingError):
            render(LIBRARY, self.src, self.dst, low_width=2, high_width=2, block_frames=31)
        self.assertFalse(self.dst.exists())

    def test_invalid_inputs(self):
        write(self.src, [0]*20, channels=2, rate=16000)
        for opts in (dict(crossover_hz=7900), dict(low_width=float("nan")), dict(high_width=2.1),
                     dict(block_frames=True), dict(crossover_hz=0)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(LIBRARY, self.src, self.dst, **opts)
        mono = self.root / "mono.wav"
        write(mono, [0]*20)
        with self.assertRaises(ValueError):
            render(LIBRARY, mono, self.dst)
        self.assertFalse(self.dst.exists())
