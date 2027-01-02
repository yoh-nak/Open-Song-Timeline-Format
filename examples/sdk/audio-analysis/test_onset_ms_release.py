# SPDX-License-Identifier: MIT
from itertools import product
import math
import unittest

from onset_ms_alerts import CorrelationAlert, events
from onset_ms_correlation import local_stereo, matched
from onset_ms_release import score


class Release(unittest.TestCase):
    def test_bounds_and_missing(self):
        gate = CorrelationAlert(2, enter=-.2, release=.1)
        values = [-.3, -.2, -.4, -.4, 0., .099, .1, -.5, None, -.5, -.5, None]
        expected = [False, False, False, True, True, True, False, False, False, False, True, False]
        self.assertEqual([gate.update(x) for x in values], expected)
        self.assertEqual(events(values, 2, enter=-.2, release=.1), [(2, 3), (9, 10)])
        gate.update(-1.)
        gate.reset()
        self.assertFalse(gate.update(-1.))
        with self.assertRaises(ValueError):
            gate.update(math.nan)
        self.assertTrue(gate.update(-1.))
        for a,b in ((-.1, -.2), (-1., 0.), (0., 1.1), (0., math.nan), (False, .5)):
            with self.assertRaises(ValueError):
                CorrelationAlert(2, enter=a, release=b)

    def test_legacy(self):
        for xs in product((None, -.5, -1e-12, .1), repeat=5):
            for n in (1, 2, 3, 5):
                run = 0
                ref = []
                for i, v in enumerate(xs):
                    run = run+1 if v is not None and v < -1e-12 else 0
                    if run == n:
                        ref.append((i+1-n, i))
                self.assertEqual(events(xs, n), ref)

    def test_meter_unavailable(self):
        _, x, _ = next(matched(8130))
        for rate in (44100, 48000):
            for status, gain in (("silentChannel", 0.), ("belowFloor", 1e-8)):
                t = CorrelationAlert(2, release=.1)
                flags = []
                for i, g in enumerate((-1., -1., gain, -1., -1.)):
                    row = local_stereo(x, [v*g for v in x], 9000+i*2048, 500,
                                       sample_rate=rate, min_power=1e-12)
                    b = row["bands"][0]
                    if i == 2:
                        self.assertEqual(b["correlationStatus"], status)
                    flags.append(t.update(b["correlation"]))
                self.assertEqual(flags, [False, True, False, False, True])

    def test_denominators(self):
        a = [-.2]*12 + [.05, .1] + [-.3]*14
        b = [-.2]*28
        c = [.2]*28
        report = score([a,b,c], .1)
        self.assertEqual([report[k] for k in ("activeAtStep","released","stillActive",
                                              "reenteredTraces","medianReleaseFrames")],
                         [2,1,1,1,4096])
        self.assertIsNone(score([b,c], .1)["medianReleaseFrames"])
