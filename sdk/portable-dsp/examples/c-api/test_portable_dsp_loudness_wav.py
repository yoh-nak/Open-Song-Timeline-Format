# SPDX-License-Identifier: MIT
import math
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from drive_demo import write
from portable_dsp_loudness_wav import measure_wav


@unittest.skipUnless(os.getenv("OSTF_LOUDNESS_EXE"), "build examples/loudness_meter.cpp first")
class LoudnessWavTest(unittest.TestCase):
    def setUp(self):
        self.exe = os.environ["OSTF_LOUDNESS_EXE"]
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "mix.wav"

    def test_pcm24_stereo_incomplete_hop(self):
        frames = 144037
        gain = 10 ** (-23 / 20)
        write(self.path, (gain * math.sin(math.tau * 997 * i / 48000)
                          for i in range(frames) for _ in range(2)), channels=2, width=3)
        original = self.path.read_bytes()
        report = measure_wav(self.path, self.exe)
        self.assertEqual(report["frames"], frames)
        self.assertEqual(report["loudnessEndFrame"], 144000)
        self.assertEqual(report["gatedBlocks"], 27)
        self.assertAlmostEqual(report["integratedLufs"], -23, delta=0.02)
        self.assertAlmostEqual(report["maxMomentaryLufs"], -23, delta=0.03)
        self.assertEqual(report["maxMomentaryStartFrame"] % 480, 0)
        self.assertAlmostEqual(report["maxShortTermLufs"], -23, delta=0.02)
        self.assertEqual(report["maxShortTermStartFrame"], 0)
        self.assertEqual(report["lraWindows"], 1)
        self.assertEqual(report["lraGatedWindows"], 1)
        self.assertEqual(report["loudnessRangeLu"], 0)
        self.assertEqual(report["lraHighLufs"], report["shortTermLufs"])
        self.assertEqual(report["lraLowLufs"], report["shortTermLufs"])
        self.assertEqual(original, self.path.read_bytes())

    def test_pcm16_silence(self):
        write(self.path, [0]*19200)
        result = measure_wav(self.path, self.exe)
        self.assertEqual(result["blocks"], 1)
        self.assertIsNone(result["integratedLufs"])
        self.assertIsNone(result["truePeakDbtp"])
        self.assertIsNone(result["loudnessRangeLu"])
        self.assertEqual(result["lraWindows"], 0)
        self.assertIsNone(result["maxMomentaryStartFrame"])
        self.assertIsNone(result["maxShortTermLufs"])

    def test_no_implicit_resampling(self):
        write(self.path, [0]*100, rate=44100)
        with self.assertRaises(ValueError):
            measure_wav(self.path, self.exe)

    def test_reject_partial_or_extra_sample(self):
        for count in (3, 5):
            result = subprocess.run([self.exe, "--native-float", "1", "1"],
                                    input=bytes(count), capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
