import tempfile
import unittest
from pathlib import Path

import scheduler


class SchedulerTests(unittest.TestCase):
    def trace(self, edges, tid=42, hz=10000000):
        rows = [dict(tid=42, qpc_hz=10000000, begin_qpc=a, end_qpc=b)
                for a, b in [(100, 200), (300, 400)]]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "switches.tsv"
            path.write_text("tid\tqpc_hz\tqpc\tedge\n" + "".join(
                f"{tid}\t{hz}\t{t}\t{direction}\n" for t, direction in edges))
            scheduler.correlate(rows, path)
        return [(p["scheduled_ticks"], p["off_ticks"]) for p in rows]

    def test_switches_and_gap(self):
        self.assertEqual(self.trace([(80, "in"), (110, "out"), (120, "in"),
                                     (140, "out"), (185, "in"), (210, "out"),
                                     (270, "in"), (410, "out")]), [(45, 55), (100, 0)])

    def test_incompatible_trace(self):
        good = [(80, "in"), (410, "out")]
        for args in ({"tid": 43}, {"hz": 1000}):
            with self.assertRaises(ValueError):
                self.trace(good, **args)
        for edges in [[], good[:1], [(80, "in"), (90, "in"), (410, "out")],
                      [(80, "in"), (150, "out"), (210, "in"), (410, "out")],
                      [(80, "in"), (95, "out"), (105, "in"), (410, "out")],
                      [(80, "in"), (140, "out"), (110, "in"), (410, "out")]]:
            with self.assertRaises(ValueError):
                self.trace(edges)

    def test_archived_windows_without_switches(self):
        data = scheduler.windows(Path(__file__).with_name("scheduler.tsv"))
        self.assertEqual(sum(p["count"] for p in data), 6142240)
        self.assertFalse(any("off_ticks" in p or "scheduled_ticks" in p for p in data))
        comparable = [p for p in data if p["packet"] and p["count"] == 480]
        self.assertEqual(len(comparable), 12604)
        self.assertEqual(sum(p["dsp_ns"] > 10000000 for p in comparable), 6)
