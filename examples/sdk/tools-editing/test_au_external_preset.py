# SPDX-License-Identifier: MIT
import json
from contextlib import contextmanager
from pathlib import Path
import plistlib
import struct
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from check_au_external_preset import BLOCK, FRAMES, GAIN_VALUES, LEAD, OTHER, capture, identity, verify


class ExternalPresetTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "evidence"
        self.probe = Path(temporary.name) / "fixture-probe"
        self.probe.write_bytes(b"mock AUv3 probe")
        baseline = Path(__file__).resolve().parents[3] / "reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp"
        self.blocks = []
        self.sessions = []

        class FakeUnit:
            def __init__(self, blocks):
                self.values = {LEAD: 75, OTHER: 50}
                self.blocks = blocks

            def snapshot(self):
                return {"parameters": [{"id": key, "value": value} for key, value in self.values.items()]}

            def compare_and_set(self, revision, key, before, after):
                if revision != 1 or self.values[key] != before:
                    raise AssertionError("Unexpected stale test parameter.")
                self.values[key] = after
                return {"status": "applied", "value": after}

            def capture_state(self):
                return plistlib.dumps(self.values, fmt=plistlib.FMT_BINARY)

            def restore_state(self, state):
                self.values = plistlib.loads(state)
                return True

            def _send(self, operation, arguments):
                count, *samples = arguments.split()
                if operation != "render-program" or not 0 < int(count) == len(samples) <= BLOCK:
                    raise AssertionError("Unexpected test program block.")
                self.blocks.append(int(count))
                return {"status": "rendered", "samples": [float(sample) * self.values[LEAD] / 100 for sample in samples]}

        @contextmanager
        def instances(probe):
            self.assertEqual(probe, self.probe)
            devices = {key: FakeUnit(self.blocks) for key in ("mix", "copy")}
            self.sessions.append(devices)
            yield devices

        with (patch("check_au_external_preset.platform.system", return_value="Darwin"),
              patch("check_au_external_preset.running_instances", side_effect=instances)):
            capture(self.root, self.probe, baseline.read_bytes())

    def alter_phase(self, field, contents):
        path = self.root / "capture.json"
        receipt = json.loads(path.read_bytes())
        suffix = {"pcm": "f32le", "state": "bplist"}[field]
        (self.root / f"reopen.{suffix}").write_bytes(contents)
        receipt["phases"]["reopen"][field] = identity(contents)
        path.write_text(json.dumps(receipt), encoding="utf-8")

    def test_checks_saved_sources_and_fresh_contexts(self):
        report = verify(self.root, self.probe)
        self.assertEqual(report["placement"]["sourceFrameRange"], [17, 12017])
        self.assertEqual(report["placement"]["targetFrameRange"], [12000, 24000])
        self.assertEqual(len(self.sessions), 3)
        self.assertEqual(self.blocks, ([BLOCK] * (FRAMES // BLOCK) + [FRAMES % BLOCK]) * 2)
        self.assertEqual(self.sessions[-1]["mix"].values, GAIN_VALUES)

    def test_refuses_shift_even_with_updated_capture_hash(self):
        pcm = (self.root / "reopen.f32le").read_bytes()
        self.alter_phase("pcm", struct.pack("<f", 0) + pcm[:-4])
        with self.assertRaisesRegex(ValueError, "absolute frame 12000"):
            verify(self.root, self.probe)

    def test_refuses_different_state_with_the_same_gain(self):
        self.alter_phase("state", plistlib.dumps({**GAIN_VALUES, OTHER: 50}, fmt=plistlib.FMT_BINARY))
        with self.assertRaisesRegex(ValueError, "state differs after reopen"):
            verify(self.root)

    def test_refuses_changed_external_wave_and_probe(self):
        self.probe.write_bytes(b"different probe")
        with self.assertRaisesRegex(ValueError, "probe identity"):
            verify(self.root, self.probe)
        wave = self.root / "external.wav"
        wave.write_bytes(wave.read_bytes()[:-1] + bytes([255]))
        with self.assertRaisesRegex(ValueError, "declared SHA-256"):
            verify(self.root)


if __name__ == "__main__":
    unittest.main()
