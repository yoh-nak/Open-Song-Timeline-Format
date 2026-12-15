# SPDX-License-Identifier: MIT
"""Exercise the exact PCM24 projection used by the notation playback check."""

import struct
import unittest

from check_notation_daw_playback import check_pcm, exact_float32_pcm24


def float_wave(*samples):
    fmt = struct.pack("<4sIHHIIHH", b"fmt ", 16, 3, 2, 44100, 352800, 8, 32)
    payload = struct.pack(f"<{len(samples)}f", *samples)
    chunks = b"WAVE" + fmt + struct.pack("<4sI", b"data", len(payload)) + payload
    return struct.pack("<4sI", b"RIFF", len(chunks)) + chunks


class NotationDawPlaybackTest(unittest.TestCase):
    def check_capture(self, wav):
        return check_pcm(wav, {"piano": [[0, 64]], "cello": [[1, 48]]},
                         2, int, "test", 44100)

    def test_exact_projection(self):
        self.assertEqual(self.check_capture(float_wave(0.5, 0, 0, 0.375)),
                         bytes.fromhex("000040000000000000000030"))

    def test_routes_use_the_order_of_the_reviewed_channels(self):
        onsets = {"lead": [[0, 60]], "lead.overlap.2": [[1, 60]]}
        data = float_wave(60 / 128, 0, 0, 60 / 128)
        actual = check_pcm(data, onsets, 2, int, "test", 44100, tracks=("lead", "lead.overlap.2"))
        self.assertEqual(actual, bytes.fromhex("00003c00000000000000003c"))
        with self.assertRaisesRegex(ValueError, "rendered pulses differ on lead.overlap.2"):
            check_pcm(data, onsets, 2, int, "test", 44100, tracks=("lead.overlap.2", "lead"))

    def test_stereo_extensible_float_preserves_pcm24(self):
        standard = float_wave(0.5, 0, 0, 0.375)
        fmt = struct.pack("<4sIHHIIHHHHI", b"fmt ", 40, 0xFFFE, 2, 44100, 352800, 8, 32, 22, 32, 3)
        subtype = bytes.fromhex("0300000000001000800000aa00389b71")
        chunks = b"WAVE" + fmt + subtype + standard[36:]
        extensible = struct.pack("<4sI", b"RIFF", len(chunks)) + chunks
        self.assertEqual(self.check_capture(extensible), self.check_capture(standard))
        with self.assertRaisesRegex(ValueError, "expected stereo Float32"):
            exact_float32_pcm24(extensible.replace(subtype, b"\x01" + subtype[1:]), 2, "test", 44100)

    def test_refuses_inexact_and_non_finite_samples(self):
        for sample in (2**-24, float("nan"), float("inf"), 1):
            with self.subTest(sample=sample):
                with self.assertRaisesRegex(ValueError, "cannot be represented exactly"):
                    self.check_capture(float_wave(0.5, sample, 0, 0.375))

    def test_refuses_shifted_pulse_and_truncated_wave(self):
        with self.assertRaisesRegex(ValueError, "rendered pulses differ on piano"):
            self.check_capture(float_wave(0, 0, 0.5, 0.375))
        with self.assertRaisesRegex(ValueError, "invalid RIFF"):
            self.check_capture(float_wave(0.5, 0, 0, 0.375)[:-1])


if __name__ == "__main__":
    unittest.main()
