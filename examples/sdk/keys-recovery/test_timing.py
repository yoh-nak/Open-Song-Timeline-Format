from pathlib import Path
import tempfile
import unittest

from timing import read_trials


class ClockLog(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).with_name("timing.tsv")
        self.rows = source.read_text(encoding="utf-8").splitlines()
        self.assertEqual(sum(t["suffix"] for t in read_trials(source)), 1395360)

    def reject(self):
        with tempfile.TemporaryDirectory() as directory:
            log = Path(directory) / "bad.tsv"
            log.write_text("\n".join(self.rows), encoding="utf-8")
            with self.assertRaises(ValueError):
                read_trials(log)

    def change(self, column, value):
        fields = self.rows[1].split("\t")
        fields[column] = str(value)
        self.rows[1] = "\t".join(fields)
        self.reject()

    def test_truncated(self):
        self.rows.pop()
        self.reject()

    def test_wrong_resume(self):
        self.change(4, 22000)

    def test_reversed_time(self):
        self.change(8, 0)

    def test_stalled_device(self):
        self.change(3, self.rows[1].split("\t")[2])


if __name__ == "__main__":
    unittest.main()
