"""Check capture verification with synthetic exports, independent of DAW availability."""

from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from ostf_sdk import stage_draft_track_freeze, stage_draft_track_unfreeze

HERE = Path(__file__).resolve().parent
CHECKER = HERE / "check-daw-capture.py"
CHECK = run_path(str(CHECKER))
SIGNAL = run_path(str(HERE / "check-signal.py"))
FIXTURE = HERE.parent / "mixer-sends/two-sends.ostfp"
POLARITY = "fixture-polarity"


def make_capture(root, original, channel, samples, end_tick, device_edit=False):
    limits = SIGNAL["LIMITS"]
    render = SIGNAL["wave_bytes"](samples)
    frozen = stage_draft_track_freeze(
        original, limits, render, channel_id=channel, render_asset_id="fixture-freeze",
        end_tick=end_tick, input_project_sha256=sha256(original).hexdigest(),
    ).output.copy_bytes()
    mixed = SIGNAL["rewrite"](frozen, lambda _, row: row.update(gainDb=SIGNAL["HALF_DB"]), channel)
    restored = stage_draft_track_unfreeze(
        mixed, limits, channel_id=channel, expected_project_sha256=sha256(mixed).hexdigest(),
    ).output.copy_bytes()
    stages = dict(zip(CHECK["STAGES"], (original, frozen, mixed, mixed, restored, mixed), strict=True))
    if device_edit:
        def enable(production, _):
            production["automation"][0]["points"][0]["value"] = True

        edited = SIGNAL["rewrite"](restored, enable, channel)
        stages.update(zip(CHECK["EDIT_STAGES"], (mixed, mixed, edited, mixed, edited), strict=True))
        steps = ("undo", *CHECK["EDIT_STAGES"])
        outcomes = ("baseline", "rejected", "rejected", "saved", "saved", "saved")
        revisions = (0, 0, 0, 1, 2, 3)
        rows = [{"stage": stage, "outcome": outcome, "projectRevision": 10 + revision,
                 "storageRevision": 4 + revision, "projectSha256": sha256(stages[stage]).hexdigest()}
                for stage, outcome, revision in zip(steps, outcomes, revisions, strict=True)]
        (root / "device-edits.json").write_text(json.dumps({"stages": rows}), encoding="utf-8")
    for stage, package in stages.items():
        (root / f"{stage}.ostfp").write_bytes(package)
        gain = 1.0 if stage in ("live", "frozen") else 0.5
        polarity = -1 if stage in ("compound-edit", "compound-redo") else 1
        for kind, scale in zip(CHECK["STEMS"], (polarity, 0.5 * polarity, 0.5 * gain * polarity,
                                                (0.5 + 1.5 * gain) * polarity), strict=True):
            wav = SIGNAL["wave_bytes"]([round(sample * scale) for sample in samples])
            (root / f"{stage}-{kind}.wav").write_bytes(wav)


class CaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = TemporaryDirectory(prefix="ostf-freeze-capture-")
        cls.addClassCleanup(cls.temp.cleanup)
        cls.root = Path(cls.temp.name)
        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), SIGNAL["configure"])
        project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
        cls.samples = SIGNAL["render_chain"](project, [])
        make_capture(cls.root, original, SIGNAL["CHANNEL"], cls.samples, SIGNAL["END"])

    def replace(self, filename, data):
        path = self.root / filename
        self.addCleanup(path.write_bytes, path.read_bytes())
        path.write_bytes(data)

    def run_cli(self, evidence):
        return subprocess.run([sys.executable, CHECKER, self.root, "--channel", SIGNAL["CHANNEL"],
                               "--host-build", "synthetic test fixture", "--evidence", evidence],
                              capture_output=True, text=True, timeout=60)

    def test_complete_capture_writes_evidence(self):
        evidence = self.root / "verified.json"
        result = self.run_cli(evidence)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(evidence.read_bytes())
        self.assertEqual(data["hostBuild"], "synthetic test fixture")
        self.assertEqual(data["captureVersion"], 1)
        self.assertEqual(data["trackKind"], "midi")
        self.assertEqual(len(data["captureSha256"]), 30)
        self.assertEqual(data["captureSha256"]["mixed.ostfp"], data["captureSha256"]["undo.ostfp"])

    def test_stale_save_must_preserve_current_zip(self):
        # Same musical bytes with an extra ZIP comment are still a different save.
        original = (self.root / "mixed.ostfp").read_bytes()
        self.replace("stale.ostfp", original[:-2] + b"\x01\x00!")
        with self.assertRaisesRegex(ValueError, "stale: expected exact bytes"):
            CHECK["verify_capture"](self.root, SIGNAL["CHANNEL"])

    def test_post_fader_tap_cannot_use_the_pre_fader_signal(self):
        self.replace("mixed-post-send.wav", (self.root / "mixed-pre-send.wav").read_bytes())
        evidence = self.root / "failed.json"
        result = self.run_cli(evidence)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("mixed post-send: frame", result.stderr)
        self.assertFalse(evidence.exists())

    def test_frozen_input_cannot_mix_live_and_render(self):
        self.replace("frozen-pre-fader.wav", SIGNAL["wave_bytes"]([sample * 2 for sample in self.samples]))
        with self.assertRaisesRegex(ValueError, "frozen pre-fader input: frame"):
            CHECK["verify_capture"](self.root, SIGNAL["CHANNEL"])


class AudioCaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory(prefix="ostf-audio-freeze-capture-")
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)

        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure_recording, "source")
        project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
        wav = project.resolve_resource("production.json", "productionAsset", "source-audio")
        cls.original_samples = list(CHECK["pcm16"](wav.copy_bytes(), "test recording"))
        cls.samples = [0] * 3750 + cls.original_samples[1500:16500] + [0] * 3750
        make_capture(cls.root, original, "source", cls.samples, 3840)

    def test_audio_capture_matches_the_bound_original_region(self):
        evidence = self.root / "verified.json"
        result = subprocess.run([sys.executable, CHECKER, self.root, "--channel", "source", "--track-kind", "audio",
                                 "--host-build", "synthetic audio fixture", "--evidence", evidence],
                                capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["trackKind"], "audio")
        self.assertEqual(len(proof["captureSha256"]), 30)

    def test_audio_capture_detects_wrong_source_offset(self):
        path = self.root / "live-pre-fader.wav"
        self.addCleanup(path.write_bytes, path.read_bytes())
        wrong = [0] * 3750 + self.original_samples[:15000] + [0] * 3750
        path.write_bytes(SIGNAL["wave_bytes"](wrong))
        with self.assertRaisesRegex(ValueError, "live original region: frame"):
            CHECK["verify_capture"](self.root, "source", "audio")

    def test_audio_unfreeze_detects_a_changed_region(self):
        path = self.root / "unfrozen.ostfp"
        prior = path.read_bytes()
        self.addCleanup(path.write_bytes, prior)
        changed = SIGNAL["rewrite"](prior, lambda production, _: production["audioRegions"][0].update(
            sourceStartFrame=1501,
        ), "source")
        path.write_bytes(changed)
        with self.assertRaisesRegex(ValueError, "unfrozen: unexpected Production change"):
            CHECK["verify_capture"](self.root, "source", "audio")


def configure_recording(production, channel):
    post = channel["sends"][0]
    post.update(enabled=True, gainDb=SIGNAL["HALF_DB"])
    channel["sends"].append({**post, "id": "recording-pre", "preFader": True})
    production["audioRegions"][0].update(
        startTick=640, durationTicks=2560, sourceStartFrame=1500, sourceFrameCount=15000,
    )


