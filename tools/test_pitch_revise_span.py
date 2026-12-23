# SPDX-License-Identifier: MIT
"""Verify a single-span revision against the previous render and the original WAV."""
import argparse
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

from pitch_revise_span import ordered_edits, replace_span, revise, revise_many
from pitch_handoff import EXAMPLES, encode, preview, reopen
from pitch_session import _session, _sha
from pitch_session_demo import _fixture, _metrics, _pitch, _read, _verify


class Revision(unittest.TestCase):
    def test_batch_guards(self):
        first = [1600, 17600, -200, "replace"]
        last = [24000, 30400, 100, "relative"]
        for edits in ([], [first]*41, [first, first], [first, [17000, 18000, 0, "replace"]],
                      [[False, 17600, 0, "relative"]], [[1, 2, 0, "unknown"]], [[1, 2, True, "replace"]]):
            with self.assertRaises(ValueError):
                ordered_edits(edits)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root/"source.wav"
            packet, digest = self.prepare(source, root, _fixture(source))
            for bad, reason in (([17600, 20800, 10, "replace"], "expected-one-voiced-span"),
                                ([20800, 24000, 10, "relative"], "expected-one-voiced-span"),
                                ([24000, 30400, 600, "relative"], "shift-out-of-range")):
                with self.assertRaisesRegex(ValueError, reason):
                    revise_many(source, packet, digest, [first, bad], root/"bad", args.node)
                self.assertFalse((root/"bad").exists())
            for label, edits in (("ab", [first, last]), ("ba", [last, first])):
                result = revise_many(source, packet, digest, edits, root/label, args.node)
                self.assertEqual(result["edits"], [first, last])
                _verify(source, root/label/"preview.wav", result["receipt"], True)
            for name in ("edit.json", "preview.wav"):
                self.assertTrue((root/"ab"/name).read_bytes() == (root/"ba"/name).read_bytes())
            with self.assertRaises(FileExistsError):
                revise_many(source, packet, digest, [first, last], root/"prior", args.node)
            self.assertEqual(_sha(packet.read_bytes()), digest)

    def test_batch_vocals(self):
        refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())
        errors = []
        for ref in refs["results"]:
            if ref["cents"] != 200:
                continue
            source = args.takes/ref["file"]
            self.assertEqual(_sha(source.read_bytes()), ref["sourceSha256"])
            a, b = ref["startFrame"], ref["startFrame"]+ref["frameCount"]
            mid = (a+b)//2
            regions = [[a, mid-220, "mono"], [mid-220, mid+220, "mono"], [mid+220, b, "mono"]]
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                packet, digest = self.prepare(source, root, regions)
                edits = [[a, mid-220, -200, "replace"], [mid+220, b, 100, "relative"]]
                batch = revise_many(source, packet, digest, edits, root/"batch", args.node)
                target = root/"applied.wav"
                result = reopen(source, root/"batch/edit.json", batch["handoffSha256"], args.node,
                                target=target)
                self.assertEqual(result, batch["receipt"])
                self.assertEqual((result["latencyFrames"], result["tailFrames"]), (0, 0))
                self.assertTrue(target.read_bytes() == (root/"batch/preview.wav").read_bytes())
                _verify(source, target, result, False)
                rate, dry = _read(source)
                _, after = _read(target)
                for start, end, cents, mode in edits:
                    single = root/str(start)
                    revise(source, packet, digest, start, end, cents, single, args.node,
                           relative=mode == "relative")
                    _, isolated = _read(single/"preview.wav")
                    self.assertTrue(after[start:end] == isolated[start:end])
                    i = (start+end-2208)//2
                    ratio = _pitch(after, i, 2208, rate)/_pitch(dry, i, 2208, rate)
                    expected = -200 if start == a else 200
                    errors.append(abs(1200*math.log2(ratio)-expected))
            print("batch", ref["file"], errors[-2:], flush=True)
        self.assertEqual(len(errors), 8)
        print("batch mean/max absolute cents", sum(errors)/len(errors), max(errors), flush=True)

    def test_guards(self):
        points = [[0, 0], [100, 50]]
        self.assertEqual(replace_span(points, 21, 80, -300),
                         [[0, 0], [20, 10], [21, -300], [79, -300], [80, 40], [100, 50]])
        for a, b in ((20, 80), (21, 81)):
            with self.assertRaisesRegex(ValueError, "fractional-guard"):
                replace_span(points, a, b, 100)
        with self.assertRaisesRegex(ValueError, "too-many-points"):
            replace_span([[i*100, 0] for i in range(256)], 20, 80, 100)
        for cents in (601, -601, True, 1.5):
            with self.assertRaisesRegex(ValueError, "invalid-cents"):
                replace_span(points, 0, 100, cents)

    def test_relative_guards(self):
        points = [[0, 10], [15, 40], [23, 0], [40, 17]]
        moved = replace_span(points, 10, 30, -30, relative=True)
        self.assertEqual(moved, [[0, 10], [9, 28], [10, 0], [15, 10], [23, -30],
                                 [29, -24], [30, 7], [40, 17]])
        self.assertEqual(replace_span(points, 10, 30, 0, relative=True), points)
        for delta in (-600, 600):
            with self.assertRaisesRegex(ValueError, "shift-out-of-range"):
                replace_span([[0, 0], [10, delta], [20, 0]], 0, 20, delta, relative=True)
        for a, b in ((21, 80), (20, 81)):
            with self.assertRaisesRegex(ValueError, "fractional-guard"):
                replace_span([[0, 0], [100, 50]], a, b, 50, relative=True)
        with self.assertRaisesRegex(ValueError, "too-many-points"):
            replace_span([[i*100, 0] for i in range(256)], 20, 80, 100, relative=True)

    def test_relative_vocals(self):
        refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())
        errors = []
        for ref in refs["results"]:
            if ref["cents"] != 200:
                continue
            source = args.takes/ref["file"]
            self.assertEqual(_sha(source.read_bytes()), ref["sourceSha256"])
            a, b = ref["startFrame"], ref["startFrame"]+ref["frameCount"]
            points = [[a, -50], [a+1800, 50], [b-1800, 50], [b, 0]]
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                packet, digest = self.prepare(source, root, [[a, b, "mono"]], points)
                rate, old = _read(root/"prior/preview.wav")
                i = (a+b-2208)//2
                for delta in (-200, 200):
                    target = root/str(delta)
                    _, after = self.check_span(source, packet, digest, a, b, target, delta=delta)
                    curve = json.loads(json.loads((target/"edit.json").read_bytes())["curve"])
                    self.assertEqual(curve["points"], [[frame, value+delta] for frame, value in points])
                    ratio = _pitch(after, i, 2208, rate)/_pitch(old, i, 2208, rate)
                    errors.append(abs(1200*math.log2(ratio)-delta))
                    # Applying the opposite shift from the original WAV restores the old render.
                    saved = target/"edit.json"
                    back = revise(source, saved, _sha(saved.read_bytes()), a, b, -delta,
                                  target/"back", args.node, relative=True)
                    self.assertEqual(back["receipt"]["wavSha256"],
                                     _sha((root/"prior/preview.wav").read_bytes()))
            print("relative", ref["file"], errors[-2:], flush=True)
        self.assertEqual(len(errors), 8)
        print("relative mean/max absolute cents", sum(errors)/len(errors), max(errors))

    def prepare(self, source, folder, regions, points=None):
        analysis, curve = folder/"analysis.json", folder/"curve.json"
        result = _session(source, analysis, regions=regions)
        curve.write_bytes(encode(dict(format="pitch-curve-v1", analysisSha256=result["analysisSha256"],
                                      points=points or [[regions[0][0], 100], [regions[-1][1], 100]])))
        prior = preview(source, analysis, curve, folder/"prior")
        return folder/"prior/edit.json", prior["handoffSha256"]

    def check_span(self, source, packet, digest, start, end, folder, synthetic=False, delta=None):
        result = revise(source, packet, digest, start, end, -200 if delta is None else delta,
                        folder, args.node, relative=delta is not None)
        self.assertEqual(result.get("relative", False), delta is not None)
        self.assertTrue(result["changed"])
        self.assertEqual(result["previousHandoffSha256"], digest)
        self.assertNotEqual(result["handoffSha256"], digest)
        target = folder/"applied.wav"
        receipt = reopen(source, folder/"edit.json", result["handoffSha256"], args.node, target=target)
        self.assertEqual(receipt, result["receipt"])
        self.assertTrue(target.read_bytes() == (folder/"preview.wav").read_bytes())
        _verify(source, target, receipt, synthetic)
        rate, before = _read(packet.parent/"preview.wav")
        _, after = _read(target)
        self.assertTrue(before[:start] == after[:start] and before[end:] == after[end:])
        self.assertNotEqual(before[start:end], after[start:end])
        self.assertEqual(receipt["latencyFrames"], 0)
        self.assertEqual(receipt["tailFrames"], 0)
        return rate, after

    def test_mixed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root/"source.wav"
            regions = _fixture(source)
            packet, digest = self.prepare(source, root, regions)
            for a, b in ((17600, 20800), (20800, 24000), (1600, 30400), (1601, 17600)):
                with self.assertRaisesRegex(ValueError, "expected-one-voiced-span"):
                    revise(source, packet, digest, a, b, 200, root/"bad", args.node)
                self.assertFalse((root/"bad").exists())
            # Even an otherwise valid preview must be rejected on exterior drift.
            from unittest.mock import patch

            def drift(*inputs):
                result = preview(*inputs)
                output = inputs[-1]/"preview.wav"
                audio = bytearray(output.read_bytes())
                audio[44+2*18000] ^= 1
                output.write_bytes(audio)
                return result

            with patch("pitch_revise_span.preview", side_effect=drift):
                with self.assertRaisesRegex(ValueError, "outside-span-changed"):
                    revise(source, packet, digest, 1600, 17600, -200, root/"drift", args.node)
                self.assertFalse((root/"drift").exists())
            self.check_span(source, packet, digest, 1600, 17600, root/"first", True)
            metrics = _metrics(source, root/"first/applied.wav", True, -200)
            print("controlled", metrics, flush=True)
            self.assertEqual(metrics["output"]["rateHz"], 5)
            self.check_span(source, packet, digest, 24000, 30400, root/"last", True)
            self.check_span(source, packet, digest, 1600, 17600, root/"relative", True, delta=-200)
            original = reopen(source, packet, digest, args.node, target=root/"restored.wav")
            self.assertEqual(_sha((root/"prior/preview.wav").read_bytes()), original["wavSha256"])

    def test_vocals(self):
        refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())
        errors = []
        for ref in refs["results"]:
            if ref["cents"] != 200:
                continue
            source = args.takes/ref["file"]
            self.assertEqual(_sha(source.read_bytes()), ref["sourceSha256"])
            a = ref["startFrame"]
            b = a+ref["frameCount"]
            mid = (a+b)//2
            # The middle 440 frames are shorter than the estimator window.
            regions = [[a, mid-220, "mono"], [mid-220, mid+220, "mono"], [mid+220, b, "mono"]]
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                packet, digest = self.prepare(source, root, regions)
                spans = json.loads(packet.read_bytes())["receipt"]["spans"]
                self.assertEqual(spans, [[a, mid-220, "voiced"], [mid-220, mid+220, "undetected"],
                                         [mid+220, b, "voiced"]])
                _, dry = _read(source)
                for start, end, _ in (regions[0], regions[2]):
                    rate, after = self.check_span(source, packet, digest, start, end, root/str(start))
                    self.assertTrue(dry[mid-220:mid+220] == after[mid-220:mid+220])
                    i = (start+end-2208)//2
                    ratio = _pitch(after, i, 2208, rate)/_pitch(dry, i, 2208, rate)
                    errors.append(abs(1200*math.log2(ratio)+200))
            print(ref["file"], errors[-2:], flush=True)
        self.assertEqual(len(errors), 8)
        print("mean/max absolute cents", sum(errors)/len(errors), max(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    unittest.main(argv=[sys.argv[0]])
