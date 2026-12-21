# SPDX-License-Identifier: MIT
"""Validate the fixed-context offset player against its original PCM."""
import base64
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import wave

from pitch_edge_offsets import inspect_range
from pitch_offset_preview import prepare, snippet


class Preview(unittest.TestCase):
    def test_silence_is_not_exported(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            identity = dict(frames=9000, sampleRateHz=44100, sha256="0"*64)
            result = inspect_range(bytes(44+18000), identity, "silent", 500, 8228, dest)
            self.assertEqual(result["spans"], [[500, 8228, "undetected"]])
            self.assertFalse(result["edits"])
            self.assertFalse(list(dest.iterdir()))

    def test_preview(self):
        state, _ = prepare(TAKES, RECORDS)
        self.assertEqual((state["start"], state["stop"]), (260190, 276738))
        self.assertEqual(len(state["views"]), 13)

        reasons = [(v["offset"], i, end["reason"]) for v in state["views"]
                   for i, end in enumerate(v["edges"]) if end["state"] == "retained"]
        self.assertCountEqual(reasons, [([-220, 0], 1, "peak"), ([220, 0], 0, "level"),
                                        ([0, 220], 1, "level"), ([220, 220], 0, "level")])

        def audio(key):
            with wave.open(io.BytesIO(base64.b64decode(state["clips"][key]))) as stream:
                self.assertEqual(stream.getparams()[:4], (1, 2, 44100, 16548))
                return stream.readframes(16548)

        original = audio(state["original"])
        raw = (TAKES / "f2_long_straight_a.wav").read_bytes()
        self.assertEqual(base64.b64decode(state["clips"][state["original"]]),
                         snippet(raw, 260190, 276738))
        self.assertTrue(original[440:-440] == raw[44+2*260410:44+2*276518])
        for view in state["views"]:
            a = 2*(view["start"] - state["start"])
            b = 2*(view["end"] - state["start"])
            base, trial = audio(view["base"]), audio(view["trial"])
            for data in (base, trial):
                self.assertTrue(data[:a+2] == original[:a+2])
                self.assertTrue(data[b-2:] == original[b-2:])
            self.assertTrue(base[a+882:b-882] == trial[a+882:b-882])
            for end, left, right in zip(view["edges"], (a, b-882), (a+882, b)):
                self.assertEqual(base[left:right] != trial[left:right], end["state"] == "adjusted")

    def test_invalid_index(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            report = json.loads((RECORDS / "index.json").read_bytes())
            rows = [r for r in report["ranges"] if r["name"] == "f2"]
            path = dest / "index.json"
            path.write_text(json.dumps(dict(report, ranges=rows[:-1])))
            with self.assertRaisesRegex(ValueError, "incomplete sweep"):
                prepare(TAKES, dest)
            path.write_text(json.dumps(dict(report, ranges=rows)))
            (dest / rows[0]["edits"][0]["record"]).write_bytes(b"{}")
            with self.assertRaisesRegex(ValueError, "stale record"):
                prepare(TAKES, dest)


if __name__ == "__main__":
    TAKES, RECORDS = Path(sys.argv.pop(1)), Path(sys.argv.pop(1))
    unittest.main()
