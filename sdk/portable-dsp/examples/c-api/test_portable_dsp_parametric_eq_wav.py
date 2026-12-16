# SPDX-License-Identifier: MIT
"""Run with PORTABLE_DSP_EQ_LIBRARY pointing to the standalone C ABI library."""

import math
import os
from pathlib import Path
import tempfile
import unittest
import wave

from pcm16_wav import PcmClippingError
from portable_dsp_parametric_eq_wav import render

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


def tone(path, width=2, amplitude=0.125, channels=2):
    with wave.open(str(path), "wb") as output:
        output.setparams((channels, width, 48000, 0, "NONE", ""))
        peak = amplitude * (1 << (8 * width - 1))
        output.writeframes(b"".join(
            round(peak * math.sin(math.tau * i / 48)).to_bytes(width, "little", signed=True)
            + bytes(width * (channels - 1)) for i in range(4800)))


def samples(path):
    with wave.open(str(path), "rb") as stream:
        data = stream.readframes(stream.getnframes())
        width = stream.getsampwidth()
        return [int.from_bytes(data[i:i+width], "little", signed=True) for i in range(0, len(data), width)]


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class ParametricEq(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name) / "dry.wav"
        self.output = Path(folder.name) / "wet.wav"
        tone(self.source)

    def test_eight_bands_and_stereo_isolation(self):
        original = self.source.read_bytes()
        bands = [(1000, q, 0.75) for q in range(1, 9)]
        other = self.output.with_name("other.wav")
        render(LIBRARY, self.source, self.output, bands, block_frames=37)
        render(LIBRARY, self.source, other, bands, block_frames=512)
        self.assertEqual(self.source.read_bytes(), original)
        self.assertEqual(self.output.read_bytes(), other.read_bytes())
        wet = samples(self.output)
        self.assertEqual(len(wet), 9600)
        self.assertFalse(any(wet[1::2]))
        self.assertAlmostEqual(20 * math.log10(max(wet[-960::2]) / 4096), 6, delta=0.01)

    def test_mono_pcm24(self):
        tone(self.source, 3, channels=1)
        render(LIBRARY, self.source, self.output, [(1000, 1, 0)])
        self.assertEqual(samples(self.output), samples(self.source))
        cut = self.output.with_name("cut.wav")
        render(LIBRARY, self.source, cut, [(1000, 1, -6)])
        self.assertAlmostEqual(20 * math.log10(max(samples(cut)[-480:]) / 1048576), -6, delta=0.001)

    def test_invalid_and_clipping_leave_no_output(self):
        for bands in ([], [(1000, 1, 1)] * 9, [(100, 1, 1), (24000, 1, 0)],
                      [(1000, 0, 2)], [(1000, 1, math.nan)]):
            with self.assertRaises(ValueError):
                render(LIBRARY, self.source, self.output, bands)
            self.assertFalse(self.output.exists())
        with self.assertRaises(PcmClippingError):
            render(LIBRARY, self.source, self.output, [(1000, 1, 20)])
        self.assertFalse(self.output.exists())
        self.output.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            render(LIBRARY, self.source, self.output, [(1000, 1, 1)])
        self.assertEqual(self.output.read_bytes(), b"keep")
