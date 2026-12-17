# SPDX-License-Identifier: MIT
"""Set PORTABLE_DSP_EQ_LIBRARY to the standalone C ABI library."""

import math
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from dynamic_eq_demo import amplitude, measure
from pcm16_wav import PcmClippingError
from portable_dsp_dynamic_eq_wav import render

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class DynamicEQTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "source.wav"
        self.dest = self.folder / "wet.wav"

    def test_selectivity_and_recovery(self):
        gains = measure(LIBRARY, self.folder)
        expected = -0.75 * (20 * math.log10(0.32 / math.sqrt(2)) + 24)
        self.assertAlmostEqual(gains[57600, 1000], expected, delta=0.03)
        self.assertLess(abs(gains[57600, 250]), 0.03)
        for start in (14400, 110400):
            self.assertLess(abs(gains[start, 1000]), 0.01)

    def test_linked_pcm24_and_block_boundaries(self):
        # The quieter right channel cannot trigger the threshold alone.
        write(self.source, (a * math.sin(math.tau*i/48) for i in range(24007)
                            for a in (0.4, -0.02)), channels=2, width=3)
        original = self.source.read_bytes()
        other = self.folder / "other.wav"
        for block, destination in ((37, self.dest), (512, other)):
            result = render(LIBRARY, self.source, destination, center_hz=1000,
                            max_cut_db=6, block_frames=block)
            self.assertEqual(result["detectorFrames"], 480)
            self.assertAlmostEqual(result["peakReductionDb"], 6, delta=1e-6)
        self.assertEqual(original, self.source.read_bytes())
        self.assertEqual(self.dest.read_bytes(), other.read_bytes())
        output = samples(self.dest)
        self.assertEqual(len(output), 48014)
        for ch, level in enumerate((0.4, 0.02)):
            measured = amplitude(output[ch::2], 1000, 14400)
            self.assertAlmostEqual(20*math.log10(measured/level), -6, delta=0.001)

    def test_attack_release_and_bypass(self):
        write(self.source, ((0.4 if i < 12000 else 0.02) * math.sin(math.tau*i/48)
                            for i in range(24000)))
        def process(name, **options):
            path = self.folder / (name + ".wav")
            render(LIBRARY, self.source, path, center_hz=1000, **options)
            return samples(path)

        fast = process("fast", attack_ms=1, release_ms=1)
        slow = process("slow", attack_ms=100, release_ms=500)
        self.assertLess(amplitude(fast, 1000, 960, 960), amplitude(slow, 1000, 960, 960))
        self.assertGreater(amplitude(fast, 1000, 14400), amplitude(slow, 1000, 14400))
        self.assertEqual(samples(self.source), process("unity", ratio=1))
        self.assertEqual(samples(self.source), process("bypass", max_cut_db=0))

    def test_opposite_polarities_and_detector_clock(self):
        for rate in (16000, 44100, 96000):
            source = self.folder / f"in-{rate}.wav"
            dest = self.folder / f"out-{rate}.wav"
            write(source, (sign * 0.4 * math.sin(math.tau*1000*i/rate)
                           for i in range(rate // 5) for sign in (1, -1)), rate=rate, channels=2)
            info = render(LIBRARY, source, dest, center_hz=1000)
            self.assertEqual(info["detectorFrames"], rate // 100)
            self.assertGreater(info["peakReductionDb"], 8.99)
            data = samples(dest)
            self.assertEqual(data[::2], [-x for x in data[1::2]])

    def test_invalid_and_overwrite(self):
        write(self.source, [0.25] * 200)
        for options in (dict(q=0), dict(ratio=0.5), dict(threshold_dbfs=1), dict(max_cut_db=-1),
                        dict(attack_ms=0), dict(release_ms=math.nan), dict(block_frames=0)):
            with self.assertRaises(ValueError):
                render(LIBRARY, self.source, self.dest, center_hz=1000, **options)
            self.assertFalse(self.dest.exists())
        with self.assertRaises(ValueError):
            render(LIBRARY, self.source, self.dest, center_hz=24000)
        self.assertFalse(self.dest.exists())
        self.dest.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            render(LIBRARY, self.source, self.dest, center_hz=1000)
        self.assertEqual(self.dest.read_bytes(), b"keep")

    def test_overload_leaves_no_destination(self):
        # A sudden polarity change can align the dry peak with the inverted band.
        write(self.source, [0.7 * math.sin(math.tau*i/48) for i in range(12012)] + [-1])
        with self.assertRaises(PcmClippingError):
            render(LIBRARY, self.source, self.dest, center_hz=1000)
        self.assertFalse(self.dest.exists())
