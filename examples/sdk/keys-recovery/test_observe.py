from pathlib import Path
import tempfile
import unittest

from observe import FIELDS, load
from refill import read_log


class WaitObservations(unittest.TestCase):
    root = Path(__file__).parent

    def test_reference(self):
        rows = [r for tag in "abcd" for r in load(self.root / f"wake-{tag}.tsv")]
        base = [r for tag in "abcd" for r in read_log(self.root / f"base-{tag}.tsv")]
        self.assertEqual(sum(72000-r["resume"] for r in rows if not r["index"]), 1121280)
        self.assertEqual(sum(int(r[6]) for r in base), 1125120)
        empty = [r for r in rows if r["write"] and not r["padding1"]]
        self.assertEqual(len(empty), 13)
        controls = [r for r in empty if r["kind"] == "sleep"]
        self.assertEqual(len(controls), 12)
        self.assertTrue(all(r["played_all"] and r["padding0"] > 0 for r in controls))
        early, = [r for r in empty if r["kind"] == "wait"]
        self.assertEqual((early["at"], early["padding0"], early["stream_frames"]), (28720, 0, 0))
        self.assertFalse(early["played_all"])

    def test_corruption(self):
        lines = (self.root / "wake-a.tsv").read_text(encoding="utf-8").splitlines()
        stall = next(i for i, line in enumerate(lines) if "\tsleep\t" in line)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.tsv"
            for i, field, value in [(1, "device1", 0), (2, "at", 22000), (2, "ticks1", 999999),
                                    (2, "padding1", 1441), (2, "index", 0),
                                    (stall, "kind", "wait"), (stall, "padding0", 1),
                                    (-1, "padding1", 1)]:
                with self.subTest(field=field):
                    bad = lines.copy()
                    row = bad[i].split("\t")
                    row[FIELDS.index(field)] = str(value)
                    bad[i] = "\t".join(row)
                    path.write_text("\n".join(bad), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)


if __name__ == "__main__":
    unittest.main()
