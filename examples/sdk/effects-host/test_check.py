# SPDX-License-Identifier: MIT
import csv
from pathlib import Path
import tempfile
import unittest

from check import summarize


class TraceTest(unittest.TestCase):
    def test_recordings(self):
        self.assertEqual(summarize(Path(__file__).with_name("normal.csv")), 1)
        self.assertEqual(summarize(Path(__file__).with_name("delayed.csv"), True), 1)

    def test_faults(self):
        with Path(__file__).with_name("delayed.csv").open() as stream:
            source = list(csv.DictReader(stream))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            for key, value in (("forced", "0"), ("gap_us", "1"), ("service_us", "nan"),
                               ("start", "0"), ("parts", "1"), ("frames", "2"), ("queued", "1")):
                with self.subTest(key=key):
                    rows = [r.copy() for r in source]
                    next(r for r in rows if r["forced"] == "1")[key] = value
                    with path.open("w", newline="") as stream:
                        writer = csv.DictWriter(stream, fieldnames=list(source[0]))
                        writer.writeheader()
                        writer.writerows(rows)
                    with self.assertRaises(ValueError):
                        summarize(path, True)


if __name__ == "__main__":
    unittest.main()
