# SPDX-License-Identifier: MIT
"""Check offset coverage, guard decisions and optionally reopen every saved edit."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from pitch_edge_offsets import EXAMPLES, _sha, classify, offsets, summarize


class Offsets(unittest.TestCase):
    def test_decisions(self):
        end = dict(steps16=0, peak10=[30, 40, 40], peak25=[50, 50], deltaDb=0)
        self.assertEqual(classify(end), "retained")
        self.assertEqual(classify(dict(end, peak10=[40, 40, 40])), "within")
        changed = dict(end, steps16=4, peak10=[30, 40, 29], deltaDb=-.25)
        self.assertEqual(classify(changed), "adjusted")
        for patch in [dict(peak25=[50, 51]), dict(deltaDb=-.251), dict(steps16=0),
                      dict(peak10=[30, 40, 31])]:
            with self.assertRaises(ValueError):
                classify(dict(changed, **patch))

    def test_coverage(self):
        self.assertEqual(len(set(offsets())), 13)
        self.assertEqual(len(REPORT["ranges"]), 52)
        self.assertEqual(summarize(REPORT["ranges"]), REPORT["summary"])
        self.assertEqual(REPORT["format"], "pitch-edge-offsets/1")
        self.assertEqual(REPORT["summary"], dict(
            ranges=52, rejected=0, edits=156, changed=9,
            ends=dict(within=294, adjusted=14, retained=4)))
        pins = json.loads((EXAMPLES / "pitch_listen.json").read_bytes())["results"]
        for ref in pins:
            if ref["cents"] != 200:
                continue
            name = ref["file"].split("_")[0]
            rows = [r for r in REPORT["ranges"] if r["name"] == name]
            self.assertCountEqual([tuple(r["offset"]) for r in rows], offsets())
            for row in rows:
                a, b = row["start"], row["end"]
                self.assertEqual(a, ref["startFrame"] + row["offset"][0])
                self.assertEqual(b, ref["startFrame"] + ref["frameCount"] + row["offset"][1])
                if row["spans"] != [[a, b, "voiced"]]:
                    self.assertFalse(row["edits"])
                    continue
                self.assertEqual([e["key"] for e in row["edits"]], ["up", "down", "ramp"])
                for edit in row["edits"]:
                    self.assertEqual(edit["record"], f"{name}-{a}-{b}-{edit['key']}.json")
                    raw = (ARGS.directory / edit["record"]).read_bytes()
                    self.assertEqual(_sha(raw), edit["sha256"])
                    saved = json.loads(raw)
                    self.assertEqual(json.loads(saved["analysis"])["regions"], [[a, b, "mono"]])
                    self.assertEqual(saved["steps16"], [e["steps16"] for e in edit["edges"]])
                    self.assertEqual(saved["baselineSha256"] == saved["wavSha256"],
                                     not any(saved["steps16"]))

    def test_reopen(self):
        if not ARGS.node:
            self.skipTest("supply --node for cross-host replay")
        extra = ["--native", *(w.resolve(strict=True) for w in ARGS.native)] if ARGS.native else []
        count = 0
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "result.wav"
            for row in REPORT["ranges"]:
                self.assertIn(row["name"], ("f1", "f2", "m1", "m2"))
                source = ARGS.takes / (row["name"] + "_long_straight_a.wav")
                original = source.read_bytes()
                left, right = 44+2*row["start"], 44+2*row["end"]
                for edit in row["edits"]:
                    record = ARGS.directory / edit["record"]
                    command = [ARGS.node, Path(__file__).with_name("pitch_edge_replay.cjs"),
                               *extra, source, record, edit["sha256"], target]
                    process = subprocess.run(command, capture_output=True, timeout=90)
                    self.assertEqual(process.returncode, 0, (record, process.stderr))
                    rendered = target.read_bytes()
                    self.assertEqual(len(rendered), len(original))
                    self.assertTrue(original[:left+2] == rendered[:left+2])
                    self.assertTrue(original[right-2:] == rendered[right-2:])
                    observed = json.loads(process.stdout)
                    self.assertEqual(observed["steps16"], [e["steps16"] for e in edit["edges"]])
                    self.assertEqual(_sha(rendered), observed["wavSha256"])
                    target.unlink()
                    count += 1
                    if count % 39 == 0:
                        print(count, "matched WAVs", flush=True)
        self.assertEqual(count, REPORT["summary"]["edits"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--node")
    parser.add_argument("--native", type=Path, nargs=2, metavar=("PITCH", "EDGE"))
    ARGS, rest = parser.parse_known_args()
    if ARGS.native and not ARGS.node:
        parser.error("--native requires --node")
    REPORT = json.loads((ARGS.directory / "index.json").read_bytes())
    unittest.main(argv=[sys.argv[0], *rest])
