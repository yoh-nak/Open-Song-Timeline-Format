# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_tanh_wav import describe_tanh_wav, process_tanh_wav


class TanhWavTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.directory = Path(workspace.name)
        self.source = self.directory / "source.wav"
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((2, 2, 48000, 3, "NONE", "not compressed"))
            audio.writeframes(struct.pack("<6h", -24576, 24576, -8192, 8192, -4096, 4096))

    def test_pcm_and_report_match_across_block_sizes_and_cli(self):
        original = self.source.read_bytes()
        tool = Path(__file__).with_name("portable_dsp_tanh_wav.py")
        cli = [sys.executable, "-B", tool]
        descriptor = json.loads(subprocess.check_output([*cli, "--describe"]))
        self.assertEqual(descriptor, describe_tanh_wav())
        self.assertEqual(descriptor["backend"]["requires"], "tanh-saturation")
        expected_report = {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3, "outputFrames": 3,
                           "tailFrames": 0, "drive": 2, "ceiling": .5, "mix": .5}
        first = self.directory / "two-frame.wav"
        result = process_tanh_wav(library, self.source, first, drive=2, ceiling=.5, mix=.5, block_frames=2)
        self.assertEqual(result, expected_report)
        second = self.directory / "one-frame.wav"
        self.assertEqual(json.loads(subprocess.check_output(
            [*cli, library, self.source, second, "--drive", "2", "--ceiling", ".5", "--mix", ".5", "--block-frames", "1"],
        )), expected_report)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        with wave.open(str(first), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (2, 2, 48000, 3))
            self.assertEqual(struct.unpack("<6h", audio.readframes(3)), (-20439, 20439, -10335, 10335, -5834, 5834))
        self.assertEqual(self.source.read_bytes(), original)

    def test_unavailable_effect_and_bad_settings_do_not_create_a_wav(self):
        target = self.directory / "sat.wav"
        with self.assertRaises(ValueError):
            process_tanh_wav(library, self.source, target, mix=1.1)
        self.assertFalse(target.exists())
        if previous is not None:
            with self.assertRaisesRegex(RuntimeError, "does not expose the tanh saturation API"):
                process_tanh_wav(previous, self.source, target)
            self.assertFalse(target.exists())


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY [LIBRARY_WITHOUT_TANH]")
    library = Path(sys.argv[1]).resolve(strict=True)
    previous = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
