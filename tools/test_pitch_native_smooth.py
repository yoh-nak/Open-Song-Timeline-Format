# SPDX-License-Identifier: MIT
"""Compare native two-pass replay with a trusted Python pitch-edge-smooth/1 report."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import unittest


class NativeSmooth(unittest.TestCase):
    def test_window(self):
        from pitch_edge_smooth import smooth, EDGE, GUARD
        window = struct.Struct(f"<{GUARD+1}h")
        response = struct.Struct(f"<B{EDGE}h")
        for step in range(17):
            dry = [10000]*(GUARD+1)
            wet = dry.copy()
            dry[221] += 1024-48*step
            wet[221] += 1024
            trial, actual = smooth(dry, wet)
            self.assertEqual(actual, step)
            packet = window.pack(*dry) + window.pack(*wet)
            expected = response.pack(step, *trial[1:EDGE+1])
            result = subprocess.run([args.edge.resolve(), "--smooth"], input=packet*2,
                                    capture_output=True, timeout=10, check=True)
            self.assertEqual(result.stdout, expected*2)

    def test_sweep(self):
        index = args.folder.joinpath("index.json").read_bytes()
        report = json.loads(args.report.read_bytes())
        self.assertEqual(report["format"], "pitch-edge-smooth/1")
        self.assertEqual(hashlib.sha256(index).hexdigest(), report["indexSha256"])
        cases = [(row["name"], edit) for row in json.loads(index)["ranges"] for edit in row["edits"]]
        self.assertEqual(len(cases), 156)
        changed = 0
        for (name, edit), expected in zip(cases, report["results"], strict=True):
            self.assertIn(name, ("f1", "f2", "m1", "m2"))
            self.assertEqual(edit["record"], expected["record"])
            source = args.takes / (name + "_long_straight_a.wav")
            record = args.folder / edit["record"]
            saved = json.loads(record.read_bytes())
            command = [args.node, Path(__file__).with_name("pitch_edge_replay.cjs"),
                       "--native", args.pitch.resolve(), args.edge.resolve()]
            inputs = [source, record, edit["sha256"]]
            digest = expected["sha256"]
            run = subprocess.run(command + ["--smooth", digest] + inputs, capture_output=True, timeout=90)
            self.assertEqual(run.returncode, 0, (record, run.stderr))
            receipt = json.loads(run.stdout)
            self.assertEqual(receipt["previousSha256"], saved["wavSha256"])
            self.assertEqual(receipt["wavSha256"], digest)
            steps = {e["side"]: e["steps16"] for e in expected["events"]}
            self.assertEqual(receipt["smoothSteps16"], [steps.get(k, 0) for k in ("start", "end")])
            if digest != saved["wavSha256"]:
                changed += 1
                if changed == 1:
                    with tempfile.TemporaryDirectory() as tmp:
                        target = Path(tmp) / "refused.wav"
                        bad = subprocess.run(command + ["--smooth", saved["wavSha256"]] + inputs + [target],
                                             capture_output=True, timeout=90)
                        self.assertEqual(bad.returncode, 2)
                        self.assertEqual(json.loads(bad.stderr)["error"], "smooth-mismatch")
                        self.assertFalse(target.exists())
                    legacy = subprocess.check_output(command + inputs, timeout=90)
                    self.assertEqual(json.loads(legacy)["wavSha256"], saved["wavSha256"])
        self.assertEqual(changed, 4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("takes", "folder", "report", "pitch", "edge"):
        parser.add_argument(key, type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    unittest.main(argv=[__file__])
