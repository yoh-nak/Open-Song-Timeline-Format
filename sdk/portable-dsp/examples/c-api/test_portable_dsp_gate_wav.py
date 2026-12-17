# SPDX-License-Identifier: MIT
import math
from pathlib import Path
import tempfile
import unittest

from drive_demo import samples, write
from portable_dsp_gate_wav import _Dynamics, render


class DynamicsTests(unittest.TestCase):
    def test_hold_restarts_and_hysteresis_does_not_reopen(self):
        gate = _Dynamics(1000, 1, -20, 40, 0, 0, None, 6, 2)
        self.assertEqual([gate.target(x) for x in (.07, .1, .04, .06, .04, .04, .04, .07)],
                         [40, 0, 0, 0, 0, 0, 40, 40])

    def test_attack_peak_expiry_and_release(self):
        gate = _Dynamics(1000, 1, -20, 40, 1, 1, None, 0, 0)
        block = [.5] + [.01]*5
        gate.process(block)
        self.assertAlmostEqual(block[0], .5 * 10 ** (-2/math.e))
        self.assertAlmostEqual(block[4], .01 * 10 ** (-2*math.exp(-5)))
        self.assertAlmostEqual(gate.reduction, 40*(1-math.exp(-1)+math.exp(-6)))

    def test_expander_curve_and_floor(self):
        exp = _Dynamics(48000, 1, -20, 36, 0, 0, 2.5, 0, 0)
        self.assertEqual([exp.target(x) for x in (.5, .1, .01, .001, 0)], [0, 0, 30, 36, 36])

    def test_stereo_and_chunk_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for width in (2, 3):
                src = root / f"in{width}.wav"
                write(src, [.25, -.25, .001, -.5]*200 + [.001, -.001]*6000, channels=2, width=width)
                original = src.read_bytes()
                for mode in ("gate", "expander"):
                    a, b = [root / f"{mode}{width}{n}.wav" for n in (37, 512)]
                    for dst, size in ((a, 37), (b, 512)):
                        render(src, dst, mode=mode, attack_ms=0, block_frames=size)
                    self.assertEqual(a.read_bytes(), b.read_bytes())
                    self.assertEqual(samples(a)[:800], samples(src)[:800])
                    self.assertLess(abs(samples(a)[-1]), abs(samples(src)[-1]))
                    self.assertEqual(src.read_bytes(), original)
                    with self.assertRaises((ValueError, FileExistsError)):
                        render(src, a)
                    self.assertEqual(a.read_bytes(), b.read_bytes())

    def test_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "in.wav"
            write(src, [-1, .5, 0, -.001]*500)
            for i, options in enumerate((dict(range_db=0), dict(mode="expander", ratio=1))):
                dst = Path(tmp) / f"{i}.wav"
                render(src, dst, **options)
                self.assertEqual(samples(src), samples(dst))

    def test_invalid_settings_before_io(self):
        for options in (dict(mode="other"), dict(ratio=2), dict(mode="expander", hold_ms=0),
                        dict(mode="expander", ratio=.5), dict(range_db=float("nan")),
                        dict(threshold_dbfs=1), dict(attack_ms=-1), dict(block_frames=True)):
            with self.subTest(options=options), self.assertRaises(ValueError):
                render("missing.wav", "unused.wav", **options)
