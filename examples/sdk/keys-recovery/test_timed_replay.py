from collections import Counter
from pathlib import Path
import tempfile
import unittest

from timed_replay import FIELDS, ROOT, budget, load, load_cpu


class TimedReplay(unittest.TestCase):
    def test_nanosecond_boundary(self):
        self.assertEqual(budget(0, 0), ("already_empty", 0))
        self.assertEqual(budget(480, 9999999), ("covered", 48000))
        self.assertEqual(budget(480, 10000000), ("exact", 0))
        self.assertEqual(budget(480, 10000001), ("late", -48000))
        with self.assertRaises(ValueError):
            budget(0, -1)

    def test_archived_release(self):
        rows = [p for tag in "abcdef" for p in load_cpu(ROOT / f"cpu-{tag}.tsv")]
        states = Counter(budget(p["queued"], p["submit_ns"])[0] for p in rows if p["packet"])
        self.assertEqual(states, {"covered": 3277, "already_empty": 20})

    def test_observed_transitions(self):
        rows = load(ROOT / "release.tsv")
        self.assertEqual(sum(p["count"] for p in rows), 576960)
        live = [p for p in rows if p["packet"]]
        self.assertEqual(len(live), 1137)
        self.assertEqual(sum(bool(p["delay_ms"]) for p in live), 6)
        self.assertEqual(sum(not p["queued"] for p in live), 1)
        depleted = [p for p in live if p["queued"] and not p["remaining"]]
        self.assertEqual(Counter(p["capacity"] for p in depleted), {1440: 3, 2880: 2})
        self.assertTrue(all(p["delay_ms"] == 35 for p in depleted))
        for p in live:
            state, _ = budget(p["queued"], p["probe_ns"])
            self.assertEqual(state in ("late", "exact"), bool(p["queued"] and not p["remaining"]))

    def test_invalid_log(self):
        lines = (ROOT / "release.tsv").read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.tsv"
            for key, value in [("remaining", "961"), ("probe_ns", "-1"),
                               ("probe_ns", "999999999"), ("delay_ms", "35"),
                               ("count", "481"), ("packet", "3")]:
                with self.subTest(key=key):
                    row = lines[2].split("\t")
                    row[FIELDS.index(key)] = value
                    path.write_text("\n".join([*lines[:2], "\t".join(row), *lines[3:]]),
                                    encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)
            path.write_text("\n".join(lines[:-1]), encoding="utf-8")
            with self.assertRaises(ValueError):
                load(path)


if __name__ == "__main__":
    unittest.main()
