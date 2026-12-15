# SPDX-License-Identifier: MIT
"""Device-free acceptance tests with authored QPC spans and non-executable stand-ins."""

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import check_wasapi_observation as observations
from check_wasapi_deadlines import budgets
from check_wasapi_trace import FORMAT, match


WINDOWS = {"clock": "windows-qpc", "frequencyHz": 10_000_000, "processId": 12, "threadId": 34,
           "ioControl": [10, 20], "waitControl": [30, 50], "dsp": [[100, 200], [300, 300], [400, 500]]}
FIXTURE = "gain-filter-delay"


def span(kind, start, end, *, process=12, thread=34):
    return {"kind": kind, "startQpc": start, "endQpc": end, "processId": process, "threadId": thread}


CONTROLS = [span("file-io", 11, 13), span("wait", 32, 47)]
TRACE = {"format": FORMAT, "clock": "windows-qpc", "frequencyHz": 10_000_000, "lostEvents": 0,
         "startQpc": 1, "endQpc": 600, "events": CONTROLS}


class WasapiTraceTests(unittest.TestCase):
    def test_selector_observation_requires_both_boundary_event_types(self):
        fixture = observations.CLAP_SELECTOR_FIXTURE
        observation = {
            "status": "observed", "fixture": fixture, "abiVersion": 1, "detectorChannels": 0,
            "renderBlocks": 7, "sampleRateHz": 48000, "channels": 2, "endpointBufferFrames": 480,
            "submittedFrames": 3360, "audioClockAdvance": 3360, "audioClockFrequency": 48000,
            "devicePeriod100ns": 100000, "streamLatency100ns": 100000, "zeroPaddingObservations": 0,
            "processingOverBlockDuration": 0, "maxProcessingUs": 3, "maxEventGapUs": 10000,
            "silentSubmission": True, "preparedPcmMatched": True, "callbackScope": "clap-process",
            "pluginId": observations.CLAP_PLUGIN_IDS[fixture], "clapVersion": [1, 2, 7],
            "selectorBlocks": {"main": 5, "alternate": 2, "deferredEvents": 2, "immediateEvents": 1},
        }
        self.assertEqual(observations.assess(observation, fixture, 7)["endpoint"], "observed")
        for field, invalid in (("main", 7), ("alternate", 0), ("deferredEvents", 1), ("immediateEvents", True)):
            counts = {**observation["selectorBlocks"], field: invalid}
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "expected switch events"):
                observations.assess({**observation, "selectorBlocks": counts}, fixture, 7)

    def test_half_open_boundaries_and_thread_identity(self):
        events = [*CONTROLS, span("wait", 90, 100), span("file-io", 200, 210),
                  span("wait", 299, 301), span("wait", 110, 120, thread=35),
                  span("file-io", 110, 120, process=13)]
        result = match(WINDOWS, {**TRACE, "events": events})
        self.assertEqual(result, {"matchedDspEvents": {"wait": 0, "file-io": 0}, "dspWindows": 3,
                                  "unresolvedDspWindows": 1, "realTime": "requires-check"})

    def test_spans_count_once_across_multiple_blocks(self):
        events = [*CONTROLS, span("wait", 150, 480), span("file-io", 409, 410)]
        result = match(WINDOWS, {**TRACE, "events": events})
        self.assertEqual(result["matchedDspEvents"], {"wait": 1, "file-io": 1})

    def test_insufficient_trace_evidence_is_refused(self):
        for mutation, message in (
            ({"lostEvents": 1}, "zero lost events"),
            ({"frequencyHz": 1}, "QPC clock"),
            ({"endQpc": 499}, "does not cover"),
            ({"events": CONTROLS[:1]}, "Missing positive controls: wait"),
            ({"events": [*CONTROLS, span("wait", 410, 410)]}, "Invalid QPC span"),
        ):
            with self.subTest(mutation=mutation), self.assertRaisesRegex(ValueError, message):
                match(WINDOWS, {**TRACE, **mutation})
        with self.assertRaisesRegex(ValueError, "No DSP windows were measurable"):
            match({**WINDOWS, "dsp": [[100, 100]]}, TRACE)

    def test_observation_windows_are_validated(self):
        observations.validate_trace_windows(WINDOWS, 3, True)
        for mutations in ({"dsp": [[100, 200]]}, {"dsp": [[100, 200], [199, 210], [400, 500]]},
                          {"waitControl": [30, 30]}, {"processId": True}):
            with self.subTest(mutations=mutations), self.assertRaises(ValueError):
                observations.validate_trace_windows({**WINDOWS, **mutations}, 3, True)

    def test_render_submission_counts_queue_and_dsp_separately(self):
        trace = {**WINDOWS, "frequencyHz": 1_000_000,
                 "dsp": [[150, 160], [550, 560], [1260, 1270]],
                 "render": [[90, 100, 440, 24], [500, 510, 1210, 24], [1250, 1260, 1300, 0]]}
        obs = {"sampleRateHz": 48000, "endpointBufferFrames": 48, "submittedFrames": 96,
               "minBlockFrames": 24, "maxBlockFrames": 48, "zeroPaddingObservations": 1}
        self.assertEqual(observations.assess_render_windows(trace, obs, 3),
                         {"windows": 3, "wakeToReleaseP99UsCeiling": 710, "wakeToReleaseMaxUsCeiling": 710,
                          "positivePaddingBudgetExceeded": 1, "zeroPaddingAtWake": 1})
        for replacement, message in (
            ([500, 510, 550, 24], "out of order"),
            ([500, 499, 1210, 24], "out of order"),
            ([500, 510, 1210, 48], "out of order"),
            ([500, 510, 1210, 23], "frame and padding counts"),
        ):
            with self.subTest(replacement=replacement), self.assertRaisesRegex(ValueError, message):
                observations.assess_render_windows({**trace,
                    "render": [trace["render"][0], replacement, trace["render"][2]]}, obs, 3)

    def test_budget_report_recomputes_dsp_overruns_at_the_client_rate(self):
        trace = {**WINDOWS, "frequencyHz": 1_000_000,
                 "dsp": [[150, 160], [550, 1080], [1260, 1270]],
                 "render": [[90, 100, 440, 24], [500, 510, 1210, 24], [1250, 1260, 1300, 0]]}
        obs = {"sampleRateHz": 48000, "endpointMixRateHz": 48000, "endpointBufferFrames": 48, "submittedFrames": 96,
               "renderBlocks": 3, "traceWindows": trace, "silentSubmission": True, "processingOverBlockDuration": 1,
               "minBlockFrames": 24, "maxBlockFrames": 48, "zeroPaddingObservations": 1}
        measured = budgets(obs)
        self.assertEqual(measured["dsp"], {"overBudgetBlocks": [2], "maxDurationUsCeiling": 530})
        self.assertEqual(measured["submission"]["estimatedQueueBudgetExceededBlocks"], [2])
        self.assertEqual(measured["submissionWarningsWithoutDspOverrun"], [3])
        self.assertEqual(measured["submission"]["minimumPositivePaddingMarginUsFloor"], -200)
        converted = budgets({**obs, "sampleRateHz": 44100, "processingOverBlockDuration": 0})
        self.assertEqual(converted["dsp"]["overBudgetBlocks"], [])
        self.assertEqual(converted["submissionWarningsWithoutDspOverrun"], [2, 3])
        self.assertEqual(converted["submission"]["minimumPositivePaddingMarginUsFloor"], -156)
        with self.assertRaisesRegex(ValueError, "reported DSP over-budget count differs"):
            budgets({**obs, "processingOverBlockDuration": 0})

    def test_hardware_position_uses_its_own_clock_and_keeps_failed_queries(self):
        trace = {"frequencyHz": 1_000_000, "render": [[9, 10, 11, 1], [19, 20, 21, 1], [29, 30, 31, 1]],
                 "deviceClock": [[1000, 99, 0], [0, 0, 1], [1480, 290, 0]]}
        measured = observations.assess_device_clock(trace)
        self.assertEqual(measured["status"], "advanced")
        self.assertEqual(measured["queryFailures"], {"0x00000001": 1})
        self.assertEqual(measured["maximumObservationGap100ns"], 191)
        self.assertEqual(measured["firstFrameAndQpc100ns"], [1000, 99])
        for bad in ([999, 290, 0], [1480, 98, 0], [1480, 302, 0], [2, 0, 1]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                observations.assess_device_clock({**trace, "deviceClock": trace["deviceClock"][:2] + [bad]})
        with self.assertRaisesRegex(ValueError, "one hardware position"):
            observations.assess_device_clock({**trace, "deviceClock": trace["deviceClock"][:2]})
        trace["deviceClock"][-1] = [1000, 99, 0]
        self.assertEqual(observations.assess_device_clock(trace)["status"], "insufficient-observation")

    def test_cli_checks_receipt_and_binary_identity(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            probe, library = root / "probe.bin", root / "library.bin"
            probe.write_bytes(b"synthetic probe identity\n")
            library.write_bytes(b"synthetic library identity\n")
            report_path, trace_path = root / "report.json", root / "trace.json"
            obs = {"status": "observed", "fixture": FIXTURE, "abiVersion": 1, "detectorChannels": 0,
                   "renderBlocks": 3, "sampleRateHz": 48000, "channels": 2, "endpointBufferFrames": 48,
                   "submittedFrames": 144, "audioClockAdvance": 144, "audioClockFrequency": 48000,
                   "devicePeriod100ns": 10000, "streamLatency100ns": 10000, "zeroPaddingObservations": 0,
                   "processingOverBlockDuration": 0, "maxProcessingUs": 10, "maxEventGapUs": 1000,
                   "silentSubmission": True, "preparedPcmMatched": True, "traceWindows": WINDOWS,
                   "ioObservation": {"method": "windows-process-io-counters", "scope": "process-during-dsp-windows",
                                     "blocks": 3, "readOperations": 0, "writeOperations": 0, "otherOperations": 0,
                                     "controlReadOperations": 1}}
            report = {"format": observations.FORMAT, "fixture": FIXTURE, "requestedBlocks": 3,
                      "requestedTraceWindows": True, "requestedIoObservation": True, "observation": obs,
                      "binaries": {"probe": observations.identify(probe), "library": observations.identify(library)},
                      "assessment": observations.assess(obs, FIXTURE, 3, observe_io=True, trace_windows=True)}
            trace_path.write_text(json.dumps(TRACE), encoding="utf-8")
            command = [sys.executable, "-B", str(Path(__file__).with_name("check_wasapi_trace.py")),
                       probe, library, report_path, trace_path]

            def run(payload):
                report_path.write_text(json.dumps(payload), encoding="utf-8")
                return subprocess.run(command, capture_output=True, text=True, timeout=10)

            result = run(report)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout), match(WINDOWS, TRACE))

            converted = copy.deepcopy(report)
            converted["requestedSampleRateHz"] = 44100
            converted["observation"].update(sampleRateHz=44100, endpointMixRateHz=48000,
                                            sharedModeRateConversion=True, minBlockFrames=47, maxBlockFrames=48,
                                            submittedFrames=143)
            result = run(converted)
            self.assertEqual(result.returncode, 0, result.stderr)
            for mutation in ({"sampleRateHz": 48000}, {"sharedModeRateConversion": False},
                             {"minBlockFrames": 48}, {"maxBlockFrames": 49}, {"submittedFrames": 144}):
                with self.subTest(mutation=mutation):
                    altered_observation = {**converted["observation"], **mutation}
                    result = run({**converted, "observation": altered_observation})
                    self.assertEqual(result.returncode, 1)
                    self.assertIn("client sample rate or measured block sizes", result.stderr)

            altered_report = copy.deepcopy(report)
            altered_report["assessment"]["realTime"] = "verified"
            result = run(altered_report)
            self.assertEqual(result.returncode, 1)
            self.assertIn("assessment does not match", result.stderr)

            clap = copy.deepcopy(report)
            clap["fixture"] = observations.CLAP_FIXTURE
            clap["binaries"]["module"] = clap["binaries"].pop("library")
            clap["observation"].update(fixture=observations.CLAP_FIXTURE, callbackScope="clap-process",
                                       pluginId=observations.CLAP_PLUGIN_ID, clapVersion=[1, 2, 7])
            clap["assessment"] = observations.assess(clap["observation"], clap["fixture"], 3,
                                                     observe_io=True, trace_windows=True)
            self.assertEqual(run(clap).returncode, 0)
            wrong_scope = {**clap["observation"], "callbackScope": "host-render"}
            self.assertIn("does not identify the stereo CLAP callback",
                          run({**clap, "observation": wrong_scope}).stderr)
            self.assertIn("library does not match", run({**clap, "binaries": report["binaries"]}).stderr)

            sidechain = {**clap["observation"], "fixture": observations.CLAP_SIDECHAIN_FIXTURE,
                         "pluginId": observations.CLAP_PLUGIN_IDS[observations.CLAP_SIDECHAIN_FIXTURE],
                         "detectorChannels": 1, "submittedFrames": 9000,
                         "endpointBufferFrames": 3000, "keyedFrames": 897}
            del sidechain["traceWindows"], sidechain["ioObservation"]
            self.assertEqual(observations.assess(sidechain, sidechain["fixture"], 3)["endpoint"], "observed")
            for invalid_keys in (0, 896, True):
                with self.subTest(keyedFrames=invalid_keys), self.assertRaisesRegex(ValueError, "sidechain bursts"):
                    observations.assess({**sidechain, "keyedFrames": invalid_keys}, sidechain["fixture"], 3)
            reference = root / "reference.bin"
            reference.write_bytes(b"synthetic reference library\n")
            bound = {**clap, "fixture": sidechain["fixture"], "observation": sidechain,
                     "requestedTraceWindows": False, "requestedIoObservation": False,
                     "binaries": {**clap["binaries"], "referenceLibrary": observations.identify(reference)},
                     "assessment": observations.assess(sidechain, sidechain["fixture"], 3)}
            observations.verify(probe, library, bound, reference_library=reference)
            with self.assertRaisesRegex(ValueError, "Provide the C ABI reference library"):
                observations.verify(probe, library, bound)
            reference.write_bytes(b"changed reference library\n")
            with self.assertRaisesRegex(ValueError, "library does not match"):
                observations.verify(probe, library, bound, reference_library=reference)

            library.write_bytes(b"different identity\n")
            result = run(report)
            self.assertEqual(result.returncode, 1)
            self.assertIn("library does not match", result.stderr)


if __name__ == "__main__":
    unittest.main()
