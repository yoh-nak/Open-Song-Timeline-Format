# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_compressor_wav import process_compressor_wav


THRESHOLD = -12.041199826559248
INPUT = (16384, -8192, 4096, 2048, -24576, 8192, 0, 0)
EXPECTED = (11585, -5793, 3264, 1632, -14189, 4730, 0, 0)


class CompressorWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "dry.wav"
        self.destination = self.root / "compressed.wav"
        self.script = Path(__file__).with_name("portable_dsp_compressor_wav.py").resolve()

    def write_source(self, values, channels=2, width=2):
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((channels, width, 48000, 0, "NONE", "not compressed"))
            raw = struct.pack(f"<{len(values)}h", *values) if width == 2 else bytes(values)
            audio.writeframes(raw)

    def read_output(self, path, values, channels=2):
        with wave.open(str(path), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (channels, 2, 48000, len(values) // channels))
            pcm = audio.readframes(audio.getnframes() + 1)
        self.assertEqual(struct.unpack(f"<{len(values)}h", pcm), values)

    def process(self, **options):
        return process_compressor_wav(library_path, self.source, self.destination, threshold_db=THRESHOLD,
                                      ratio=2, release_frames=3, **options)

    def test_pcm_matches_reference_across_blocks(self):
        self.write_source(INPUT)
        original = self.source.read_bytes()
        for capacity in (1, 2, 4, 10):
            with self.subTest(capacity=capacity):
                self.destination = self.root / f"compressed-{capacity}.wav"
                result = self.process(block_frames=capacity)
                self.assertEqual(result, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 4,
                                          "outputFrames": 4, "tailFrames": 0, "thresholdDb": THRESHOLD,
                                          "ratio": 2.0, "kneeDb": 0.0, "attackFrames": 0,
                                          "releaseFrames": 3, "makeupDb": 0.0})
                self.read_output(self.destination, EXPECTED)
                self.assertEqual(self.source.read_bytes(), original)

    def test_truncated_input_never_publishes_previous_good_blocks(self):
        self.write_source(INPUT)
        original = self.source.read_bytes()[:-1]
        self.source.write_bytes(original)
        with self.assertRaises(ValueError):
            self.process(block_frames=1)
        self.assertEqual(set(self.root.iterdir()), {self.source})
        self.assertEqual(self.source.read_bytes(), original)

    def test_pcm24_release_preserves_sub_pcm16_samples_across_blocks(self):
        values = (4194304, -2097152, 1048576, 128)
        expected = (2965821, -1482910, 835579, 102)
        pcm = b"".join(value.to_bytes(3, "little", signed=True) for value in values)
        self.write_source(pcm, width=3)
        original = self.source.read_bytes()
        for block_frames in (1, 2, 4):
            with self.subTest(block_frames=block_frames):
                self.destination = self.root / f"compressed-pcm24-{block_frames}.wav"
                result = self.process(block_frames=block_frames)
                self.assertEqual((result["sampleBits"], result["sourceFrames"], result["outputFrames"],
                                  result["tailFrames"]), (24, 2, 2, 0))
                with wave.open(str(self.destination), "rb") as audio:
                    self.assertEqual(audio.getparams()[:4], (2, 3, 48000, 2))
                    self.assertEqual(audio.readframes(2), b"".join(
                        value.to_bytes(3, "little", signed=True) for value in expected
                    ))
        self.assertEqual(self.source.read_bytes(), original)

    @unittest.skipUnless(sys.version_info >= (3, 12), "Python wave needs WAVE_FORMAT_EXTENSIBLE support.")
    def test_pcm24_in_32_writes_packed_compressed_output(self):
        pcm_guid = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 2, 48000, 384000, 8, 32, 22, 24, 3) + pcm_guid
        samples = struct.pack("<4i", 4194304 << 8, -2097152 << 8, 1048576 << 8, 128 << 8)
        chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(samples)) + samples
        self.source.write_bytes(b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks)
        result = self.process(block_frames=1)
        self.assertEqual((result["sampleBits"], result["sourceContainerBits"], result["outputFrames"]), (24, 32, 2))
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (2, 3, 48000, 2))
            self.assertEqual(audio.readframes(2), b"".join(
                value.to_bytes(3, "little", signed=True) for value in (2965821, -1482910, 835579, 102)
            ))

    def test_rejects_wrong_encoding_occupied_target_and_invalid_settings(self):
        self.write_source((128, 255), channels=1, width=1)
        with self.assertRaises(ValueError):
            self.process()
        self.assertFalse(self.destination.exists())
        self.write_source(INPUT)
        self.destination.write_bytes(b"external bytes")
        with self.assertRaises(FileExistsError):
            self.process()
        self.assertEqual(self.destination.read_bytes(), b"external bytes")
        self.destination.unlink()
        with self.assertRaises(ValueError):
            self.process(attack_frames=-1)
        self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_empty_mono_and_pcm16_makeup_saturation(self):
        self.write_source((), channels=1)
        result = self.process()
        self.assertEqual((result["sourceFrames"], result["outputFrames"], result["tailFrames"]), (0, 0, 0))
        self.read_output(self.destination, (), channels=1)
        self.destination.unlink()
        self.write_source((16384, -16384), channels=1)
        process_compressor_wav(library_path, self.source, self.destination, threshold_db=0, ratio=1, makeup_db=12)
        self.read_output(self.destination, (32767, -32768), channels=1)

    def test_cli_descriptor_and_output_agree(self):
        descriptor = json.loads(subprocess.check_output([sys.executable, "-B", self.script, "--describe"], cwd=self.root))
        self.assertEqual(set(self.root.iterdir()), set())
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "internal-detector-compressor"})
        self.assertIn("pcm24", descriptor["audio"]["sampleFormats"])
        self.assertEqual(descriptor["outputSchema"]["properties"]["tailFrames"], {"const": 0})
        self.assertEqual(descriptor["inputSchema"]["properties"]["releaseFrames"]["maximum"], 16777216)
        self.write_source(INPUT)
        args = [sys.executable, "-B", self.script, library_path, self.source, self.destination]
        invalid = subprocess.run([*args, "--threshold-db", "nan", "--ratio", "2"], cwd=self.root, capture_output=True)
        self.assertEqual(invalid.returncode, 1)
        self.assertEqual(invalid.stdout, b"")
        self.assertNotIn(b"Traceback", invalid.stderr)
        self.assertFalse(self.destination.exists())
        output = subprocess.check_output([*args, f"--threshold-db={THRESHOLD}", "--ratio", "2",
                                          "--release-frames", "3", "--block-frames", "1"], cwd=self.root)
        self.assertEqual(set(json.loads(output)), set(descriptor["outputSchema"]["required"]))
        self.read_output(self.destination, EXPECTED)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = Path(sys.argv.pop()).resolve(strict=True)
    unittest.main()
