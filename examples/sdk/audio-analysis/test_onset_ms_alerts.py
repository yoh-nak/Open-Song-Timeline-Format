# SPDX-License-Identifier: MIT
import math
import unittest

from onset_ms_alerts import LONG, STEP, evaluate, events, summarize
from onset_ms_stability import source


class Alerts(unittest.TestCase):
    def test_runs(self):
        self.assertEqual(events([-1.]*7, 3), [(0, 2)])
        self.assertEqual(events([-.2, -.2, None, -.2, -.2, 0., -.2, -.2], 2),
                         [(0, 1), (3, 4), (6, 7)])
        self.assertEqual(events([-1e-14, -.5, .1, -.5], 2), [])
        for count in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                events([], count)
        for value in (math.nan, math.inf, 1.1, False):
            with self.assertRaises(ValueError):
                events([value], 1)

    def test_step_accounting(self):
        row = evaluate([1.]*9 + [-1.]*19, 3)
        self.assertEqual(row["falseFrames"], [STEP])
        self.assertTrue(row["activeAtStep"])
        self.assertIsNone(row["freshFrame"])
        self.assertIsNone(row["crossingFrame"])
        row = evaluate([1.]*11 + [-1.]*3 + [1.] + [-1.]*13, 3)
        self.assertEqual(row["crossingFrame"], STEP+2*LONG)
        self.assertFalse(row["activeAtStep"])
        self.assertEqual(row["freshFrame"], STEP+6*LONG)
        self.assertEqual(evaluate([1.]*12 + [-1.]*16, 3)["freshFrame"], STEP+3*LONG)
        with self.assertRaises(ValueError):
            evaluate([1.]*27, 1)

    def test_denominators(self):
        a = ([-1.]*3 + [1.])*3 + [-1.]*16
        b = [-1.]*28
        c = [1.]*11 + [-1.]*17
        result = summarize([a, b, c], 3)
        self.assertEqual([result[k] for k in ("falseEvents", "falseTraces", "activeAtStep",
                                            "crossing", "fresh", "noFresh")], [4, 2, 1, 1, 1, 2])
        self.assertEqual(result["medianFrames"], 3*LONG)
        self.assertIsNone(summarize([b, c], 3)["p90Frames"])

    def test_source(self):
        self.assertEqual(next(source(8130)), next(source(8130, rho=.6)))
        for bad in (0, -1, 1.1, math.nan, True):
            with self.assertRaises(ValueError):
                next(source(8130, rho=bad))
        pairs = list(source(8130, rho=.2))
        for segment, sign in ((pairs[:24], 1), (pairs[24:], -1)):
            x, y = [sum(v, []) for v in zip(*segment)]
            rho = sum(a*b for a, b in zip(x,y))/math.sqrt(sum(a*a for a in x)*sum(b*b for b in y))
            self.assertAlmostEqual(rho, sign*.2, delta=.02)
