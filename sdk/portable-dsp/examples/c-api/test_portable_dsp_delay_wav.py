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

from pcm16_wav import write_pcm16_block
from portable_dsp_delay_wav import process_delay_wav


class DelayWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "in.wav"
        self.destination = self.root / "out.wav"

    def write_source(self, samples, *, channels=2, width=2, rate=48000):
        with wave.open(str(self.source), "wb") as output:
            output.setparams((channels, width, rate, 0, "NONE", "not compressed"))
            output.writeframes(struct.pack(f"={len(samples)}h", *samples))

    def run_delay(self, **options):
        return process_delay_wav(library_path, self.source, self.destination, delay_frames=2, **options)

    def read_output(self, *, channels, frames, rate=48000):
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (channels, 2, rate, frames))
            return struct.unpack(f"={frames * channels}h", audio.readframes(frames))

    def test_exact_samples_with_and_without_tail(self):
        samples = (-32768, 32767, 16384, -1200, 1, -1)
        self.write_source(samples)
        original = self.source.read_bytes()
        for include_tail, block_frames, expected in (
            (False, 2, (0, 0, 0, 0, -32768, 32767)),
            (True, 1, (0, 0, 0, 0, *samples)),
            (True, 3, (0, 0, 0, 0, *samples)),
        ):
            with self.subTest(tail=include_tail, block=block_frames):
                self.destination = self.root / f"result-{include_tail}-{block_frames}.wav"
                report = self.run_delay(block_frames=block_frames, include_tail=include_tail)
                self.assertEqual(report, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                          "outputFrames": len(expected) // 2, "delayFrames": 2,
                                          "tailFrames": 2 if include_tail else 0})
                self.assertEqual(self.read_output(channels=2, frames=len(expected) // 2), expected)
                self.assertEqual(self.source.read_bytes(), original)

    def test_short_mono_source_and_empty_input(self):
        self.write_source((8192,), channels=1, rate=44100)
        self.run_delay(block_frames=1, include_tail=True)
        self.assertEqual(self.read_output(channels=1, frames=3, rate=44100), (0, 0, 8192))
        self.destination = self.root / "empty.wav"
        self.write_source((), channels=1)
        self.assertEqual(self.run_delay(include_tail=True)["outputFrames"], 0)
        self.assertEqual(self.read_output(channels=1, frames=0), ())

    def test_packed_pcm24_preserves_samples_and_pads_odd_output(self):
        original = bytes.fromhex("010000 000080 ffff7f")
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((1, 3, 48000, 3, "NONE", "not compressed"))
            audio.writeframes(original + b"\x00")
        # The final byte aligns the RIFF data chunk and is outside its size.
        container = self.source.read_bytes()
        self.source.write_bytes(container[:40] + struct.pack("<I", len(original)) + container[44:])
        for include_tail, block_frames, expected in (
            (False, 2, bytes(6) + original[:3]),
            (True, 1, bytes(6) + original),
            (True, 3, bytes(6) + original),
        ):
            self.destination = self.root / f"pcm24-{include_tail}-{block_frames}.wav"
            result = self.run_delay(block_frames=block_frames, include_tail=include_tail)
            self.assertEqual(result["sampleBits"], 24)
            self.assertEqual(result["outputFrames"], len(expected) // 3)
            self.assertEqual(result["tailFrames"], 2 if include_tail else 0)
            with wave.open(str(self.destination), "rb") as audio:
                self.assertEqual(audio.getparams()[:4], (1, 3, 48000, len(expected) // 3))
                self.assertEqual(audio.readframes(len(expected) // 3), expected)
            self.assertEqual(self.destination.read_bytes()[44:], expected + b"\x00")

    def test_rejects_truncated_and_unsupported_input(self):
        self.write_source((1, -1, 2, -2))
        self.source.write_bytes(self.source.read_bytes()[:-2])
        with self.assertRaisesRegex(ValueError, "declared frame count"):
            self.run_delay(block_frames=1)
        self.assertFalse(self.destination.exists())
        self.write_source((1, -1), width=1)
        with self.assertRaisesRegex(ValueError, "PCM16"):
            self.run_delay()
        self.assertFalse(self.destination.exists())

    def test_keeps_destination_even_if_created_during_render(self):
        self.write_source((1, -1))
        self.destination.write_bytes(b"existing")
        with self.assertRaises(FileExistsError):
            self.run_delay()
        self.assertEqual(self.destination.read_bytes(), b"existing")
        self.destination = self.root / "late.wav"

        def write_with_writer(*args):
            write_pcm16_block(*args)
            self.destination.write_bytes(b"other writer")

        with patch("pcm16_wav.write_pcm16_block", side_effect=write_with_writer):
            with self.assertRaises(FileExistsError):
                self.run_delay()
        self.assertEqual(self.destination.read_bytes(), b"other writer")
        self.assertEqual(set(self.root.iterdir()), {self.source, self.root / "out.wav", self.destination})

    def test_cli_discovers_contract_without_opening_files(self):
        command = [sys.executable, Path(__file__).with_name("portable_dsp_delay_wav.py")]
        descriptor = json.loads(subprocess.check_output([*command, "--describe"], cwd=self.root))
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertEqual(descriptor["descriptorVersion"], 1)
        self.assertEqual(descriptor["name"], "portable_dsp_wav_delay")
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "fixed-delay"})
        self.assertEqual(descriptor["audio"]["channels"], [1, 2])
        self.assertIn("pcm24", descriptor["audio"]["sampleFormats"])
        self.assertEqual(descriptor["outputSchema"]["properties"]["sampleBits"], {"const": 24})
        schema = descriptor["inputSchema"]
        self.assertEqual(set(schema["required"]), {"source", "destination", "delayFrames"})
        self.assertEqual(schema["properties"]["delayFrames"]["minimum"], 1)
        self.assertEqual(schema["properties"]["blockFrames"]["default"], 4096)
        self.assertIs(schema["properties"]["includeTail"]["default"], False)

        self.write_source((8192,), channels=1)
        call = [*command, library_path, self.source, self.destination, "--delay-frames", "1"]
        mixed = subprocess.run([*call, "--describe"], capture_output=True)
        self.assertNotEqual(mixed.returncode, 0)
        self.assertFalse(mixed.stdout)
        self.assertFalse(self.destination.exists())
        result = json.loads(subprocess.check_output(call))
        self.assertEqual(set(result), set(descriptor["outputSchema"]["required"]))
        self.assertEqual(result, {"sampleRateHz": 48000, "channels": 1, "sourceFrames": 1,
                                  "outputFrames": 1, "delayFrames": 1, "tailFrames": 0})
        self.assertEqual(self.read_output(channels=1, frames=1), (0,))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
