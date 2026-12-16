# SPDX-License-Identifier: MIT
import math
from pathlib import Path
import struct
import tempfile
import unittest
import wave

from portable_dsp_shift_wav import shift_sustain_wav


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
