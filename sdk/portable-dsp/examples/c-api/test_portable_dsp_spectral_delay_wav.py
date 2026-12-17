# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from spectral_delay_demo import measure
from portable_dsp_spectral_delay_wav import render

HELPER = os.environ.get("PORTABLE_DSP_SPECTRAL_DELAY_HELPER")


@unittest.skipUnless(HELPER, "Set PORTABLE_DSP_SPECTRAL_DELAY_HELPER")
class SpectralDelayTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_three_bursts(self):
        for i, row in enumerate(measure(HELPER, self.root)):
            for j, value in enumerate(row):
                self.assertAlmostEqual(value, .15 if i == j else 0, delta=1e-6)

    def test_equal_delays_include_first_and_last_samples(self):
        for rate, width in ((16000, 2), (44100, 3), (96000, 3)):
            src, dst = self.root / f"a{rate}.wav", self.root / f"b{rate}.wav"
            write(src, [-1, .25, 0, 1-2**(1-width*8)], channels=2, width=width, rate=rate)
            info = render(HELPER, src, dst, delays_ms=(10,)*3, block_frames=1)
            self.assertEqual(info["tailFrames"], rate//100)
            self.assertEqual(samples(dst), [0]*(2*(rate//100)) + samples(src))

    def test_unity_and_bypass(self):
        write(self.src, [.125, -.75, .375, 0]*753, width=3)
        original = self.src.read_bytes()
        for i, options in enumerate((dict(delays_ms=(0, 0, 0)), dict(mix=0))):
            dst = self.root / f"{i}.wav"
            render(HELPER, self.src, dst, **options)
            self.assertEqual(original, dst.read_bytes())
        self.assertEqual(original, self.src.read_bytes())

    def test_stereo_tail_and_blocks(self):
        write(self.src, [0, 0]*1030 + [.5, 0], channels=2, width=3)
        other = self.root / "second.wav"
        for path, size in ((self.dst, 37), (other, 4096)):
            info = render(HELPER, self.src, path, block_frames=size, delays_ms=(0, 10, 20))
            self.assertEqual(info["tailFrames"], 960+1023)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        audio = samples(self.dst)
        self.assertFalse(any(audio[1::2]))
        self.assertGreater(max(audio[2*1031::2]), .3)
        with self.assertRaises(FileExistsError):
            render(HELPER, self.src, self.dst)

    def test_invalid_settings(self):
        write(self.src, [0]*10)
        for options in (dict(delays_ms=(0, -1, 0)), dict(delays_ms=(0, 0)),
                        dict(crossovers=(800, 801)), dict(crossovers=(500, 24000)),
                        dict(mix=float("nan")), dict(block_frames=0)):
            with self.subTest(options=options), self.assertRaises(ValueError):
                render(HELPER, self.src, self.dst, **options)
        self.assertFalse(self.dst.exists())
