# SPDX-License-Identifier: MIT
"""Verify multi-thread wait-trace correlation and incomplete-trace refusals."""

from copy import deepcopy
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from zipfile import ZipFile

from check_sidechain_callback_clock import callback_clock
from check_sidechain_wait_trace import (
    CONTROL_FORMAT, TRACE_FORMAT, match, match_gain, match_playback_observation, match_windows, playback,
)
from check_windows_wait_etw_control import verify as verify_etw_control
from normalize_windows_kernel_qpc import KERNEL_FORMAT, normalize, select_raw_kernel


def event(kind, pid, tid, start, end):
    return {"kind": kind, "processId": pid, "threadId": tid, "startQpc": start, "endQpc": end}


class ControlledEtwObservationTests(TestCase):
    def setUp(self):
        self.capture = {
            "clock": "windows-qpc", "frequencyHz": 10_000_000, "processId": 20,
            "startQpc": 100, "endQpc": 180, "lostEvents": 0, "lostBuffers": 0,
            "controls": {"threadId": 21, "wait": [101, 110], "file-io": [111, 120]},
            "markers": [
                [1, 21, 102], [2, 21, 109], [3, 21, 112], [4, 21, 119],
                [5, 21, 130], [7, 21, 131], [8, 21, 140], [9, 21, 141],
                [10, 21, 149], [11, 22, 151], [12, 22, 159], [6, 21, 170],
            ],
        }

    def test_controlled_etw_keeps_observer_and_callback_scope_distinct(self):
        result = verify_etw_control(self.capture, "test-etw-control")
        self.assertEqual(result["providerScope"], "controlled-application-markers")
        self.assertEqual(result["observation"]["matchedEvents"], {"wait": 1, "file-io": 1})
        self.assertEqual(result["observation"]["realTime"], "requires-check")

    def test_controlled_etw_refuses_lost_or_misattributed_evidence(self):
        worker = deepcopy(self.capture["markers"])
        worker[9][1] = worker[10][1] = 21
        for changes, message in (
            ({"lostBuffers": 1}, "zero lost"),
            ({"markers": self.capture["markers"][:-1]}, "complete ordered"),
            ({"markers": worker}, "separate thread"),
            ({"controls": self.capture["controls"] | {"wait": [103, 110]}}, "do not enclose"),
        ):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, message):
                verify_etw_control(self.capture | changes, "test-etw-control")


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

    def kernel_capture(self):
        common = {key: self.trace[key] for key in ("clock", "frequencyHz", "captureId", "startQpc", "endQpc")}
        return {
            **common, "format": KERNEL_FORMAT, "lostEvents": 0, "lostBuffers": 0,
            "streams": ["scheduler", "file-read"],
            "threads": [
                event("lifetime", 30, 31, 1, 15),
                event("lifetime", 20, 21, 19, 71),
                event("lifetime", 20, 22, 35, 55),
                event("lifetime", 20, 24, 19, 75),
            ],
            "events": [
                {"kind": "thread-waiting", "qpc": 4, "threadId": 31},
                {"kind": "thread-ready", "qpc": 6, "threadId": 31},
                {"kind": "read-start", "qpc": 9, "threadId": 31, "requestId": 8},
                {"kind": "read-complete", "qpc": 10, "threadId": 99, "requestId": 8},
                {"kind": "read-start", "qpc": 21, "threadId": 24, "requestId": 9},
                {"kind": "read-complete", "qpc": 24, "requestId": 9},
                {"kind": "thread-waiting", "qpc": 25, "threadId": 21},
                {"kind": "thread-ready", "qpc": 29, "threadId": 21},
                {"kind": "read-start", "qpc": 41, "threadId": 22, "requestId": 8},
                {"kind": "read-complete", "qpc": 46, "threadId": 24, "requestId": 8},
            ],
        }

    def raw_kernel_capture(self):
        capture = self.kernel_capture()
        ownership = [
            {"kind": kind, "qpc": row[field], "processId": row["processId"], "threadId": row["threadId"]}
            for row in capture["threads"]
            for kind, field in (("thread-rundown-start", "startQpc"), ("thread-rundown-end", "endQpc"))
        ]
        raw = {"format": "OSTF-Windows-Raw-Kernel-QPC-1", "clock": "windows-qpc",
               "frequencyHz": capture["frequencyHz"], "firstQpc": 1, "lastQpc": 91,
               "lostEvents": 0, "lostBuffers": 0,
               "events": sorted(ownership + capture["events"], key=lambda row: row["qpc"])}
        scope = {"format": "OSTF-Windows-Kernel-Selection-1", "captureId": capture["captureId"],
                 "startQpc": 1, "endQpc": capture["endQpc"], "threads": [
                     {"processId": row["processId"], "threadId": row["threadId"]} for row in capture["threads"]
                 ]}
        return raw, scope

    def test_replay_measured_windows_kernel_callback(self):
        path = Path(__file__).resolve().parents[1] / "fixtures/windows-kernel-callback-control.json"
        raw = path.read_bytes()
        self.assertEqual(sha256(raw.replace(b"\r\n", b"\n")).hexdigest(), "eb076ee6b48915621129e9e1317eb35e06d2fb7629a0333703773620782d8038")
        fixture = json.loads(raw)
        self.assertEqual(fixture["recordedLoss"], {"events": 0, "buffers": 0})
        measured = fixture["observation"]
        plugin = {"callbackClock": {**measured["callbackClock"], "windows": fixture["callbackWindows"]},
                  "callbackWindows": [row[:2] for row in fixture["callbackWindows"]]}
        identity = callback_clock(plugin)
        result = match_windows(identity, fixture["callbackWindows"], fixture["normalized"],
                               fixture["controls"], measured["format"])
        self.assertEqual(result, measured)
        self.assertEqual(result["matchedEvents"], {"wait": 2, "file-io": 1})
        self.assertEqual(result["otherThreadsInHost"]["events"], {"wait": 1, "file-io": 1})
        self.assertEqual(result["realTime"], "requires-check")

    def test_native_raw_selection_replays_wait_reads_and_controls(self):
        raw, scope = self.raw_kernel_capture()
        converted = normalize(select_raw_kernel(raw, scope))
        expected = normalize(self.kernel_capture() | {"startQpc": 1})
        self.assertEqual(converted, expected)
        self.assertEqual(match(self.plugin, converted, self.controls)["affectedProjectFrames"],
                         {"wait": [0], "file-io": [48]})

    def test_raw_ready_without_wait_does_not_add_a_blocking_interval(self):
        raw, scope = self.raw_kernel_capture()
        expected = normalize(select_raw_kernel(raw, scope))
        raw["events"].append({"kind": "thread-ready", "threadId": 22, "qpc": 37})
        raw["events"].sort(key=lambda row: row["qpc"])
        self.assertEqual(normalize(select_raw_kernel(raw, scope)), expected)

    def test_unselected_idle_thread_does_not_require_a_user_process_id(self):
        raw, scope = self.raw_kernel_capture()
        expected = normalize(select_raw_kernel(raw, scope))
        raw["events"].insert(0, {"kind": "thread-rundown-start", "qpc": 1, "threadId": 42})
        self.assertEqual(normalize(select_raw_kernel(raw, scope)), expected)
        scope["threads"].append({"processId": 20, "threadId": 42})
        with self.assertRaisesRegex(ValueError, "Invalid process or thread identity"):
            select_raw_kernel(raw, scope)

    def test_native_raw_selection_refuses_incomplete_and_misattributed_input(self):
        raw, scope = self.raw_kernel_capture()
        for changes, detail in (
            ({"lostEvents": 1}, "zero recorded loss"),
            ({"lastQpc": scope["endQpc"] - 1}, "outside the observed"),
            ({"events": [row for row in raw["events"] if row["kind"] != "read-start"]}, "does not contain both"),
            ({"events": [row for row in raw["events"] if row["kind"] != "thread-rundown-end"]}, "ownership is missing"),
            ({"events": [row | {"processId": 99} if row["kind"] == "thread-rundown-end"
                         and row["threadId"] == 22 else row for row in raw["events"]]}, "ownership is missing"),
        ):
            with self.subTest(detail=detail), self.assertRaisesRegex(ValueError, detail):
                select_raw_kernel(raw | changes, scope)
        with self.assertRaisesRegex(ValueError, "crosses the selection boundary"):
            select_raw_kernel(raw, scope | {"endQpc": 45})

    def test_decoded_kernel_events_use_initiator_identity_and_ready_time(self):
        trace = normalize(self.kernel_capture())
        result = match(self.plugin, trace, self.controls)
        self.assertIn(event("file-io", 20, 22, 41, 46), trace["events"])
        self.assertIn(event("wait", 20, 21, 25, 29), trace["events"])
        self.assertEqual(result["affectedProjectFrames"], {"wait": [0], "file-io": [48]})
        self.assertEqual(result["otherThreadsInHost"]["events"], {"wait": 0, "file-io": 1})
        self.assertEqual(result["eventScope"], "kernel-scheduler-wait-and-file-read")
        self.assertEqual(result["realTime"], "requires-check")

    def test_kernel_pairing_refuses_ambiguous_or_incomplete_evidence(self):
        capture = self.kernel_capture()
        captures = (
            (capture | {"lostBuffers": 1}, "zero recorded loss"),
            (capture | {"events": capture["events"][:-1]}, "unfinished"),
            (capture | {"events": capture["events"][1:]}, "Unpaired wait"),
            (capture | {"threads": capture["threads"] + [capture["threads"][0]]}, "thread ID is reused"),
            (capture | {"events": capture["events"][:9] + [
                {"kind": "read-start", "qpc": 42, "threadId": 22, "requestId": 8}
            ] + capture["events"][9:]}, "duplicated"),
        )
        for document, reason in captures:
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                normalize(document)

    def test_kernel_trace_requires_thread_coverage_for_entire_playback_window(self):
        capture = self.kernel_capture()
        capture["threads"][2]["endQpc"] = 49  # contains the read but not the complete callback
        with self.assertRaisesRegex(ValueError, "complete callback"):
            match(self.plugin, normalize(capture), self.controls)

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

    def test_host_background_io_is_separate_from_file_io_on_callback_thread(self):
        self.trace["events"].extend([
            event("file-io", 20, 24, 23, 27),
            event("file-io", 20, 21, 25, 45),  # callback thread for frame 0, concurrent at frame 48
            event("file-io", 30, 24, 43, 45),  # different process even though times overlap
            event("wait", 20, 24, 30, 39),     # no callback body active
            event("wait", 20, 24, 23, 27),
        ])
        result = match(self.plugin, self.trace, self.controls)
        self.assertEqual(result["matchedEvents"], {"wait": 0, "file-io": 1})
        self.assertEqual(result["affectedProjectFrames"], {"wait": [], "file-io": [0]})
        self.assertEqual(result["otherThreadsInHost"], {
            "events": {"wait": 1, "file-io": 2},
            "concurrentProjectFrames": {"wait": [0], "file-io": [0, 48]},
        })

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


