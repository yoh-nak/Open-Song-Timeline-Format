# SPDX-License-Identifier: MIT
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
import wave

from portable_dsp_delay_wav import process_delay_wav, write_delayed_block


class DelayWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "in.wav"
        self.destination = self.root / "out.wav"

    def write_source(self, samples, *, channels=2, width=2, rate=48000):
        with wave.open(str(self.source), "wb") as output:
            output.setparams((channels, width, rate, 0, "NONE", "not compressed"))
            output.writeframes(struct.pack(f"={len(samples)}h", *samples))

    def run_delay(self, **options):
        return process_delay_wav(library_path, self.source, self.destination, delay_frames=2, **options)

    def read_output(self, *, channels, frames, rate=48000):
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (channels, 2, rate, frames))
            return struct.unpack(f"={frames * channels}h", audio.readframes(frames))

    def test_exact_samples_with_and_without_tail(self):
        samples = (-32768, 32767, 16384, -1200, 1, -1)
        self.write_source(samples)
        original = self.source.read_bytes()
        for include_tail, block_frames, expected in (
            (False, 2, (0, 0, 0, 0, -32768, 32767)),
            (True, 1, (0, 0, 0, 0, *samples)),
            (True, 3, (0, 0, 0, 0, *samples)),
        ):
            with self.subTest(tail=include_tail, block=block_frames):
                self.destination = self.root / f"result-{include_tail}-{block_frames}.wav"
                report = self.run_delay(block_frames=block_frames, include_tail=include_tail)
                self.assertEqual(report, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                          "outputFrames": len(expected) // 2, "delayFrames": 2,
                                          "tailFrames": 2 if include_tail else 0})
                self.assertEqual(self.read_output(channels=2, frames=len(expected) // 2), expected)
                self.assertEqual(self.source.read_bytes(), original)

    def test_short_mono_source_and_empty_input(self):
        self.write_source((8192,), channels=1, rate=44100)
        self.run_delay(block_frames=1, include_tail=True)
        self.assertEqual(self.read_output(channels=1, frames=3, rate=44100), (0, 0, 8192))
        self.destination = self.root / "empty.wav"
        self.write_source((), channels=1)
        self.assertEqual(self.run_delay(include_tail=True)["outputFrames"], 0)
        self.assertEqual(self.read_output(channels=1, frames=0), ())

    def test_rejects_truncated_and_unsupported_input(self):
        self.write_source((1, -1, 2, -2))
        self.source.write_bytes(self.source.read_bytes()[:-2])
        with self.assertRaisesRegex(ValueError, "declared frame count"):
            self.run_delay(block_frames=1)
        self.assertFalse(self.destination.exists())
        self.write_source((1, -1), width=1)
        with self.assertRaisesRegex(ValueError, "PCM16"):
            self.run_delay()
        self.assertFalse(self.destination.exists())

    def test_keeps_destination_even_if_created_during_render(self):
        self.write_source((1, -1))
        self.destination.write_bytes(b"existing")
        with self.assertRaises(FileExistsError):
            self.run_delay()
        self.assertEqual(self.destination.read_bytes(), b"existing")
        self.destination = self.root / "late.wav"

        def write_with_writer(*args):
            write_delayed_block(*args)
            self.destination.write_bytes(b"other writer")

        with patch("portable_dsp_delay_wav.write_delayed_block", side_effect=write_with_writer):
            with self.assertRaises(FileExistsError):
                self.run_delay()
        self.assertEqual(self.destination.read_bytes(), b"other writer")
        self.assertEqual(set(self.root.iterdir()), {self.source, self.root / "out.wav", self.destination})


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
