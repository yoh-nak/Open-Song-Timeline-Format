from pathlib import Path
import tempfile
import unittest

from handoff import FIELDS, load


class Handoff(unittest.TestCase):
    source = Path(__file__).with_name("handoff.tsv")

    def test_recording(self):
        rows = load(self.source)
        self.assertEqual(sum(p["count"] for p in rows), 569760)
        live = [p for p in rows if p["packet"]]
        self.assertEqual(len(live), 1111)
        normal = [p for p in live if p["mode"] == "normal"]
        self.assertEqual(len(normal), 571)
        self.assertTrue(all(p["remaining"] and p["after_padding"] for p in normal))
        self.assertTrue(all(p["transfer_ns"]*48000 <= p["count"]*10**9 for p in live))
        tail, = [p for p in normal if p["submit_ns"]*48000 > p["count"]*10**9]
        self.assertEqual((tail["at"], tail["count"], tail["queued"]), (71920, 80, 960))

    def test_long_release(self):
        p = max(load(self.source), key=lambda row: row["release_ns"])
        self.assertEqual((p["at"], p["delay_ms"], p["release_ns"]), (49840, 0, 9498800))
        self.assertEqual(p["remaining"]+p["count"]-p["after_padding"], 480)
        self.assertEqual((p["after_ticks"]-p["before_ticks"])*48000//p["frequency"], 457)

    def test_invalid_trace(self):
        lines = self.source.read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.tsv"
            for index, key, value in [(1, "after_padding", 0), (2, "frequency", 48000),
                                      (2, "get_ns", -1), (2, "release_ns", 99999999),
                                      (2, "copy_ns", 99999999), (2, "dsp_ns", 99999999),
                                      (2, "after_padding", 1441), (2, "before_ticks", 1),
                                      (2, "after_ticks", 99999999)]:
                with self.subTest(key=key):
                    changed = lines.copy()
                    row = changed[index].split("\t")
                    row[FIELDS.index(key)] = str(value)
                    changed[index] = "\t".join(row)
                    path.write_text("\n".join(changed), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)


if __name__ == "__main__":
    unittest.main()
