from pathlib import Path
import tempfile
import unittest

from refill import HEADER, read_log


class RefillLog(unittest.TestCase):
    root = Path(__file__).parent

    def test_observations(self):
        frames = 0
        for capacity, expected_empty in [(1440, 2), (2880, 0)]:
            rows = [r for suffix in "ab" for r in
                    read_log(self.root / f"refill-{capacity}-{suffix}.tsv")]
            self.assertTrue(all(int(r[2]) == capacity for r in rows))
            frames += sum(int(r[6]) for r in rows)
            empty = [r for r in rows if int(r[3]) and not int(r[5])]
            self.assertEqual(sum(r[1] == "normal" for r in empty), expected_empty)
            self.assertEqual(sum(r[7] == "90" for r in empty), 6)
        self.assertEqual(frames, 1123680)

    def test_bad_packet(self):
        source = (self.root / "refill-1440-a.tsv").read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.tsv"
            for field, value in [("at", "23000"), ("queued", "1441"), ("count", "479"),
                                 ("packet", "2"), ("delay_ms", "90"), ("submit_ns", "-1")]:
                with self.subTest(field=field):
                    row = source[2].split("\t")
                    row[HEADER.index(field)] = value
                    path.write_text("\n".join(source[:2]+["\t".join(row)]+source[3:]), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        read_log(path)
            path.write_text("\n".join(source[:-1]), encoding="utf-8")
            with self.assertRaises(ValueError):
                read_log(path)


if __name__ == "__main__":
    unittest.main()
