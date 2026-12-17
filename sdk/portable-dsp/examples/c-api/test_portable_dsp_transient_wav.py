# SPDX-License-Identifier: MIT
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from pcm16_wav import PcmClippingError
from portable_dsp_transient_wav import render
from transient_demo import levels


class TransientTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_independent_step_response(self):
        write(self.src, [.2]*2400 + [.02]*9600 + [0]*12000, width=3)
        baseline = levels(self.src)
        for index, options in enumerate((dict(attack_db=6), dict(sustain_db=-9))):
            path = self.root / f"{index}.wav"
            render(self.src, path, **options)
            result = levels(path)
            self.assertEqual(result[1-index], baseline[1-index])
            change = result[index] - baseline[index]
            if index == 0:
                self.assertTrue(4 < change < 6)
            else:
                self.assertTrue(-9 < change < -5)

    def test_stereo_link_and_block_invariance(self):
        frames = [(.2, -.2)]*700 + [(.01, -.001)]*3000 + [(.001, -.2)]*200
        write(self.src, (x for frame in frames for x in frame), channels=2, width=3)
        other = self.root / "other.wav"
        for dst, size in ((self.dst, 37), (other, 4096)):
            render(self.src, dst, attack_db=6, sustain_db=-6, block_frames=size)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        wet, dry = samples(self.dst), samples(self.src)
        self.assertGreater(wet[0], .39)
        for i in range(0, len(wet), 2):
            self.assertAlmostEqual(wet[i]*dry[i+1], wet[i+1]*dry[i], delta=5e-8)

    def test_neutral_and_silence(self):
        for rate, width in ((16000, 2), (44100, 3), (96000, 3)):
            a, b = self.root / f"in{rate}.wav", self.root / f"out{rate}.wav"
            write(a, [-1, 0, 1 - 2**(1-width*8)], rate=rate, width=width)
            render(a, b, block_frames=1)
            self.assertEqual(samples(a), samples(b))
        write(self.src, [0]*61)
        render(self.src, self.dst, attack_db=18, sustain_db=18)
        self.assertEqual(samples(self.dst), [0]*61)

    def test_clipping_trim_and_overwrite(self):
        write(self.src, [0]*100 + [.9]*200)
        original = self.src.read_bytes()
        with self.assertRaises(PcmClippingError):
            render(self.src, self.dst, attack_db=12, block_frames=31)
        self.assertFalse(self.dst.exists())
        render(self.src, self.dst, attack_db=12, trim_db=-12)
        saved = self.dst.read_bytes()
        with self.assertRaises((FileExistsError, ValueError)):
            render(self.src, self.dst)
        self.assertEqual(saved, self.dst.read_bytes())
        self.assertEqual(original, self.src.read_bytes())

    def test_invalid_inputs(self):
        write(self.src, [0]*50, rate=48000)
        for opts in (dict(attack_db=float("nan")), dict(sustain_db=-19),
                     dict(trim_db=1), dict(block_frames=True)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(self.src, self.dst, **opts)
            self.assertFalse(self.dst.exists())
        low = self.root / "low.wav"
        write(low, [0]*50, rate=8000)
        with self.assertRaises(ValueError):
            render(low, self.dst)
