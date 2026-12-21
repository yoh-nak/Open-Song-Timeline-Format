import tempfile
import unittest
from pathlib import Path

from restart_stages import BLOCK_NS, CAPTURES, STAGES, load


class RestartStageTests(unittest.TestCase):
    def test_archived_stages(self):
        rows = [p for path in CAPTURES for p in load(path, stages=True)]
        self.assertEqual(sum(p["capacity"] for p in rows), 552960)
        late = [p for p in rows if p["restart_ns"] > BLOCK_NS]
        self.assertEqual(len(late), 35)
        self.assertEqual(sum(p["start_ns"] > BLOCK_NS for p in rows), 24)
        self.assertTrue(all(max(STAGES, key=p.get) == "start_ns" for p in late))

    def test_reject_bad_accounting(self):
        lines = CAPTURES[0].read_text().splitlines()
        fields = lines[0].split("\t")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "trace.tsv"
            for name, value in [("first_ticks", 0), ("first_ticks", 11521),
                                ("progress_ns", -1), ("compare_ns", 777),
                                ("restart_ns", 99999999)]:
                with self.subTest(name=name, value=value):
                    row = lines[1].split("\t")
                    row[fields.index(name)] = str(value)
                    path.write_text("\n".join([lines[0], "\t".join(row), *lines[2:]]))
                    with self.assertRaises(ValueError):
                        load(path, stages=True)

    def test_formats_are_distinct(self):
        with self.assertRaisesRegex(ValueError, "header"):
            load(CAPTURES[0])
        with self.assertRaisesRegex(ValueError, "header"):
            load(CAPTURES[0].with_name("restarts.tsv"), stages=True)
