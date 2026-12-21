from pathlib import Path
import tempfile
import unittest

from refill_pairs import FIELDS, ROOT, load


class RefillPairTests(unittest.TestCase):
    def test_running_clock_accumulates(self):
        rows = load(ROOT / "pairs4.tsv")
        self.assertEqual(len(rows), 64)
        self.assertEqual(sum(p["capacity"] for p in rows), 138240)
        self.assertEqual([p["origin"] for p in rows[:8]], [0]*4 + [11520, 23040, 34560, 46080])
        for p in rows:
            self.assertEqual(p["observed_ns"], p["before_ns"]+p["ready_ns"]+p["progress_ns"])

    def test_reject_stale_ticks_and_bad_intervals(self):
        lines = (ROOT / "pairs4.tsv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "pairs.tsv"
            for key, value, reason in [
                ("mode", "restart", "order"), ("origin", 0, "stream"),
                ("first_ticks", 11520, "stream"), ("first_ticks", 23041, "stream"),
                ("ticks", 11520, "stream"), ("last", 999999, "device"),
                ("at", 22001, "cursor"), ("progress_ns", -1, "timing"),
                ("submit_ns", 0, "timing"), ("ready_ns", 999999999, "timing"),
            ]:
                with self.subTest(key=key):
                    row = lines[5].split("\t")
                    row[FIELDS.index(key)] = str(value)
                    path.write_text("\n".join(lines[:5]+["\t".join(row)]+lines[6:]))
                    with self.assertRaisesRegex(ValueError, reason):
                        load(path)
            path.write_text("\n".join(lines[:-1]))
            with self.assertRaisesRegex(ValueError, "incomplete"):
                load(path)
