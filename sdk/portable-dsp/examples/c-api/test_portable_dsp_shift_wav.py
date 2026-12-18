# SPDX-License-Identifier: MIT
import base64
import hashlib
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_analysis import analyze_pcm_window
from portable_dsp_shift_wav import PitchRefusal, _range_edit, shift_sustain_wav


RATE = 16000


def audio(path):
    with wave.open(str(path)) as wav:
        return wav.getparams(), wav.readframes(wav.getnframes())


class SustainShift(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.src = Path(folder.name) / "in.wav"
        self.dst = self.src.with_name("out.wav")
        self.tone(lambda i: 330)
        self.request = dict(operation="pitch-shift", version=1, action="preview", startFrame=800,
                            frameCount=1600, cents=200, sourceSha256=hashlib.sha256(self.src.read_bytes()).hexdigest())

    def test_host_preview_apply(self):
        command = [sys.executable, "-B", str(Path(__file__).with_name("pitch_range.py")), str(self.src)]

        def call(request, *paths):
            return subprocess.run(command + list(paths), input=json.dumps(request), capture_output=True, text=True)

        before = audio(self.src)[1]
        preview = json.loads(call(self.request).stdout)
        self.assertFalse(self.dst.exists())
        samples = struct.unpack("<800h", before[1600:3200])
        self.assertEqual(preview["windows"][0], analyze_pcm_window(
            [s / 32768 for s in samples], sample_rate_hz=RATE, start_frame=800))
        apply = dict(self.request, action="apply", previewId=preview["previewId"])
        for changes in (dict(cents=201), dict(startFrame=801), dict(frameCount=1601), dict(previewId="")):
            refused = call(dict(apply, **changes), self.dst)
            self.assertEqual(refused.returncode, 2)
            self.assertEqual(json.loads(refused.stderr)["error"], "stale-preview")
            self.assertFalse(self.dst.exists())
        self.assertEqual(json.loads(call(apply, self.dst).stdout)["previewId"], preview["previewId"])
        after = audio(self.dst)[1]
        self.assertEqual(after[1600:4800], base64.b64decode(preview["pcm16leBase64"]))
        self.assertEqual((before[:1602], before[4798:]), (after[:1602], after[4798:]))
        self.assertEqual(json.loads(call(apply, self.dst).stderr)["error"], "destination-exists")

    def test_reject_stale_or_ambiguous_request(self):
        preview = _range_edit(self.src, self.request)
        for change in (dict(version=True), dict(frameCount=None), dict(startFrame=False),
                       dict(action="apply"), dict(extra=1), dict(cents=float("inf"))):
            with self.assertRaises(ValueError):
                _range_edit(self.src, dict(self.request, **change))
        data = bytearray(self.src.read_bytes())
        data[-1] ^= 1  # Outside the selected interval.
        self.src.write_bytes(data)
        with self.assertRaisesRegex(PitchRefusal, "stale-source"):
            _range_edit(self.src, dict(self.request, action="apply", previewId=preview["previewId"]), self.dst)
        self.assertFalse(self.dst.exists())

    def test_diagnostic_windows(self):
        self.tone(lambda i: 0)
        with self.assertRaisesRegex(PitchRefusal, "below-level-floor") as caught:
            shift_sustain_wav(self.src, self.dst, start_frame=20, cents=100)
        self.assertEqual(caught.exception.window["startFrame"], 20)
        self.tone(lambda i: 330 + i / 500)
        with self.assertRaisesRegex(PitchRefusal, "unstable-pitch"):
            shift_sustain_wav(self.src, self.dst, cents=-100)
        self.assertFalse(self.dst.exists())

    def tone(self, frequency, channels=1):
        with wave.open(str(self.src), "wb") as wav:
            wav.setparams((channels, 2, RATE, 0, "NONE", "not compressed"))
            samples = [round(14000 * math.sin(math.tau * frequency(i) * i / RATE)) for i in range(4800)]
            wav.writeframes(struct.pack("<4800h", *samples))

    def test_frequency_and_boundaries(self):
        params, before = audio(self.src)
        for cents in (-600, -100, 0, 350, 600):
            with self.subTest(cents=cents):
                self.dst = self.src.with_name(f"out-{cents}.wav")
                shift_sustain_wav(self.src, self.dst, start_frame=800, frame_count=3200, cents=cents)
                result, after = audio(self.dst)
                self.assertEqual(params, result)
                self.assertEqual(before[:1602], after[:1602])
                self.assertEqual(before[7998:], after[7998:])
                if cents == 0:
                    self.assertEqual(before, after)
                # Independent measurement using interpolated rising zero crossings.
                x = struct.unpack("<4800h", after)
                crossings = [i - x[i] / (x[i+1] - x[i]) for i in range(1100, 3700)
                             if x[i] <= 0 < x[i+1]]
                hz = RATE * (len(crossings) - 1) / (crossings[-1] - crossings[0])
                self.assertAlmostEqual(1200 * math.log2(hz / 330), cents, delta=2)
        self.assertEqual(audio(self.src), (params, before))

    def test_reject_without_publishing(self):
        for options in (dict(cents=601), dict(cents=float("nan")), dict(cents=1, start_frame=-1),
                        dict(cents=1, frame_count=700), dict(cents=1, frame_count=4801)):
            with self.assertRaises(ValueError):
                shift_sustain_wav(self.src, self.dst, **options)
        for frequency, channels in [(lambda i: 0, 1), (lambda i: 330 if i < 2400 else 440, 1),
                                    (lambda i: 330, 2)]:
            self.tone(frequency, channels)
            with self.assertRaises(ValueError):
                shift_sustain_wav(self.src, self.dst, cents=200)
        self.assertFalse(self.dst.exists())

    def test_protect_existing_file(self):
        original = self.src.read_bytes()
        with self.assertRaises(FileExistsError):
            shift_sustain_wav(self.src, self.src, cents=100)
        self.assertEqual(self.src.read_bytes(), original)
