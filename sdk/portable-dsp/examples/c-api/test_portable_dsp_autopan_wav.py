# SPDX-License-Identifier: MIT
from pathlib import Path
import tempfile
import unittest
import wave

from drive_demo import samples, write
from pcm16_wav import PcmClippingError
from portable_dsp_autopan_wav import render


class AutoPanTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_mono_power_and_tempo(self):
        write(self.src, [.5]*8001, rate=16000, width=3)
        info = render(self.src, self.dst, bpm=120, beats=1)
        self.assertEqual(info["rateHz"], 2)
        with wave.open(str(self.dst)) as output:
            self.assertEqual(output.getparams()[:4], (2, 3, 16000, 8001))
        data = samples(self.dst)
        self.assertEqual(data[4000:4002], [0, .5])
        self.assertEqual(data[12000:12002], [.5, 0])
        self.assertEqual(data[:2], data[-2:])
        for l, r in zip(data[::2], data[1::2]):
            self.assertAlmostEqual(l*l+r*r, .25, delta=1e-7)

    def test_single_sided_source_moves_across(self):
        write(self.src, [.25, 0]*4001, channels=2, rate=16000)
        render(self.src, self.dst, rate_hz=1)
        data = samples(self.dst)
        self.assertEqual(data[:2], [.25, 0])
        self.assertEqual(data[-2:], [0, .25])
        right = self.root / "right.wav"
        write(right, [0, .5], channels=2)
        out = self.root / "left.wav"
        render(right, out, phase_deg=-90)
        self.assertEqual(samples(out), [.5, 0])

    def test_neutral_stereo_and_preservation(self):
        write(self.src, [-1, .5, .25, -.125]*150, channels=2, width=3)
        original = self.src.read_bytes()
        render(self.src, self.dst, depth=0)
        self.assertEqual(original, self.dst.read_bytes())
        with self.assertRaises(FileExistsError):
            render(self.src, self.dst)
        self.assertEqual(original, self.src.read_bytes())
        self.assertEqual(original, self.dst.read_bytes())

    def test_fractional_period_across_blocks(self):
        write(self.src, [.25, -.125]*45000, channels=2, rate=44100)
        other = self.root / "second.wav"
        render(self.src, self.dst, bpm=123.456, beats=1.5, block_frames=37, depth=.7)
        render(self.src, other, rate_hz=123.456/90, block_frames=4096, depth=.7)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())

    def test_clip_rejected_then_trim(self):
        write(self.src, [0, 0]*12000 + [.75, .75], channels=2)
        with self.assertRaises(PcmClippingError):
            render(self.src, self.dst, rate_hz=1)
        self.assertFalse(self.dst.exists())
        render(self.src, self.dst, rate_hz=1, trim_db=-7)
        self.assertAlmostEqual(samples(self.dst)[-1], 1.5*10**(-7/20), delta=2e-5)

    def test_invalid_settings(self):
        for opts in (dict(bpm=120, rate_hz=1), dict(beats=1), dict(depth=float("nan")),
                     dict(bpm=0), dict(rate_hz=0), dict(phase_deg=361), dict(block_frames=True),
                     dict(trim_db=1), dict(bpm=100, beats=0)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(self.src, self.dst, **opts)
        self.assertFalse(self.dst.exists())
