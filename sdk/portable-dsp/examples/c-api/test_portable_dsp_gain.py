# SPDX-License-Identifier: MIT
from array import array
import ctypes
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from portable_dsp_gain import FixedGain


class FixedGainTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gain = FixedGain(library_path)

    def test_processes_the_callers_buffer_in_place(self):
        samples = array("f", [0.5, -0.5, 1, -0.25])
        self.assertIsNone(self.gain.apply(samples, 0.5))
        self.assertEqual(list(samples), [0.25, -0.25, 0.5, -0.125])
        self.gain.apply(memoryview(samples)[1:3], -1)
        self.assertEqual(list(samples), [0.25, 0.25, -0.5, -0.125])
        native = (ctypes.c_float * 2)(1, -0.5)
        self.gain.apply(native, 0.5)
        self.assertEqual(list(native), [0.5, -0.25])

    def test_empty_and_invalid_gain(self):
        self.gain.apply(array("f"), 0.5)
        for value in (float("nan"), float("inf"), 1e100):
            samples = array("f", [0.5, -0.5])
            before = samples.tobytes()
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.gain.apply(samples, value)
            self.assertEqual(samples.tobytes(), before)

    def test_rejects_incompatible_buffers(self):
        samples = array("f", [0.5, -0.5, 1, -0.25])
        before = samples.tobytes()
        raw = bytearray(9)
        raw_address = ctypes.addressof(ctypes.c_char.from_buffer(raw))
        offset = 1 if raw_address % ctypes.alignment(ctypes.c_float) == 0 else 0
        misaligned = memoryview(raw)[offset:offset + 8].cast("f")
        for view in (b"\x00" * 8, memoryview(samples).toreadonly(), array("d", [1]),
                     memoryview(samples)[::2], memoryview(samples).cast("B").cast("f", shape=(2, 2)),
                     misaligned):
            with self.subTest(view=view), self.assertRaises(TypeError):
                self.gain.apply(view, 0.5)
        self.assertEqual(samples.tobytes(), before)

    def test_rejects_abi_mismatch_before_processing(self):
        with patch("portable_dsp_gain.ctypes.CDLL") as load:
            library = load.return_value
            library.portable_dsp_c_abi_version.return_value = 2
            with self.assertRaisesRegex(RuntimeError, "ABI 2"):
                FixedGain(library_path)
            self.assertEqual([call[0] for call in library.mock_calls], ["portable_dsp_c_abi_version"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
