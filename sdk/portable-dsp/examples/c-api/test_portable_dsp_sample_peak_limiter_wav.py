# SPDX-License-Identifier: MIT
import json
import math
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

    def write_source(self, channels, samples, *, width=2):
        with wave.open(str(self.source), "wb") as stream:
            stream.setparams((channels, width, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(b"".join(value.to_bytes(width, "little", signed=True) for value in samples))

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

    def test_pcm24_rounded_samples_do_not_exceed_requested_ceiling(self):
        self.write_source(2, (8388607, -8388608, 32, -32), width=3)
        original = self.source.read_bytes()
        ceiling = 20 * math.log10(102.75 / 8388608)
        for block in (1, 2, 4):
            with self.subTest(block=block):
                output = self.root / f"limited-pcm24-{block}.wav"
                result = process_sample_peak_limiter_wav(library, self.source, output, ceiling_db=ceiling,
                                                         block_frames=block)
                self.assertEqual((result["sampleBits"], result["ceilingPcm24"]), (24, 102))
                self.assertNotIn("ceilingPcm16", result)
                with wave.open(str(output), "rb") as stream:
                    self.assertEqual(stream.getparams()[:4], (2, 3, 48000, 2))
                    self.assertEqual(stream.readframes(2), bytes.fromhex("660000 9affff 200000 e0ffff"))
        self.assertEqual(self.source.read_bytes(), original)

    @unittest.skipUnless(sys.version_info >= (3, 12), "Python wave needs WAVE_FORMAT_EXTENSIBLE support.")
    def test_lookahead_compensates_24_in_32_with_a_short_source(self):
        pcm_guid = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 1, 48000, 192000, 4, 32, 22, 24, 4) + pcm_guid
        pcm = struct.pack("<i", 128 << 8)
        chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(pcm)) + pcm
        self.source.write_bytes(b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks)
        result = process_sample_peak_limiter_wav(library, self.source, self.output, ceiling_db=0,
                                                 lookahead_frames=5, max_history_bytes=1024, block_frames=2)
        self.assertEqual((result["sampleBits"], result["sourceContainerBits"], result["ceilingPcm24"]), (24, 32, 8388608))
        self.assertEqual((result["latencyFrames"], result["outputFrames"], result["tailFrames"]), (5, 1, 0))
        with wave.open(str(self.output), "rb") as stream:
            self.assertEqual(stream.getparams()[:4], (1, 3, 48000, 1))
            self.assertEqual(stream.readframes(1), bytes.fromhex("800000"))
        self.assertEqual(self.output.read_bytes()[44:], bytes.fromhex("80000000"))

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
        self.assertEqual(set(result), set(descriptor["outputSchema"]["required"]) | {"ceilingPcm16"})
        self.assertEqual((result["outputFrames"], result["tailFrames"]), (0, 0))
        self.assertEqual(self.read_output(self.output, 1, 0), ())

    def test_compensates_lookahead_without_shifting_or_lengthening_audio(self):
        self.write_source(2, (8192, -4096, 4096, -4096, -32768, 16384))
        before = self.source.read_bytes()
        expected = (4096, -2048, 2048, -2048, -16384, 8192)
        outputs = []
        for width in (1, 2, 3, 5):
            with self.subTest(block_frames=width):
                output = self.root / f"lookahead-{width}.wav"
                result = process_sample_peak_limiter_wav(
                    library, self.source, output, ceiling_db=20 * math.log10(0.5),
                    lookahead_frames=2, max_history_bytes=1024, block_frames=width,
                )
                self.assertEqual((result["latencyFrames"], result["sourceFrames"], result["outputFrames"],
                                  result["tailFrames"]), (2, 3, 3, 0))
                self.assertEqual(self.read_output(output, 2, 3), expected)
                outputs.append(output.read_bytes())
        self.assertTrue(all(output == outputs[0] for output in outputs))
        self.assertEqual(self.source.read_bytes(), before)

    def test_input_shorter_than_lookahead_and_empty_input(self):
        for samples in ((), (1234,), (1234, -2345)):
            with self.subTest(samples=samples):
                self.write_source(1, samples)
                output = self.root / f"short-{len(samples)}.wav"
                result = process_sample_peak_limiter_wav(
                    library, self.source, output, ceiling_db=0, lookahead_frames=5,
                    max_history_bytes=1024, block_frames=2,
                )
                self.assertEqual(result["outputFrames"], len(samples))
                self.assertEqual(result["tailFrames"], 0)
                self.assertEqual(self.read_output(output, 1, len(samples)), samples)

    def test_compensated_cli_schema_and_failed_renders_do_not_publish(self):
        script = Path(__file__).with_name("portable_dsp_sample_peak_limiter_wav.py")
        descriptor = json.loads(subprocess.check_output([sys.executable, "-B", script, "--describe-lookahead"]))
        self.assertEqual(descriptor["name"], "portable_dsp_wav_sample_peak_limiter_lookahead")
        self.assertIn("maxHistoryBytes", descriptor["inputSchema"]["required"])
        self.assertIn("lookaheadFrames", descriptor["inputSchema"]["required"])
        self.write_source(1, (8192, -32768))
        arguments = [sys.executable, "-B", script, library, self.source, self.output, "--ceiling-db=-1",
                     "--lookahead-frames", "2"]
        for additional_args in ([], ["--max-history-bytes", "1"]):
            failed = subprocess.run([*arguments, *additional_args], capture_output=True)
            self.assertEqual(failed.returncode, 1)
            self.assertFalse(self.output.exists())
        ok = [*arguments, "--max-history-bytes", "1024"]
        original = self.source.read_bytes()
        self.source.write_bytes(original[:-1])
        self.assertEqual(subprocess.run(ok, capture_output=True).returncode, 1)
        self.assertFalse(self.output.exists())
        self.source.write_bytes(original)
        result = json.loads(subprocess.check_output(ok))
        self.assertEqual(set(result), set(descriptor["outputSchema"]["required"]) | {"ceilingPcm16"})
        self.assertEqual(result["latencyFrames"], 2)
        self.assertEqual(self.read_output(self.output, 1, 2), (7301, -29204))
        snapshot = self.output.read_bytes()
        self.assertEqual(subprocess.run(ok, capture_output=True).returncode, 1)
        self.assertEqual(self.output.read_bytes(), snapshot)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library = Path(sys.argv.pop()).resolve(strict=True)
    unittest.main()
