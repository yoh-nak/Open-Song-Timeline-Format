# SPDX-License-Identifier: MIT
"""Run with the pinned recordings, exported records and Node 24."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Replay(unittest.TestCase):
    def call(self, source, record, trusted, target=None, error=None):
        args = [NODE, Path(__file__).with_name("pitch_edge_replay.cjs"), *WORKERS, source, record, trusted]
        if target is not None:
            args.append(target)
        result = subprocess.run(args, capture_output=True, timeout=90)
        if error:
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(json.loads(result.stderr)["error"], error)
            if error != "EEXIST":
                self.assertFalse(target.exists())
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_replays(self):
        measurements = json.loads((SESSIONS / "measurements.json").read_bytes())
        self.assertEqual(set(measurements), {f"{name}/{key}" for name in ("f1", "f2", "m1", "m2")
                                            for key in ("up", "down", "ramp")})
        for case, metrics in measurements.items():
            with self.subTest(case=case), tempfile.TemporaryDirectory() as tmp:
                source = TAKES / (case.split("/")[0] + "_long_straight_a.wav")
                record = SESSIONS / (case.replace("/", "-") + ".json")
                target = Path(tmp) / "render.wav"
                saved = json.loads(record.read_bytes())
                original = source.read_bytes()
                actual = self.call(source, record, metrics["replaySha256"], target)
                output = target.read_bytes()
                self.assertEqual(source.read_bytes(), original)
                self.assertEqual(len(output), len(original))
                a, b, kind = json.loads(saved["analysis"])["regions"][0]
                self.assertEqual(kind, "mono")
                left, right = 44+2*a, 44+2*b
                self.assertTrue(original[:left+2] == output[:left+2])
                self.assertTrue(original[right-2:] == output[right-2:])
                self.assertEqual(digest(output[left:right]), metrics["pcmSha256"])
                self.assertEqual(digest(output), saved["wavSha256"])
                self.assertEqual(actual["steps16"], [end["steps16"] for end in metrics["edges"]])
                self.assertEqual(actual["steps16"], [1, 3] if case == "f2/up" else [0, 0])
                self.assertEqual(saved["baselineSha256"] == actual["wavSha256"], case != "f2/up")

    def test_refusals(self):
        source = TAKES / "f2_long_straight_a.wav"
        record = SESSIONS / "f2-up.json"
        raw = record.read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "new.wav"
            wrong = TAKES / "f1_long_straight_a.wav"
            self.call(wrong, record, digest(raw), target, "stale-source")
            self.call(source, record, "0"*64, target, "untrusted-record")
            for key, value, error in [
                ("format", "pitch-render-v1", "unsupported-record"),
                ("policy", "unknown", "unsupported-record"),
                ("analysis", json.loads(raw)["analysis"] + " ", "render-refused"),
                ("curve", "{}", "render-refused"),
                ("steps16", [0, 0], "edge-mismatch"),
                ("selectionSha256", "0"*64, "edge-mismatch"),
                ("wavSha256", "0"*64, "edge-mismatch"),
                ("baselineSha256", "0"*64, "baseline-mismatch"),
            ]:
                case = json.loads(raw)
                case[key] = value
                fake = Path(tmp) / "changed.json"
                fake.write_bytes(json.dumps(case, separators=(",", ":")).encode())
                self.call(source, fake, digest(fake.read_bytes()), target, error)
            target.write_bytes(b"keep")
            self.call(source, record, digest(raw), target, "EEXIST")
            self.assertEqual(target.read_bytes(), b"keep")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("sessions", type=Path)
    parser.add_argument("node")
    parser.add_argument("--native", nargs=2, type=Path, metavar=("PITCH", "EDGE"))
    options, rest = parser.parse_known_args()
    TAKES, SESSIONS, NODE = options.takes, options.sessions, options.node
    WORKERS = ["--native", *(p.resolve(strict=True) for p in options.native)] if options.native else []
    unittest.main(argv=[sys.argv[0], *rest])
