# SPDX-License-Identifier: MIT
from array import array
import copy
import ctypes
import sys
import unittest
from unittest.mock import patch

from portable_dsp_delay import FixedDelay


class FixedDelayTests(unittest.TestCase):
    def open_delay(self, **overrides):
        options = {"sample_rate_hz": 48000, "max_block_frames": 3, "channels": 2, "delay_frames": 2}
        return FixedDelay(library_path, **(options | overrides))

    def test_carries_history_and_resets(self):
        with self.open_delay() as delay:
            first = array("f", [1, -1])
            following = array("f", [2, -2, 3, -3, 4, -4])
            self.assertIsNone(delay.process(first))
            self.assertEqual(list(first), [0, 0])
            delay.process(array("f"))
            delay.process(following)
            self.assertEqual(list(following), [0, 0, 1, -1, 2, -2])
            delay.reset()
            first = array("f", [1, -1])
            delay.process(first)
            self.assertEqual(list(first), [0, 0])

    def test_invalid_layout_and_size_preserve_stream(self):
        with self.open_delay() as delay:
            delay.process(array("f", [1, -1]))
            for block, exception in ((array("f", [1]), ValueError),
                                     (array("f", range(8)), ValueError),
                                     (memoryview(array("f", [1, -1])).toreadonly(), TypeError)):
                before = memoryview(block).tobytes()
                with self.subTest(block=block), self.assertRaises(exception):
                    delay.process(block)
                self.assertEqual(memoryview(block).tobytes(), before)
            last = array("f", [2, -2, 3, -3])
            delay.process(last)
            self.assertEqual(list(last), [0, 0, 1, -1])

    def test_close_after_exception_and_reject_copy(self):
        delay = self.open_delay()
        with self.assertRaisesRegex(ValueError, "test exception"):
            with delay:
                with self.assertRaises(TypeError):
                    copy.copy(delay)
                with self.assertRaises(TypeError):
                    copy.deepcopy(delay)
                raise ValueError("test exception")
        delay.close()
        with self.assertRaisesRegex(RuntimeError, "closed"):
            delay.process(array("f"))
        with self.assertRaisesRegex(RuntimeError, "closed"):
            delay.reset()

    def test_invalid_configuration(self):
        for options in ({"max_block_frames": 0}, {"channels": -1}, {"delay_frames": 1 << (ctypes.sizeof(ctypes.c_size_t) * 8)},
                        {"sample_rate_hz": float("nan")}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.open_delay(**options)

    def test_missing_delay_symbols(self):
        with patch("portable_dsp_native.load_library", return_value=object()):
            with self.assertRaisesRegex(RuntimeError, "does not expose the delay API"):
                self.open_delay()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
