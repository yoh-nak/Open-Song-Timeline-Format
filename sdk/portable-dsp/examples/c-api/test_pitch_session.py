# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from pitch_session import _session
from pitch_session_demo import _fixture, _read, _save


class PitchSession(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.src = self.folder / "input.wav"
        _fixture(self.src)
        self.analysis = self.folder / "analysis.json"
        self.output = self.folder / "out.wav"
        self.curve = self.folder / "edit.json"

    def prepare(self, regions, points):
        info = _session(self.src, self.analysis, regions=regions)
        _save(self.curve, dict(format="pitch-curve-v1", analysisSha256=info["analysisSha256"], points=points))
        return info

    def render(self):
        return _session(self.src, self.analysis, curve=self.curve, destination=self.output)

    def test_reuse_without_analysis_or_drift(self):
        a, b = 24000, 32000
        self.prepare([[a, b, "mono"]], [[a, 0], [b, 0]])
        original = self.src.read_bytes()
        with patch("pitch_session.analyze_pcm_window", side_effect=AssertionError("reanalyzed")):
            self.render()
            self.assertEqual(_read(self.src), _read(self.output))
            with self.assertRaises(FileExistsError):
                self.render()
            self.output = self.folder / "ramp.wav"
            obj = json.loads(self.curve.read_bytes())
            obj["points"] = [[a, -200], [28000, 100], [b, 200]]
            self.curve = self.folder / "other.json"
            _save(self.curve, obj)
            result = self.render()
            self.assertEqual((result["latencyFrames"], result["outputFrames"]), (0, b))
            _, x = _read(self.src)
            _, y = _read(self.output)
            self.assertEqual(x[:a+1], y[:a+1])
            self.assertEqual(x[-1], y[-1])
            self.assertNotEqual(x, y)
        self.assertEqual(self.src.read_bytes(), original)

    def test_nonperiodic_audio_is_not_a_note(self):
        info = self.prepare([[17600, 20800, "unvoiced"], [20800, 24000, "mono"]],
                            [[17600, 100], [24000, 100]])
        self.assertEqual(info["spans"], [[17600, 20800, "unvoiced"], [20800, 24000, "undetected"]])
        with self.assertRaisesRegex(ValueError, "no-voiced-audio"):
            self.render()
        self.assertFalse(self.output.exists())

    def test_stale_files(self):
        self.prepare([[0, 1600, "mono"]], [[0, 100], [1600, 100]])
        data = self.analysis.read_bytes()
        self.analysis.write_bytes(data + b" ")
        with self.assertRaisesRegex(ValueError, "stale-curve"):
            self.render()
        self.analysis.write_bytes(data)
        original = bytearray(self.src.read_bytes())
        original[-1] ^= 1
        self.src.write_bytes(original)
        with self.assertRaisesRegex(ValueError, "stale-analysis"):
            self.render()
        self.assertFalse(self.output.exists())

    def test_ambiguous_scope(self):
        for regions in ([[0, 1600, "overlap"]], [[0, 1600, "mono"], [1599, 3000, "mono"]],
                        [[0, 1600, "mono"], [1601, 3000, "mono"]], [[0, 32001, "mono"]]):
            with self.assertRaises(ValueError):
                _session(self.src, self.analysis, regions=regions)
        self.assertFalse(self.analysis.exists())

    def test_invalid_curves(self):
        self.prepare([[0, 1600, "mono"]], [[0, 100], [1600, 100]])
        obj = json.loads(self.curve.read_bytes())
        for points in ([[0, 0], [1600, 601]], [[0, 0], [1599, 0]], [[0, 0], [0, 10], [1600, 0]],
                       [[0, False], [1600, 0]], [[1, 0], [1600, 0]]):
            obj["points"] = points
            self.curve.write_text(json.dumps(obj))
            with self.assertRaisesRegex(ValueError, "invalid-points"):
                self.render()
        self.assertFalse(self.output.exists())
