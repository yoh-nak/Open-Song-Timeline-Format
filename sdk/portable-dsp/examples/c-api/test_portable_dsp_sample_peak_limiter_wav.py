# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_sample_peak_limiter_wav import process_sample_peak_limiter_wav


class SamplePeakLimiterWavTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "dry.wav"
        self.output = self.root / "limited.wav"

    def write_source(self, channels, samples):
        with wave.open(str(self.source), "wb") as stream:
            stream.setparams((channels, 2, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(struct.pack(f"<{len(samples)}h", *samples))

    def read_output(self, path, channels, frames):
        with wave.open(str(path), "rb") as stream:
            self.assertEqual(stream.getparams()[:4], (channels, 2, 48000, frames))
            pcm = stream.readframes(frames + 1)
        return struct.unpack(f"<{frames * channels}h", pcm)

    def test_integer_ceiling_holds_at_fractional_pcm16_boundary(self):
        self.write_source(2, (32767, -32768, 8192, -4096, 32767, -32768))
        original = self.source.read_bytes()
        expected = (29204, -29204, 7554, -3777, 29204, -29204)
        for block in (1, 2, 3, 5):
            with self.subTest(block=block):
                output = self.root / f"limited-{block}.wav"
                result = process_sample_peak_limiter_wav(library, self.source, output, ceiling_db=-1,
                                                         release_frames=3, block_frames=block)
                self.assertEqual(result, {"ceilingDb": -1, "ceilingPcm16": 29204, "releaseFrames": 3,
                                          "sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                          "outputFrames": 3, "tailFrames": 0})
                samples = self.read_output(output, 2, 3)
                self.assertEqual(samples, expected)
                self.assertLessEqual(max(map(abs, samples)) / 32768, 10 ** (-1 / 20))
        self.assertEqual(self.source.read_bytes(), original)

    def test_zero_db_preserves_pcm16_endpoints_and_extreme_ceiling_silences(self):
        original = (-32768, 32767, -1, 1)
        self.write_source(1, original)
        full = process_sample_peak_limiter_wav(library, self.source, self.output, ceiling_db=0)
        self.assertEqual(full["ceilingPcm16"], 32768)
        self.assertEqual(self.read_output(self.output, 1, 4), original)
        quiet = self.root / "quiet.wav"
        limited = process_sample_peak_limiter_wav(library, self.source, quiet, ceiling_db=-120)
        self.assertEqual(limited["ceilingPcm16"], 0)
        self.assertEqual(self.read_output(quiet, 1, 4), (0, 0, 0, 0))

    def test_truncated_input_and_existing_destination_preserve_files(self):
        self.write_source(2, (32767, -32768, 8192, -4096))
        truncated = self.source.read_bytes()[:-1]
        self.source.write_bytes(truncated)
        with self.assertRaises(ValueError):
            process_sample_peak_limiter_wav(library, self.source, self.output, ceiling_db=-1, block_frames=1)
        self.assertEqual(set(self.root.iterdir()), {self.source})
        self.output.write_bytes(b"existing")
        with self.assertRaises(FileExistsError):
            process_sample_peak_limiter_wav(library, self.source, self.output, ceiling_db=-1)
        self.assertEqual(self.output.read_bytes(), b"existing")
        self.assertEqual(self.source.read_bytes(), truncated)

    def test_cli_describes_and_reports_an_empty_wav(self):
        script = Path(__file__).with_name("portable_dsp_sample_peak_limiter_wav.py")
        descriptor = json.loads(subprocess.check_output([sys.executable, "-B", script, "--describe"]))
        self.assertEqual(descriptor["name"], "portable_dsp_wav_sample_peak_limiter")
        self.assertEqual(descriptor["inputSchema"]["properties"]["ceilingDb"]["maximum"], 0)
        self.write_source(1, ())
        arguments = [sys.executable, "-B", script, library, self.source, self.output]
        invalid = subprocess.run([*arguments, "--ceiling-db", "inf"], capture_output=True)
        self.assertEqual(invalid.returncode, 1)
        self.assertEqual(invalid.stdout, b"")
        self.assertFalse(self.output.exists())
        result = json.loads(subprocess.check_output([*arguments, "--ceiling-db=-1"]))
        self.assertEqual(set(result), set(descriptor["outputSchema"]["required"]))
        self.assertEqual((result["outputFrames"], result["tailFrames"]), (0, 0))
        self.assertEqual(self.read_output(self.output, 1, 0), ())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library = Path(sys.argv.pop()).resolve(strict=True)
    unittest.main()
