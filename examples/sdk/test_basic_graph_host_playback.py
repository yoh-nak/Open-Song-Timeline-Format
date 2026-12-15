# SPDX-License-Identifier: MIT
"""Exercise evidence binding and independent comparison of the fixed graph."""

from importlib import import_module
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest

test_playback = import_module("check-basic-graph-host-playback")
preflight = import_module("read-ostfp-preflight")


def stereo_float_wave(pcm):
    return (struct.pack("<4sI4s4sIHHIIHH4sI", b"RIFF", 36 + len(pcm), b"WAVE", b"fmt ", 16, 3, 2,
                        48000, 384000, 8, 32, b"data", len(pcm)) + pcm)


class BasicGraphHostPlaybackTests(unittest.TestCase):
    def test_replays_pcm_with_exact_binary_artifacts_and_scope(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            host, module, report = (root / name for name in ("host.exe", "effect.clap", "report.json"))
            host.write_bytes(b"host build")
            module.write_bytes(b"module build")
            (root / "project.bin").write_bytes(b"host project")
            dry = struct.pack("<12f", .5, -.25, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
            wet = struct.pack("<12f", 0, 0, 0, 0, 0, 0, .125, -.0625, .125, -.0625, 0, 0)
            for name, pcm in (("dry.wav", dry), ("graph.wav", wet), ("reopened.wav", wet)):
                (root / name).write_bytes(stereo_float_wave(pcm))
            raw = root / "live.f32le"
            raw.write_bytes(bytes(8) + wet)
            (root / "capture.json").write_text(json.dumps({
                "processId": 1, "sampleRateHz": 48000, "channels": 2, "packets": 2, "frames": 7,
                "discontinuities": 0, "timestampErrors": 0,
            }))
            recorded = test_playback.replay(root, host, module, "Example host", 48000, 1)
            self.assertEqual(recorded["status"], "matched")
            self.assertEqual(recorded["captureFrameRange"], [1, 7])
            report.write_text(json.dumps(recorded))
            binding = {"status": "matched-configuration", "targetId": "track-dsp", "documentSha256": "a" * 64}
            observation = preflight.check_host_playback(binding, "gain-filter-delay", 48000, 2,
                                                        report, host, module)
            self.assertEqual(observation["scope"], "process-output-pcm")
            self.assertEqual(observation["graphDocumentSha256"], "a" * 64)
            module.write_bytes(b"changed module")
            with self.assertRaisesRegex(ValueError, "did not match"):
                test_playback.verify(report, host, module, 48000)
            refused = preflight.check_host_playback(binding, "gain-filter-delay", 48000, 2, report, host, module)
            self.assertEqual(refused["findings"][0]["targetId"], "track-dsp")
            self.assertEqual(refused["findings"][0]["code"], "host-playback-evidence-mismatch")
            module.write_bytes(b"module build")
            with self.assertRaisesRegex(ValueError, "requested fixed graph"):
                test_playback.verify(report, host, module, 44100)
            raw.write_bytes(bytes(56))
            refused = test_playback.replay(root, host, module, "Example host", 48000, 1)
            self.assertEqual(refused["status"], "refused")
            self.assertEqual(refused["checks"]["playback"]["firstDifference"]["frame"], 3)


if __name__ == "__main__":
    unittest.main()
