# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from frequency_shift_demo import measure
from pcm16_wav import PcmClippingError
from portable_dsp_frequency_shift_wav import render

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class FrequencyShiftTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_two_tones_both_directions(self):
        for shift, peaks in measure(LIBRARY, self.root).items():
            for hz, value in peaks.items():
                expected = .2 if hz in (1000+shift, 1600+shift) else 0
                self.assertAlmostEqual(value, expected, delta=2e-6)

    def test_neutral_short_stereo_and_last_frame(self):
        for rate, width in ((16000, 2), (44100, 3), (96000, 3)):
            src = self.root / f"in{rate}.wav"
            write(src, [-1, .125, .25, 1-2**(1-8*width)], channels=2, rate=rate, width=width)
            for shift, mix in ((0, 1), (-150, 0)):
                dst = self.root / f"out{rate}-{mix}.wav"
                info = render(LIBRARY, src, dst, shift_hz=shift, mix=mix, block_frames=1)
                self.assertEqual(info["compensatedFrames"], round(.01*rate))
                self.assertEqual(src.read_bytes(), dst.read_bytes())

    def test_phase_alignment_and_stereo_isolation(self):
        write(self.src, (x for i in range(6000) for x in (.25*math.cos(math.tau*i/48), 0)),
              channels=2, width=3)
        original = self.src.read_bytes()
        other = self.root / "second.wav"
        for dst, size in ((self.dst, 37), (other, 4096)):
            render(LIBRARY, self.src, dst, shift_hz=123.45, mix=.5, block_frames=size)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        data = samples(self.dst)
        self.assertEqual(len(data), 12000)
        self.assertFalse(any(data[1::2]))
        for i in range(500, 5500, 13):
            expected = .125*(math.cos(math.tau*i/48) + math.cos(math.tau*1123.45*i/48000))
            self.assertAlmostEqual(data[2*i], expected, delta=3e-6)
        with self.assertRaises(FileExistsError):
            render(LIBRARY, self.src, self.dst, shift_hz=100)
        self.assertEqual(original, self.src.read_bytes())

    def test_overload_and_trim(self):
        write(self.src, [-.9]*1200 + [.9]*1200)
        with self.assertRaises(PcmClippingError):
            render(LIBRARY, self.src, self.dst, shift_hz=10)
        self.assertFalse(self.dst.exists())
        render(LIBRARY, self.src, self.dst, shift_hz=10, trim_db=-18)
        self.assertEqual(len(samples(self.dst)), 2400)

    def test_invalid_controls(self):
        write(self.src, [0]*100, rate=16000)
        for opts in (dict(shift_hz=-8000), dict(shift_hz=float("nan")), dict(shift_hz=100, mix=1.1),
                     dict(shift_hz=10, trim_db=1), dict(shift_hz=1, block_frames=True)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(LIBRARY, self.src, self.dst, **opts)
        self.assertFalse(self.dst.exists())
