import tempfile
import unittest
from pathlib import Path

from check import ROOT, load


class TraceTests(unittest.TestCase):
    def test_reference(self):
        groups = load(ROOT / "sustained.tsv")
        for width, rows in groups.items():
            self.assertEqual(len(rows)*width, 864000)
            self.assertEqual(sum(p["events"] for p in rows), 240)
            self.assertEqual(sum(p["dsp"]*48000 > p["hz"]*width for p in rows),
                             int(width == 480))

    def test_corruption(self):
        lines = (ROOT / "sustained.tsv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.tsv"
            for field, value in [("events", 1), ("at", 0), ("hz", 0),
                                 ("remaining", 3000), ("queued", 3000), ("wait", -1)]:
                row = lines[7].split("\t")
                row[lines[0].split("\t").index(field)] = str(value)
                path.write_text("\n".join([*lines[:7], "\t".join(row), *lines[8:]]))
                with self.subTest(field=field), self.assertRaises(ValueError):
                    load(path)
            path.write_text("\n".join(lines[:-1]))
            with self.assertRaisesRegex(ValueError, "incomplete"):
                load(path)
