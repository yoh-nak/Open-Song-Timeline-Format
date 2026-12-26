import json
from pathlib import Path
import subprocess
import sys
import unittest

from ostf_theory import analyze, VERSION


def query(op, source=None, **options):
    return analyze(dict(version=VERSION, op=op, **options), project=source)


class Theory(unittest.TestCase):
    def test_transpositions(self):
        for root in range(12):
            values = [48 + root + i for i in (4, 7, 12, 16)]
            row = query("midi", values=values)
            self.assertEqual(row["chords"][0]["root"], root)
            self.assertEqual(row["bass"], (root + 4) % 12)
            self.assertEqual(sum(row["weights"]), 3)
            self.assertIn("/", row["chords"][0]["label"])
            self.assertTrue(all(not s["outside"] for s in row["scales"]))

    def test_ambiguity(self):
        row = query("classes", values=[9, 7, 0, 4, 4])
        self.assertIsNone(row["bass"])
        self.assertEqual([x["label"] for x in row["chords"][:2]], ["C6", "Am7"])
        self.assertEqual(query("classes", values=[0, 7])["chords"], [])
        self.assertEqual(query("midi", values=[55, 59, 62, 65])["chords"][0]["label"], "G7")
        s = query("classes", values=[0, 2, 4, 5, 7, 9, 11])["scales"][0]
        self.assertEqual((s["label"], s["outside"]), ("C major", []))
        s = query("classes", values=list(range(12)))["scales"][0]
        self.assertEqual(s["coverage"], 7 / 12)
        self.assertEqual(s["outside"], [1, 3, 6, 8, 10])

    def test_contract(self):
        for values in ([], [True], [-1], [128], [1.5], "C"):
            with self.assertRaises(ValueError):
                query("midi", values=values)
        for request in (dict(op="classes", values=[12]), dict(op="project"),
                        dict(op="midi", values=[60], path="x"), dict(op="classes", limit=0)):
            with self.assertRaises(ValueError):
                query(**request)
        with self.assertRaises(ValueError):
            analyze(dict(version="other", op="capabilities"))

    def test_worker(self):
        commands = ['{"op":"a","op":"b"}', 'x' * 70000, '{}',
                    json.dumps(dict(version=VERSION, op="classes", values=[0, 4, 7]))]
        output = subprocess.check_output([sys.executable, str(Path(__file__).with_name("worker.py"))],
                                         input="\n".join(commands).encode())
        rows = list(map(json.loads, output.splitlines()))
        self.assertEqual([list(r) for r in rows], [["error"]] * 3 + [["result"]])
        self.assertEqual(rows[-1]["result"]["chords"][0]["label"], "C")


class Projects(unittest.TestCase):
    # Pass the original published pair to also exercise packaging and Score identity.
    base = Path("examples/6.0/a-path-into-the-chorus")

    def test_package(self):
        for mode in ("chart", "notes"):
            score, package = [query("project", self.base.with_suffix(ext).read_bytes(),
                                    evidence=mode, windowTicks=3840) for ext in (".ostf", ".ostfp")]
            self.assertNotEqual(score.pop("sha256"), package.pop("sha256"))
            self.assertEqual(score, package)
            self.assertEqual(score["windows"][0]["chords"][0]["label"], "Am")
            if mode == "chart":
                self.assertEqual([w["chords"][0]["label"] for w in score["windows"][:4]],
                                 ["Am", "F", "C", "G"])

    def test_chart_scope(self):
        d = json.loads(self.base.with_suffix(".ostf").read_bytes())
        d["harmony"]["chords"] = [
            dict(id="a", start=0, duration=120, label="F#m7/A"),
            dict(id="b", start=120, duration=120, label="N.C.")]
        source = json.dumps(d).encode()
        result = query("project", source, endTick=120, evidence="chart")
        w = result["windows"][0]
        self.assertEqual(w["bass"], 9)
        self.assertIn("Gbm7/A", [x["label"] for x in w["chords"]])
        with self.assertRaisesRegex(ValueError, "unsupported chart"):
            query("project", source, endTick=121, evidence="chart")

    def test_window(self):
        d = json.loads(self.base.with_suffix(".ostf").read_bytes())
        t = d["tracks"][0]
        t["clips"] = [dict(id="clip", start=10, duration=100, notes=[
            dict(id="a", start=0, duration=80, pitch=60),
            dict(id="b", start=10, duration=30, pitch=64),
            dict(id="c", start=10, duration=30, pitch=67),
            dict(id="d", start=10, duration=30, pitch=61, enabled=False),
            dict(id="e", start=10, duration=30, pitch=62, pitchRole="fixedTrigger"),
            dict(id="f", start=10, duration=30, pitch=63, probability=0)])]
        source = json.dumps(d).encode()
        r = query("project", source, startTick=20, endTick=101, windowTicks=40, trackId=t["id"])
        a, b, c = r["windows"]
        self.assertEqual(a["chords"][0]["label"], "C")
        self.assertEqual((sum(a["weights"]), sum(b["weights"]), sum(c["weights"])), (100, 30, 0))
        self.assertEqual((c["endTick"], c["bass"], c["scales"]), (101, None, []))
        self.assertEqual(sum(r["weights"]), 130)
        for kw in [dict(trackId="absent"), dict(windowTicks=0), dict(endTick=0),
                   dict(windowTicks=1), dict(trackId=t["id"], evidence="chart")]:
            with self.assertRaises(ValueError):
                query("project", source, **kw)


if __name__ == "__main__":
    unittest.main()
