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

    def test_queue_pair(self):
        for mode, filename in ((0, "queues.tsv"), (1, "audio.tsv"), (1, "audio2.tsv")):
            groups = load(ROOT / filename)
            for capacity in (1440, 2880):
                rows = groups[capacity]
                self.assertEqual(len(rows), 1800)
                self.assertEqual(sum(p["events"] for p in rows), 240)
                self.assertEqual({p["mmcss"] for p in rows}, {mode})

    def test_bad_pair(self):
        lines = (ROOT / "queues.tsv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.tsv"
            for key, value in (("interval", "0"), ("mmcss", "1"), ("capacity", "2880")):
                row = lines[4].split("\t")
                row[lines[0].split("\t").index(key)] = value
                path.write_text("\n".join([*lines[:4], "\t".join(row), *lines[5:]]))
                with self.subTest(key=key), self.assertRaises(ValueError):
                    load(path)
