from pathlib import Path
import tempfile
import unittest

import queue_replay as replay


class Replay(unittest.TestCase):
    def test_archive(self):
        runs = list(replay.histories())
        self.assertEqual(len(runs), 30)
        self.assertEqual(sum(72000-r[0]["resume"] for r in runs), 1402080)
        self.assertEqual(sum(r[0]["padding0"] < r[0]["capacity"] for r in runs), 2)
        counts = [0, 0]
        for run in runs:
            packets, empty = replay.schedules(run)
            expected = [run[0]["capacity"]]+[r["write"] for r in run if r["write"]]
            self.assertEqual(packets, [expected, expected])
            for i in (0, 1):
                counts[i] += empty[i]
        self.assertEqual(counts, [21, 21])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "queue.txt"
            from contextlib import redirect_stdout
            import io
            with redirect_stdout(io.StringIO()):
                replay.replay(path)
            self.assertEqual(len(path.read_text().splitlines()), 91)

    def test_partial_queue_can_split_a_write(self):
        # Synthetic fixture: 480 frames removed before the first wait and 480 during it.
        run = next(replay.histories())
        self.assertEqual(run[0]["capacity"], 1440)
        run[0].update(padding0=960, padding1=480, write=960)
        # Use the same 960-frame submission by merging the first two original writes.
        self.assertEqual(run[1]["write"], 480)
        del run[1]
        packets, empty = replay.schedules(run)
        self.assertEqual(packets[0][:2], [1440, 960])
        self.assertEqual(packets[1][:3], [1440, 480, 480])
        self.assertEqual(sum(packets[0]), sum(packets[1]))
        self.assertEqual(empty, [0, 0])

    def test_exact_exhaustion_is_not_unserved_demand(self):
        r = dict(policy="wait", capacity=1440, padding=480, before_wait=480, after_wait=0)
        self.assertEqual(replay.first_wait(r), ((0, 0), (960, 0)))
        self.assertEqual(replay.first_wait(r, 480), ((0, 480), (480, 0)))
        self.assertEqual(replay.first_wait(r, 1440), ((0, 1440), (0, 480)))
        with self.assertRaises(ValueError):
            replay.first_wait(dict(r, policy="fill"))

    def test_decision_inputs(self):
        rows = list(replay.decisions())
        self.assertEqual(len(rows), 64)
        self.assertEqual(sum(r["padding"] == 0 for r in rows), 18)
        self.assertEqual(sum(0 < r["padding"] < r["capacity"] for r in rows), 36)
        self.assertTrue(all(replay.first_wait(r)[0] == (r["after_wait"], 0) for r in rows))

    def test_missing_or_impossible_write(self):
        run = next(replay.histories())
        with self.assertRaises(ValueError):
            replay.schedules(run[:-4])
        for change in (dict(padding0=1441), dict(write=1), dict(at=0)):
            with self.assertRaises(ValueError):
                replay.schedules([dict(run[0], **change), *run[1:]])


if __name__ == "__main__":
    unittest.main()
