import tempfile
import unittest
from pathlib import Path

import render_cycles as rc


class RenderCyclesTests(unittest.TestCase):
    def test_replay_partition_and_measurements(self):
        self.assertEqual(rc.original()["at"], rc.CENTER)
        groups = rc.focus(rc.ROOT / "focus.tsv")
        self.assertEqual(sum(map(len, groups.values())), 2025)
        self.assertEqual(rc.describe(groups[rc.CENTER]),
                         ((384258, 549652, 593644), (114.9, 914.6, 3179.0), 0))

    def test_bad_rotation_counter_and_truncation(self):
        lines = (rc.ROOT / "focus.tsv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "focus.tsv"
            for bad in (lines[:-1], lines[:10]+[lines[11]]+lines[11:],
                        [lines[0], "0\t473200\t0\t1"]+lines[2:],
                        [lines[0], "0\t473200\t1\t-1"]+lines[2:]):
                path.write_text("\n".join(bad))
                with self.assertRaises(ValueError):
                    rc.focus(path)

    def test_strict_deadline(self):
        self.assertEqual(rc.describe([(1, 10_000_000), (2, 10_000_001)])[2], 1)

    def test_live_packet_lengths(self):
        rows = rc.load(rc.ROOT / "cycles.tsv", sustained=True, cycles=True)
        self.assertEqual(sum(p["count"] for p in rows), 6137920)
        self.assertEqual(sum(p["at"] == rc.CENTER and p["count"] == 480 for p in rows), 8)
        late = [p for p in rows if p["packet"] and p["dsp_ns"]*48000 > p["count"]*10**9]
        self.assertEqual([(p["at"], p["remaining"], p["delay_ms"]) for p in late],
                         [(648880, 0, 0), (742000, 480, 0), (727600, 0, 0)])
