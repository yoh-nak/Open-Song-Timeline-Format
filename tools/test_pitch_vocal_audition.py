# SPDX-License-Identifier: MIT
"""Exercise the four-take audit using the locally supplied VocalSet inputs."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

from pitch_vocal_audition import edges, run
from pitch_audition import TASKS, VARIANTS, check


class VocalAudition(unittest.TestCase):
    def test_edges(self):
        before = [0] * 100
        after = before.copy()
        after[12] = -500
        after[78] = 800
        self.assertEqual(edges(before, after, 10, 80, 1000), [[0, 0], [500, 800]])
        for i in (9, 10, 79, 80):
            changed = after.copy()
            changed[i] = 1
            with self.assertRaises(ValueError):
                edges(before, changed, 10, 80, 1000)

    def test_wrong_take(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "f1_long_straight_a.wav").write_bytes(b"unrelated")
            with self.assertRaisesRegex(ValueError, "wrong recording"):
                run(Path(folder), NODE)

    def test_replay(self):
        digest, tasks, clips, results = run(ROOT, NODE)
        self.assertEqual(len(tasks), 8)
        self.assertEqual(len(clips), 32)
        self.assertEqual(set(results), {"f1", "f2", "m1", "m2"})
        for row in results.values():
            for key in VARIANTS:
                item = row[key]
                self.assertTrue(item["exteriorEqual"])
                self.assertEqual(item["frames"], row["frames"])
                self.assertEqual(item["seamDeltaPCM16"], [0, 0])
                if key == "ramp":
                    self.assertNotIn("errorsCents", item)
                else:
                    self.assertEqual(len(item["errorsCents"]), 4)
        answers = {t[0]+"/"+v: "unsure" for t in tasks for v in VARIANTS}
        raw = json.dumps(dict(format="pitch-ratings/1", sessionSha256=digest, answers=answers))
        self.assertEqual(check(raw, digest, tasks)["counts"]["unsure"], 24)
        with self.assertRaises(ValueError):
            check(raw, digest, TASKS)
        with self.assertRaises(ValueError):
            check(raw, "0"*64, tasks)


if __name__ == "__main__":
    ROOT, NODE = Path(sys.argv.pop(1)), sys.argv.pop(1)
    unittest.main()
