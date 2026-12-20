# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import tempfile
import unittest
import wave

from pitch_listen import _pair, prepare


class PitchListening(unittest.TestCase):
    def test_both_orders_and_exact_context(self):
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            dry = tuple(range(80))
            wet = dry[:25] + (900,) * 10 + dry[35:]
            for number, swap in enumerate((False, True), 1):
                label = _pair(directory, number, 80, 25, 10, dry, wet, swap)
                self.assertEqual(label, "A" if swap else "B")
                for side in "AB":
                    with wave.open(str(directory / f"{number:02}-{side}.wav")) as wav:
                        self.assertEqual((wav.getnframes(), wav.getframerate()), (50, 80))
                        samples = struct.unpack("<50h", wav.readframes(50))
                        self.assertEqual(samples, (wet if side == label else dry)[5:55])
            with self.assertRaises(FileExistsError):
                _pair(directory, 1, 80, 25, 10, dry, wet, False)
            with self.assertRaises(ValueError):
                _pair(directory, 3, 80, 19, 10, dry, wet, False)

    def test_bad_recording_does_not_create_pack(self):
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            data = json.loads(Path(__file__).with_name("pitch_listen.json").read_text("utf-8"))
            (directory / data["results"][0]["file"]).write_bytes(b"wrong take")
            with self.assertRaisesRegex(ValueError, "Wrong recording"):
                prepare(directory, directory / "review")
            self.assertFalse((directory / "review").exists())
