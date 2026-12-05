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
                (SineEvent(0, "note-choke", 9, 0, 1),),
                (SineEvent(0, "note-gain", 9, 1, .25),),
                (SineEvent(0, "note-gain", 9, 0, 1.0000000001),),
                (SineEvent(0, "note-gain", 9, 0, float("nan")),),
                (SineEvent(0, "note-frequency", 9, 6000, .25),),
                (SineEvent(0, "note-frequency", 9, 24000),),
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

    def test_choke_cuts_the_release_at_the_requested_frame(self):
        output = array("f", [99] * 16)
        with self.voice(max_events=3) as voice:
            voice.render(output, (SineEvent(0, "note-on", 1, 12000, 1),
                                  SineEvent(4, "note-off", 1), SineEvent(5, "note-choke", 1)))
        self.assertEqual(output[2:4].tolist(), [.5, .5])
        self.assertEqual(output[10:].tolist(), [0] * 6)

    def test_older_c_abi_reports_missing_voice(self):
        if previous is None:
            self.skipTest("Requires an older ABI 1 library without a sine voice.")
        with self.assertRaisesRegex(RuntimeError, "does not expose the sine voice API"):
            self.voice(path=previous)

    def test_gain_replaces_the_held_level_and_preserves_phase(self):
        output = array("f", [99] * 16)
        with self.voice(max_events=3) as voice:
            voice.render(output, (SineEvent(0, "note-on", 1, 12000, 1),
                                  SineEvent(1, "note-gain", 1, linear_gain=.25),
                                  SineEvent(4, "note-off", 1)))
        self.assertEqual(output[::2], output[1::2])
        self.assertEqual([output[2 * frame] for frame in (1, 3, 5)], [.25, -.25, .125])

    def test_older_c_abi_rejects_gain_without_writing_audio(self):
        if prior_gain is None:
            self.skipTest("Requires a sine voice library without note-gain.")
        output = array("f", [99] * 16)
        with self.voice(path=prior_gain) as voice:
            with self.assertRaisesRegex(ValueError, "native sine voice rejected the block"):
                voice.render(output, (SineEvent(0, "note-on", 1, 12000, 1),
                                      SineEvent(1, "note-gain", 1, linear_gain=.25)))
            self.assertEqual(output.tolist(), [99] * 16)
            voice.render(output)
            self.assertEqual(output.tolist(), [0] * 16)

    def test_frequency_update_keeps_the_phase_and_attack(self):
        out = array("f", [99] * 16)
        split = array("f", [99] * 16)
        on = SineEvent(0, "note-on", 1, 12000, 1)
        tune = SineEvent(1, "note-frequency", 1, 6000)
        with self.voice(max_events=3) as voice, self.voice() as partitioned:
            voice.render(out, (on, tune, SineEvent(4, "note-off", 1)))
            partitioned.render(memoryview(split)[:2], (on,))
            partitioned.render(memoryview(split)[2:], (SineEvent(0, "note-frequency", 1, 6000),
                                                       SineEvent(3, "note-off", 1)))
        self.assertEqual(out, split)
        self.assertEqual(out[::2], out[1::2])
        self.assertAlmostEqual(out[4], .5303301)
        self.assertEqual(out[10], -.5)

    def test_older_c_abi_rejects_frequency_without_writing_audio(self):
        if prior_frequency is None:
            self.skipTest("Requires a sine voice library without note-frequency.")
        out = array("f", [99] * 16)
        with self.voice(path=prior_frequency) as voice:
            with self.assertRaisesRegex(ValueError, "native sine voice rejected the block"):
                voice.render(out, (SineEvent(0, "note-on", 1, 12000, 1),
                                   SineEvent(1, "note-frequency", 1, 6000)))
            self.assertEqual(out.tolist(), [99] * 16)
            voice.render(out)
            self.assertEqual(out.tolist(), [0] * 16)

    def test_older_c_abi_rejects_choke_without_writing_audio(self):
        if prior_sine is None:
            self.skipTest("Requires an ABI 1 library with a sine voice but no note-choke.")
        output = array("f", [99] * 16)
        with self.voice(path=prior_sine) as voice:
            with self.assertRaisesRegex(ValueError, "native sine voice rejected the block"):
                voice.render(output, (SineEvent(0, "note-on", 1, 12000, 1), SineEvent(5, "note-choke", 1)))
            self.assertEqual(output.tolist(), [99] * 16)
            voice.render(output, (SineEvent(0, "note-on", 1, 12000, 1), SineEvent(4, "note-off", 1)))
            self.assertEqual(output[10:12].tolist(), [.5, .5])


if __name__ == "__main__":
    if not 2 <= len(sys.argv) <= 6:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY "
                         "[LIBRARY_WITHOUT_VOICE [LIBRARY_WITHOUT_CHOKE [LIBRARY_WITHOUT_GAIN "
                         "[LIBRARY_WITHOUT_FREQUENCY]]]]")
    library = Path(sys.argv[1]).resolve(strict=True)
    previous = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) >= 3 else None
    prior_sine = Path(sys.argv[3]).resolve(strict=True) if len(sys.argv) >= 4 else None
    prior_gain = Path(sys.argv[4]).resolve(strict=True) if len(sys.argv) >= 5 else None
    prior_frequency = Path(sys.argv[5]).resolve(strict=True) if len(sys.argv) == 6 else None
    unittest.main(argv=[sys.argv[0]])
