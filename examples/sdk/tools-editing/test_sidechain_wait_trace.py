# SPDX-License-Identifier: MIT
"""Verify multi-thread wait-trace correlation and incomplete-trace refusals."""

from copy import deepcopy
from unittest import TestCase, main

from check_sidechain_wait_trace import CONTROL_FORMAT, TRACE_FORMAT, match, match_gain


def event(kind, pid, tid, start, end):
    return {"kind": kind, "processId": pid, "threadId": tid, "startQpc": start, "endQpc": end}


class SidechainWaitTraceTests(TestCase):
    def setUp(self):
        clock = {"clock": "windows-qpc", "frequencyHz": 10000000}
        self.plugin = {
            "sampleRateHz": 48000, "spans": [[0, 48, 0, 48, 200], [48, 48, 48, 48, 200], [96, 48, 96, 48, 200]],
            "callbackWindows": [[0, 48, 800], [48, 48, 800], [96, 48, 800]],
            "callbackClock": {**clock, "processId": 20,
                              "windows": [[0, 48, 21, 20, 30], [48, 48, 22, 40, 50], [96, 48, 21, 60, 70]]},
        }
        common = {**clock, "captureId": "test-system-trace"}
        self.controls = {**common, "format": CONTROL_FORMAT, "markers": {
            "wait": event("wait", 30, 31, 3, 7), "file-io": event("file-io", 30, 31, 8, 12),
        }}
        self.trace = {**common, "format": TRACE_FORMAT, "lostEvents": 0, "collectedProcesses": [20, 30],
                      "collectedKinds": ["wait", "file-io"], "startQpc": 0, "endQpc": 80,
                      "events": [event("wait", 30, 31, 4, 6), event("file-io", 30, 31, 9, 10)]}

    def test_event_can_cross_multiple_windows_but_is_counted_once(self):
        self.trace["events"].extend([
            event("wait", 20, 21, 25, 65),
            event("file-io", 20, 22, 45, 46),
            event("file-io", 20, 22, 22, 24),  # other thread at that time
            event("wait", 20, 21, 30, 40),  # touches the first window's exclusive end
            event("wait", 30, 21, 24, 26),  # same thread number, different process
        ])
        result = match(self.plugin, self.trace, self.controls)
        self.assertEqual(result["matchedEvents"], {"wait": 1, "file-io": 1})
        self.assertEqual(result["affectedProjectFrames"], {"wait": [0, 96], "file-io": [48]})
        self.assertEqual(result["realTime"], "requires-check")

    def test_valid_trace_can_have_no_overlapping_events(self):
        result = match(self.plugin, self.trace, self.controls)
        self.assertEqual(result["matchedEvents"], {"wait": 0, "file-io": 0})
        self.assertEqual(result["realTime"], "requires-check")

    def test_missing_coverage_or_controls_cannot_report_zero_events(self):
        for changes, detail in (
            ({"endQpc": 69}, "time range"),
            ({"lostEvents": 1}, "lost or unaccounted"),
            ({"collectedKinds": ["wait"]}, "must cover wait and file I/O"),
            ({"collectedProcesses": [30]}, "callback process"),
            ({"events": self.trace["events"][:1]}, "both marked positive controls"),
            ({"events": self.trace["events"] * 2}, "duplicated"),
            ({"captureId": "different-session"}, "one capture"),
        ):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, detail):
                match(self.plugin, self.trace | changes, self.controls)

    def test_control_cannot_be_relabelled_from_a_measured_callback(self):
        controls = deepcopy(self.controls)
        controls["markers"]["wait"] = event("wait", 20, 21, 21, 23)
        self.trace["events"].append(event("wait", 20, 21, 21, 23))
        with self.assertRaisesRegex(ValueError, "outside the measured callbacks"):
            match(self.plugin, self.trace, controls)

    def test_gain_matches_controls_on_activation_thread_and_events_on_playback_threads(self):
        qpc = {**self.plugin["callbackClock"], "readControl": [23, 2, 6], "waitControl": [23, 7, 12],
               "windows": [[0, 256, 21, 20, 30], [256, 256, 22, 40, 50]]}
        capture = {"restoredGain": {"callbacks": {"scope": "native-gain-insertion-output-on-dummy-device",
                   "runs": {"256": {"blockFrames": 256, "playingCallbacks": 2, "projectCoverage": [0, 512],
                                    "qpc": qpc}}}}}
        trace = {**self.trace, "collectedProcesses": [20], "events": [
            event("file-io", 20, 23, 4, 5), event("wait", 20, 23, 8, 10),
            event("wait", 20, 22, 42, 44), event("wait", 20, 21, 42, 44),
        ]}
        result = match_gain(capture, 256, trace)
        self.assertEqual(result["format"], "OSTF-Gain-External-Callback-Trace-1")
        self.assertEqual(result["affectedProjectFrames"], {"wait": [256], "file-io": []})
        with self.assertRaisesRegex(ValueError, "both marked positive controls"):
            match_gain(capture, 256, {**trace, "events": trace["events"][1:]})


if __name__ == "__main__":
    main()
