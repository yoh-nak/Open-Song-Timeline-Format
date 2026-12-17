# SPDX-License-Identifier: MIT
import math
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from portable_dsp_wah_wav import _Wah, render
from wah_demo import measure


class WahTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_sweep_endpoints(self):
        gains = measure(self.root)
        for mode, selected in (("up", (0, 3)), ("down", (1, 2))):
            for i, db in enumerate(gains[mode]):
                self.assertAlmostEqual(db, 0 if i in selected else -11.84, delta=.02)

    def test_attack_and_release_time_constants(self):
        for rate in (16000, 48000, 96000):
            effect = _Wah(rate, 2, 400, 2400, 3, -36, -15, 5, 65, False, 1)
            block = [0.0, -.5] * (rate*5//1000)
            effect.process(block)
            expected = .25 * (1 - math.exp(-1))
            self.assertAlmostEqual(effect.power, expected)
            self.assertFalse(any(block[::2]))
            effect.process([0.0, 0.0] * (rate*65//1000))
            self.assertAlmostEqual(effect.power, expected/math.e)

    def test_stereo_link_and_chunk_invariance(self):
        data = [.25*math.sin(math.tau*i/80) for i in range(10000)]
        write(self.src, (x for v in data for x in (v, -v/16)), channels=2, width=3)
        original = self.src.read_bytes()
        other = self.root / "other.wav"
        for dst, size in ((self.dst, 37), (other, 4096)):
            render(self.src, dst, block_frames=size)
        self.assertEqual(other.read_bytes(), self.dst.read_bytes())
        wet = samples(self.dst)
        self.assertLess(max(abs(l/16+r) for l, r in zip(wet[::2], wet[1::2])), 3e-7)
        with self.assertRaises(FileExistsError):
            render(self.src, self.dst)
        self.assertEqual(original, self.src.read_bytes())
        self.assertEqual(other.read_bytes(), self.dst.read_bytes())

    def test_mix_zero_and_silence(self):
        for width in (2, 3):
            src, dst = self.root / f"a{width}.wav", self.root / f"b{width}.wav"
            write(src, [-1, .25, 0, 1-2**(1-8*width)], width=width)
            render(src, dst, mix=0, block_frames=1)
            self.assertEqual(src.read_bytes(), dst.read_bytes())
        write(self.src, [0]*100)
        render(self.src, self.dst, direction="down", mix=1)
        self.assertEqual(samples(self.dst), [0]*100)

    def test_invalid_inputs(self):
        write(self.src, [0]*40, rate=16000)
        for opts in (dict(high_hz=7201), dict(low_hz=2400), dict(q=float("nan")), dict(mix=2),
                     dict(floor_dbfs=-15), dict(attack_ms=0), dict(release_ms=-1),
                     dict(block_frames=True), dict(direction="reverse")):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(self.src, self.dst, **opts)
            self.assertFalse(self.dst.exists())
