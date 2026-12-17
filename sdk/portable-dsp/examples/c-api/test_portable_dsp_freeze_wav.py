# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from freeze_demo import measure
from portable_dsp_freeze_wav import render

HELPER = os.environ.get("PORTABLE_DSP_FREEZE_HELPER")


@unittest.skipUnless(HELPER, "Set PORTABLE_DSP_FREEZE_HELPER")
class FreezeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst = self.root / "src.wav", self.root / "out.wav"

    def test_sustains_two_off_bin_tones(self):
        for low, high in measure(HELPER, self.root):
            self.assertAlmostEqual(low, .25, delta=.0001)
            self.assertAlmostEqual(high, .125, delta=.0001)

    def test_stereo_boundaries_and_blocks(self):
        write(self.src, (v for i in range(16000) for v in
                         (.3*math.sin(math.tau*i/64), 0 if i < 3200 else .2)), channels=2, rate=16000)
        data = samples(self.src)
        original = self.src.read_bytes()
        other = self.root / "other.wav"
        for path, size in ((self.dst, 37), (other, 4096)):
            render(HELPER, self.src, path, start_frame=3200, hold_ms=500, block_frames=size)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        wet = samples(self.dst)
        self.assertEqual(data[:6400], wet[:6400])
        self.assertEqual(data[22400:], wet[22400:])
        self.assertFalse(any(wet[8001:21000:2]))
        self.assertLess(max(abs(a-b) for a,b in zip(data[::2], wet[::2])), .0001)
        with self.assertRaises(FileExistsError):
            render(HELPER, self.src, self.dst, start_frame=3200)
        self.assertEqual(original, self.src.read_bytes())

    def test_extension_fade_and_bypass(self):
        write(self.src, [.25]*2400, rate=44100, width=3)
        info = render(HELPER, self.src, self.dst, start_frame=1280, hold_ms=101, fade_ms=10)
        wet = samples(self.dst)
        self.assertEqual(len(wet), 1280 + round(44.1*101))
        self.assertEqual(info["tailFrames"], len(wet)-2400)
        self.assertEqual(wet[-1], 0)
        self.assertAlmostEqual(wet[-442], .25, delta=1e-6)
        bypass = self.root / "bypass.wav"
        render(HELPER, self.src, bypass, start_frame=1280, mix=0)
        self.assertEqual(self.src.read_bytes(), bypass.read_bytes())

    def test_invalid_capture_or_controls(self):
        write(self.src, [0]*4800)
        for opts in (dict(start_frame=1279), dict(start_frame=4500), dict(start_frame=4800),
                     dict(start_frame=2000, hold_ms=30), dict(start_frame=2000, mix=float("nan")),
                     dict(start_frame=2000, block_frames=True)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(HELPER, self.src, self.dst, **opts)
        self.assertFalse(self.dst.exists())
