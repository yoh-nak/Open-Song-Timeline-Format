# SPDX-License-Identifier: MIT
import unittest
from pathlib import Path
from check_packets import check, read


import check_dense
import check_restart


class Restart(unittest.TestCase):
    def test_restart(self):
        rows = check_restart.read(Path(__file__).with_name("ping-restart.csv"))
        check_restart.check(rows)
        with self.assertRaises(ValueError):
            check_restart.check(rows[:-1])
        for i, key, value in ((1, "start", "48005"), (1, "rejected", "0"), (2, "events", "0"),
                              (3, "left", "nan"), (4, "peak_dsp_ns", "-1"), (5, "from", "0"),
                              (6, "right", "0"), (7, "target", "1")):
            bad = rows.copy()
            bad[i] = dict(rows[i], **{key: value})
            with self.subTest(i=i, key=key), self.assertRaises(ValueError):
                check_restart.check(bad)



class Dense(unittest.TestCase):
    def test_short_release(self):
        path = Path(__file__).with_name("peak-release-64-min.csv")
        rows = check_dense.read(path, short=True)
        result = check_dense.check_short(rows)
        self.assertEqual((result["blocks"], result["replay_blocks"]), (24000, 175))
        for bad in (rows[1:], rows[:-1], rows[:1]+rows):
            with self.assertRaises(ValueError):
                check_dense.check_short(bad)
        for col in (4, 9, 10, 11, 12):
            changed = list(rows[1])
            changed[col] = -1
            with self.subTest(col=col), self.assertRaises(ValueError):
                check_dense.check_short([rows[0], tuple(changed)]+rows[2:])
        # Delay one 32-frame call past its own budget but within 480 frames.
        delayed = [list(row) for row in rows[:8]]
        for row in delayed:
            row[7:9] = [2_000_000, 2_100_000]
        delayed[-1][-1] = 1_000_000
        measured = check_dense.check_short(delayed+rows[8:])
        self.assertEqual(measured["over"], result["over"])
        self.assertEqual(measured["block_over"], result["block_over"]+1)

    def test_event_offsets(self):
        for end in range(128):
            self.assertEqual(check_dense.changes(end),
                             sum(i%32 in (0, 8) or i%32 >= 16 for i in range(end)))

    def test_packets(self):
        rows = check_dense.read(Path(__file__).with_name("ping-dense.csv"))
        result = check_dense.check(rows)
        self.assertEqual(result["events"], check_dense.changes(result["frames"]))
        for bad in (rows[1:], rows[:-1], rows[:1]+rows):
            with self.assertRaises(ValueError):
                check_dense.check(bad)
        for col in range(9):
            damaged = list(rows[-1])
            damaged[col] = -1
            with self.assertRaises(ValueError):
                check_dense.check(rows[:-1]+[damaged])
        delayed = list(rows[0])
        delayed[-2:] = [100_000_000, 100_000_001]
        self.assertGreater(check_dense.check([delayed]+rows[1:])["over"], result["over"])


class Packets(unittest.TestCase):
    def test_traces(self):
        for name in ("ping-64.csv", "ping-64-min.csv"):
            rows = read(Path(__file__).with_name(name))
            self.assertEqual(check(rows)["slices"], len(rows))
            for bad in (rows[:-1], rows[1:], rows[:1]+rows, rows[:-8]):
                with self.assertRaises(ValueError):
                    check(bad)
            for col in range(12):
                changed = rows[1].copy()
                changed[col] = -1
                with self.assertRaises(ValueError):
                    check([rows[0], changed]+rows[2:])

    def test_misses(self):
        rows = read(Path(__file__).with_name("ping-64.csv"))
        for row in rows:
            if row[4]:
                break
            row[8] = 30_000_000
        rows[0][-1] = 2_000_000
        result = check(rows)
        self.assertGreaterEqual(result["over"], 1)
        self.assertGreaterEqual(result["late"], 1)
        self.assertLess(result["min_margin_us"], 0)


if __name__ == "__main__":
    unittest.main()
