# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_fir_wav import process_fir_wav


class FirWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "input.wav"
        self.destination = self.root / "output.wav"
        self.kernel = (0.5, 0.25, -0.125)

    def write_source(self, values, channels):
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((channels, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack(f"<{len(values)}h", *values))

    def assert_output(self, path, expected, channels):
        with wave.open(str(path), "rb") as audio:
            frames = len(expected) // channels
            self.assertEqual(audio.getparams()[:4], (channels, 2, 48000, frames))
            self.assertEqual(audio.readframes(frames + 1), struct.pack(f"<{len(expected)}h", *expected))

    def test_stereo_tail_and_exact_pcm_across_block_sizes(self):
        self.write_source((16384, 0, 0, -16384), 2)
        original = self.source.read_bytes()
        reference = (8192, 0, 4096, -8192, -2048, -4096, 0, 2048)
        for block_frames in (1, 2, 4):
            with self.subTest(block_frames=block_frames):
                destination = self.root / f"response-{block_frames}.wav"
                result = process_fir_wav(library_path, self.source, destination, coefficients=self.kernel,
                                         include_tail=True, block_frames=block_frames)
                self.assertEqual(result, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 2,
                                          "outputFrames": 4, "tailFrames": 2, "coefficientCount": 3})
                self.assert_output(destination, reference, 2)
                self.assertEqual(self.source.read_bytes(), original)
        short = process_fir_wav(library_path, self.source, self.destination, coefficients=self.kernel)
        self.assertEqual(short["tailFrames"], 0)
        self.assert_output(self.destination, reference[:4], 2)

    def test_failed_block_removes_staged_output_and_invalid_coefficients_are_rejected(self):
        self.write_source((16384, 0), 1)
        original = self.source.read_bytes()
        with self.assertRaises(ArithmeticError):
            process_fir_wav(library_path, self.source, self.destination, coefficients=(1, 1e39), block_frames=1)
        for kernel in ((), [True], ["1"], [float("inf")], [float("nan")], [1 << 4096]):
            with self.subTest(kernel=kernel), self.assertRaises(ValueError):
                process_fir_wav(library_path, self.source, self.destination, coefficients=kernel)
        self.assertEqual(set(self.root.iterdir()), {self.source})
        self.assertEqual(self.source.read_bytes(), original)

    def test_pcm24_impulse_and_odd_tail_keep_sub_pcm16_samples(self):
        sample = (12).to_bytes(3, "little", signed=True)
        self.source.write_bytes(
            struct.pack("<4sI4s4sIHHIIHH4sI", b"RIFF", 40, b"WAVE", b"fmt ", 16,
                        1, 1, 48000, 144000, 3, 24, b"data", len(sample)) + sample + b"\x00"
        )
        original = self.source.read_bytes()
        expected = b"".join(value.to_bytes(3, "little", signed=True) for value in (6, 3, -2))
        for block_frames in (1, 2, 4):
            with self.subTest(block_frames=block_frames):
                destination = self.root / f"pcm24-{block_frames}.wav"
                result = process_fir_wav(library_path, self.source, destination, coefficients=self.kernel,
                                         include_tail=True, block_frames=block_frames)
                self.assertEqual(result, {"sampleRateHz": 48000, "channels": 1, "sourceFrames": 1,
                                          "outputFrames": 3, "tailFrames": 2, "coefficientCount": 3,
                                          "sampleBits": 24})
                with wave.open(str(destination), "rb") as audio:
                    self.assertEqual(audio.getparams()[:4], (1, 3, 48000, 3))
                    self.assertEqual(audio.readframes(3), expected)
                self.assertEqual(destination.read_bytes()[44:], expected + b"\x00")
        self.assertEqual(self.source.read_bytes(), original)

    @unittest.skipUnless(sys.version_info >= (3, 12), "Python wave needs WAVE_FORMAT_EXTENSIBLE support.")
    def test_pcm24_in_32_yields_packed_impulse_response(self):
        pcm_guid = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 1, 48000, 192000, 4, 32, 22, 24, 4) + pcm_guid
        samples = struct.pack("<i", 12 << 8)
        chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(samples)) + samples
        self.source.write_bytes(b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks)
        result = process_fir_wav(library_path, self.source, self.destination, coefficients=self.kernel,
                                 include_tail=True, block_frames=1)
        self.assertEqual((result["sampleBits"], result["sourceContainerBits"], result["tailFrames"]), (24, 32, 2))
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (1, 3, 48000, 3))
            self.assertEqual(audio.readframes(3), bytes.fromhex("060000 030000 feffff"))

    def test_empty_input_and_existing_destination(self):
        self.write_source((), 1)
        result = process_fir_wav(library_path, self.source, self.destination, coefficients=self.kernel, include_tail=True)
        self.assertEqual((result["sourceFrames"], result["outputFrames"], result["tailFrames"]), (0, 0, 0))
        self.assert_output(self.destination, (), 1)
        saved = self.destination.read_bytes()
        with self.assertRaises(FileExistsError):
            process_fir_wav(library_path, self.source, self.destination, coefficients=self.kernel)
        self.assertEqual(self.destination.read_bytes(), saved)

    def test_cli_descriptor_and_render(self):
        script = Path(__file__).with_name("portable_dsp_fir_wav.py").resolve()
        descriptor = json.loads(subprocess.check_output([sys.executable, script, "--describe"], cwd=self.root))
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertEqual(descriptor["name"], "portable_dsp_wav_fir")
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "fixed-fir"})
        self.assertIn("pcm24", descriptor["audio"]["sampleFormats"])
        inputs = descriptor["inputSchema"]["properties"]
        self.assertEqual((inputs["coefficients"]["minItems"], inputs["includeTail"]["default"]), (1, False))
        self.write_source((16384,), 1)
        result = subprocess.check_output(
            [sys.executable, script, library_path, self.source, self.destination,
             "--coefficients-json", "[0.5, 0.25, -0.125]", "--include-tail", "--block-frames", "1"],
            cwd=self.root,
        )
        self.assertEqual(set(json.loads(result)), set(descriptor["outputSchema"]["required"]))
        self.assert_output(self.destination, (8192, 4096, -2048), 1)

    def test_cli_rejects_wrong_shape_and_non_finite_json(self):
        script = Path(__file__).with_name("portable_dsp_fir_wav.py").resolve()
        self.write_source((16384,), 1)
        for value in ("{}", "[NaN]", "[1e309]"):
            with self.subTest(value=value):
                result = subprocess.run(
                    [sys.executable, script, library_path, self.source, self.destination, "--coefficients-json", value],
                    cwd=self.root, capture_output=True, check=False,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")
                self.assertNotIn(b"Traceback", result.stderr)
                self.assertFalse(self.destination.exists())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = Path(sys.argv.pop()).resolve(strict=True)
    unittest.main()
