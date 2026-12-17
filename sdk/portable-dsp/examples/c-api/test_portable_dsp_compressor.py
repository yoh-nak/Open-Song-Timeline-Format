# SPDX-License-Identifier: MIT
import argparse
from array import array
from copy import copy
from itertools import pairwise, repeat
import math
import sys
import unittest

from portable_dsp_compressor import Compressor, CompressorCurveEvent
from portable_dsp_native import load_library


class CompressorTests(unittest.TestCase):
    def test_linked_release_survives_block_boundaries_and_reset(self):
        with Compressor(library_path, sample_rate_hz=48000, max_block_frames=2, channels=2,
                        ratio=2, release_frames=3) as compressor:
            loud = array("f", [4, -2])
            quiet = array("f", [0.25, 0.125])
            compressor.process(loud)
            compressor.process(array("f"))
            compressor.process(quiet)
            self.assertEqual(list(loud), [2, -1])
            self.assertAlmostEqual(quiet[0], 0.14587759550284152, places=7)
            self.assertEqual(quiet[0], 2 * quiet[1])
            compressor.reset()
            quiet = array("f", [0.25, 0.125])
            compressor.process(quiet)
            self.assertEqual(list(quiet), [0.25, 0.125])

    def test_bad_block_preserves_buffer_and_envelope(self):
        with Compressor(library_path, sample_rate_hz=48000, max_block_frames=2, channels=2,
                        ratio=2, release_frames=3) as compressor:
            compressor.process(array("f", [4, -2]))
            bad = array("f", [16, 0, 1, math.nan])
            original = bad.tobytes()
            with self.assertRaises(ArithmeticError):
                compressor.process(bad)
            self.assertEqual(bad.tobytes(), original)
            for incomplete in (array("f", [1]), array("f", [0]) * 6):
                before = incomplete.tobytes()
                with self.assertRaises(ValueError):
                    compressor.process(incomplete)
                self.assertEqual(incomplete.tobytes(), before)
            with self.assertRaises(TypeError):
                compressor.process(memoryview(bytes(8)).cast("f"))
            quiet = array("f", [0.25, 0.125])
            compressor.process(quiet)
            self.assertAlmostEqual(quiet[0], 0.14587759550284152, places=7)

    def test_planar_stereo_keeps_linked_release_when_switching_layouts(self):
        with Compressor(library_path, sample_rate_hz=48000, max_block_frames=2, channels=2,
                        ratio=2, release_frames=3) as compressor:
            self.assertTrue(compressor.supports_planar)
            left, right = array("f", [4]), array("f", [-2])
            compressed_left = array("f", [99])
            compressor.process_planar((array("f"), array("f")))
            self.assertIsNone(compressor.process_planar((left, right), (compressed_left, right)))
            self.assertEqual((left[0], compressed_left[0], right[0]), (4, 2, -1))
            quiet = array("f", [.25, .125])
            compressor.process(quiet)
            self.assertAlmostEqual(quiet[0], 0.14587759550284152, places=7)
            self.assertEqual(quiet[0], 2 * quiet[1])
            compressor.reset()
            compressor.process_planar((left, right))
            self.assertEqual((left[0], right[0]), (2, -.5))

    def test_planar_rejections_preserve_output_and_envelope(self):
        with Compressor(library_path, sample_rate_hz=48000, max_block_frames=2, channels=2,
                        ratio=2, release_frames=3) as compressor:
            compressor.process(array("f", [4, -2]))
            sources = array("f", [16, 1]), array("f", [0, math.nan])
            left, right = array("f", [99, 98]), array("f", [97, 96])
            with self.assertRaises(ValueError):
                compressor.process_planar(sources, (left, left))
            with self.assertRaises(ArithmeticError):
                compressor.process_planar(sources, (left, right))
            self.assertEqual((list(left), list(right)), ([99, 98], [97, 96]))
            self.assertEqual(list(sources[0]), [16, 1])
            self.assertTrue(math.isnan(sources[1][1]))
            quiet = array("f", [.25, .125])
            compressor.process(quiet)
            self.assertAlmostEqual(quiet[0], 0.14587759550284152, places=7)

    def test_legacy_compressor_can_still_process_interleaved_audio(self):
        if library_without_planar is None:
            self.skipTest("Pass a compressor library predating planar processing.")
        with Compressor(library_without_planar, sample_rate_hz=48000, max_block_frames=1,
                        channels=2, ratio=2) as compressor:
            self.assertFalse(compressor.supports_planar)
            with self.assertRaisesRegex(RuntimeError, "does not expose planar compressor"):
                compressor.process_planar((array("f", [4]), array("f", [-2])))
            block = array("f", [4, -2])
            compressor.process(block)
            self.assertEqual(list(block), [2, -1])

    def test_sidechain_layout_switch_matches_whole_block(self):
        settings = dict(sample_rate_hz=48000, max_block_frames=3, channels=2, ratio=2, release_frames=3)
        with Compressor(library_path, **settings) as compressor, Compressor(library_path, **settings) as reference:
            self.assertTrue(compressor.supports_sidechain)
            self.assertTrue(compressor.supports_sidechain_planar)
            program = array("f", [0.5, -0.25] * 3)
            reference.process_sidechain(program, array("f", [0, -4, 0, 0, 1, -4]), detector_channels=2)
            mono = memoryview(array("f", [-4])).toreadonly()
            first = array("f", [0.5, -0.25])
            compressor.process_sidechain(first, mono)
            self.assertEqual(list(first), [0.25, -0.125])
            compressor.process_sidechain(array("f"), memoryview(array("f")).toreadonly())
            left, right, out_left = array("f", [0.5, 0.5]), array("f", [-0.25, -0.25]), array("f", [9, 9])
            key_left = array("f", [0, 1])
            key_right = memoryview(array("f", [0, -4])).toreadonly()
            compressor.process_sidechain_planar((left, right), (key_left, key_right), (out_left, right))
            self.assertEqual(list(first) + [out_left[0], right[0], out_left[1], right[1]], list(program))
            self.assertEqual((list(left), list(mono), list(key_left), list(key_right)),
                             ([0.5, 0.5], [-4], [0, 1], [0, -4]))

    def test_invalid_sidechain_preserves_program_and_detector_state(self):
        settings = dict(sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2, release_frames=3)
        with Compressor(library_path, **settings) as compressor, Compressor(library_path, **settings) as reference:
            for engine in (compressor, reference):
                engine.process_sidechain(array("f", [0.5, -0.25]), array("f", [4]))
            block = array("f", [0.5, -0.25] * 2)
            before = block.tobytes()
            with self.assertRaises(ValueError):
                compressor.process_sidechain(block, memoryview(block)[:2])
            with self.assertRaises(ValueError):
                compressor.process_sidechain(block, array("f", [0]))
            with self.assertRaises(TypeError):
                compressor.process_sidechain(memoryview(block).toreadonly(), array("f", [0, 0]))
            with self.assertRaises(TypeError):
                compressor.process_sidechain(block, memoryview(array("f", [0] * 4))[::2])
            with self.assertRaisesRegex(ValueError, "maximum frame count"):
                compressor.process_sidechain(array("f", [0] * 6), memoryview(array("f", [0] * 3)).toreadonly())
            self.assertEqual(block.tobytes(), before)
            planes = array("f", [0.5, 0.5]), array("f", [-0.25, -0.25])
            with self.assertRaises(ArithmeticError):
                compressor.process_sidechain_planar(planes, (array("f", [16, math.nan]),))
            with self.assertRaises(ValueError):
                compressor.process_sidechain_planar(planes, (array("f", [0]),))
            with self.assertRaises(ValueError):
                compressor.process_sidechain_planar(planes, (planes[1],))
            self.assertEqual(tuple(map(list, planes)), ([0.5, 0.5], [-0.25, -0.25]))
            compressor.process_sidechain_planar(planes, (array("f", [0, 0]),))
            reference.process_sidechain(block, array("f", [0, 0]))
            self.assertEqual([planes[0][0], planes[1][0], planes[0][1], planes[1][1]], list(block))

    def test_sidechain_curve_is_sample_accurate_and_persists(self):
        settings = dict(sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2,
                        threshold_db=20 * math.log10(0.25), max_events=2)
        with Compressor(library_path, **settings) as compressor:
            self.assertTrue(compressor.supports_sidechain_curve)
            inputs = array("f", [0.5, 0.5]), array("f", [-0.25, -0.25])
            outputs = array("f", [0, 0]), array("f", [0, 0])
            detector = (array("f", [1, 1]),)
            change = CompressorCurveEvent(1, 20 * math.log10(0.0625), 4)
            compressor.process_sidechain_planar(inputs, detector, outputs, events=iter((change,)))
            self.assertEqual(tuple(map(list, outputs)), ([0.25, 0.0625], [-0.125, -0.03125]))
            before = tuple(plane.tobytes() for plane in outputs)
            with self.assertRaises(ArithmeticError):
                compressor.process_sidechain_planar(inputs, (array("f", [1, math.nan]),), outputs,
                                                    events=(CompressorCurveEvent(0, 0, 1),))
            self.assertEqual(tuple(plane.tobytes() for plane in outputs), before)
            compressor.process_sidechain_planar(inputs, detector, outputs)
            self.assertEqual(tuple(map(list, outputs)), ([0.0625, 0.0625], [-0.03125, -0.03125]))

    def test_equal_elapsed_sidechain_times_across_rates_and_partitions(self):
        settings = (44100, 48000, 96000)
        for rate in settings:
            with self.subTest(sample_rate_hz=rate):
                ten_ms = rate // 100
                edit_frame, release_frame, frames = 2 * ten_ms, 3 * ten_ms, 6 * ten_ms
                # Place the edit both within a block and at offset zero in the split run.
                boundaries = (0, 137, edit_frame - 1, edit_frame, edit_frame + 1,
                              release_frame + 37, frames)
                key = array("f", [4]) * release_frame + array("f", [0]) * (frames - release_frame)
                program = (array("f", [0.5]) * frames, array("f", [-0.25]) * frames)
                detector = memoryview(key)
                sources = tuple(map(memoryview, program))

                def render(edges):
                    output = tuple(array("f", [0]) * frames for _ in sources)
                    targets = tuple(map(memoryview, output))
                    capacity = max(end - start for start, end in pairwise(edges))
                    with Compressor(library_path, sample_rate_hz=rate, max_block_frames=capacity,
                                    channels=2, ratio=2, attack_frames=ten_ms,
                                    release_frames=2 * ten_ms, max_events=1) as compressor:
                        for start, end in pairwise(edges):
                            events = ()
                            if start <= edit_frame < end:
                                events = (CompressorCurveEvent(edit_frame - start, 20 * math.log10(0.25), 2),)
                            compressor.process_sidechain_planar(
                                tuple(source[start:end] for source in sources), (detector[start:end],),
                                tuple(target[start:end] for target in targets), events=events)
                    return output

                whole = render((0, frames))
                split = render(boundaries)
                self.assertEqual(tuple(plane.tobytes() for plane in split),
                                 tuple(plane.tobytes() for plane in whole))
                attack_end = -4 * math.expm1(-3)
                for frame, (left, right) in enumerate(zip(*split, strict=True)):
                    if frame < release_frame:
                        envelope = -4 * math.expm1(-(frame + 1) / ten_ms)
                    else:
                        envelope = attack_end * math.exp(-(frame + 1 - release_frame) / (2 * ten_ms))
                    threshold = 1 if frame < edit_frame else 0.25
                    gain = min(1, math.sqrt(threshold / envelope))
                    self.assertAlmostEqual(left, 0.5 * gain, delta=5e-8, msg=f"Left frame {frame}")
                    self.assertEqual(right, -0.5 * left, f"Linked stereo frame {frame}")

    def test_sidechain_curve_rejects_invalid_events_before_writing(self):
        settings = dict(sample_rate_hz=48000, max_block_frames=2, channels=1, max_events=2)
        with Compressor(library_path, **settings) as compressor:
            plane = array("f", [0.5, 0.5])
            detector = (array("f", [1, 1]),)
            valid = CompressorCurveEvent(0, -18, 4)
            for events in (repeat(valid), (valid, valid), (CompressorCurveEvent(-1, -18, 4),),
                           (CompressorCurveEvent(2, -18, 4),), (CompressorCurveEvent(0, math.nan, 4),)):
                with self.subTest(events=events), self.assertRaises(ValueError):
                    compressor.process_sidechain_planar((plane,), detector, events=events)
            with self.assertRaises(TypeError):
                compressor.process_sidechain_planar((plane,), detector, events=((0, -18, 4),))
            self.assertEqual(list(plane), [0.5, 0.5])

    def test_legacy_compressor_still_accepts_planar_sidechain_without_curve(self):
        if library_without_curve is None:
            self.skipTest("Pass an ABI 1 library with planar sidechain processing that predates curve events.")
        settings = dict(sample_rate_hz=48000, max_block_frames=1, channels=1, ratio=2)
        with Compressor(library_without_curve, **settings) as compressor:
            self.assertTrue(compressor.supports_sidechain_planar)
            self.assertFalse(compressor.supports_sidechain_curve)
            block, detector = (array("f", [0.5]),), (array("f", [4]),)
            with self.assertRaisesRegex(RuntimeError, "max_events"):
                compressor.process_sidechain_planar(block, detector, events=(CompressorCurveEvent(0, -18, 4),))
            self.assertEqual(block[0][0], 0.5)
            compressor.process_sidechain_planar(block, detector)
            self.assertEqual(block[0][0], 0.25)
        with self.assertRaisesRegex(RuntimeError, "does not expose the compressor sidechain curve API"):
            Compressor(library_without_curve, **settings, max_events=1)

    def test_legacy_compressor_still_accepts_existing_calls_without_sidechain(self):
        if library_without_sidechain is None:
            self.skipTest("Pass an ABI 1 compressor library predating external sidechains.")
        with Compressor(library_without_sidechain, sample_rate_hz=48000, max_block_frames=1,
                        channels=2, ratio=2) as compressor:
            self.assertFalse(compressor.supports_sidechain)
            self.assertFalse(compressor.supports_sidechain_planar)
            block = array("f", [4, -2])
            with self.assertRaisesRegex(RuntimeError, "does not expose interleaved compressor sidechain"):
                compressor.process_sidechain(block, array("f", [4]))
            with self.assertRaisesRegex(RuntimeError, "does not expose planar compressor sidechain"):
                compressor.process_sidechain_planar((array("f", [4]), array("f", [-2])), (array("f", [4]),))
            self.assertEqual(list(block), [4, -2])
            compressor.process(block)
            self.assertEqual(list(block), [2, -1])
            if compressor.supports_planar:
                left, right = array("f", [4]), array("f", [-2])
                compressor.process_planar((left, right))
                self.assertEqual((left[0], right[0]), (2, -1))

    def test_rejects_invalid_settings_before_native_size_wrap(self):
        options = dict(sample_rate_hz=48000, max_block_frames=2, channels=2)
        for invalid in (dict(ratio=0), dict(threshold_db=math.nan), dict(attack_frames=-1),
                        dict(release_frames=1 << 128), dict(max_events=-1), dict(max_events=3)):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                Compressor(library_path, **options, **invalid)
        with self.assertRaises(TypeError):
            Compressor(library_path, **options, attack_frames=0.5)

    def test_handle_closes_on_exception_and_cannot_be_copied(self):
        compressor = Compressor(library_path, sample_rate_hz=48000, max_block_frames=1, channels=1)
        with self.assertRaisesRegex(ValueError, "caller"):
            with compressor:
                with self.assertRaises(TypeError):
                    copy(compressor)
                raise ValueError("caller")
        compressor.close()
        with self.assertRaisesRegex(RuntimeError, "closed"):
            compressor.reset()
        with self.assertRaisesRegex(RuntimeError, "closed"):
            compressor.process_planar((array("f"),))

    def test_reports_version_one_library_without_compressor_symbols(self):
        if legacy_library_path is None:
            self.skipTest("Pass an older ABI version 1 library to exercise missing symbols.")
        self.assertFalse(hasattr(load_library(legacy_library_path), "portable_dsp_c_compressor_create"))
        with self.assertRaisesRegex(RuntimeError, "does not expose the compressor API"):
            Compressor(legacy_library_path, sample_rate_hz=48000, max_block_frames=1, channels=1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check installed Portable DSP compressor libraries.")
    parser.add_argument("library_path")
    parser.add_argument("legacy_library_path", nargs="?", help="ABI 1 library without the compressor")
    parser.add_argument("--without-planar", help="ABI 1 compressor library without planar processing")
    parser.add_argument("--without-sidechain", help="ABI 1 compressor library without external sidechains")
    parser.add_argument("--without-curve", help="ABI 1 compressor library with planar sidechain but without curve events")
    args = parser.parse_args()
    library_path = args.library_path
    legacy_library_path = args.legacy_library_path
    library_without_planar = args.without_planar
    library_without_sidechain = args.without_sidechain
    library_without_curve = args.without_curve
    unittest.main(argv=[sys.argv[0]])
