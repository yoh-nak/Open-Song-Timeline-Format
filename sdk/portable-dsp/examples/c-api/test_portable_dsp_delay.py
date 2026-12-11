# SPDX-License-Identifier: MIT
from array import array
from concurrent.futures import ThreadPoolExecutor
import copy
import ctypes
import sys
from threading import Barrier
import unittest
from unittest.mock import patch

from portable_dsp_delay import FixedDelay


class FixedDelayTests(unittest.TestCase):
    def open_delay(self, path=None, **overrides):
        options = {"sample_rate_hz": 48000, "max_block_frames": 3, "channels": 2, "delay_frames": 2}
        return FixedDelay(path or library_path, **(options | overrides))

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

    def test_parallel_handles_keep_independent_history(self):
        start_block = Barrier(3, timeout=10)
        block_frames = 4096

        def render(stream_index, delay_frames):
            with self.open_delay(delay_frames=delay_frames, max_block_frames=block_frames) as delay:
                stream_base = 1_000_000 * stream_index
                for block_index in range(16):
                    start_frame = block_index * block_frames
                    frames = range(start_frame, start_frame + block_frames)
                    source = [stream_base + frame for frame in frames]
                    expected = [
                        0 if frame < delay_frames else stream_base + frame - delay_frames
                        for frame in frames
                    ]
                    if block_index % 2 == 0:
                        interleaved = array("f", (sample for value in source for sample in (value, -value)))
                        start_block.wait()
                        delay.process(interleaved)
                        self.assertEqual(list(interleaved), [sample for value in expected for sample in (value, -value)])
                    else:
                        left = array("f", source)
                        right = array("f", (-value for value in source))
                        start_block.wait()
                        delay.process_planar((left, right))
                        self.assertEqual((list(left), list(right)), (expected, [-value for value in expected]))

        with ThreadPoolExecutor(max_workers=3) as executor:
            workers = [executor.submit(render, stream, frames) for stream, frames in enumerate((1, 2, 4), 1)]
            for worker in workers:
                worker.result()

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

    def test_channel_buffers_keep_history_across_layouts(self):
        with self.open_delay() as delay:
            self.assertTrue(delay.supports_planar)
            delay.process(array("f", [1, -1, 2, -2]))
            left = array("f", [3, 4])
            right = array("f", [-3, -4])
            delayed_right = array("f", [99, 99])
            delay.process_planar((array("f"), array("f")))
            delay.process_planar((left, right), (left, delayed_right))
            self.assertEqual(list(left), [1, 2])
            self.assertEqual(list(delayed_right), [-1, -2])
            self.assertEqual(list(right), [-3, -4])

            following = array("f", [5, -5])
            delay.process(following)
            self.assertEqual(list(following), [3, -3])
            left, right = array("f", [6, 7]), array("f", [-6, -7])
            delay.process_planar((left, right))
            self.assertEqual((list(left), list(right)), ([4, 5], [-4, -5]))

    def test_invalid_planes_preserve_history_and_audio(self):
        with self.open_delay() as delay:
            delay.process(array("f", [1, -1, 2, -2]))
            left = array("f", [3, 4, 99])
            right = array("f", [-3, -4, 99])
            output = array("f", [99, 99])
            sources = memoryview(left)[:2], memoryview(right)[:2]
            for inputs, outputs, exception in (
                ((sources[0],), None, ValueError),
                (sources, (output, array("f", [99])), ValueError),
                ((sources[0].toreadonly(), sources[1]), None, TypeError),
                (sources, (memoryview(left)[1:], output), ValueError),
                (sources, (output, output), ValueError),
                (sources, (sources[1], output), ValueError),
            ):
                with self.subTest(outputs=outputs), self.assertRaises(exception):
                    delay.process_planar(inputs, outputs)
            self.assertEqual(list(left), [3, 4, 99])
            self.assertEqual(list(right), [-3, -4, 99])
            self.assertEqual(list(output), [99, 99])
            delay.process_planar(sources)
            self.assertEqual(list(left), [1, 2, 99])
            self.assertEqual(list(right), [-1, -2, 99])

    def test_legacy_interleaved_delay(self):
        if legacy_library is None:
            self.skipTest("No ABI 1 library predating planar delay was supplied.")
        with self.open_delay(legacy_library) as delay:
            self.assertFalse(delay.supports_planar)
            samples = array("f", [1, -1, 2, -2, 3, -3])
            with self.assertRaisesRegex(RuntimeError, "does not expose planar delay"):
                delay.process_planar((array("f", [1]), array("f", [-1])))
            delay.process(samples)
            self.assertEqual(list(samples), [0, 0, 0, 0, 1, -1])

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
        with self.assertRaisesRegex(RuntimeError, "closed"):
            delay.process_planar((array("f"), array("f")))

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
    if not 2 <= len(sys.argv) <= 3:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [SHARED_LIBRARY_WITHOUT_PLANAR]")
    library_path = sys.argv[1]
    legacy_library = sys.argv[2] if len(sys.argv) == 3 else None
    unittest.main(argv=[sys.argv[0]])
