# SPDX-License-Identifier: MIT
import math
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_low_pass_wav import process_low_pass_wav


class LowPassWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "input.wav"
        self.destination = self.root / "output.wav"

    def write_source(self, samples):
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack(f"={len(samples)}h", *samples))

    def test_block_size_does_not_change_filtered_pcm(self):
        self.write_source((32767, 0, 0, 0, -32768, 0))
        original = self.source.read_bytes()
        expected = (23987, 0, 6427, 0, -22266, 0)
        for width in (1, 2, 3):
            with self.subTest(block_frames=width):
                destination = self.root / f"filtered-{width}.wav"
                result = process_low_pass_wav(library_path, self.source, destination,
                                              cutoff_hz=12000, block_frames=width)
                self.assertEqual(result, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                          "outputFrames": 3, "tailFrames": 0, "cutoffHz": 12000})
                with wave.open(str(destination), "rb") as audio:
                    self.assertEqual(audio.getparams()[:4], (2, 2, 48000, 3))
                    self.assertEqual(struct.unpack("=6h", audio.readframes(3)), expected)
                self.assertEqual(self.source.read_bytes(), original)

    def test_invalid_cutoff_does_not_create_a_file(self):
        self.write_source((1, -1))
        with self.assertRaisesRegex(ValueError, "low-pass configuration"):
            process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=24000)
        self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_rejects_partial_frame_after_complete_frames(self):
        self.write_source((32767, 0))
        original = self.source.read_bytes()
        for trailing in (b"", b"\x01", b"\x01\x00"):
            with self.subTest(available_trailing_bytes=len(trailing)):
                payload = original + trailing
                trailing_count = max(1, len(trailing))
                padding = trailing_count % 2
                malformed = bytearray(payload + b"\x00" * (padding if trailing else 0))
                struct.pack_into("<I", malformed, 4, len(original) + trailing_count + padding - 8)
                struct.pack_into("<I", malformed, 40, len(original) - 44 + trailing_count)
                self.source.write_bytes(malformed)
                with self.assertRaisesRegex(ValueError, "partial PCM16 frame"):
                    process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000, block_frames=1)
                self.assertEqual(set(self.root.iterdir()), {self.source})
                self.assertEqual(self.source.read_bytes(), malformed)

    def test_rejects_inconsistent_pcm_format_fields(self):
        self.write_source((32767, 0))
        original = self.source.read_bytes()
        for name, offset, encoding, value in (
            ("container bits", 34, "<H", 12),
            ("frame alignment", 32, "<H", 2),
            ("byte rate", 28, "<I", 96000),
        ):
            with self.subTest(field=name):
                malformed = bytearray(original)
                struct.pack_into(encoding, malformed, offset, value)
                self.source.write_bytes(malformed)
                with self.assertRaisesRegex(ValueError, "PCM WAV format"):
                    process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
                self.assertEqual(set(self.root.iterdir()), {self.source})

    @unittest.skipUnless(sys.version_info >= (3, 12), "wave requires Python 3.12 for extensible PCM")
    def test_extensible_pcm16_requires_all_container_bits_to_be_valid(self):
        self.write_source((32767, 0))
        original = self.source.read_bytes()
        fmt = bytearray(original[20:36])
        struct.pack_into("<H", fmt, 0, 0xFFFE)
        for valid_bits in (12, 16):
            with self.subTest(valid_bits=valid_bits):
                extension = struct.pack("<HHI", 22, valid_bits, 3) + bytes.fromhex("0100000000001000800000aa00389b71")
                chunks = b"WAVEfmt " + struct.pack("<I", len(fmt) + len(extension)) + fmt + extension + original[36:]
                self.source.write_bytes(b"RIFF" + struct.pack("<I", len(chunks)) + chunks)
                if valid_bits == 12:
                    with self.assertRaisesRegex(ValueError, "valid bits"):
                        process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
                    self.assertEqual(set(self.root.iterdir()), {self.source})
                else:
                    report = process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
                    self.assertEqual(report["sourceFrames"], 1)
                    with wave.open(str(self.destination), "rb") as audio:
                        self.assertEqual(struct.unpack("=2h", audio.readframes(1)), (23987, 0))

    def test_half_sample_rounds_away_from_zero(self):
        self.write_source((1, -1))
        cutoff_for_half_gain_on_first_frame = 48000 * math.acos(0.75) / (2 * math.pi)
        process_low_pass_wav(library_path, self.source, self.destination,
                             cutoff_hz=cutoff_for_half_gain_on_first_frame)
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(struct.unpack("=2h", audio.readframes(1)), (1, -1))

    def test_empty_and_existing_outputs(self):
        self.write_source(())
        report = process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
        self.assertEqual(report["outputFrames"], 0)
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.readframes(1), b"")
        saved = self.destination.read_bytes()
        with self.assertRaises(FileExistsError):
            process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
        self.assertEqual(self.destination.read_bytes(), saved)

    def test_cli_descriptor_without_a_wav_or_library(self):
        command = [sys.executable, Path(__file__).with_name("portable_dsp_low_pass_wav.py"), "--describe"]
        descriptor = json.loads(subprocess.check_output(command, cwd=self.root))
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertEqual(descriptor["name"], "portable_dsp_wav_low_pass")
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "one-pole-low-pass"})
        self.assertEqual(descriptor["inputSchema"]["properties"]["cutoffHz"]["exclusiveMinimum"], 0)
        self.assertEqual(descriptor["outputSchema"]["properties"]["tailFrames"]["const"], 0)
        output_by_input = {"pcm-s16le": "pcm-s16le", "pcm-s24le": "pcm-s24le"}
        if sys.version_info >= (3, 12):
            self.assertEqual(descriptor["audio"]["extensibleValidBitsByContainerBits"], {
                "16": [16], "24": [24], "32": [24],
            })
            output_by_input["pcm-s24-in-s32le"] = "pcm-s24le"
        else:
            self.assertNotIn("extensibleValidBitsByContainerBits", descriptor["audio"])
        self.assertEqual(descriptor["outputAudio"]["encodingByInputEncoding"], output_by_input)
        self.assertEqual(descriptor["outputAudio"]["waveFormatTag"], 1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
