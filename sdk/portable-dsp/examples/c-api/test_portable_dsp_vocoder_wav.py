# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from pcm16_wav import PcmClippingError
from portable_dsp_vocoder_wav import render
from vocoder_demo import measure

LIBRARY = os.environ.get("PORTABLE_DSP_EQ_LIBRARY")


@unittest.skipUnless(LIBRARY, "Set PORTABLE_DSP_EQ_LIBRARY")
class VocoderTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.src, self.key, self.dst = (self.root / f"{n}.wav" for n in ("carrier", "key", "out"))

    def test_transfer(self):
        for i, row in enumerate(measure(LIBRARY, self.root)):
            self.assertGreater(row[i], .14)
            self.assertGreater(row[i], 4 * row[1-i])

    def test_stereo_link_and_blocks(self):
        tone = [.15*math.sin(math.tau*i/96) for i in range(4801)]
        write(self.src, (x for v in tone for x in (v, -.5*v)), channels=2, width=3)
        write(self.key, (x for v in tone for x in (v, -v)), channels=2)
        original = self.src.read_bytes(), self.key.read_bytes()
        other = self.root / "other.wav"
        for dst, size in ((self.dst, 37), (other, 4096)):
            info = render(LIBRARY, self.src, self.key, dst, block_frames=size)
            self.assertEqual(info["outputFrames"], len(tone))
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        wet = samples(self.dst)
        self.assertGreater(max(wet), .03)
        self.assertLess(max(abs(l/2+r) for l, r in zip(wet[::2], wet[1::2])), 3e-7)
        with self.assertRaises(FileExistsError):
            render(LIBRARY, self.src, self.key, self.dst)
        self.assertEqual(original, (self.src.read_bytes(), self.key.read_bytes()))

    def test_silent_inputs_do_not_leak(self):
        write(self.src, [.25, -.125]*200, channels=2)
        write(self.key, [0]*200, width=3)
        for i, (carrier, mod) in enumerate(((self.src, self.key), (self.key, self.src))):
            out = self.root / f"silent{i}.wav"
            render(LIBRARY, carrier, mod, out)
            self.assertFalse(any(samples(out)))
        render(LIBRARY, self.src, self.key, self.dst, mix=0)
        self.assertEqual(self.src.read_bytes(), self.dst.read_bytes())

    def test_clip_rejection_and_recovery(self):
        write(self.src, (.5*math.sin(math.tau*i/96) for i in range(2400)))
        with self.assertRaises(PcmClippingError):
            render(LIBRARY, self.src, self.src, self.dst, gain_db=36)
        self.assertFalse(self.dst.exists())
        render(LIBRARY, self.src, self.src, self.dst, gain_db=0)
        self.assertEqual(len(samples(self.dst)), 2400)

    def test_alignment_and_controls(self):
        write(self.src, [.1]*20)
        for rate, count in ((44100, 20), (48000, 19), (48000, 21)):
            key = self.root / f"{count}.wav"
            write(key, [.2]*count, rate=rate)
            with self.assertRaises(ValueError):
                render(LIBRARY, self.src, key, self.dst)
        for opts in (dict(gain_db=float("nan")), dict(mix=-1), dict(block_frames=True),
                     dict(attack_ms=0), dict(release_ms=2001)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(LIBRARY, self.src, self.src, self.dst, **opts)
        self.assertFalse(self.dst.exists())
