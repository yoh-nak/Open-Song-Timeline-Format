# SPDX-License-Identifier: MIT
import json
from contextlib import contextmanager
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from check_au_timed_evidence import (
    BLOCK, FRAMES, PHASES, PcmMismatch, build_timed_project, capture, expected_values, identity, read_plan, verify,
)


class TimedEvidenceTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        archive = build_timed_project(boundary=True).original.copy_bytes()
        (self.root / "project.ostfp").write_bytes(archive)
        opening, points = read_plan(archive)
        self.mix = struct.pack(f"<{FRAMES}f", *expected_values(opening, points))
        self.copy = struct.pack(f"<{FRAMES}f", *expected_values(opening, ()))
        self.receipt = {"format": "OSTF-AU-Timed-Gain-Capture-1", "archive": identity(archive),
                        "probe": identity(b"unit-test-probe"), "captureHost": {"os": "Darwin", "architecture": "arm64"},
                        "phases": {}}
        for phase in PHASES:
            (self.root / phase).mkdir()
            self.write_pcm(phase, "mix", self.mix)
            self.write_pcm(phase, "copy", self.copy)
            self.receipt["phases"][phase]["readback"] = [50, 12.5]
        self.save_receipt()

    def write_pcm(self, phase, instance, data):
        (self.root / phase / f"{instance}.f32le").write_bytes(data)
        self.receipt["phases"].setdefault(phase, {})[instance] = identity(data)

    def save_receipt(self):
        (self.root / "capture.json").write_text(json.dumps(self.receipt), encoding="utf-8")

    def test_verifies_both_sides_of_boundary(self):
        result = verify(self.root)
        self.assertEqual(result["points"][1:3], [{"frame": 511, "gainPercent": 50},
                                                {"frame": 512, "gainPercent": 87.5}])
        self.assertEqual(struct.unpack_from("<ff", self.mix, 511 * 4), (-0.25, 0.4375))
        self.assertEqual(result["phases"]["render"], result["phases"]["reopen"])
        self.assertEqual(result["delayedPcmControl"]["frame"], 512)

    def test_refuses_one_frame_delay_even_when_both_recordings_agree(self):
        delayed = bytearray(self.mix)
        struct.pack_into("<f", delayed, 512 * 4, 0.25)
        for phase in PHASES:
            self.write_pcm(phase, "mix", delayed)
        self.save_receipt()
        with self.assertRaises(PcmMismatch) as rejected:
            verify(self.root)
        self.assertEqual(rejected.exception.diagnostic,
                         {"code": "au-timed-pcm-mismatch", "phase": "render", "instance": "mix", "frame": 512})

    def test_refuses_mismatch_in_second_instance(self):
        self.write_pcm("reopen", "copy", self.mix)
        self.save_receipt()
        with self.assertRaises(PcmMismatch) as rejected:
            verify(self.root)
        self.assertEqual(rejected.exception.diagnostic["instance"], "copy")
        self.assertEqual(rejected.exception.diagnostic["frame"], 256)

    def test_refuses_probe_identity_mismatch(self):
        probe = self.root / "replacement"
        probe.write_bytes(b"replacement")
        with self.assertRaisesRegex(ValueError, "probe binary"):
            verify(self.root, probe)

    def test_capture_reads_saved_project_a_second_time_in_fresh_context(self):
        probe = self.root / "mock-probe"
        probe.write_bytes(b"mock")
        output = self.root / "captured"
        opened = []

        class Untouched:
            def _send(self, operation):
                if operation != "render-block":
                    raise AssertionError(operation)
                return {"status": "rendered", "samples": list(expected_values(75, ()))[:BLOCK]}

        @contextmanager
        def process(path):
            self.assertEqual(path, probe)
            instances = {"copy": Untouched()}
            opened.append(instances)
            yield instances

        def render(instances, *, boundary, archive):
            self.assertIs(instances, opened[-1])
            self.assertTrue(boundary)
            self.assertEqual(archive, (output / "project.ostfp").read_bytes())
            opening, points = read_plan(archive)
            return {"samples": list(expected_values(opening, points)), "readback": [50, 12.5]}

        with (patch("check_au_timed_evidence.platform.system", return_value="Darwin"),
              patch("check_au_timed_evidence.running_instances", side_effect=process),
              patch("check_au_timed_evidence.check_timed_render", side_effect=render)):
            capture(output, probe)
        self.assertEqual(len(opened), 2)
        self.assertIsNot(opened[0], opened[1])
        self.assertEqual(verify(output, probe)["status"], "verified")
