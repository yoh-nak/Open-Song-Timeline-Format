# SPDX-License-Identifier: MIT
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from portable_dsp_shimmer_wav import render
from reverse_reverb_demo import measure

HELPER = os.environ.get("PORTABLE_DSP_SHIMMER_HELPER")


@unittest.skipUnless(HELPER, "Set PORTABLE_DSP_SHIMMER_HELPER")
class ReverseReverbTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.src, self.dst = self.root / "source.wav", self.root / "out.wav"

    def test_pre_echo_builds_and_stops_before_attack(self):
        (early, middle, late), gap = measure(HELPER, self.root)
        self.assertGreater(middle-early, 12)
        self.assertGreater(late-middle, 12)
        self.assertEqual(gap, 1200)

    def test_matches_reversed_reference_without_swapping_channels(self):
        frames = [(.4, -.1)] + [(0, 0)]*3173 + [(-.25, .2)]
        backwards = self.root / "backwards.wav"
        reference = self.root / "reference.wav"
        for path, sequence in ((self.src, frames), (backwards, reversed(frames))):
            write(path, (x for pair in sequence for x in pair), channels=2, width=3)
        render(HELPER, backwards, reference, shimmer=65, decay_cs=20, mix=1)
        render(HELPER, self.src, self.dst, shimmer=65, decay_cs=20, mix=1, reverse=True, block_frames=37)
        wet, expected = samples(self.dst), samples(reference)
        self.assertEqual(wet[::2], expected[::2][::-1])
        self.assertEqual(wet[1::2], expected[1::2][::-1])

    def test_keep_length_and_dry_alignment(self):
        write(self.src, [.5]+[0]*9000+[-.25])
        original = self.src.read_bytes()
        kept = self.root / "kept.wav"
        opts = dict(reverse=True, shimmer=0, decay_cs=20, mix=.5, pre_ms=10)
        info = render(HELPER, self.src, self.dst, **opts)
        short = render(HELPER, self.src, kept, keep_length=True, block_frames=257, **opts)
        self.assertEqual(short["leadFrames"], 0)
        self.assertEqual(short["outputFrames"], 9002)
        data = samples(kept)
        self.assertEqual(data, samples(self.dst)[2*info["leadFrames"]:])
        self.assertEqual(data[-2:], [-.125, -.125])
        self.assertTrue(any(data[2:18002]))
        with self.assertRaises(FileExistsError):
            render(HELPER, self.src, kept, **opts)
        self.assertEqual(original, self.src.read_bytes())

    def test_bypass_and_empty(self):
        write(self.src, [.5, -.2, .1, -.3], channels=2)
        render(HELPER, self.src, self.dst, reverse=True, mix=0)
        self.assertEqual(self.src.read_bytes(), self.dst.read_bytes())
        empty = self.root / "empty.wav"
        write(empty, [])
        info = render(HELPER, empty, self.root / "empty-out.wav", reverse=True)
        self.assertEqual(info["outputFrames"], 0)

    def test_invalid_modes(self):
        for opts in (dict(reverse=1), dict(keep_length=True), dict(reverse=True, keep_length=1)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(HELPER, self.src, self.dst, **opts)
        self.assertFalse(self.dst.exists())
