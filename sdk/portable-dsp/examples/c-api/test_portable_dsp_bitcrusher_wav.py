# SPDX-License-Identifier: MIT
"""Exact PCM and update-clock checks for the offline crusher example."""

from pathlib import Path
import tempfile
import unittest
import wave

from drive_demo import samples, write
from portable_dsp_bitcrusher_wav import render


class CrusherTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "in.wav"
        self.dest = self.folder / "out.wav"

    def test_midpoints_and_rails(self):
        write(self.source, [-1, -0.875, -0.25, -0.125, 0, 0.125, 0.25, 0.875, 32767/32768])
        render(self.source, self.dest, bits=3)
        self.assertEqual(samples(self.dest), [-1, -1, -0.25, -0.25, 0, 0.25, 0.25, 0.75, 0.75])

    def test_full_ramp(self):
        write(self.source, (i / 32768 for i in range(-32768, 32768)))
        render(self.source, self.dest, bits=6)
        self.assertEqual(set(samples(self.dest)), {i / 32 for i in range(-32, 32)})

    def test_fractional_clock_and_stereo(self):
        rate, hz, count = 44100, 8000, 44107
        data = [v for i in range(count) for v in (i / 8388608, -(i + 1) / 8388608)]
        write(self.source, data, rate=rate, channels=2, width=3)
        original = self.source.read_bytes()
        other = self.folder / "other.wav"
        render(self.source, self.dest, update_hz=hz, block_frames=37)
        render(self.source, other, update_hz=hz, block_frames=512)
        self.assertEqual(self.dest.read_bytes(), other.read_bytes())
        self.assertEqual(self.source.read_bytes(), original)
        with wave.open(str(self.dest)) as stream:
            self.assertEqual(stream.getparams()[:4], (2, 3, rate, count))
        # Independent closed form: the start of interval k is ceil(k * rate / hz).
        expected = []
        for frame in range(count):
            k = frame * hz // rate
            start = (k * rate + hz - 1) // hz
            expected.extend(data[2*start:2*start+2])
        self.assertEqual(samples(self.dest), expected)

    def test_partial_hold_and_mix(self):
        write(self.source, [0.125, 0.5, -0.25, -0.375, 0.25])
        render(self.source, self.dest, bits=3, hold_frames=3, mix=0.5, block_frames=2)
        self.assertEqual(samples(self.dest), [0.1875, 0.375, 0, -0.4375, -0.125])

    def test_bypass_and_equivalent_clocks(self):
        data = [i / 32768 for i in range(-2000, 2001)]
        write(self.source, data)
        for n, settings in enumerate((dict(bits=2, hold_frames=9, mix=0), dict(bits=24),
                                      dict(update_hz=48000), dict(hold_frames=1))):
            path = self.folder / f"identity-{n}.wav"
            render(self.source, path, **settings)
            self.assertEqual(samples(path), data)
        other = self.folder / "held.wav"
        render(self.source, self.dest, bits=6, hold_frames=12)
        render(self.source, other, bits=6, update_hz=4000)
        self.assertEqual(self.dest.read_bytes(), other.read_bytes())

    def test_invalid_and_no_overwrite(self):
        write(self.source, [0.25] * 32)
        for settings in ({}, dict(bits=1), dict(bits=25), dict(bits=True), dict(hold_frames=0),
                         dict(update_hz=48001), dict(update_hz=0), dict(update_hz=1, hold_frames=2),
                         dict(bits=6, mix=float("nan")), dict(bits=6, block_frames=0)):
            with self.assertRaises(ValueError):
                render(self.source, self.dest, **settings)
            self.assertFalse(self.dest.exists())
        self.dest.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            render(self.source, self.dest, bits=6)
        self.assertEqual(self.dest.read_bytes(), b"keep")
