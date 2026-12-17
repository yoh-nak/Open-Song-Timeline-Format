# SPDX-License-Identifier: MIT
"""Set PORTABLE_DSP_EQ_LIBRARY to the standalone Portable DSP C ABI library."""

import math
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from multiband_demo import measure, settings
from pcm16_wav import PcmClippingError
from portable_dsp_multiband_wav import render

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class MultibandTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "dry.wav"
        self.target = self.folder / "result.wav"

    def test_selectivity(self):
        for i, row in enumerate(measure(LIBRARY, self.folder)):
            for j, gain in enumerate(row):
                if i == j:
                    self.assertTrue(-9 < gain < -8, gain)
                else:
                    self.assertLess(abs(gain), 0.05)

    def test_exact_unity_including_short_inputs_and_last_frame(self):
        for n, (rate, width, count) in enumerate(((16000, 2, 1), (44100, 3, 129),
                                                 (48000, 3, 1025), (96000, 2, 701))):
            source, target = (self.folder / f"{n}-{name}.wav" for name in ("a", "b"))
            scale = 1 << (8*width - 1)
            values = [((i * 982451653) % (2*scale) - scale) / scale for i in range(2*count)]
            values[-2:] = [-1, (scale-1)/scale]
            write(source, values, rate=rate, width=width, channels=2)
            info = render(LIBRARY, source, target, bands=settings([]), block_frames=37)
            self.assertEqual(info["compensatedFrames"], round(rate * 0.006))
            self.assertEqual(source.read_bytes(), target.read_bytes())

    def test_linked_channels_and_block_identity(self):
        write(self.source, (a * math.sin(math.tau*i/48) for i in range(12001)
                            for a in (0.4, -0.025)), width=3, channels=2)
        before = self.source.read_bytes()
        other = self.folder / "other.wav"
        for block, path in ((37, self.target), (512, other)):
            render(LIBRARY, self.source, path, bands=settings(["mid"]), block_frames=block)
        self.assertEqual(before, self.source.read_bytes())
        self.assertEqual(self.target.read_bytes(), other.read_bytes())
        wet = samples(other)
        self.assertEqual(len(wet), 24002)
        self.assertLess(max(wet[16000:20000:2]), 0.2)
        self.assertLess(max(abs(l + 16*r) for l, r in zip(wet[::2], wet[1::2])), 0.00001)

    def test_moving_crossover_changes_low_band(self):
        write(self.source, (0.35 * math.sin(math.tau*i/80) for i in range(12000)))
        a, b = self.target, self.folder / "other.wav"
        for low, path in ((300, a), (1000, b)):
            render(LIBRARY, self.source, path, crossovers=(low, 3000), bands=settings(["low"]))
        self.assertGreater(max(samples(a)[8000:10000]), 2 * max(samples(b)[8000:10000]))

    def test_overload_rejects_partial_export(self):
        # Reducing a sustained positive bass component can expose a negative peak.
        write(self.source, [0.5] * 8000 + [-1] + [0.5] * 500)
        with self.assertRaises(PcmClippingError):
            render(LIBRARY, self.source, self.target, bands=settings(["low"]), block_frames=37)
        self.assertFalse(self.target.exists())

    def test_invalid_settings_and_overwrite(self):
        write(self.source, [0.25] * 50)
        for options in (dict(crossovers=(300, 300)), dict(crossovers=(300, 24000)),
                        dict(bands=[]), dict(bands=[(-18, 0, 1, 2)] * 3),
                        dict(bands=[(-12, 3, -1, 80)] * 3), dict(block_frames=0)):
            with self.assertRaises(ValueError):
                render(LIBRARY, self.source, self.target, **options)
            self.assertFalse(self.target.exists())
        self.target.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            render(LIBRARY, self.source, self.target)
        self.assertEqual(self.target.read_bytes(), b"keep")
