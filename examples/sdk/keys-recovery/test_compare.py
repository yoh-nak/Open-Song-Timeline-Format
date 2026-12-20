from pathlib import Path
import tempfile
import unittest

from compare import read_pairs


class Comparison(unittest.TestCase):
    source = Path(__file__).with_name("compare.tsv")

    def test_recording(self):
        groups = read_pairs(self.source)
        self.assertEqual([sum(t["suffix"] for t in groups[m]) for m in ("poll", "event")],
                         [1403040, 1406400])
        self.assertEqual(sum(e["restart"] < p["restart"]
                             for p, e in zip(groups["poll"], groups["event"])), 24)

    def test_invalid_pairs(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.tsv"
            for index, field, value in [(2, "mode", "poll"), (2, "restart_wakes", "0"),
                                        (2, "initial_wakes", "0"), (1, "restart_wakes", "1"),
                                        (2, "first_ticks", "11521"), (2, "frequency", "48000"),
                                        (2, "capacity", "1920"), (2, "wait_ms", "60")]:
                with self.subTest(field=field, value=value):
                    lines = self.source.read_text(encoding="utf-8").splitlines()
                    fields = lines[index].split("\t")
                    fields[lines[0].split("\t").index(field)] = value
                    lines[index] = "\t".join(fields)
                    path.write_text("\n".join(lines), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        read_pairs(path)


if __name__ == "__main__":
    unittest.main()
