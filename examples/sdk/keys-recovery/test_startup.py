from pathlib import Path
import tempfile
import unittest

import observe
from startup import FIELDS, load


class Startup(unittest.TestCase):
    source = Path(__file__).with_name("startup.tsv")

    def test_recording(self):
        rows = load(self.source)
        self.assertEqual(sum(72000-r["resume"] for r in rows), 1161120)
        self.assertEqual([r["first_empty"] for r in rows if not r["hold_ms"]], ["none"]*12)
        early, = [r for r in rows if r["first_empty"] == "post"]
        self.assertEqual((early["start_ns"], early["post_ticks"]//8), (33240400, 662))
        self.assertEqual(sum(r["finished_before_wait"] for r in rows), 6)
        self.assertEqual(sum(not r["before_padding"] for r in rows), 7)

    def test_followup_waits(self):
        rows = observe.load(self.source.with_name("wake-regression.tsv"))
        empty = [r for r in rows if r["mode"] == "normal" and r["write"] and not r["padding1"]]
        self.assertEqual(len(empty), 3)
        self.assertEqual([r["at"] for r in empty if r["played_all"]], [55600])

    def test_invalid_trace(self):
        lines = self.source.read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.tsv"
            for field, value in [("pre_padding", 0), ("post_ticks", 11521),
                                 ("before_padding", 1440), ("after_device", 0),
                                 ("hold_ms", 45), ("refills", 1), ("end_ticks", 0)]:
                with self.subTest(field=field):
                    row = lines[1].split("\t")
                    row[FIELDS.index(field)] = str(value)
                    path.write_text("\n".join([lines[0], "\t".join(row), *lines[2:]]),
                                    encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)
            path.write_text("\n".join(lines[:-1]), encoding="utf-8")
            with self.assertRaises(ValueError):
                load(path)


if __name__ == "__main__":
    unittest.main()
