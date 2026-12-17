# SPDX-License-Identifier: MIT
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from granular_delay_demo import measure
from portable_dsp_granular_delay_wav import render


class GranularDelayTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.src, self.dst = self.root / "in.wav", self.root / "out.wav"

    def test_fixed_delay_sample_exact_including_last_frame(self):
        for rate, width in ((16000, 2), (44100, 3), (96000, 3)):
            src, dst = self.root / f"in{rate}.wav", self.root / f"out{rate}.wav"
            write(src, [-1, 0, .25, -.5, 1-2**(1-8*width)]*1000, rate=rate, width=width)
            info = render(src, dst, delay_ms=10, grain_ms=7, scatter_ms=0, mix=1, block_frames=37)
            self.assertEqual(info["tailFrames"], rate//100)
            self.assertEqual(samples(dst), [0]*(rate//100) + samples(src))

    def test_reversed_impulse_timing_and_weights(self):
        peaks = measure(self.root)
        self.assertEqual(peaks[False], [(15600, .5)])
        self.assertEqual([i for i, x in peaks[True]], [13199, 17999])
        self.assertAlmostEqual(sum(x for i, x in peaks[True]), .5, delta=2e-7)

    def test_reverse_order_inside_each_slice(self):
        write(self.src, [0]*1200 + [.5, -.5], width=3)
        info = render(self.src, self.dst, reverse=True, scatter_ms=0, mix=1)
        data = samples(self.dst)
        self.assertEqual(len(data), 1202 + 14400 + 4799)
        self.assertEqual(info["outputFrames"], len(data))
        for i in (13199, 17999):
            self.assertLess(data[i-1], -.24)
            self.assertGreater(data[i], .24)

    def test_linked_scatter_and_seed_across_blocks(self):
        write(self.src, [.125, -.125, .25, -.25, 0, 0]*3100, channels=2, width=3)
        original = self.src.read_bytes()
        outputs = []
        for seed, size in ((42, 37), (42, 4096), (43, 37)):
            dst = self.root / f"{seed}-{size}.wav"
            render(self.src, dst, delay_ms=25, grain_ms=25, scatter_ms=40, reverse=True,
                   seed=seed, mix=1, block_frames=size)
            outputs.append(samples(dst))
        self.assertEqual(outputs[0], outputs[1])
        self.assertNotEqual(outputs[0], outputs[2])
        self.assertTrue(all(l == -r for l, r in zip(outputs[0][::2], outputs[0][1::2])))
        with self.assertRaises(FileExistsError):
            render(self.src, dst)
        self.assertEqual(original, self.src.read_bytes())

    def test_zero_delay_and_bypass(self):
        write(self.src, [-1, .125, 0, -.25])
        for i, opts in enumerate((dict(delay_ms=0, scatter_ms=0, mix=1), dict(mix=0, reverse=True))):
            dst = self.root / f"{i}.wav"
            info = render(self.src, dst, **opts)
            self.assertEqual(info["tailFrames"], 0)
            self.assertEqual(self.src.read_bytes(), dst.read_bytes())

    def test_invalid_controls(self):
        write(self.src, [0]*10)
        for opts in (dict(delay_ms=10, grain_ms=20, reverse=True), dict(grain_ms=float("nan")),
                     dict(scatter_ms=-1), dict(seed=-1), dict(mix=2), dict(block_frames=True)):
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                render(self.src, self.dst, **opts)
        self.assertFalse(self.dst.exists())
