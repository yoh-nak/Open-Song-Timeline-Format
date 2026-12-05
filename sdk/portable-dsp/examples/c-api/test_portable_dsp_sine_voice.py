# SPDX-License-Identifier: MIT
from array import array
from pathlib import Path
import sys
import unittest

from portable_dsp_sine_voice import SineEvent, SineVoice


class SineVoiceTests(unittest.TestCase):
    def voice(self, path=None, max_events=2):
        return SineVoice(path or library, sample_rate_hz=48000, max_block_frames=8, channels=2,
                         attack_frames=4, release_frames=4, max_events=max_events)

    def test_render_split_note_and_clear(self):
        on = SineEvent(0, "note-on", 1, 12000, 1)
        off = SineEvent(0, "note-off", 1)
        output = array("f", [99] * 16)
        with self.voice() as voice:
            voice.render(memoryview(output)[:8], (on, SineEvent(2, "note-off", 2)))
            voice.render(memoryview(output)[8:], (off,))
            self.assertEqual(output[::2], output[1::2])
            for actual, expected in zip(output[::2], (0, .5, 0, -1, 0, .5, 0, 0), strict=True):
                self.assertAlmostEqual(actual, expected, places=6)
            voice.reset()
            voice.render(output)
            self.assertEqual(output, array("f", [0] * 16))
        with self.assertRaises(RuntimeError):
            voice.render(output)

    def test_invalid_event_or_block_leaves_state_and_output_intact(self):
        on = SineEvent(0, "note-on", 0xFFFFFFFF, 12000, 1)
        off = SineEvent(0, "note-off", 0xFFFFFFFF)
        output = array("f", [99] * 8)
        with self.voice() as voice, self.voice() as control:
            for processor in (voice, control):
                processor.render(array("f", [0, 0]), (on,))
            for bad in (
                (off, SineEvent(3, "note-on", 9, 24000, 1)),
                (SineEvent(0, "note-on", 1 << 32, 12000, .5),),
                (SineEvent(0, "note-on", 9, 12000, 1.0000000001),),
                (SineEvent(0, "note-off", 9, 1, 0),),
                (SineEvent(1, "unknown", 9),),
                (SineEvent(2, "note-off", 9), off),
                (off, off, off),
            ):
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    voice.render(output, bad)
                self.assertEqual(output.tolist(), [99] * 8)
            with self.assertRaises(TypeError):
                voice.render(memoryview(output).toreadonly())
            actual = array("f", output)
            expected = array("f", output)
            voice.render(actual)
            control.render(expected)
            self.assertEqual(actual, expected)

    def test_capacity_and_empty_render(self):
        with self.assertRaises(ValueError):
            self.voice(max_events=1 << 100)
        with self.voice(max_events=0) as voice:
            voice.render(array("f"))
            output = array("f", [99, 99])
            with self.assertRaises(ValueError):
                voice.render(output, (SineEvent(0, "note-off", 0),))
            voice.render(output)
            self.assertEqual(output.tolist(), [0, 0])

    @unittest.skipUnless(len(sys.argv) == 3, "Requires an older version-1 library without a sine voice.")
    def test_older_c_abi_reports_missing_voice(self):
        with self.assertRaisesRegex(RuntimeError, "does not expose the sine voice API"):
            self.voice(path=previous)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [OLDER_ABI_ONE_LIBRARY]")
    library = Path(sys.argv[1]).resolve(strict=True)
    previous = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
