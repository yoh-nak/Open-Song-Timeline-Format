from pathlib import Path
import tempfile
import unittest

from refill_cpu import FIELDS, load, stats


class ProfileLog(unittest.TestCase):
    root = Path(__file__).parent

    def test_recording(self):
        rows = [row for tag in "abcdef" for row in load(self.root / f"cpu-{tag}.tsv")]
        self.assertEqual(sum(r["count"] for r in rows), 1683840)
        live = [p for p in rows if p["packet"]]
        self.assertEqual(len(live), 3297)
        empty = [p for p in live if not p["queued"]]
        self.assertEqual(sum(bool(p["delay_ms"]) for p in empty), 18)
        extra = [p for p in empty if not p["delay_ms"]]
        self.assertEqual([p["at"] for p in extra], [67600, 68560])
        self.assertTrue(all(p["wait_ns"]*48000 > p["capacity"]*10**9 for p in extra))
        slow = [p for p in live if p["submit_ns"]*48000 > p["count"]*10**9]
        self.assertEqual([p["at"] for p in slow], [59920])
        self.assertFalse(any(p["submit_ns"]*48000 > p["queued"]*10**9
                             for p in live if p["queued"]))

    def test_accounting(self):
        lines = (self.root / "cpu-a.tsv").read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bad.tsv"
            for index, field, value in [(1, "run_ns", "1"), (1, "cpu_100ns", "-1"),
                                        (2, "run_ns", "123"), (2, "wait_ns", "999999999"),
                                        (2, "sleep_ns", "1"), (2, "submit_cycles", "-1"),
                                        (2, "at", "0")]:
                with self.subTest(field=field, value=value):
                    fields = lines[index].split("\t")
                    fields[FIELDS.index(field)] = value
                    bad = lines.copy()
                    bad[index] = "\t".join(fields)
                    path.write_text("\n".join(bad), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)

    def test_percentiles(self):
        self.assertEqual(stats(range(1, 101)), (50.5, 99, 100))


if __name__ == "__main__":
    unittest.main()
