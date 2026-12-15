# SPDX-License-Identifier: MIT
"""Check retained variable partition evidence independently from native execution."""

import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from check_sidechain_automation_partitions import (
    PARTITION, SEEK_FRAME, assess, assess_seek, detector_fixture, pcm, seek_automation, verify_capture,
)
from check_sidechain_daw_wave import float_wave, identity, routed_wet


class SidechainPartitionEvidenceTests(unittest.TestCase):
    def test_seek_requires_both_failed_controls(self):
        frames = sum(PARTITION)
        key, points = detector_fixture([.5] * frames)
        manifest = {"frames": frames, "sampleRateHz": 48000,
                    "processor": {"thresholdDbFs": -18, "ratio": 4, "releaseFrames": 2400}}
        files = {"program.wav": float_wave(struct.pack("<ff", .25, -.5) * frames, 2, 48000),
                 "detector.wav": float_wave(struct.pack("<f", .5) * frames, 1, 48000)}
        prepared = manifest, files, b"", None, key, points
        route, _, prefix = seek_automation(points, frames)
        restored = routed_wet(manifest, files, b"", route, gain_prefix=prefix)[SEEK_FRAME * 8:]
        clipped = routed_wet(manifest, files, b"", route)[SEEK_FRAME * 8:]
        cold = routed_wet(manifest, files, b"", route, gain_prefix=prefix, reset_before=[SEEK_FRAME])[SEEK_FRAME * 8:]
        payloads = {"seek-restored.f32le": restored, "seek-clipped-history.f32le": clipped, "seek-cold.f32le": cold}
        self.assertTrue(assess_seek(prepared, payloads)["restoredSeek"]["matches"])
        for control in ("seek-clipped-history.f32le", "seek-cold.f32le"):
            with self.subTest(control=control), self.assertRaisesRegex(ValueError, "negative controls"):
                assess_seek(prepared, {**payloads, control: restored})

    def test_replay_refuses_changed_native_library_pcm_or_report(self):
        frames = sum(PARTITION)
        key, points = detector_fixture([.5] * frames)
        program = struct.pack("<ff", .25, -.5) * frames
        manifest = {"frames": frames, "sampleRateHz": 48000, "sourceArchive": identity(b"source"),
                    "processor": {"thresholdDbFs": -18, "ratio": 4, "releaseFrames": 2400}}
        files = {"program.wav": float_wave(program, 2, 48000),
                 "detector.wav": float_wave(struct.pack("<f", .5) * frames, 1, 48000)}
        prepared = manifest, files, b"", None, key, points
        route = {"tapPoint": "postFader", "detectorGainDb": 0, "faderAutomation": {
            "interpolation": "linear-amplitude-per-block", "points": points,
            "blockFrames": {"offline": PARTITION, "playback": PARTITION[::-1]},
        }}
        rendered = routed_wet(manifest, files, b"", route)
        payloads = {"detector.f32le": pcm(key), "output.f32le": rendered,
                    "single-block.f32le": rendered, "reset-control.f32le": bytes(len(rendered))}
        library = b"test native library bytes"
        report = {**assess(prepared, payloads, identity(library)),
                  "environment": {"system": "Windows", "architecture": "AMD64"}}
        with TemporaryDirectory() as temp, patch(
                "check_sidechain_automation_partitions.prepared_inputs", return_value=prepared):
            folder = Path(temp)
            for name, data in {**payloads, "library.bin": library}.items():
                (folder / name).write_bytes(data)
            (folder / "report.json").write_text(json.dumps(report), encoding="utf-8")
            verified, output = verify_capture(folder, folder)
            self.assertEqual(verified["files"], report["files"])
            self.assertEqual(output, rendered)
            for name, expression in (("library.bin", "report differs"), ("output.f32le", "continuity check differs"),
                                     ("detector.f32le", "detector samples differ")):
                path = folder / name
                original = path.read_bytes()
                path.write_bytes(bytes(len(original)))
                with self.subTest(name=name), self.assertRaisesRegex(ValueError, expression):
                    verify_capture(folder, folder)
                path.write_bytes(original)
            checks = report["checks"]
            checks["resetAtBoundary"]["matches"] = True
            (folder / "report.json").write_text(json.dumps(report), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "comparison differs"):
                verify_capture(folder, folder)


if __name__ == "__main__":
    unittest.main()
