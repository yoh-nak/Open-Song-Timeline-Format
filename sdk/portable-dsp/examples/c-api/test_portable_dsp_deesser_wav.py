# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import tempfile
import unittest

from deesser_demo import measure
from drive_demo import samples, write
from portable_dsp_deesser_wav import render

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class DeEsserTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.out = self.root / "in.wav", self.root / "out.wav"

    def test_same_high_level_different_share(self):
        low1, high1, low2, high2 = measure(LIBRARY, self.root)
        for gain in (low1, high1, low2):
            self.assertLess(abs(gain), .01)
        self.assertAlmostEqual(high2, -7.07, delta=.03)

    def test_quiet_high_band_and_silence(self):
        write(self.src, [.01 * math.sin(math.tau*6500*i/48000) for i in range(4800)] + [0]*300)
        stats = render(LIBRARY, self.src, self.out)
        self.assertEqual(stats["peakReductionDb"], 0)
        self.assertEqual(self.src.read_bytes(), self.out.read_bytes())

    def test_stereo_link_limit_reconstruction_and_blocks(self):
        values = [.3*math.sin(math.tau*6500*i/48000) for i in range(6001)]
        write(self.src, (x for v in values for x in (v, -v/32)), channels=2, width=3)
        original = self.src.read_bytes()
        second, removed = self.root / "second.wav", self.root / "removed.wav"
        for path, size in ((self.out, 37), (second, 512), (removed, 71)):
            info = render(LIBRARY, self.src, path, max_cut_db=5, block_frames=size, listen=path == removed)
            self.assertAlmostEqual(info["peakReductionDb"], 5, places=5)
            self.assertEqual(info["outputFrames"], len(values))
        self.assertEqual(original, self.src.read_bytes())
        self.assertEqual(second.read_bytes(), self.out.read_bytes())
        wet = samples(self.out)
        self.assertLess(max(abs(l/32+r) for l, r in zip(wet[::2], wet[1::2])), 3e-7)
        self.assertLess(max(abs(x-y-z) for x, y, z in zip(samples(self.src), wet, samples(removed))), 2e-7)
        with self.assertRaises((ValueError, FileExistsError)):
            render(LIBRARY, self.src, self.out)

    def test_short_bypass_and_rate_limits(self):
        for rate in (16000, 44100, 96000):
            source, dest = self.root / f"{rate}.wav", self.root / f"{rate}-out.wav"
            write(source, [-1, .25, .999], rate=rate, width=3)
            info = render(LIBRARY, source, dest, high_hz=7500, max_cut_db=0, block_frames=1)
            self.assertEqual(info["compensatedFrames"], round(.002*rate))
            # The writer pads odd-length RIFF chunks. Compare the actual PCM codes.
            self.assertEqual(samples(source), samples(dest))
            self.assertEqual(info["outputFrames"], 3)

    def test_invalid_band_or_controls_leave_no_file(self):
        write(self.src, [0]*500, rate=16000)
        for opts in ({}, dict(low_hz=7100, high_hz=7500), dict(relative_db=float("nan")),
                     dict(block_frames=0), dict(max_cut_db=-1), dict(listen=1)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(LIBRARY, self.src, self.out, **opts)
            self.assertFalse(self.out.exists())
