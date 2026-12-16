# SPDX-License-Identifier: MIT
"""Acceptance verifier controls using synthetic callback observations."""

from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave

live = import_module("replay-retained-preset-live")


class PresetLiveReplayTest(unittest.TestCase):
    def setUp(self):
        self.scratch = TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.directory = Path(self.scratch.name)
        stream = BytesIO()
        with wave.open(stream, "wb") as wav:
            wav.setparams((1, 2, 48000, 2, "NONE", "not compressed"))
            wav.writeframes(pack("<hh", 8192, -16384))
        self.wave = stream.getvalue()
        self.source = {
            "archive": self.put("recovery.ostfp", b"archive bytes"),
            "review": self.put("recovery-receipt.json", b"review bytes"),
            "preset": self.put("external-preset.bin", b"preset bytes"),
            "wave": live.identity(self.wave), "targetId": "effect", "range": [2, 4],
        }
        self.put("missing-inventory.json", b"inventory")
        self.project = self.put("recovered.project", b"saved project")
        self.capture = {"format": "OSTF-RetainedPresetMaster-1", "source": self.source,
                        "host": "synthetic test", "audioBackend": "test scheduler",
                        "sampleRateHz": 48000, "channels": 2, "frames": 5, "phases": {}}
        for pid, name in enumerate(live.PHASES, start=1):
            armed = name != "withdrawn"
            pcm = pack("<10f", 0, 0, 0, 0, .25, .25, -.5, -.5, 0, 0) if armed else bytes(40)
            self.capture["phases"][name] = {
                "processId": pid, "readyFrame": 1 if armed else -1, "admitted": armed,
                "project": self.project, "discontinuities": 0, "frames": 5,
                "sampleRateHz": 48000, "blockFrames": 2,
                "pcm": self.put(f"{name}.f32le", pcm),
            }
        restore = ({"status": "retained-audio", "targetFrameRange": [2, 4],
                    "targetId": "effect"}, self.wave)
        withdraw = ({"code": "HANDOFF_PREVIEW_BLOCKED", "findings": [
            {"code": "SDK.UNRESOLVED_RESOURCE", "targetId": "required-preset"}]}, None)
        prepare = patch.object(live.receiver, "prepare", side_effect=[restore, withdraw])
        self.prepare = prepare.start()
        self.addCleanup(prepare.stop)

    def put(self, name, data):
        (self.directory / name).write_bytes(data)
        return live.identity(data)

    def run_replay(self, archive=None):
        raw = json.dumps(self.capture).encode()
        capture = self.put("capture.json", raw)
        return live.replay(self.directory, archive or self.source["archive"]["sha256"],
                           self.source["review"]["sha256"], capture["sha256"])

    def test_three_independent_phases(self):
        result = self.run_replay()
        self.assertTrue(result["phases"]["reopened"]["admitted"])
        self.assertFalse(result["phases"]["withdrawn"]["admitted"])
        self.assertEqual(5, result["phases"]["restored"]["matchedStereoFrames"])

    def test_wrong_archive_refused_before_prepare(self):
        with self.assertRaisesRegex(ValueError, "OSTFP differs"):
            self.run_replay("0" * 64)
        self.prepare.assert_not_called()

    def test_late_receipt_is_refused(self):
        self.capture["phases"]["restored"]["readyFrame"] = 2
        with self.assertRaisesRegex(ValueError, "invalid boundary admission"):
            self.run_replay()

    def test_reused_reopen_process_is_refused(self):
        self.capture["phases"]["reopened"]["processId"] = 1
        with self.assertRaisesRegex(ValueError, "invalid boundary admission"):
            self.run_replay()

    def test_same_pcm_identity_does_not_qualify_shifted_playback(self):
        row = self.capture["phases"]["restored"]
        row["pcm"] = self.put("restored.f32le", pack("<10f", 0, 0, 0, 0, 0, 0, .25, .25, -.5, -.5))
        with self.assertRaisesRegex(ValueError, "differs at frame 2"):
            self.run_replay()

    def test_reopened_clock_mismatch_is_refused(self):
        self.capture["phases"]["reopened"]["sampleRateHz"] = 44100
        with self.assertRaisesRegex(ValueError, "invalid boundary admission"):
            self.run_replay()

    def test_withdrawal_with_wrongly_latched_audio_fails(self):
        pcm = (self.directory / "restored.f32le").read_bytes()
        self.capture["phases"]["withdrawn"]["pcm"] = self.put("withdrawn.f32le", pcm)
        with self.assertRaisesRegex(ValueError, "withdrawn: master PCM"):
            self.run_replay()


if __name__ == "__main__":
    unittest.main()
