# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_hard_clip_wav import describe_hard_clip_wav, process_hard_clip_wav


class HardClipWavTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.directory = Path(workspace.name)
        self.source = self.directory / "source.wav"
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((2, 2, 48000, 3, "NONE", "not compressed"))
            audio.writeframes(struct.pack("<6h", -32768, 32767, -8192, 8192, -4096, 4096))

    def test_clip_and_mix_bytes_match_across_partitions(self):
        source = self.source.read_bytes()
        payloads = []
        for width in (1, 2, 4096):
            output = self.directory / f"clipped-{width}.wav"
            result = process_hard_clip_wav(library, self.source, output, drive=2, ceiling=.5, mix=.5, block_frames=width)
            self.assertEqual(result, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3, "outputFrames": 3,
                                      "tailFrames": 0, "drive": 2, "ceiling": .5, "mix": .5})
            with wave.open(str(output), "rb") as audio:
                self.assertEqual(audio.getparams()[:4], (2, 2, 48000, 3))
                self.assertEqual(struct.unpack("<6h", audio.readframes(3)), (-24576, 24576, -12288, 12288, -6144, 6144))
            payloads.append(output.read_bytes())
        self.assertEqual(payloads, [payloads[0]] * 3)
        self.assertEqual(self.source.read_bytes(), source)

    def test_failures_publish_no_partial_file_and_never_replace(self):
        output = self.directory / "clipped.wav"
        for settings in ({"drive": True}, {"ceiling": 0}, {"ceiling": 1e-100}, {"mix": float("nan")}):
            with self.subTest(settings=settings), self.assertRaises(ValueError):
                process_hard_clip_wav(library, self.source, output, **settings)
            self.assertFalse(output.exists())
        original = self.source.read_bytes()
        self.source.write_bytes(original[:-2])
        with self.assertRaisesRegex(ValueError, "ends before its declared frame count"):
            process_hard_clip_wav(library, self.source, output, block_frames=1)
        self.assertFalse(output.exists())
        self.source.write_bytes(original)
        output.write_bytes(b"existing")
        with self.assertRaises(FileExistsError):
            process_hard_clip_wav(library, self.source, output)
        self.assertEqual(output.read_bytes(), b"existing")

    def test_cli_uses_the_same_descriptor_and_defaults(self):
        tool = Path(__file__).with_name("portable_dsp_hard_clip_wav.py")
        command = [sys.executable, "-B", tool]
        descriptor = json.loads(subprocess.check_output([*command, "--describe"]))
        self.assertEqual(descriptor, describe_hard_clip_wav())
        output = self.directory / "default.wav"
        result = json.loads(subprocess.check_output([*command, library, self.source, output]))
        self.assertEqual(set(result), set(descriptor["outputSchema"]["required"]))
        self.assertEqual(output.read_bytes(), self.source.read_bytes())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    library = Path(sys.argv[1]).resolve(strict=True)
    unittest.main(argv=[sys.argv[0]])
