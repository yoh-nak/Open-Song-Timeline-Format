# SPDX-License-Identifier: MIT
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from portable_dsp_ducker_wav import render


class DuckerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.src, self.key, self.dst = (self.root / name for name in ("bed.wav", "key.wav", "wet.wav"))

    def test_exact_ramps_hold_and_retrigger(self):
        cuts = [0, 3, 6, 9, 12, 12, 12, 12, 9, 6, 9, 12, 12, 9, 6, 3, 0]
        write(self.src, [.5]*len(cuts), rate=16000, width=3)
        write(self.key, [.5 if i in (1, 2, 3, 5, 10) else 0 for i in range(len(cuts))], rate=16000)
        info = render(self.src, self.key, self.dst, attack_ms=.25, hold_ms=.125,
                      release_ms=.25, block_frames=3)
        self.assertEqual(info["holdFrames"], 2)
        self.assertEqual(info["peakReductionDb"], 12)
        for sample, cut in zip(samples(self.dst), cuts, strict=True):
            self.assertAlmostEqual(sample, .5*10**(-cut/20), delta=1e-7)

    def test_stereo_key_and_no_leakage(self):
        write(self.src, [.5, .5, .5, 0, .5])
        write(self.key, [.1, -.1, 0, .9, .01, 0, .5, .5, 0, 0], channels=2, width=3)
        render(self.src, self.key, self.dst, attack_ms=0, release_ms=0, hold_ms=0, depth_db=20)
        for sample, expected in zip(samples(self.dst), [.05, .05, .5, 0, .5], strict=True):
            self.assertAlmostEqual(sample, expected, delta=2e-5)

    def test_linked_program_and_blocks(self):
        write(self.src, [.5, -.25]*24000, channels=2, width=3)
        write(self.key, [.25]*500 + [0]*23500)
        other = self.root / "other.wav"
        for dst, size in ((self.dst, 37), (other, 4096)):
            render(self.src, self.key, dst, block_frames=size)
        self.assertEqual(self.dst.read_bytes(), other.read_bytes())
        data = samples(self.dst)
        self.assertLess(max(abs(l/2+r) for l, r in zip(data[::2], data[1::2])), 2e-7)
        self.assertEqual(data[-2:], [.5, -.25])

    def test_bypass_and_input_preservation(self):
        write(self.src, [-1, 0, .5, .99])
        write(self.key, [.8]*4)
        original = self.src.read_bytes(), self.key.read_bytes()
        render(self.src, self.key, self.dst, depth_db=0)
        self.assertEqual(self.dst.read_bytes(), original[0])
        for path in (self.src, self.key, self.dst):
            with self.assertRaises((ValueError, FileExistsError)):
                render(self.src, self.key, path)
        self.assertEqual(original, (self.src.read_bytes(), self.key.read_bytes()))

    def test_alignment_and_validation(self):
        write(self.src, [.25]*20)
        write(self.key, [.5]*20)
        for opts in (dict(depth_db=-1), dict(attack_ms=float("nan")), dict(hold_ms=-1),
                     dict(threshold_dbfs=1), dict(block_frames=True), dict(release_ms=10001)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(self.src, self.key, self.dst, **opts)
        for rate, count in ((44100, 20), (48000, 19), (48000, 21)):
            bad = self.root / f"{count}.wav"
            write(bad, [.5]*count, rate=rate)
            with self.assertRaises(ValueError):
                render(self.src, bad, self.dst)
            self.assertFalse(self.dst.exists())
