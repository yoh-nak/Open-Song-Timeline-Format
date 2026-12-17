# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from portable_dsp_shimmer_wav import render
from shimmer_demo import measure

HELPER = os.environ.get("PORTABLE_DSP_SHIMMER_HELPER")


@unittest.skipUnless(HELPER, "Set PORTABLE_DSP_SHIMMER_HELPER")
class ShimmerTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_octave_during_input_and_tail(self):
        levels = measure(HELPER, self.root)
        for amount, selected in ((0, 0), (100, 1)):
            for offset in (0, 2):
                wanted = levels[amount][offset+selected]
                self.assertGreater(wanted, .02)
                self.assertGreater(wanted, 100*levels[amount][offset+1-selected])

    def test_pre_delay_and_stereo_tail(self):
        write(self.src, [.5, 0], channels=2, width=3)
        info = render(HELPER, self.src, self.dst, shimmer=0, mix=1, pre_ms=10, decay_cs=20)
        audio = samples(self.dst)
        self.assertEqual(len(audio), info["outputFrames"]*2)
        self.assertFalse(any(audio[:960]))
        self.assertAlmostEqual(audio[960], .16, delta=1e-6)
        self.assertTrue(any(audio[961::2]))
        self.assertEqual(info["tailFrames"], 9600 + 480 + 4830)

    def test_blocks_and_preservation(self):
        write(self.src, [.15, -.1, .05, 0]*1301, channels=2)
        original = self.src.read_bytes()
        other = self.root / "second.wav"
        for path, size in ((self.dst, 37), (other, 4096)):
            render(HELPER, self.src, path, decay_cs=20, block_frames=size)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        with self.assertRaises(FileExistsError):
            render(HELPER, self.src, self.dst)
        self.assertEqual(original, self.src.read_bytes())

    def test_bypass_and_silence(self):
        write(self.src, [-1, .25, .5, 0], channels=2, width=3)
        render(HELPER, self.src, self.dst, mix=0)
        self.assertEqual(self.src.read_bytes(), self.dst.read_bytes())
        silent = self.root / "silent.wav"
        write(silent, [0]*100)
        out = self.root / "wet.wav"
        info = render(HELPER, silent, out, decay_cs=20)
        self.assertEqual(info["channels"], 2)
        self.assertFalse(any(samples(out)))

    def test_invalid_rate_and_controls(self):
        write(self.src, [.2]*20, rate=44100)
        with self.assertRaises(ValueError):
            render(HELPER, self.src, self.dst)
        for opts in (dict(shimmer=101), dict(decay_cs=19), dict(pre_ms=-1), dict(mix=float("nan")),
                     dict(trim_db=1), dict(block_frames=True)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(HELPER, self.root / "missing.wav", self.dst, **opts)
        self.assertFalse(self.dst.exists())
