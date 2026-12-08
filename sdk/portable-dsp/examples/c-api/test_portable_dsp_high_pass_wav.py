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

from portable_dsp_filter_wav import process_pcm16_or_pcm24_wav
from portable_dsp_high_pass_wav import preview_high_pass_wav, process_high_pass_wav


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


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
