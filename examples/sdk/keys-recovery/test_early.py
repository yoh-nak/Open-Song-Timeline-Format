from pathlib import Path
import tempfile
import unittest

from early import FIELDS, load
import startup


class EarlyRefill(unittest.TestCase):
    source = Path(__file__).with_name("early.tsv")

    def test_complete_recording(self):
        rows = load(self.source)
        self.assertEqual(sum(72000-r["resume"] for r in rows), 1544320)
        eligible = [r for r in rows if r["early_frames"]]
        self.assertEqual(len(eligible), 9)
        self.assertEqual(sum(not r["hold_ms"] for r in eligible), 1)
        self.assertEqual(sum(not r["first_padding"] for r in rows), 5)
        self.assertTrue(all(r["first_padding"] or not r["padding"] for r in rows))
        self.assertFalse(any(r["empty"] for r in rows if not r["hold_ms"]))
        self.assertEqual(sum(r["empty"] for r in rows), 7)

    def test_original_mode(self):
        rows = startup.load(self.source.with_name("startup-regression.tsv"))
        self.assertEqual(sum(72000-r["resume"] for r in rows), 1158720)

    def test_corruption(self):
        lines = self.source.read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.tsv"
            for i, field, value in [(1, "policy", "fill"), (2, "early_frames", 480),
                                    (3, "early_frames", 960), (4, "early_frames", 0),
                                    (4, "first_padding", 960), (1, "release_ns", 0),
                                    (1, "after_wait", 1441), (1, "empty", 999),
                                    (1, "first_count", 481), (1, "end_ticks", 0)]:
                with self.subTest(row=i, field=field):
                    bad = lines.copy()
                    parts = bad[i].split("\t")
                    parts[FIELDS.index(field)] = str(value)
                    bad[i] = "\t".join(parts)
                    path.write_text("\n".join(bad), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)


if __name__ == "__main__":
    unittest.main()
