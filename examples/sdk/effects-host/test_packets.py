# SPDX-License-Identifier: MIT
import unittest
from pathlib import Path
from check_packets import check, read


class Packets(unittest.TestCase):
    def test_traces(self):
        for name in ("ping-64.csv", "ping-64-min.csv"):
            rows = read(Path(__file__).with_name(name))
            self.assertEqual(check(rows)["slices"], len(rows))
            for bad in (rows[:-1], rows[1:], rows[:1]+rows, rows[:-8]):
                with self.assertRaises(ValueError):
                    check(bad)
            for col in range(12):
                changed = rows[1].copy()
                changed[col] = -1
                with self.assertRaises(ValueError):
                    check([rows[0], changed]+rows[2:])

    def test_misses(self):
        rows = read(Path(__file__).with_name("ping-64.csv"))
        for row in rows:
            if row[4]:
                break
            row[8] = 30_000_000
        rows[0][-1] = 2_000_000
        result = check(rows)
        self.assertGreaterEqual(result["over"], 1)
        self.assertGreaterEqual(result["late"], 1)
        self.assertLess(result["min_margin_us"], 0)


if __name__ == "__main__":
    unittest.main()