class PlaybackWaitTraceTests(TestCase):
    def setUp(self):
        self.clock = {"clock": "windows-qpc", "frequencyHz": 10000000}
        self.raw = {
            "sampleRate": 48000, "omitted": 0,
            "callbackPcm": {"encoding": "float32-interleaved", "byteOrder": "little",
                            "channels": 2, "frames": 192, "activationFrames": 192, "written": True},
            "callbackTiming": {"omitted": 0, "blocks": [[64, 100, 1], [128, 100, 1]]},
            "playingTimeline": {"omitted": 0, "blocks": [[0, 0], [64, round(64 * (1 << 31) / 48000)]]},
            "callbackQpcSpans": {**self.clock, "complete": True, "processId": 20,
                "readControl": [23, 2, 6], "waitControl": [23, 7, 12],
                "blocks": [[21, 20, 30], [22, 40, 50]]},
        }
        self.raw_pcm = bytes(192 * 8)
        self.events = {**self.clock, "captureId": "event-control", "format": TRACE_FORMAT,
                       "lostEvents": 0, "startQpc": 0, "endQpc": 80, "collectedProcesses": [20],
                       "collectedKinds": ["wait", "file-io"], "events": [
                           event("file-io", 20, 23, 3, 4), event("wait", 20, 23, 8, 9),
                           event("file-io", 20, 22, 42, 44),
                       ]}
        self.samples = {"method": "windows-wct-sampled", "mutexControlObserved": True, "omitted": 0,
                        "processId": 20, "observerProcessId": 52, "frequencyHz": 10000000,
                        "samples": [[21, 29, 31, "blocked"], [22, 42, 44, "blocked"]]}

    def test_unequal_blocks_match_an_event_in_the_second_callback(self):
        result = playback(self.raw, self.raw_pcm, self.events)
        self.assertEqual(result["format"], "OSTF-Playback-External-Callback-Trace-1")
        self.assertEqual(result["affectedProjectFrames"], {"wait": [], "file-io": [64]})
        self.assertEqual(result["realTime"], "requires-check")

    def test_automation_attributes_kernel_events_only_to_selected_callbacks(self):
        examples = str(Path(__file__).resolve().parents[1])
        sys.path.insert(0, examples)
        check = import_module("check-clap-sidechain-automation-capture")
        selected = [(64, 64, 128, 100, 1)]
        covered = self.events | {
            "eventScope": "kernel-scheduler-wait-and-file-read",
            "threadCoverage": [event("lifetime", 20, tid, 0, 80) for tid in (21, 22, 23)],
            "events": self.events["events"] + [event("wait", 20, 21, 22, 24)],
        }
        with TemporaryDirectory() as directory:
            path = Path(directory, "kernel.json")
            raw = json.dumps(covered).encode()
            path.write_bytes(raw)
            result = check.verify_callback_observation(self.raw, selected, path, sampled=False)
            self.assertEqual(result["affectedProjectFrames"], {"wait": [], "file-io": [64]})
            self.assertEqual(result["externalSha256"], sha256(raw).hexdigest())
            self.assertEqual(result["realTime"], "requires-check")
            for bad, message in (
                (self.events, "requires normalized kernel"),
                (covered | {"threadCoverage": covered["threadCoverage"][2:]}, "complete callback"),
                (covered | {"lostEvents": 1}, "lost or unaccounted"),
            ):
                path.write_text(json.dumps(bad), encoding="utf-8")
                with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                    check.verify_callback_observation(self.raw, selected, path, sampled=False)

    def test_automation_normalizes_raw_kernel_for_the_recorded_process(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        check = import_module("check-clap-sidechain-automation-capture")
        events = [
            {"kind": "thread-start", "qpc": 1, "processId": 20, "threadId": tid}
            for tid in (21, 22, 23, 24)
        ] + [
            {"kind": "read-start", "qpc": 3, "threadId": 23, "requestId": 1},
            {"kind": "read-complete", "qpc": 4, "requestId": 1},
            {"kind": "thread-waiting", "qpc": 8, "threadId": 23},
            {"kind": "thread-ready", "qpc": 9, "threadId": 23},
            {"kind": "thread-waiting", "qpc": 22, "threadId": 21},
            {"kind": "thread-ready", "qpc": 24, "threadId": 21},
            {"kind": "read-start", "qpc": 42, "threadId": 22, "requestId": 2},
            {"kind": "read-start", "qpc": 43, "threadId": 24, "requestId": 3},
            {"kind": "read-complete", "qpc": 44, "requestId": 2},
            {"kind": "read-complete", "qpc": 45, "requestId": 3},
        ] + [
            {"kind": "thread-end", "qpc": 75, "processId": 20, "threadId": tid}
            for tid in (21, 22, 23, 24)
        ]
        raw = {**self.clock, "format": "OSTF-Windows-Raw-Kernel-QPC-1", "firstQpc": 1, "lastQpc": 80,
               "lostEvents": 0, "lostBuffers": 0, "events": events,
               "recording": {"captureId": "full-playback", "processId": 20, "fromQpc": 1, "toQpc": 79}}
        with TemporaryDirectory() as directory:
            path = Path(directory, "raw-kernel.json")
            path.write_text(json.dumps(raw), encoding="utf-8")
            selected = [(64, 64, 128, 100, 1)]
            result = check.verify_callback_observation(
                self.raw, selected, path, sampled=False, raw_kernel=True, background_threads=[24])
            self.assertEqual(result["affectedProjectFrames"], {"wait": [], "file-io": [64]})
            self.assertEqual(result["otherThreadsInHost"]["events"], {"wait": 0, "file-io": 1})
            for changes, message in (
                ({"recording": None}, "Expected a kernel export"),
                ({"recording": raw["recording"] | {"processId": 25}}, "identify the playback process"),
                ({"recording": raw["recording"] | {"toQpc": 49}}, "does not cover"),
                ({"lostBuffers": 1}, "zero recorded loss"),
            ):
                path.write_text(json.dumps(raw | changes), encoding="utf-8")
                with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, message):
                    check.verify_callback_observation(self.raw, selected, path, sampled=False, raw_kernel=True)

    def test_sample_is_attributed_only_inside_a_callback_on_its_thread(self):
        result = playback(self.raw, self.raw_pcm, self.samples, sampled=True)
        self.assertEqual(result["status"], "wait-observed")
        self.assertEqual(result["callbacksSampled"], 1)
        self.assertEqual(result["states"]["unattributed"], 1)
        self.assertEqual(result["findings"][0]["projectFrame"], 64)
        self.assertEqual(result["realTime"], "requires-check")

    def test_sample_outside_playback_cannot_prove_no_wait(self):
        self.samples["samples"] = [[21, 29, 31, "running"]]
        result = playback(self.raw, self.raw_pcm, self.samples, sampled=True)
        self.assertEqual(result["status"], "no-attributed-samples")
        self.assertEqual(result["realTime"], "requires-check")

    def test_selected_callbacks_exclude_an_observation_before_the_fixture(self):
        windows = [[64, 128, 22, 40, 50]]
        qpc = {**self.raw["callbackQpcSpans"], "windows": windows}
        blocks = [(64, 64, 128, 100, 1)]
        samples = {**self.samples, "samples": [[21, 22, 24, "blocked"], [22, 42, 44, "running"]]}
        result = match_playback_observation(qpc, blocks, samples, sampled=True)
        self.assertEqual(result["status"], "no-wait-in-sampled-windows")
        self.assertEqual(result["totalCallbacks"], 1)
        self.assertEqual(result["states"], {"running": 1, "blocked": 0, "unknown": 0, "unattributed": 1})
        self.assertEqual(result["realTime"], "requires-check")

    def test_observer_must_be_distinct_and_report_the_capture_clock(self):
        for changes in ({"observerProcessId": 20}, {"processId": 21}, {"frequencyHz": 9}):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, "independent samples"):
                playback(self.raw, self.raw_pcm, self.samples | changes, sampled=True)

    def test_targeted_wait_observation_verifies_the_declared_thread(self):
        samples = {**self.samples, "targetThreadId": 22, "samples": [[22, 42, 44, "blocked"]]}
        result = playback(self.raw, self.raw_pcm, samples, sampled=True)
        self.assertEqual(result["targetThreadId"], 22)
        self.assertEqual(result["status"], "wait-observed")
        self.assertEqual(result["realTime"], "requires-check")
        with self.assertRaisesRegex(ValueError, "different thread"):
            playback(self.raw, self.raw_pcm, samples | {"samples": self.samples["samples"]}, sampled=True)
        for thread in (None, False, 99):
            with self.subTest(thread=thread), self.assertRaisesRegex(ValueError, "selected callback thread"):
                playback(self.raw, self.raw_pcm, samples | {"targetThreadId": thread}, sampled=True)

    def test_live_seek_targeted_wait_observation_handles_a_thread_change(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        check = import_module("check-restored-sidechain-restart")
        before = [(0, 0, 64, 100, 1)]
        after = [(0, 64, 128, 100, 1)]
        groups = {"beforeSeek": before, "seekBoundary": before + after, "afterSeek": after}
        sample = {**self.samples, "targetThreadId": 22,
                  "samples": [[22, 42, 44, "blocked"], [22, 55, 75, "running"]]}
        with TemporaryDirectory() as directory:
            path = Path(directory, "seek-samples.json")
            path.write_text(json.dumps(sample), encoding="utf-8")
            result = check.sampled_waits(self.raw, groups, path)
            self.assertEqual(result["beforeSeek"]["status"], "no-attributed-samples")
            self.assertEqual(result["beforeSeek"]["timing"]["shortestSameThreadQueryQpcTicks"], None)
            self.assertEqual(result["seekBoundary"]["status"], "wait-observed")
            self.assertEqual(result["afterSeek"]["timing"], {
                "longestCallbackQpcTicks": 10, "shortestSameThreadQueryQpcTicks": 2,
                "sameThreadQueriesShortEnough": 1,
            })
            path.write_text(json.dumps(sample | {"targetThreadId": 99}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "selected callback thread"):
                check.sampled_waits(self.raw, groups, path)

    def test_pinned_independent_wct_trace_cannot_claim_wait_free_playback(self):
        fixture = Path(__file__).resolve().parents[1] / "fixtures" / "retained-preset-independent-wct.zip"
        self.assertEqual(sha256(fixture.read_bytes()).hexdigest(),
                         "f0152e0cc02022853f23926925d9354fa2daf364882efcf8664c223356c9216b")
        with ZipFile(fixture) as bundle:
            observed = json.loads(bundle.read("observation.json"))
            expected = {key: value for key, value in observed.items() if key != "inputs"}
            result = playback(json.loads(bundle.read("callback.json")), bundle.read("callback.f32"),
                              json.loads(bundle.read("samples.json")), sampled=True)
        reasons = result.pop("unattributedByReason")
        self.assertEqual(reasons, {"other-thread": 43, "outside-playback": 1,
                                   "crosses-callback-boundary": 0, "between-callbacks": 0})
        self.assertEqual(result, expected)
        self.assertEqual(result["status"], "no-attributed-samples")
        self.assertEqual(result["totalCallbacks"], 89)
        self.assertEqual(result["states"]["unattributed"], 44)

    def test_failed_callback_and_lost_external_events_are_refused(self):
        with self.assertRaisesRegex(ValueError, "lost or unaccounted"):
            playback(self.raw, self.raw_pcm, self.events | {"lostEvents": 1})
        self.raw["callbackTiming"]["blocks"][1][2] = 0
        with self.assertRaisesRegex(ValueError, "completed playback callbacks"):
            playback(self.raw, self.raw_pcm, self.events)


if __name__ == "__main__":
    main()
