# SPDX-License-Identifier: MIT
"""Reject misplaced spans even when their total frame count is correct."""

from copy import deepcopy
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest

from check_sidechain_callback_clock import (
    block_partition, callback_activity, callback_clock, callback_period_budget, check_detector_tap, compare_hosts, history_gains,
    observed_activity, processor_period_budget, repeated_inputs, repeated_points,
)
from check_sidechain_daw_wave import float_wave, routed_wet


class SidechainCallbackClockTests(unittest.TestCase):
    def setUp(self):
        self.trace = {"sampleRateHz": 48000, "omitted": 0,
                      "spans": [[14, 1, 12, 4, 100], [15, 1, 12, 4, 100], [16, 3, 16, 5, 100]]}

    def test_sustained_fixture_repeats_both_inputs_and_offsets_automation(self):
        mono = struct.pack("<3000f", *([0.25] + [0.0] * 2999))
        stereo = struct.pack("<6000f", *([-0.5, 0.75] + [0.0] * 5998))
        manifest = {"frames": 3000, "sampleRateHz": 48000}
        inputs = {"program.wav": float_wave(stereo, 2, 48000), "detector.wav": float_wave(mono, 1, 48000)}
        self.assertEqual(repeated_inputs(manifest, inputs, 2),
                         {"program.wav": float_wave(stereo * 2, 2, 48000),
                          "detector.wav": float_wave(mono * 2, 1, 48000)})
        points = [{"frame": 0, "gainDb": 0}, {"frame": 1024, "gainDb": -6.0206}]
        self.assertEqual([point["frame"] for point in repeated_points(points, 3000, 2)], [0, 1024, 3000, 4024])
        for repeats in (0, 33, True):
            with self.subTest(repeats=repeats), self.assertRaisesRegex(ValueError, "between 1 and 32"):
                repeated_inputs(manifest, inputs, repeats)

    def test_in_span_seek_preserves_the_original_automation_ramp_before_the_cut(self):
        automation = {"interpolation": "linear-amplitude-per-block",
                      "points": [{"frame": 0, "gainDb": 0}, {"frame": 4, "gainDb": -12}]}
        prefix = history_gains(automation, 5, [5], 3)
        self.assertAlmostEqual(prefix[1], 1 + (10 ** (-12 / 20) - 1) / 4)
        self.assertNotEqual(prefix, history_gains(automation, 5, [3, 2], 3))

    def test_spans_can_be_clipped_to_either_end_of_the_capture(self):
        result = block_partition(self.trace, 14, 5, 48000, "adapter-sub-block")
        self.assertEqual(result["processorFrames"], [1, 1, 3])
        self.assertEqual(result["hostCallbacks"], [[12, 4], [16, 5]])
        self.assertEqual(result["processorCallsOverOwnFrameDuration"], 0)
        with self.assertRaisesRegex(ValueError, "sub-block"):
            block_partition(self.trace, 14, 5, 48000, "host-callback")

    def test_same_length_with_a_gap_or_overlap_is_refused(self):
        for moved in (14, 16):
            duplicate = deepcopy(self.trace)
            duplicate["spans"][1][0] = moved
            with self.subTest(moved=moved), self.assertRaisesRegex(ValueError, "discontinuous.*15"):
                block_partition(duplicate, 14, 5, 48000, "adapter-sub-block")

    def test_detector_observation_requires_its_authored_boundary_and_both_sample_planes(self):
        partition = block_partition(self.trace, 14, 5, 48000, "adapter-sub-block")
        automation = {"interpolation": "linear-amplitude-per-block",
                      "points": [{"frame": 0, "gainDb": 0}, {"frame": 2, "gainDb": -20}],
                      "blockFrames": {"offline": 5, "playback": [1, 1, 3]}}
        raw = struct.pack("<5f", 1, 1, 2, 3, 4)
        pairs = [1, 1, 1, 10 ** (-10 / 20), 2, 0.2, 3, 0.3, 4, 0.4]
        with TemporaryDirectory() as temporary:
            tap = Path(temporary) / "detector.f32le"
            tap.write_bytes(struct.pack("<10f", *pairs))
            result = check_detector_tap(tap, raw, automation, partition, 2)
            self.assertTrue(result["matches"])
            self.assertTrue(result["boundary"]["hostBlockStart"])
            self.assertEqual(result["boundary"]["projectFrame"], 16)
            with self.assertRaisesRegex(ValueError, "authored automation point"):
                check_detector_tap(tap, raw, automation, partition, 1)
            pairs[5] = 2
            tap.write_bytes(struct.pack("<10f", *pairs))
            result = check_detector_tap(tap, raw, automation, partition, 2)
            self.assertFalse(result["matches"])
            self.assertTrue(result["rawMatches"])
            self.assertEqual(result["firstDifferenceProjectFrame"], 16)

    def test_processor_period_combines_sub_blocks_but_not_different_callbacks(self):
        trace = {"sampleRateHz": 48000, "omitted": 0,
                 "spans": [[0, 24, 0, 48, 550000], [24, 24, 0, 48, 450000],
                           [48, 48, 48, 48, 990000]]}
        partition = block_partition(trace, 0, 96, 48000, "adapter-sub-block")
        self.assertEqual(partition["processorCallsOverOwnFrameDuration"], 1)
        self.assertEqual(processor_period_budget(trace)["status"], "met")
        trace["spans"][1][-1] += 1
        result = processor_period_budget(trace)
        self.assertEqual(result["status"], "processor-period-exceeded")
        self.assertEqual(result["overruns"], [{"projectFrame": 0, "hostFrames": 48,
                                               "observedFrames": 48, "observedProcessorNs": 1000001}])

    def test_partial_callbacks_cannot_establish_a_pass_but_can_prove_an_overrun(self):
        result = processor_period_budget(self.trace)
        self.assertEqual((result["status"], result["completeCallbacks"], result["partialCallbacks"]),
                         ("no-complete-callback", 0, 2))
        self.trace["spans"][0][-1] = 100000
        self.assertEqual(processor_period_budget(self.trace)["status"], "processor-period-exceeded")

    def test_callback_overrun_can_occur_outside_the_processor_spans(self):
        trace = {"sampleRateHz": 48000, "spans": [[0, 24, 0, 48, 200], [24, 24, 0, 48, 300],
                                                 [48, 24, 48, 48, 100]],
                 "callbackWindows": [[0, 48, 1_000_000], [48, 48, 1_000_001]]}
        self.assertEqual(processor_period_budget(trace)["status"], "met")
        report = callback_period_budget(trace)
        self.assertEqual(report["status"], "callback-period-exceeded")
        self.assertEqual(report["callbacks"], 2)
        self.assertEqual(report["overruns"], [{"projectFrame": 48, "hostFrames": 48, "elapsedNs": 1_000_001}])

    def test_callback_timing_rejects_missing_reordered_or_impossibly_short_windows(self):
        with self.assertRaisesRegex(ValueError, "no full plug-in"):
            callback_period_budget(self.trace)
        for rows, message in (
            ([[12, 4, 200]], "each observed parent block"),
            ([[16, 5, 100], [12, 4, 200]], "does not enclose"),
            ([[12, 4, 199], [16, 5, 100]], "does not enclose"),
        ):
            with self.subTest(rows=rows), self.assertRaisesRegex(ValueError, message):
                callback_period_budget({**self.trace, "callbackWindows": rows})

    def test_full_callback_activity_preserves_a_nonzero_process_counter(self):
        scope = ("plugin-callback-thread", "process-during-plugin-callback")
        report = {"heapScope": scope[0], "heapMethod": "msvc-debug-crt-hook", "ioScope": scope[1],
                  "ioMethod": "windows-process-io-counters", "controlAllocations": 1, "controlFrees": 1,
                  "controlReadOperations": 1, "spans": [[12, 4, 0, 0, 0, 0, 0], [16, 5, 0, 0, 0, 1, 0]]}
        windows = [[12, 4, 300], [16, 5, 220]]
        result = observed_activity(report, windows, *scope)
        self.assertEqual(result["status"], "activity-observed")
        self.assertEqual(result["counts"]["writeOperations"], 1)
        self.assertEqual(result["activeSpans"][0]["projectFrame"], 16)
        with self.assertRaisesRegex(ValueError, "different processor span"):
            observed_activity(report, list(reversed(windows)), *scope)
        with self.assertRaisesRegex(ValueError, "scopes and calibrated controls"):
            observed_activity(report, windows, "dsp-process-thread", "process-during-dsp-windows")

    def test_callback_clock_binds_ordered_qpc_windows_to_host_blocks(self):
        trace = {"callbackWindows": [[12, 4, 200], [16, 5, 100]],
                 "callbackClock": {"clock": "windows-qpc", "frequencyHz": 10_000_000, "processId": 109,
                                   "windows": [[12, 4, 111, 1200, 1205], [16, 5, 113, 1210, 1214]]}}
        report = callback_clock(trace)
        self.assertEqual(report["captureRangeQpc"], [1200, 1214])
        self.assertEqual(report["threadIds"], [111, 113])
        for field, value, detail in ((0, 17, "different timed callback"), (2, 0, "invalid thread"),
                                     (3, 1204, "overlaps")):
            broken = deepcopy(trace)
            broken["callbackClock"]["windows"][1][field] = value
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, detail):
                callback_clock(broken)

    def test_refuses_crossing_the_parent_boundary_or_dropped_records(self):
        trace = deepcopy(self.trace)
        trace["spans"][-1][2] = 15
        with self.assertRaisesRegex(ValueError, "overlaps or skips"):
            block_partition(trace, 14, 5, 48000, "adapter-sub-block")
        trace["spans"][-1][3] = 3
        with self.assertRaisesRegex(ValueError, "outside its host"):
            block_partition(trace, 14, 5, 48000, "adapter-sub-block")
        with self.assertRaisesRegex(ValueError, "complete callback trace"):
            block_partition({**self.trace, "omitted": 1}, 14, 5, 48000, "adapter-sub-block")

    def test_activity_requires_positive_controls_and_exact_span_alignment(self):
        self.assertEqual(callback_activity(self.trace)["status"], "not-supplied")
        self.trace["activity"] = {
            "heapScope": "dsp-process-thread", "heapMethod": "msvc-debug-crt-hook",
            "ioScope": "process-during-dsp-windows", "ioMethod": "windows-process-io-counters",
            "controlAllocations": 1, "controlFrees": 1, "controlReadOperations": 1,
            "spans": [span[:2] + [0, 0, 0, 0, 0] for span in self.trace["spans"]],
        }
        self.assertEqual(callback_activity(self.trace)["status"], "none-observed")
        self.trace["activity"]["spans"][2][4] = 2
        result = callback_activity(self.trace)
        self.assertEqual(result["status"], "activity-observed")
        self.assertEqual(result["activeSpans"][0]["projectFrame"], 16)
        self.assertEqual(result["counts"]["readOperations"], 2)
        self.trace["activity"]["spans"][2][0] += 1
        with self.assertRaisesRegex(ValueError, "different processor span"):
            callback_activity(self.trace)
        self.trace["activity"]["controlFrees"] = 0
        with self.assertRaisesRegex(ValueError, "calibrated controls"):
            callback_activity(self.trace)

    def test_compare_uses_reference_agreement_and_reports_pcm_identity_separately(self):
        first = {"hostExecutable": {"sha256": "a"}, "processorModule": {"sha256": "p"},
                 "sourceArchive": "source", "program": "program", "detector": "detector", "automation": "curve",
                 "partition": {"projectFrameRange": [14, 19]},
                 "playback": {"matches": True, "sampleRateHz": 48000, "output": {"sha256": "x"}}}
        second = deepcopy(first)
        with self.assertRaisesRegex(ValueError, "different host"):
            compare_hosts(first, second)
        second["hostExecutable"]["sha256"] = "b"
        second["playback"]["output"]["sha256"] = "y"
        report = compare_hosts(first, second)
        self.assertTrue(report["audioMatches"])
        self.assertTrue(report["sameProcessorModule"])
        self.assertFalse(report["identicalCapture"])
        with self.assertRaisesRegex(ValueError, "different processor module"):
            compare_hosts(first, second, require_distinct_modules=True)
        second["processorModule"]["sha256"] = "q"
        self.assertFalse(compare_hosts(first, second, require_distinct_modules=True)["sameProcessorModule"])
        second["playback"]["matches"] = False
        self.assertFalse(compare_hosts(first, second)["audioMatches"])
        second["automation"] = "other curve"
        with self.assertRaisesRegex(ValueError, "same source"):
            compare_hosts(first, second)

    def test_reset_model_preserves_boundary_position_and_drops_only_envelope_history(self):
        manifest = {"frames": 4, "processor": {"thresholdDbFs": -18, "ratio": 4, "releaseFrames": 2400}}
        files = {"program.wav": struct.pack("<8f", *([0.5, -0.25] * 4)),
                 "detector.wav": struct.pack("<4f", 0.75, 0, 0, 0)}
        route = {"tapPoint": "postFader", "detectorGainDb": -1}
        continuous = routed_wet(manifest, files, b"", route)
        restarted = routed_wet(manifest, files, b"", route, reset_before=[2])
        self.assertEqual(restarted[:16], continuous[:16])
        self.assertNotEqual(restarted[16:], continuous[16:])
        self.assertEqual(struct.unpack("<4f", restarted[16:]), (0.5, -0.25, 0.5, -0.25))


