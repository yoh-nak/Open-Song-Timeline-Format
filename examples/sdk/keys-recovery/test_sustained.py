from pathlib import Path
import tempfile
import unittest

from sustained import PREVIOUS_MAX, load, summarize


class Sustained(unittest.TestCase):
    source = Path(__file__).with_name("sustained.tsv")

    def test_complete_runs(self):
        rows = load(self.source, sustained=True)
        starts = [p["at"] for p in rows if not p["packet"]]
        self.assertEqual(len(starts), 8)
        self.assertEqual(sum(p["count"] for p in rows), 6147040)
        total = summarize(rows)
        self.assertEqual((total["refills"], total["at_least_1ms"]), (12732, 0))
        slow, = [p for p in rows if p["mode"] == "normal" and p["queued"] and not p["remaining"]]
        self.assertEqual((slow["at"], slow["dsp_ns"], slow["release_ns"]), (475120, 28548100, 1900))
        self.assertEqual(sum(p["count"] for p in rows), sum(792000-s for s in starts))
        for cap in (1440, 2880):
            for mode in ("normal", "blocked"):
                group = [p for p in rows if p["capacity"] == cap and p["mode"] == mode]
                summary = summarize(group)
                self.assertEqual(summary["refills"], len(group)-2)
                self.assertEqual(summary["injected"], 2 if mode == "blocked" else 0)

    def test_thresholds_exclude_prefill(self):
        rows = [dict(packet=i, count=480, release_ns=ns, transfer_ns=ns, submit_ns=ns,
                     queued=960, remaining=960, after_padding=1440, delay_ms=0)
                for i, ns in enumerate([20000000, 999999, 1000000, 5000000, PREVIOUS_MAX,
                                        10000000, 10000001])]
        result = summarize(rows)
        self.assertEqual(result["at_least_1ms"], 5)
        self.assertEqual(result["at_least_5ms"], 4)
        self.assertEqual(result["at_least_previous"], 3)
        self.assertEqual(result["release_over_packet"], 1)

    def test_wrong_duration_or_missing_tail(self):
        with self.assertRaises(ValueError):
            load(self.source)
        with self.assertRaises(ValueError):
            load(self.source.with_name("handoff.tsv"), sustained=True)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "truncated.tsv"
            lines = self.source.read_text(encoding="utf-8").splitlines()
            path.write_text("\n".join(lines[:-1]), encoding="utf-8")
            with self.assertRaises(ValueError):
                load(path, sustained=True)


if __name__ == "__main__":
    unittest.main()
