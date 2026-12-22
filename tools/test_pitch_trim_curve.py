# SPDX-License-Identifier: MIT
"""Compare trimmed curves with a clean analysis and independent Node replay."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from pitch_trim_curve import clip_points, save, trim
from pitch_edge_smooth import INDEX
from pitch_session import _session, _sha


class Trim(unittest.TestCase):
    def test_math(self):
        points = [[10, -3], [16, 0], [20, 2]]
        self.assertEqual(clip_points(points, (10, 20), 12, 16, False),
                         ([[12, -2], [16, 0]], ["0", "0"]))
        self.assertEqual(clip_points(points, (10, 20), 11, 19, True),
                         ([[11, -2], [16, 0], [19, 2]], ["1/2", "1/2"]))
        for a, b in [(9, 15), (12, 21), (10, 20), (14, 14)]:
            with self.assertRaisesRegex(ValueError, "shorter-range"):
                clip_points(points, (10, 20), a, b, True)
        with self.assertRaisesRegex(ValueError, "invalid-points"):
            clip_points([[10, 0], [10, 1], [20, 0]], (10, 20), 12, 18, True)

    def test_protected_and_stale(self):
        import struct
        import wave

        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            wav = p / "tone.wav"
            x = [v for v in [10000, 7071, 0, -7071, -10000, -7071, 0, 7071] for _ in range(10)]*30
            with wave.open(str(wav), "wb") as w:
                w.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                w.writeframes(struct.pack("<2400h", *x))
            info, edit = p/"old.json", p/"curve.json"
            _session(wav, info, regions=[[0, 1200, "mono"], [1200, 1400, "unvoiced"], [1400, 2400, "mono"]])
            old = info.read_bytes()

            def bind(data):
                return json.dumps(dict(format="pitch-curve-v1", analysisSha256=_sha(data),
                                       points=[[0, 100], [2400, 200]])).encode()

            curve = bind(old)
            edit.write_bytes(curve)
            with self.assertRaisesRegex(ValueError, "untrusted-curve"):
                trim(wav, old, curve+b" ", _sha(curve), 0, 1200)
            with self.assertRaisesRegex(ValueError, "stale-curve"):
                trim(wav, old+b" ", curve, _sha(curve), 0, 1200)
            with self.assertRaisesRegex(ValueError, "no-voiced-audio"):
                trim(wav, old, curve, _sha(curve), 1200, 1320)
            # Simulate an earlier low-confidence window overlapping the new grid.
            prior = json.loads(old)
            prior["windows"][0]["periodicity"] = 0.8
            protected = json.dumps(prior).encode()
            with self.assertRaisesRegex(ValueError, "newly-voiced"):
                trim(wav, protected, bind(protected), _sha(bind(protected)), 120, 2400)

            cmd = [sys.executable, "-B", Path(__file__).with_name("pitch_trim_curve.py"),
                   wav, info, edit, _sha(curve), "120", "2280"]
            before = set(p.iterdir())
            preview = json.loads(subprocess.check_output(cmd))
            self.assertEqual(set(p.iterdir()), before)
            self.assertEqual(preview["points"], [[120, 105], [2280, 195]])
            self.assertIn([1200, 1400, "unvoiced"], preview["spans"])
            saved = json.loads(subprocess.check_output(cmd + ["--save", p/"saved"]))
            self.assertEqual(preview, saved)
            self.assertEqual(saved["curveSha256"], _sha((p/"saved/curve.json").read_bytes()))
            self.assertEqual(edit.read_bytes(), curve)
            self.assertEqual(info.read_bytes(), old)

    def record(self, case):
        data = (args.offsets / case["record"]).read_bytes()
        self.assertEqual(_sha(data), case["sha256"])
        return json.loads(data)

    def test_extension_limits(self):
        from pitch_trim_curve import extend_points
        regions = [[10, 20, "mono"], [20, 25, "unvoiced"], [25, 30, "mono"]]
        points = [[10, -13], [19, 45], [30, 75]]
        for mode, left, right in (("hold", -13, 75), ("to-zero", 0, 0)):
            result, expanded = extend_points(points, regions, 0, 40, mode)
            self.assertEqual(result, [[0, left], *points, [40, right]])
            self.assertEqual(expanded, [[0, 20, "mono"], [20, 25, "unvoiced"], [25, 40, "mono"]])
        self.assertEqual(regions[0][0], 10)
        self.assertEqual(regions[-1][1], 30)
        for a, b in ((11, 35), (0, 29), (10, 30), (-1, 30)):
            with self.assertRaisesRegex(ValueError, "longer-range"):
                extend_points(points, regions, a, b, "hold")
        with self.assertRaisesRegex(ValueError, "non-mono-edge"):
            extend_points([[10, 0], [20, 0]], [[10, 20, "unvoiced"]], 10, 21, "hold")
        with self.assertRaisesRegex(ValueError, "too-many-points"):
            extend_points([[i, 0] for i in range(256)], [[0, 255, "mono"]], 0, 256, "hold")

    def test_vocals(self):
        self.check_vocals(0, -220, None)
        for policy in ("hold", "to-zero"):
            self.check_vocals(0, 220, policy)
            self.check_vocals(-220, 0, policy)

    def test_slide_guards(self):
        import struct
        import wave

        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)
            source, info = p/"tone.wav", p/"analysis.json"
            values = [v for v in (10000, 7071, 0, -7071, -10000, -7071, 0, 7071) for _ in range(10)]*50
            with wave.open(str(source), "wb") as w:
                w.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                w.writeframes(struct.pack("<4000h", *values))
            regions = [[800, 1800, "mono"], [1800, 2200, "unvoiced"], [2200, 3200, "mono"]]
            prior = _session(source, info, regions=regions)
            old = info.read_bytes()
            curve = json.dumps(dict(format="pitch-curve-v1", analysisSha256=prior["analysisSha256"],
                                    points=[[800, 0], [2000, 100], [3200, 0]])).encode()
            inputs = source, old, curve, _sha(curve)
            for a, b in ((800, 3200), (920, 3200), (3200, 5600), (3201, 5601), (-1, 2399)):
                with self.assertRaisesRegex(ValueError, "expected-overlapping-slide"):
                    trim(*inputs, a, b, slide="hold")
            with self.assertRaisesRegex(ValueError, "incompatible-options"):
                trim(*inputs, 920, 3320, extend="hold", slide="hold")
            with self.assertRaisesRegex(ValueError, "outside-source"):
                trim(*inputs, 1640, 4040, slide="hold")
            analysis, data, result = trim(*inputs, 920, 3320, slide="hold")
            self.assertEqual(result["points"], [[920, 10], [2000, 100], [3200, 0], [3320, 0]])
            self.assertIn(regions[1], result["spans"])
            target = p/"slide"
            save(target, analysis, data)
            edit = target/"curve.json"
            original = p/"previous.json"
            original.write_bytes(curve)
            with self.assertRaisesRegex(ValueError, "stale-curve"):
                _session(source, target/"analysis.json", curve=original, destination=p/"bad.wav")
            self.assertFalse((p/"bad.wav").exists())
            _session(source, target/"analysis.json", curve=edit, destination=p/"new.wav")
            raw, out = source.read_bytes(), (p/"new.wav").read_bytes()
            self.assertEqual(raw[44+2*1800:44+2*2200], out[44+2*1800:44+2*2200])
            self.assertEqual(raw[:44+2*920], out[:44+2*920])

    def test_slides(self):
        for policy in ("hold", "to-zero"):
            for offset in (-220, 220):
                self.check_vocals(offset, offset, policy)

    def check_vocals(self, left, right, policy):
        moving = left == right
        index = (args.offsets / "index.json").read_bytes()
        self.assertEqual(_sha(index), INDEX)
        rows = json.loads(index)["ranges"]
        count = 0
        for row in rows:
            if row["offset"] != [0, 0]:
                continue
            source = args.takes / (row["name"] + "_long_straight_a.wav")
            raw = source.read_bytes()
            a, b = row["start"]+left, row["end"]+right
            ref = next(r for r in rows if r["name"] == row["name"] and r["offset"] == [left, right])
            for case, check in zip(row["edits"], ref["edits"], strict=True):
                prior = self.record(case)
                old, curve = prior["analysis"].encode(), prior["curve"].encode()
                inputs = source, old, curve, _sha(curve), a, b
                ramp = case["key"] == "ramp"
                if ramp and (not policy or moving):
                    with self.assertRaisesRegex(ValueError, "fractional-endpoint"):
                        trim(*inputs, slide=policy if moving else None)
                if moving:
                    analysis, data, result = trim(*inputs, round_cents=ramp, slide=policy)
                else:
                    analysis, data, result = trim(*inputs, round_cents=ramp and not policy, extend=policy)
                self.assertEqual(analysis, self.record(check)["analysis"].encode())
                if moving:
                    prior_points = json.loads(curve)["points"]
                    self.assertEqual(result["offsetFrames"], left)
                    self.assertEqual(result["overlap"], [max(a, row["start"]), min(b, row["end"])])
                    self.assertEqual(result["slide"], policy)
                    if left < 0:
                        extra = prior_points[0][1] if policy == "hold" else 0
                        expected = [[a, extra], *prior_points[:-1], [b, 6 if ramp else prior_points[-1][1]]]
                    else:
                        extra = prior_points[-1][1] if policy == "hold" else 0
                        expected = [[a, -89 if ramp else prior_points[0][1]], *prior_points[1:], [b, extra]]
                    self.assertEqual(result["points"], expected)
                elif policy:
                    prior_points = json.loads(curve)["points"]
                    extra = [a, prior_points[0][1]] if left else [b, prior_points[-1][1]]
                    if policy == "to-zero":
                        extra[1] = 0
                    expected = [extra, *prior_points] if left else [*prior_points, extra]
                    self.assertEqual(result["points"], expected)
                    self.assertEqual(result["extension"], policy)
                elif ramp:
                    self.assertEqual(result["points"][1], json.loads(curve)["points"][1])
                    self.assertEqual(result["points"][-1], [b, 6])
                with tempfile.TemporaryDirectory() as folder:
                    target = Path(folder) / "trimmed"
                    save(target, analysis, data)
                    with self.assertRaises(FileExistsError):
                        save(target, analysis, data)
                    info, edit = target/"analysis.json", target/"curve.json"
                    py = _session(source, info, curve=edit, destination=target/"py.wav")
                    if not ramp and policy != "to-zero":
                        self.assertEqual(py["wavSha256"], self.record(check)["baselineSha256"])
                    command = [args.node, Path(__file__).resolve().parents[1] /
                               "sdk/portable-dsp/examples/c-api/pitch_render.cjs",
                               "render", source, info, edit, target/"node.wav"]
                    node = json.loads(subprocess.check_output(command, timeout=90))
                    self.assertEqual(node, py)
                    output = (target/"node.wav").read_bytes()
                    self.assertTrue(output == (target/"py.wav").read_bytes())
                    self.assertEqual(len(output), len(raw))
                    self.assertTrue(raw[:44+2*a] == output[:44+2*a] and raw[44+2*b:] == output[44+2*b:])
                    self.assertEqual((node["latencyFrames"], node["tailFrames"]), (0, 0))
                    count += 1
            print(row["name"], policy, left, right, count, flush=True)
        self.assertEqual(count, 12)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("offsets", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    unittest.main(argv=[sys.argv[0]])