class CallbackWaitSampleTests(unittest.TestCase):
    def test_wait_sample_requires_matching_thread_and_entire_qpc_window(self):
        import check_sidechain_callback_clock as validator

        trace = {"callbackWindows": [[4096, 144, 100], [4240, 144, 100]],
                 "callbackClock": {"clock": "windows-qpc", "frequencyHz": 10_000_000, "processId": 42,
                                   "windows": [[4096, 144, 12, 100, 150], [4240, 144, 13, 200, 250]]},
                 "callbackWaitSamples": {"method": "windows-wct-sampled", "mutexControlObserved": True, "omitted": 0,
                                         "samples": [[13, 99, 100, "blocked"], [12, 100, 120, "running"],
                                                     [13, 130, 140, "blocked"], [99, 160, 170, "blocked"],
                                                     [13, 190, 210, "blocked"], [13, 220, 250, "blocked"]]}}
        report = validator.callback_wait_samples(trace)
        self.assertEqual(report["status"], "wait-observed")
        self.assertEqual(report["states"], {"running": 1, "blocked": 1, "unknown": 0, "unattributed": 4})
        self.assertEqual(report["callbacksSampled"], 2)
        self.assertEqual(report["unattributedByReason"], {"other-thread": 1, "outside-playback": 1,
                                                          "crosses-callback-boundary": 1, "between-callbacks": 1})
        finding, = report["findings"]
        self.assertEqual(finding["pointer"], "/callbackWaitSamples/samples/5")
        self.assertEqual(finding["projectFrame"], 4240)

        samples = trace["callbackWaitSamples"]
        samples["samples"].pop()
        self.assertEqual(validator.callback_wait_samples(trace)["status"], "no-wait-in-sampled-windows")
        del samples["samples"][1]
        self.assertEqual(validator.callback_wait_samples(trace)["status"], "no-attributed-samples")
        samples["mutexControlObserved"] = False
        self.assertEqual(validator.callback_wait_samples(trace)["status"], "inconclusive")


if __name__ == "__main__":
    unittest.main()
