# SPDX-License-Identifier: MIT
import unittest

from pitch_edge_study import EDGE, GUARD, compare, protect


class EdgeStudy(unittest.TestCase):
    def test_identity(self):
        x = [100, -100] * (GUARD+1)
        output, ends = compare(x, x)
        self.assertEqual(output, x)
        self.assertEqual([e["steps16"] for e in ends], [0, 0])

    def test_unreachable_limit(self):
        x = [0] * (GUARD+1)
        y = x.copy()
        y[EDGE] = 900
        self.assertEqual(protect(x, y), (y, 0))

    def test_independent_ends(self):
        x = [1000] * (2*GUARD+2)
        x[20] += 100
        y = x.copy()
        y[20] += 10
        z, ends = compare(x, y)
        self.assertGreater(ends[0]["steps16"], 0)
        self.assertEqual(ends[1]["steps16"], 0)
        self.assertEqual(z[EDGE+1:], y[EDGE+1:])
        self.assertLessEqual(ends[0]["peak10"][2], 100)
        self.assertLessEqual(abs(ends[0]["deltaDb"]), .25)

    def test_reject_missing_context(self):
        with self.assertRaises(ValueError):
            compare([0]*100, [0]*100)
        x = [0] * (GUARD+1)
        with self.assertRaises(ValueError):
            protect(x, [1] + x[1:])


if __name__ == "__main__":
    unittest.main()
