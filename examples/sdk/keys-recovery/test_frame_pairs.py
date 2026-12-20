from collections import Counter
from pathlib import Path
import tempfile
import unittest

from frame_pairs import FIELDS, classify, load, pairs


class FramePairs(unittest.TestCase):
    root = Path(__file__).parent

    def test_archive(self):
        rows = [r for tag in "bc" for r in load(self.root / f"paired-{tag}.tsv")]
        self.assertEqual(sum(72000-r["resume"] for r in rows), 3040640)
        self.assertEqual(Counter(reason for reason, _, _ in pairs(rows)),
                         Counter(overshoot=21, padding=6, resume=1, matched=4))
        usable = [(w, f) for reason, w, f in pairs(rows) if reason == "matched"]
        self.assertEqual(sum(f["release_ns"] < w["release_ns"] for w, f in usable), 2)
        self.assertTrue(all(w["first_padding"] and f["first_padding"] for w, f in usable))

    def test_exclusions(self):
        rows = load(self.root / "paired-b.tsv")
        w, f = next((w, f) for reason, w, f in pairs(rows) if reason == "matched")
        self.assertEqual(classify(w, dict(f, confirmed=f["confirmed"]+480)), "moved")
        self.assertEqual(classify(dict(w, padding=0), dict(f, padding=0)), "empty_or_full")
        with self.assertRaises(ValueError):
            load(self.root / "paired-incomplete.tsv")

    def test_corruption(self):
        lines = (self.root / "paired-b.tsv").read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.tsv"
            for key, value in [("confirmed", 0), ("device", 0), ("hold_ms", 15),
                               ("target", 960), ("policy", "fill"), ("end_ticks", 0)]:
                with self.subTest(key=key):
                    row = lines[1].split("\t")
                    row[FIELDS.index(key)] = str(value)
                    path.write_text("\n".join([lines[0], "\t".join(row), *lines[2:]]),
                                    encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)


if __name__ == "__main__":
    unittest.main()
