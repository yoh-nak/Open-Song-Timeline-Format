# SPDX-License-Identifier: MIT
from array import array
from pathlib import Path
import sys
import unittest

from portable_dsp_sine_voice import SineEvent, SineVoice, SineVoicePool


class SineVoicePoolTests(unittest.TestCase):
    def pool(self, path=None, **options):
        settings = {"max_voices": 2, "max_storage_bytes": 4096, "release_frames": 2, "max_events": 4} | options
        return SineVoicePool(path or library, sample_rate_hz=48000, max_block_frames=8, channels=2, **settings)

    def test_render_and_reuse_at_release_boundary(self):
        events = (
            SineEvent(0, "note-on", 10, 12000, .5), SineEvent(0, "note-on", 20, 12000, .5),
            SineEvent(2, "note-off", 10), SineEvent(4, "note-on", 30, 12000, .25),
        )
        expected = (0, 1, 0, -.5, 0, .75, 0, -.75)
        rendered = array("f", [99] * 16)
        split = array("f", [99] * 16)
        with self.pool() as pool, self.pool() as partitioned:
            pool.render(rendered, events)
            partitioned.render(memoryview(split)[:8], events[:3])
            partitioned.render(memoryview(split)[8:], (SineEvent(0, "note-on", 30, 12000, .25),))
            self.assertEqual(rendered, split)
            self.assertEqual(rendered[::2], rendered[1::2])
            for actual, expected_sample in zip(rendered[::2], expected, strict=True):
                self.assertAlmostEqual(actual, expected_sample, places=6)
            pool.reset()
            pool.render(rendered)
            self.assertEqual(rendered.tolist(), [0] * 16)
        with self.assertRaisesRegex(RuntimeError, "closed"):
            pool.render(rendered)

    def test_note_after_choke_reuses_the_slot_at_the_same_frame(self):
        output = array("f", [99] * 8)
        events = (SineEvent(0, "note-on", 10, 12000, .5), SineEvent(2, "note-choke", 10),
                  SineEvent(2, "note-on", 20, 12000, .25))
        with self.pool(max_voices=1) as pool:
            pool.render(output, events)
        self.assertEqual(output.tolist(), [0, 0, .5, .5, 0, 0, .25, .25])

    def test_note_gain_updates_one_slot_across_a_block_boundary(self):
        notes = (SineEvent(0, "note-on", 10, 12000, .5), SineEvent(0, "note-on", 20, 12000, .5))
        rendered = array("f", [99] * 16)
        split = array("f", [99] * 16)
        with self.pool() as pool, self.pool() as partitioned:
            pool.render(rendered, (*notes, SineEvent(1, "note-gain", 10, linear_gain=.125),
                                   SineEvent(3, "note-off", 10)))
            partitioned.render(memoryview(split)[:2], notes)
            partitioned.render(memoryview(split)[2:], (SineEvent(0, "note-gain", 10, linear_gain=.125),
                                                        SineEvent(2, "note-off", 10)))
        self.assertEqual(rendered, split)
        self.assertEqual(rendered[2:4].tolist(), [.625, .625])
        self.assertEqual(rendered[6:8].tolist(), [-.5625, -.5625])

    def test_frequency_update_targets_one_of_two_held_voices(self):
        rendered = array("f", [99] * 16)
        with self.pool() as pool:
            pool.render(rendered, (SineEvent(0, "note-on", 10, 12000, .5),
                                   SineEvent(0, "note-on", 20, 12000, .5),
                                   SineEvent(1, "note-frequency", 10, 6000)))
        self.assertEqual(rendered[::2], rendered[1::2])
        self.assertEqual(rendered[2], 1)
        self.assertAlmostEqual(rendered[4], .3535534)
        self.assertEqual(rendered[6], -.5)

    def test_rejected_block_and_preparation_leave_outputs_unchanged(self):
        for options in ({"max_voices": 0}, {"max_events": 65537}, {"max_storage_bytes": 1},
                        {"max_voices": 1 << 100}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.pool(**options)
        output = array("f", [99] * 8)
        note = SineEvent(0, "note-on", 1, 12000, .5)
        with self.pool(max_voices=1) as pool, self.pool(max_voices=1) as control:
            pool.render(array("f", [0] * 2), (note,))
            control.render(array("f", [0] * 2), (note,))
            exhausted = (SineEvent(0, "note-off", 1), SineEvent(1, "note-on", 2, 12000, 1))
            with self.assertRaises(ValueError):
                pool.render(output, exhausted)
            self.assertEqual(output.tolist(), [99] * 8)
            expected = array("f", [0] * 8)
            pool.render(output)
            control.render(expected)
            self.assertEqual(output, expected)

    @unittest.skipUnless(len(sys.argv) == 3, "Requires an ABI 1 library with the single voice without a pool.")
    def test_old_library_still_prepares_one_voice(self):
        with SineVoice(previous, sample_rate_hz=48000, max_block_frames=1, channels=1) as voice:
            voice.render(array("f", [0]))
        with self.assertRaisesRegex(RuntimeError, "does not expose the sine voice pool API"):
            self.pool(path=previous)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [OLDER_ABI_ONE_LIBRARY]")
    library = Path(sys.argv[1]).resolve(strict=True)
    previous = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
