from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import cpu_batch as batch


class BatchTests(unittest.TestCase):
    def test_recorded_granularity(self):
        groups = batch.load(batch.ROOT / "cpu_batch.tsv")
        single = groups[1, 0]
        self.assertEqual(len(single), 240)
        self.assertTrue(all(c == 0 and 0 < w < 10_000_000 for c, w, _ in single))
        continuous = groups[224, 0]
        self.assertEqual(gcd(*(c for c, _, _ in continuous)), 15_625_000)
        self.assertEqual(sum(c > w for c, w, _ in continuous), 28)
        self.assertTrue(all(0 < sleep < w for _, w, sleep in groups[224, 35]))

    def test_mismatched_fixture_and_bad_readings(self):
        rows = (batch.ROOT / "cpu_batch.tsv").read_text().splitlines()
        with TemporaryDirectory() as folder:
            path = Path(folder) / "batch.tsv"
            for line, field, value in [(1, 1, "23921"), (1, 2, "126161"), (2, 3, "1"),
                                       (1, 5, "-1"), (3, 7, "0"), (1, 7, "5")]:
                bad = rows.copy()
                parts = bad[line].split("\t")
                parts[field] = value
                bad[line] = "\t".join(parts)
                path.write_text("\n".join(bad))
                with self.assertRaisesRegex(ValueError, "bad CPU batch row"):
                    batch.load(path)
            path.write_text("\n".join(rows[:-1]))
            with self.assertRaisesRegex(ValueError, "incomplete"):
                batch.load(path)
