# SPDX-License-Identifier: MIT
import unittest

from pitch_edge_smooth import EDGE, GUARD, refine, smooth
from pitch_edge_study import compare, peak


class SmoothTests(unittest.TestCase):
    def test_silent_and_within(self):
        for value in (0, -32768, 32767):
            x = [value]*(GUARD+1)
            self.assertEqual(smooth(x, x), (x, 0))

    def test_no_solution(self):
        dry = [0]*(GUARD+1)
        wet = dry.copy()
        wet[EDGE] = 32767
        self.assertEqual(smooth(dry, wet), (wet, 0))

    def test_level_limit(self):
        dry = [0]*(GUARD+1)
        wet = dry.copy()
        dry[221], wet[221] = 500, 1000
        self.assertEqual(smooth(dry, wet), (wet, 0))

    def test_first_passing_step(self):
        dry = [10000]*(GUARD+1)
        wet = dry.copy()
        dry[221], wet[221] = 10960, 11000
        result, step = smooth(dry, wet)
        self.assertEqual(step, 1)
        self.assertLessEqual(peak(result, EDGE), 960)
        self.assertEqual(wet[221], 11000)
        self.assertEqual(result[EDGE:], wet[EDGE:])

    def test_both_directions(self):
        dry = [10000]*(GUARD+1)
        wet = dry.copy()
        dry[221] = 10960
        wet[221] = 11000
        x, y = dry+dry[::-1], wet+wet[::-1]
        _, ends = compare(x, y)
        # Supply bypass metadata to isolate placement from blend selection.
        for e in ends:
            e.update(steps16=0, peak10=[960, 1000, 1000], peak25=[1000, 1000], deltaDb=0)
        result, events = refine(x, y, ends)
        self.assertEqual(len(events), 2)
        self.assertEqual(result, result[::-1])
        self.assertNotEqual(result, y)
        self.assertEqual(result[EDGE:-EDGE], y[EDGE:-EDGE])


if __name__ == "__main__":
    unittest.main()
