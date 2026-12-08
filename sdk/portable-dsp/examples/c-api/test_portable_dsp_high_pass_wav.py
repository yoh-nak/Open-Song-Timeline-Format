# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import wave

from pcm16_wav import PcmClippingError, quantize_pcm_samples
from portable_dsp_filter_wav import process_pcm16_or_pcm24_wav
from portable_dsp_high_pass_wav import preview_high_pass_wav, process_high_pass_wav
from verify_fixed_filter_preview import verify_fixed_filter_preview


class HighPassWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "input.wav"
        self.cli = [sys.executable, str(Path(__file__).with_name("portable_dsp_high_pass_wav.py"))]
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack("<6h", 8192, -8192, 8192, -8192, 0, 0))

    def test_native_cli_and_python_output_across_blocks(self):
        original = self.source.read_bytes()
        expected = (4096, -4096, 0, 0, -4096, 4096)
        outputs = []
        for block_frames in (1, 2, 3):
            destination = self.root / f"high-pass-{block_frames}.wav"
            if block_frames == 1:
                report = json.loads(subprocess.check_output(
                    [*self.cli, library_path, self.source, destination, "--cutoff-hz", "12000", "--block-frames", "1"]))
            else:
                report = process_high_pass_wav(library_path, self.source, destination,
                                               cutoff_hz=12000, block_frames=block_frames)
            self.assertEqual(report, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                      "outputFrames": 3, "tailFrames": 0, "cutoffHz": 12000})
            with wave.open(str(destination), "rb") as audio:
                self.assertEqual(audio.getparams()[:4], (2, 2, 48000, 3))
                self.assertEqual(struct.unpack("<6h", audio.readframes(3)), expected)
            outputs.append(destination.read_bytes())
        self.assertEqual(outputs, [outputs[0]] * 3)
        self.assertEqual(self.source.read_bytes(), original)

    def test_invalid_cutoff_and_existing_output(self):
        destination = self.root / "output.wav"
        with self.assertRaisesRegex(ValueError, "below Nyquist"):
            process_high_pass_wav(library_path, self.source, destination, cutoff_hz=24000)
        self.assertEqual(list(self.root.iterdir()), [self.source])
        destination.write_bytes(b"existing output")
        with self.assertRaises(FileExistsError):
            process_high_pass_wav(library_path, self.source, destination, cutoff_hz=20)
        self.assertEqual(destination.read_bytes(), b"existing output")

    def test_selected_frames_keep_filter_history_and_match_full_render(self):
        full = self.root / "full.wav"
        process_high_pass_wav(library_path, self.source, full, cutoff_hz=12000, block_frames=3)
        excerpt = self.root / "excerpt.wav"
        report = json.loads(subprocess.check_output([
            *self.cli, library_path, self.source, excerpt, "--cutoff-hz", "12000",
            "--start-frame", "1", "--frame-count", "1", "--block-frames", "2",
        ]))
        self.assertEqual((report["startFrame"], report["frameCount"], report["outputFrames"]), (1, 1, 1))
        with wave.open(str(full), "rb") as complete, wave.open(str(excerpt), "rb") as selected:
            complete.setpos(1)
            self.assertEqual(selected.readframes(1), complete.readframes(1))
            self.assertEqual(selected.getnframes(), 1)
            self.assertEqual(selected.tell(), 1)
        invalid = self.root / "invalid.wav"
        with self.assertRaises(ValueError):
            process_high_pass_wav(library_path, self.source, invalid, cutoff_hz=12000, start_frame=4)
        self.assertFalse(invalid.exists())

    def test_descriptor_requires_no_shared_library(self):
        descriptor = json.loads(subprocess.check_output([*self.cli, "--describe"], cwd=self.root))
        self.assertEqual(descriptor["name"], "portable_dsp_wav_high_pass")
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "first-order-high-pass"})
        self.assertIn("cutoffHz", descriptor["inputSchema"]["required"])
        self.assertEqual(descriptor["outputSchema"]["properties"]["tailFrames"], {"const": 0})

    def test_checked_output_refuses_changed_source_and_source_changed_while_rendering(self):
        identities = preview_high_pass_wav(library_path, self.source, cutoff_hz=12000,
                                           include_input_identities=True)["inputIdentities"]
        original = self.source.read_bytes()
        changed = original[:-1] + bytes([original[-1] ^ 1])
        destination = self.root / "bound.wav"
        self.source.write_bytes(changed)
        with self.assertRaisesRegex(ValueError, "does not match the preview"):
            process_high_pass_wav(library_path, self.source, destination, cutoff_hz=12000,
                                  expected_input_identities=identities)
        self.source.write_bytes(original)

        def change_before_publication(source, output, *, inspect_staged, **settings):
            def inspect(path):
                source.write_bytes(changed)
                inspect_staged(path)

            return process_pcm16_or_pcm24_wav(source, output, inspect_staged=inspect, **settings)

        with patch("portable_dsp_filter_wav.process_pcm16_or_pcm24_wav", side_effect=change_before_publication):
            with self.assertRaisesRegex(RuntimeError, "changed during the fixed filter render"):
                process_high_pass_wav(library_path, self.source, destination, cutoff_hz=12000,
                                      expected_input_identities=identities)
        self.assertFalse(destination.exists())

    def test_clipping_guard_checks_output_range_and_keeps_default_saturation(self):
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack("<132h", *([-32768, 0] * 64 + [32767, 0] * 2)))
        original = self.source.read_bytes()
        preview = preview_high_pass_wav(library_path, self.source, cutoff_hz=100, include_clipping=True,
                                         include_input_identities=True, start_frame=64, frame_count=2)
        self.assertEqual(preview["clippedSamples"], [2, 0])
        options = {"cutoff_hz": 100, "start_frame": 64, "frame_count": 2,
                   "expected_input_identities": preview["inputIdentities"]}
        refused = self.root / "refused.wav"
        with self.assertRaisesRegex(PcmClippingError, "exceed the PCM sample range"):
            process_high_pass_wav(library_path, self.source, refused, reject_clipping=True, **options)
        self.assertFalse(refused.exists())
        failure = subprocess.run([*self.cli, library_path, self.source, refused, "--cutoff-hz", "100",
                                  "--reject-clipping"], capture_output=True, timeout=20)
        self.assertEqual(failure.returncode, 1)
        self.assertIn(b"exceed the PCM sample range", failure.stderr)
        self.assertFalse(refused.exists())
        default = self.root / "default.wav"
        report = process_high_pass_wav(library_path, self.source, default, **options)
        self.assertNotIn("clippedSamples", report)
        with wave.open(str(default), "rb") as audio:
            self.assertEqual(struct.unpack("<4h", audio.readframes(2)), (32767, 0, 32767, 0))
        counted = self.root / "counted.wav"
        receipt = json.loads(subprocess.check_output([*self.cli, library_path, self.source, counted, "--cutoff-hz", "100",
                                                       "--start-frame", "64", "--frame-count", "2", "--include-clipping"]))
        self.assertEqual(receipt["clippedSamples"], preview["clippedSamples"])
        self.assertEqual(counted.read_bytes(), default.read_bytes())
        safe = self.root / "safe.wav"
        report = process_high_pass_wav(library_path, self.source, safe, cutoff_hz=100, start_frame=1,
                                       frame_count=63, reject_clipping=True, include_clipping=True)
        self.assertEqual(report["outputFrames"], 63)
        self.assertEqual(report["clippedSamples"], [0, 0])
        self.assertEqual(self.source.read_bytes(), original)

    def test_sample_limits_count_only_when_rounding_crosses_the_pcm_boundary(self):
        for scale in (32768, 8388608):
            with self.subTest(scale=scale):
                bounds = [(scale - 1) / scale, -1.0]
                half_steps = [(scale - 0.5) / scale, (-scale - 0.5) / scale]
                counts = [0, 0]
                result = list(quantize_pcm_samples(bounds + half_steps, scale, scale, clipped_counts=counts))
                self.assertEqual(result, [scale - 1, -scale] * 2)
                self.assertEqual(counts, [1, 1])
                for sample in half_steps:
                    with self.assertRaises(PcmClippingError):
                        list(quantize_pcm_samples([sample], scale, scale, reject_clipping=True))

    def test_saved_preview_recomputes_levels_and_replays_exact_wav(self):
        preview = preview_high_pass_wav(library_path, self.source, cutoff_hz=12000, frames_per_window=2,
                                        include_input_identities=True, block_frames=2)
        output = self.root / "verified.wav"
        process_high_pass_wav(library_path, self.source, output, cutoff_hz=12000,
                              expected_input_identities=preview["inputIdentities"], block_frames=1)
        saved = self.root / "preview.json"
        saved.write_text(json.dumps(preview), encoding="utf-8")
        checker = Path(__file__).with_name("verify_fixed_filter_preview.py")
        report = json.loads(subprocess.check_output([sys.executable, checker, self.source, output, saved]))
        self.assertFalse(report["replayed"])
        self.assertEqual(report["verifiedWindows"], 2)
        replayed = verify_fixed_filter_preview(self.source, output, preview, replay_library=library_path)
        self.assertEqual(replayed, report | {"replayed": True})
        with self.assertRaisesRegex(ValueError, "number of preview windows"):
            verify_fixed_filter_preview(self.source, output, preview | {"windows": preview["windows"][:1]})
        with self.assertRaisesRegex(ValueError, "after measurements differ"):
            verify_fixed_filter_preview(self.source, output, preview | {"afterPeakLinear": [0, 0]})
        # Polarity reversal preserves peak and RMS, but produces different PCM.
        with wave.open(str(output), "rb") as rendered:
            samples = struct.unpack("<6h", rendered.readframes(3))
        with wave.open(str(output), "wb") as rendered:
            rendered.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            rendered.writeframes(struct.pack("<6h", *(-value for value in samples)))
        verify_fixed_filter_preview(self.source, output, preview)
        with self.assertRaisesRegex(ValueError, "did not reproduce the exact output WAV"):
            verify_fixed_filter_preview(self.source, output, preview, replay_library=library_path)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
