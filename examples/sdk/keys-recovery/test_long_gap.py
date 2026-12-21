from pathlib import Path
import tempfile
import unittest

from restarts import load

TRACE = Path(__file__).with_name("long_gap.tsv")


class LongGapTests(unittest.TestCase):
    def test_recorded_coverage(self):
        rows = load(TRACE, long_gap=True)
        chunks = [(p["last"]-p["first"]+8191)//8192 for p in rows]
        self.assertEqual([chunks.count(n) for n in (2, 3, 4)], [8, 8, 8])
        self.assertEqual(sum(p["capacity"] for p in rows), 51840)
        self.assertEqual(sum(72000-p["end"] for p in rows), 700320)
        with self.assertRaises(ValueError):
            load(TRACE, stages=True)

    def test_bounds_and_partial_capture(self):
        lines = TRACE.read_text().splitlines()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "gap.tsv"
            for delta in (0, 8192, 8193, 32768, 32769):
                row = dict(zip(lines[0].split("\t"), lines[1].split("\t")))
                row["last"] = str(int(row["first"])+delta)
                row["resume"] = str(int(row["at"])+delta)
                row["end"] = str(int(row["resume"])+int(row["capacity"]))
                path.write_text("\n".join([lines[0], "\t".join(row.values()), *lines[2:]]))
                if 0 < delta <= 32768:
                    self.assertEqual(len(load(path, long_gap=True)), 24)
                else:
                    with self.assertRaisesRegex(ValueError, "device interval"):
                        load(path, long_gap=True)
            path.write_text("\n".join(lines[:-1]))
            with self.assertRaisesRegex(ValueError, "incomplete"):
                load(path, long_gap=True)
