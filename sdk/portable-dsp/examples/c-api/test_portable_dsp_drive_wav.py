# SPDX-License-Identifier: MIT
"""Set PORTABLE_DSP_EQ_LIBRARY to the standalone C ABI library."""

import math
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import harmonics, samples, write
from pcm16_wav import PcmClippingError
from portable_dsp_drive_wav import DRIVES, render

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class DriveTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "dry.wav"
        self.dest = self.folder / "wet.wav"

    def test_harmonics(self):
        write(self.source, (0.25 * math.sin(math.tau * i / 96) for i in range(48000)))
        for mode, target in zip(DRIVES, (-23.50, -11.57, -9.78)):
            dest = self.folder / (mode + ".wav")
            render(LIBRARY, self.source, dest, mode)
            h2, h3, _ = harmonics(dest)
            self.assertAlmostEqual(h3, target, delta=0.05)
            if mode == "fuzz":
                self.assertAlmostEqual(h2, -27.63, delta=0.05)
                self.assertLess(abs(sum(samples(dest)[24000:]) / 24000), 0.0001)
            else:
                self.assertLess(h2, -90)

    def test_stereo_pcm24(self):
        write(self.source, (v for i in range(4351) for v in (0.2 * math.sin(i/7), 0)),
              rate=44100, channels=2, width=3)
        original = self.source.read_bytes()
        for mode in DRIVES:
            a, b = (self.folder / f"{mode}-{n}.wav" for n in (37, 512))
            render(LIBRARY, self.source, a, mode, block_frames=37)
            render(LIBRARY, self.source, b, mode, block_frames=512)
            self.assertEqual(a.read_bytes(), b.read_bytes())
            data = samples(a)
            self.assertEqual(len(data), 8702)
            self.assertTrue(any(data[::2]))
            self.assertFalse(any(data[1::2]))
        render(LIBRARY, self.source, self.dest, "fuzz", mix=0)
        self.assertEqual(samples(self.source), samples(self.dest))
        self.assertEqual(self.source.read_bytes(), original)

    def test_tone_and_parallel_mix(self):
        for rate in (16000, 96000):
            source = self.folder / f"{rate}.wav"
            write(source, (0.2 * math.sin(math.tau * 4000*i/rate) for i in range(4800)), rate=rate)
            dry = samples(source)
            outputs = []
            for cutoff, mix in ((1000, 1), (6000, 1), (6000, 0.5)):
                path = self.folder / f"{rate}-{cutoff}-{mix}.wav"
                render(LIBRARY, source, path, "overdrive", tone_hz=cutoff, mix=mix)
                outputs.append(samples(path))
            dark, bright, blend = outputs
            self.assertLess(max(map(abs, dark[1000:])), max(map(abs, bright[1000:])) / 10)
            self.assertEqual(len(blend), len(dry))
            for x, y, z in zip(dry, bright, blend):
                self.assertAlmostEqual((x + y) / 2, z, delta=1 / 32768)

    def test_refuse_invalid_and_clipped_files(self):
        write(self.source, [0.5] * 500)
        for settings in (dict(drive=65), dict(tone_hz=24000), dict(mix=math.nan),
                         dict(level=-1), dict(block_frames=0)):
            with self.assertRaises(ValueError):
                render(LIBRARY, self.source, self.dest, "distortion", **settings)
            self.assertFalse(self.dest.exists())
        with self.assertRaises(PcmClippingError):
            render(LIBRARY, self.source, self.dest, "distortion", level=1)
        self.assertFalse(self.dest.exists())
        self.dest.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            render(LIBRARY, self.source, self.dest, "overdrive")
        self.assertEqual(self.dest.read_bytes(), b"keep")