def add_polarity(production, channel):
    channel["deviceIds"].append(POLARITY)
    production["devices"].append({
        "id": POLARITY, "role": "effect", "enabled": False, "bypass": False,
        "plugin": {"format": "builtin", "pluginId": POLARITY, "name": "Fixture polarity"},
    })
    production["automation"] = [
        {"id": "polarity-enabled", "target": {"kind": "deviceControl", "deviceId": POLARITY, "parameter": "enabled"},
         "valueType": "boolean", "interpolation": "step", "points": [{"atTick": 0, "value": False}]}
    ]


class DeviceEditCaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory(prefix="ostf-device-edit-capture-")
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure_recording, "source")
        original = SIGNAL["rewrite"](original, add_polarity, "source")
        project = SIGNAL["_open_draft_track_freeze_archive"](original, SIGNAL["LIMITS"])
        wav = project.resolve_resource("production.json", "productionAsset", "source-audio")
        samples = [0] * 3750 + list(CHECK["pcm16"](wav.copy_bytes(), "source"))[1500:16500] + [0] * 3750
        make_capture(cls.root, original, "source", samples, 3840, device_edit=True)

    def replace(self, name, content):
        path = self.root / name
        self.addCleanup(path.write_bytes, path.read_bytes())
        path.write_bytes(content)

    def test_extended_audio_capture_writes_v2_evidence(self):
        evidence = self.root / "verified-edit.json"
        result = subprocess.run([sys.executable, CHECKER, self.root, "--channel", "source", "--track-kind", "audio",
                                 "--device-edit", POLARITY, "--host-build", "synthetic audio fixture",
                                 "--evidence", evidence], capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(evidence.read_bytes())
        self.assertEqual(proof["captureVersion"], 2)
        self.assertEqual(proof["deviceId"], POLARITY)
        self.assertEqual(len(proof["captureSha256"]), 56)

    def test_extended_midi_capture(self):
        def configure(production, channel):
            SIGNAL["configure"](production, channel)
            production["devices"].pop()
            channel["deviceIds"].pop()
            add_polarity(production, channel)

        def instrument_only(production, channel):
            production["devices"].pop()
            channel["deviceIds"].pop()
            production.pop("automation")

        with TemporaryDirectory(prefix="ostf-midi-edit-capture-") as folder:
            root = Path(folder)
            original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure)
            # Use the synthetic instrument alone to compute the disabled-insert baseline.
            signal_input = SIGNAL["rewrite"](original, instrument_only)
            instrument = SIGNAL["_open_draft_track_freeze_archive"](signal_input, SIGNAL["LIMITS"])
            samples = SIGNAL["render_chain"](instrument, [])
            make_capture(root, original, SIGNAL["CHANNEL"], samples, SIGNAL["END"], device_edit=True)
            self.assertEqual(len(CHECK["verify_capture"](root, SIGNAL["CHANNEL"], "midi", POLARITY)), 56)

    def test_rejected_edit_cannot_advance_revision(self):
        trace = json.loads((self.root / "device-edits.json").read_bytes())
        trace["stages"][1]["projectRevision"] += 1
        self.replace("device-edits.json", json.dumps(trace).encode())
        with self.assertRaisesRegex(ValueError, "unexpected revision change at edit-denied"):
            CHECK["verify_capture"](self.root, "source", "audio", POLARITY)

    def test_compound_edit_requires_the_changed_pre_fader_signal(self):
        self.replace("compound-edit-pre-fader.wav", (self.root / "unfrozen-pre-fader.wav").read_bytes())
        with self.assertRaisesRegex(ValueError, "compound-edit pre-fader input: frame"):
            CHECK["verify_capture"](self.root, "source", "audio", POLARITY)

    def test_compound_undo_preserves_the_exact_frozen_zip(self):
        changed = (self.root / "compound-undo.ostfp").read_bytes()
        self.replace("compound-undo.ostfp", changed[:-2] + b"\x01\x00!")
        with self.assertRaisesRegex(ValueError, "compound-undo: expected exact bytes"):
            CHECK["verify_capture"](self.root, "source", "audio", POLARITY)


if __name__ == "__main__":
    unittest.main()
