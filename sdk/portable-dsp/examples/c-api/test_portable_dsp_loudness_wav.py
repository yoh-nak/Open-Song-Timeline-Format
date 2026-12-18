# SPDX-License-Identifier: MIT
import hashlib
import json
import struct
import math
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from compare_loudness import compare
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

    def test_contract_selection_and_identity(self):
        spec = json.loads((Path(__file__).resolve().parents[2] / "loudness-v1.json").read_text())
        for hz in spec["sampleRatesHz"]:
            path = self.path.with_name(f"{hz}.wav")
            n = hz*3 + hz//100 + 7
            # Loud samples outside the selection must never reach the filters.
            write(path, [0.75]*10 + [0.0, -0.25]*n + [0.75]*2, rate=hz, channels=2, width=3)
            r = measure_wav(path, self.exe, report=True, start_frame=5, frame_count=n)
            for key in ("contract", "units", "playbackMask", "offlineMask"):
                self.assertEqual(r[key], spec[key])
            self.assertEqual(r["layout"], "LR")
            self.assertEqual(r["requested"], [5, 5+n])
            self.assertEqual(r["processed"], r["requested"])
            self.assertEqual(r["grid100msEnd"], 5+3*hz)
            self.assertEqual(r["grid10msEnd"], 5+n-7)
            self.assertEqual(r["samplePeak"], 0.25)
            self.assertEqual(r["pcmF32LeSha256"], hashlib.sha256(struct.pack("<ff", 0, -0.25)*n).hexdigest())
            for start, count in ((-1, 1), (0, 0), (5, n+2), (n+6, None)):
                with self.assertRaises(ValueError):
                    measure_wav(path, self.exe, report=True, start_frame=start, frame_count=count)

    def test_contract_silence_and_short_tail(self):
        write(self.path, [0]*144000 + [0.5])
        silent = measure_wav(self.path, self.exe, report=True, frame_count=144000)
        self.assertEqual(silent["layout"], "M")
        self.assertEqual((silent["samplePeak"], silent["truePeak"]), (0, 0))
        self.assertEqual((silent["blocks"], silent["lraWindows"]), (27, 1))
        for k, v in silent.items():
            if k.endswith(("Lufs", "Dbtp", "StartFrame", "RangeLu")):
                self.assertIsNone(v)
        short = measure_wav(self.path, self.exe, report=True, start_frame=144000)
        self.assertEqual(short["processed"], [144000, 144001])
        self.assertEqual(short["grid100msEnd"], 144000)
        self.assertEqual(short["samplePeak"], 0.5)
        self.assertIsNotNone(short["truePeakDbtp"])
        self.assertIsNone(short["momentaryLufs"])
        self.assertEqual(short["blocks"], 0)

    def test_compare_reports(self):
        write(self.path, [0.25]*44100, rate=44100)
        r = measure_wav(self.path, self.exe, report=True)
        delta = compare(r, dict(r, truePeakDbtp=r["truePeakDbtp"]+1))
        self.assertEqual(delta["truePeakDbtp"], 1)
        self.assertIsNone(delta["shortTermLufs"])
        for patch in (dict(contract="other"), dict(units={}), dict(layout="LR"),
                      dict(pcmF32LeSha256="a"*64), dict(processed=[1, 44100]),
                      dict(grid10msEnd=0), dict(shortTermLufs=0), dict(offlineMask=31)):
            with self.assertRaises(ValueError):
                compare(r, dict(r, **patch))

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

    def test_44100_preserves_source_clock(self):
        rate = 44100
        offset = 3 * 441
        frames = offset + 3 * rate + 37
        write(self.path, (0.1 * math.sin(math.tau * 997 * i / rate)
                          if offset <= i < frames-37 else 0 for i in range(frames)), rate=rate)
        result = measure_wav(self.path, self.exe)
        self.assertEqual(result["sampleRateHz"], rate)
        self.assertEqual(result["frames"], frames)
        self.assertEqual(result["loudnessEndFrame"], 3 * rate)
        self.assertEqual(result["maxShortTermStartFrame"], offset)
        self.assertAlmostEqual(result["maxShortTermLufs"], -23.01, delta=0.02)
        self.assertEqual(result["lraWindows"], 1)

    def test_rate_argument_and_trace(self):
        for rate in ("44100", "48000"):
            frames = int(rate) // 10
            result = subprocess.run([self.exe, "--trace", "1", str(frames), rate],
                                    input=bytes(4*frames), capture_output=True, check=True)
            self.assertEqual(json.loads(result.stdout)["trace"], [[None]*4])
        result = subprocess.run([self.exe, "--native-float", "1", "1", "44100x"],
                                input=bytes(4), capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(result.stdout)

    def test_no_implicit_resampling(self):
        write(self.path, [0]*100, rate=32000)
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
