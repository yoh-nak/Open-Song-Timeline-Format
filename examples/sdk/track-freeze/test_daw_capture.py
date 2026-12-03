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


def make_capture(root, original, channel, samples, end_tick):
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
    for index, (stage, package) in enumerate(zip(
        CHECK["STAGES"], (original, frozen, mixed, mixed, restored, mixed), strict=True,
    )):
        (root / f"{stage}.ostfp").write_bytes(package)
        gain = 1.0 if index < 2 else 0.5
        for kind, scale in zip(CHECK["STEMS"], (1, 0.5, 0.5 * gain, 0.5 + 1.5 * gain), strict=True):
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

        def configure(production, channel):
            post = channel["sends"][0]
            post.update(enabled=True, gainDb=SIGNAL["HALF_DB"])
            channel["sends"].append({**post, "id": "recording-pre", "preFader": True})
            production["audioRegions"][0].update(
                startTick=640, durationTicks=2560, sourceStartFrame=1500, sourceFrameCount=15000,
            )

        original = SIGNAL["rewrite"](FIXTURE.read_bytes(), configure, "source")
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


if __name__ == "__main__":
    unittest.main()
