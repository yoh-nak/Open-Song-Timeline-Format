# SPDX-License-Identifier: MIT
import cmath
import json
import math
import unittest

from onset_ms_correlation import matched
from onset_ms_response import response, sweep, timings


def project(samples, center):
    return [sum(v * math.sin(math.pi*i/2048)**2 *
                cmath.exp(-2j*math.pi*(center+d)*i/2048) for i, v in enumerate(samples))
            for d in (-5, -4, -3, 3, 4, 5)]


class PolarityResponse(unittest.TestCase):
    def test_full_sweep(self):
        cases = list(sweep())
        self.assertEqual(len(cases), 48)
        json.dumps(cases, allow_nan=False)
        for a, b in zip(cases[::2], cases[1::2], strict=True):
            n = a["windows"]
            self.assertEqual(a["stepFrame"], 9000+n*2048+a["phaseFrames"])
            self.assertEqual(a["frames"], [9000, 9000+(2*n+2)*2048])
            self.assertEqual(len(a["bands"]), 4)
            for left, right in zip(a["bands"], b["bands"], strict=True):
                self.assertAlmostEqual(left["initial"], 1.)
                self.assertAlmostEqual(right["initial"], -1.)
                self.assertEqual(len(left["trace"]), n+2)
                for key in ("firstSignFrames", "settledFrames"):
                    self.assertIsNotNone(left[key])
                    self.assertEqual(left[key], right[key])
                for i, ((t, v), (u, w)) in enumerate(zip(left["trace"], right["trace"], strict=True), 1):
                    self.assertEqual(t, i*2048-a["phaseFrames"])
                    self.assertEqual(t, u)
                    self.assertAlmostEqual(v, -w, places=12)
                    if not a["phaseFrames"]:
                        self.assertAlmostEqual(v, 1-2*min(i, n)/n, places=12)
                        self.assertEqual(left["firstSignFrames"], (n//2+1)*2048)
                        self.assertEqual(left["settledFrames"], n*2048)

    def test_partial_window_direct_dft(self):
        _, x, _ = next(matched(8130))
        y = x[:1024] + [-v for v in x[1024:]]
        for rate, centers in ((44100, (23,70,116,163)), (48000, (21,64,107,149))):
            case = response(rate, 300, 1024)
            n = case["windows"]
            for center, band in zip(centers, case["bands"], strict=True):
                a, b = project(x, center), project(y, center)
                p, q = [sum(abs(z)**2 for z in bins) for bins in (a,b)]
                cross = sum((l*r.conjugate()).real for l,r in zip(a,b))
                for i, (_, value) in enumerate(band["trace"][:n]):
                    expected = ((n-1-2*i)*p + cross) / math.sqrt(n*p*((n-1)*p+q))
                    self.assertAlmostEqual(value, expected, places=11)

    def test_settling_requires_final_run(self):
        self.assertEqual(timings([(1, 1e-14), (2, None)], 1), (None, None))
        self.assertEqual(timings([(1, 1.), (2, 1.), (3, .8), (4, 1.)], 1), (1, None))
        self.assertEqual(timings([(1, -.5), (2, -.995), (3, -1.)], -1), (1, 2))
        for args in ((48000, 300, 2048), (48000, 300, 1, 0), (48000, 0), (96000, 300)):
            with self.assertRaises(ValueError):
                response(*args)
