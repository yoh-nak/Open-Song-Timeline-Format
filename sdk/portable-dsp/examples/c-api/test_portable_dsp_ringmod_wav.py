# SPDX-License-Identifier: MIT
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from portable_dsp_ringmod_wav import render
from ringmod_demo import measure


class RingTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst, self.key = (self.root / name for name in ("in.wav", "out.wav", "key.wav"))

    def test_sidebands_and_suppression(self):
        peaks = measure(self.root)
        for hz in (750, 1250):
            self.assertAlmostEqual(peaks[hz], .25, delta=1e-7)
        for hz in (250, 1000):
            self.assertLess(peaks[hz], 1e-7)

    def test_phase_mix_and_signed_limit(self):
        write(self.src, [-1]*4)
        render(self.src, self.dst, carrier_hz=12000, phase_deg=-90)
        self.assertEqual(samples(self.dst), [32767/32768, 0, -1, 0])
        render(self.src, self.key, carrier_hz=12000, phase_deg=-90, mix=.5)
        self.assertEqual(samples(self.key), [0, -.5, -1, -.5])

    def test_mono_carrier_on_stereo_and_preservation(self):
        write(self.src, [.5, -.25]*3, channels=2, width=3)
        write(self.key, [.5, 0, -1])
        originals = self.src.read_bytes(), self.key.read_bytes()
        render(self.src, self.dst, carrier_wav=self.key, block_frames=1)
        self.assertEqual(samples(self.dst), [.25, -.125, 0, 0, -.5, .25])
        for path in (self.src, self.key, self.dst):
            with self.assertRaises(FileExistsError):
                render(self.src, path, carrier_wav=self.key)
        self.assertEqual(originals, (self.src.read_bytes(), self.key.read_bytes()))

    def test_stereo_carrier_channels(self):
        write(self.src, [.5, .25]*2, channels=2)
        write(self.key, [.25, -.5, -1, 0], channels=2, width=3)
        render(self.src, self.dst, carrier_wav=self.key)
        self.assertEqual(samples(self.dst), [.125, -.125, -.5, 0])

    def test_fractional_cycles_and_bypass(self):
        write(self.src, [.5, -.25]*5000, channels=2, rate=44100, width=3)
        for path, size in ((self.dst, 37), (self.key, 4096)):
            render(self.src, path, carrier_hz=123.45, block_frames=size)
        self.assertEqual(self.dst.read_bytes(), self.key.read_bytes())
        bypass = self.root / "bypass.wav"
        render(self.src, bypass, mix=0)
        self.assertEqual(self.src.read_bytes(), bypass.read_bytes())

    def test_invalid_alignment_and_settings(self):
        write(self.src, [.5]*4)
        for n, rate, channels in ((3, 48000, 1), (4, 44100, 1), (4, 48000, 2)):
            key = self.root / f"{n}-{rate}-{channels}.wav"
            write(key, [.25]*(n*channels), channels=channels, rate=rate)
            with self.assertRaises(ValueError):
                render(self.src, self.dst, carrier_wav=key)
            self.assertFalse(self.dst.exists())
        for opts in (dict(carrier_hz=24000), dict(carrier_hz=float("nan")), dict(mix=-1),
                     dict(carrier_wav=self.src, phase_deg=0), dict(carrier_wav=self.src, carrier_hz=10),
                     dict(block_frames=True), dict(phase_deg=361)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(self.src, self.dst, **opts)
        self.assertFalse(self.dst.exists())
