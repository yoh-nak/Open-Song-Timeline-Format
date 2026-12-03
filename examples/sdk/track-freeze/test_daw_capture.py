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


class CaptureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = TemporaryDirectory(prefix="ostf-freeze-capture-")
        cls.addClassCleanup(cls.temp.cleanup)
        cls.root = Path(cls.temp.name)
        limits = SIGNAL["LIMITS"]
        channel = SIGNAL["CHANNEL"]
        original = SIGNAL["rewrite"]((HERE.parent / "mixer-sends/two-sends.ostfp").read_bytes(), SIGNAL["configure"])
        project = SIGNAL["_open_draft_track_freeze_archive"](original, limits)
        cls.samples = SIGNAL["render_chain"](project, [])
        render = SIGNAL["wave_bytes"](cls.samples)
        frozen = stage_draft_track_freeze(
            original, limits, render, channel_id=channel, render_asset_id=SIGNAL["RENDER"],
            end_tick=SIGNAL["END"], input_project_sha256=sha256(original).hexdigest(),
        ).output.copy_bytes()
        mixed = SIGNAL["rewrite"](frozen, lambda _, channel: channel.update(gainDb=SIGNAL["HALF_DB"]))
        restored = stage_draft_track_unfreeze(
            mixed, limits, channel_id=channel, expected_project_sha256=sha256(mixed).hexdigest(),
        ).output.copy_bytes()
        for index, (stage, package) in enumerate(zip(
            CHECK["STAGES"], (original, frozen, mixed, mixed, restored, mixed), strict=True,
        )):
            (cls.root / f"{stage}.ostfp").write_bytes(package)
            gain = 1.0 if index < 2 else 0.5
            for kind, scale in zip(CHECK["STEMS"], (1, 0.5, 0.5 * gain, 0.5 + 1.5 * gain), strict=True):
                wav = SIGNAL["wave_bytes"]([round(sample * scale) for sample in cls.samples])
                (cls.root / f"{stage}-{kind}.wav").write_bytes(wav)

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


if __name__ == "__main__":
    unittest.main()
