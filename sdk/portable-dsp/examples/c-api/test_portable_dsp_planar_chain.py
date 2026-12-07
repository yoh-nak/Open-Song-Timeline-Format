# SPDX-License-Identifier: MIT
"""Check the standalone host's filtered output and latency compensation."""

import argparse
from array import array
import sys
import unittest

from portable_dsp_low_pass import OnePoleLowPass
from portable_dsp_planar_chain import render_planar_chain
from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter


class PlanarChainTests(unittest.TestCase):
    def test_partitioned_stereo_matches_one_interleaved_render(self):
        left = array("f", [0, .5, 4, -4, .25, 0, 0])
        right = array("f", [.25, -.25, 0, 1, -.5, 0, 0])
        original = left.tobytes(), right.tobytes()
        interleaved = array("f", (sample for pair in zip(left, right, strict=True) for sample in pair))
        stream = {"sample_rate_hz": 48000, "channels": 2, "max_block_frames": len(left)}
        with OnePoleLowPass(current_library, cutoff_hz=12000, **stream) as low_pass:
            low_pass.process(interleaved)
        with LookaheadSamplePeakLimiter(
            current_library, lookahead_frames=2, max_history_bytes=1024, release_frames=3, **stream,
        ) as limiter:
            limiter.process(interleaved)
            tail = array("f", [0]) * 4
            self.assertEqual(limiter.drain(tail), 2)
            self.assertEqual(limiter.drain(array("f", [99, 99])), 0)
            interleaved.extend(tail)
            del interleaved[:2 * limiter.latency_frames]

        expected_left, expected_right = interleaved[::2], interleaved[1::2]
        self.assertEqual(max(map(abs, interleaved)), 1.0)
        for block_frames in (1, 2, 3, 5, 8):
            with self.subTest(block_frames=block_frames):
                actual_left, actual_right = render_planar_chain(
                    current_library, left, right, block_frames=block_frames,
                )
                self.assertEqual(actual_left.tobytes(), expected_left.tobytes())
                self.assertEqual(actual_right.tobytes(), expected_right.tobytes())
                self.assertEqual(len(actual_left), len(left))
        self.assertEqual((left.tobytes(), right.tobytes()), original)

    def test_empty_and_shorter_than_lookahead(self):
        empty = array("f")
        self.assertEqual(render_planar_chain(current_library, (), ()), (empty, empty))
        left, right = render_planar_chain(current_library, (4,), (-2,), block_frames=1)
        self.assertEqual((list(left), list(right)), ([1], [-.5]))

    def test_invalid_stereo_input(self):
        for left, right, block_frames in (((1,), (), 1), ((float("nan"),), (0,), 1), ((), (), 0)):
            with self.subTest(left=left, right=right, block_frames=block_frames), self.assertRaises(ValueError):
                render_planar_chain(current_library, left, right, block_frames=block_frames)

    def test_legacy_library_reports_missing_planar_chain(self):
        if legacy_library is None:
            self.skipTest("Pass an older ABI 1 library with interleaved-only processors.")
        with self.assertRaisesRegex(RuntimeError, "requires planar low-pass"):
            render_planar_chain(legacy_library, (1,), (-1,))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current_library")
    parser.add_argument("legacy_library", nargs="?")
    args = parser.parse_args()
    current_library, legacy_library = args.current_library, args.legacy_library
    unittest.main(argv=[sys.argv[0]])
