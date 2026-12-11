# SPDX-License-Identifier: MIT
from array import array
from copy import copy
import ctypes
import sys
import unittest
from unittest.mock import patch

from portable_dsp_gain import FixedGain
from portable_dsp_gain_smoother import GainEvent, GainSmoother, supports_gain_smoother


class GainSmootherTests(unittest.TestCase):
    def open_smoother(self):
        return GainSmoother(library_path, max_block_frames=4, channels=2, max_events=2, initial_gain=.75)

    def test_carries_ramp_and_rejects_invalid_blocks_without_writing(self):
        with self.open_smoother() as gain:
            first = array("f", [1, -1] * 2)
            gain.process(first, [GainEvent(1, .25, 4)])
            self.assertEqual(list(first), [.75, -.75, .625, -.625])
            gain.process(array("f"))
            second = array("f", [1, -1] * 3)
            for events in ([GainEvent(0, .5), GainEvent(0, .3)], [GainEvent(3, .75)],
                           [GainEvent(0, .5, -1)], [GainEvent(0, float("inf"))],
                           [GainEvent(0, 1), GainEvent(1, .5), GainEvent(2, .25)]):
                with self.subTest(events=events), self.assertRaises(ValueError):
                    gain.process(second, events)
                self.assertEqual(list(second), [1, -1] * 3)
            with self.assertRaises(ValueError):
                gain.reset(float("nan"))
            gain.process(second)
            self.assertEqual(list(second), [.5, -.5, .375, -.375, .25, -.25])
            gain.reset(.5)
            after_reset = array("f", [1, -1] * 2)
            gain.process(after_reset, [GainEvent(1, 1)])
            self.assertEqual(list(after_reset), [.5, -.5, 1, -1])

    def test_handle_lifetime_and_sample_shape(self):
        self.assertTrue(supports_gain_smoother(library_path))
        with self.open_smoother() as gain:
            with self.assertRaises(ValueError):
                gain.process(array("f", [1]))
            with self.assertRaises(TypeError):
                copy(gain)
        gain.close()
        with self.assertRaisesRegex(RuntimeError, "closed"):
            gain.process(array("f"))

    def test_planar_routes_preserve_audio_and_ramp_state(self):
        with self.open_smoother() as gain:
            self.assertTrue(gain.supports_planar)
            first = array("f", [1, -1] * 2)
            gain.process(first, [GainEvent(0, .25, 4)])
            self.assertEqual(list(first), [.625, -.625, .5, -.5])
            left = array("f", [1, 1, 1])
            right = array("f", [-1, -1])
            wet_right = array("f", [8, 8])
            source = (memoryview(left)[:2], right)
            for outputs in ((right, wet_right), (memoryview(left)[1:], wet_right), (left, wet_right)):
                with self.subTest(outputs=outputs), self.assertRaises(ValueError):
                    gain.process_planar(source, outputs)
                self.assertEqual((list(left), list(right), list(wet_right)), ([1, 1, 1], [-1, -1], [8, 8]))
            gain.process_planar((array("f"), array("f")))
            gain.process_planar(source, (source[0], wet_right))
            self.assertEqual((list(left), list(right), list(wet_right)), ([.375, .25, 1], [-1, -1], [-.375, -.25]))
            gain.process_planar((left, array("f", [-1] * 3)), events=[GainEvent(0, .5)])
            self.assertEqual(list(left), [.1875, .125, .5])

    def test_planar_symbol_is_optional_for_interleaved_clients(self):
        library = ctypes.CDLL(library_path)

        class InterleavedSymbols:
            def __getattr__(self, name):
                if name == "portable_dsp_c_gain_smoother_process_planar":
                    raise AttributeError(name)
                return getattr(library, name)

        with patch("portable_dsp_gain_smoother.load_library", return_value=InterleavedSymbols()):
            with self.open_smoother() as gain:
                self.assertFalse(gain.supports_planar)
                with self.assertRaisesRegex(RuntimeError, "does not expose planar"):
                    gain.process_planar((array("f", [1]), array("f", [-1])))
                audio = array("f", [1, -1])
                gain.process(audio)
                self.assertEqual(list(audio), [.75, -.75])

    def test_readonly_planes_keep_gain_ramp_state(self):
        with self.open_smoother() as gain:
            left = memoryview(array("f", [1, 1])).toreadonly()
            right = memoryview(array("f", [-1, -1])).toreadonly()
            outputs = array("f", [0, 0]), array("f", [0, 0])
            gain.process_planar((left, right), outputs, events=[GainEvent(0, .25, 4)])
            self.assertEqual((list(outputs[0]), list(outputs[1])), ([.625, .5], [-.625, -.5]))
            self.assertEqual((list(left), list(right)), ([1, 1], [-1, -1]))
            tail = array("f", [1, -1] * 2)
            gain.process(tail)
            self.assertEqual(list(tail), [.375, -.375, .25, -.25])

    @unittest.skipUnless(len(sys.argv) == 3, "supply a previous ABI 1 library for compatibility verification")
    def test_previous_library_remains_usable(self):
        self.assertFalse(supports_gain_smoother(previous_library))
        with self.assertRaisesRegex(RuntimeError, "does not expose"):
            GainSmoother(previous_library, max_block_frames=4, channels=2, max_events=1)
        samples = array("f", [1, -1])
        FixedGain(previous_library).apply(samples, .5)
        self.assertEqual(list(samples), [.5, -.5])


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [PREVIOUS_ABI_1_LIBRARY]")
    library_path = sys.argv[1]
    previous_library = sys.argv[2] if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
