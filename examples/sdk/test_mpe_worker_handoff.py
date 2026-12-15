# SPDX-License-Identifier: MIT
from importlib import import_module
from io import BytesIO
from struct import pack
import unittest
import wave

replay = import_module("check-mpe-worker-handoff")


class WorkerHandoffTests(unittest.TestCase):
    def setUp(self):
        frames = replay.WINDOW_END - replay.PREFIX
        payload = BytesIO()
        with wave.open(payload, "wb") as writer:
            writer.setparams((2, 2, 48000, frames, "NONE", "not compressed"))
            writer.writeframes(pack("<hh", 8192, -8192) * frames)
        self.window = payload.getvalue()
        self.capture = bytes(replay.PREFIX * 8) + pack("<ff", .25, -.25) * (3 * frames)
        self.routes = [{"frame": frame, "route": route}
                       for frame, route in ((3120, "live"), (6144, "retained"),
                                            (9000, "retained"), (9168, "prepared"))]
        self.worker = {"requestFrame": 7168, "readinessObservedFrame": 8192, "adoptedFrame": 9168,
                       "callbacks": 12, "minCallbackFrames": 1024, "maxCallbackFrames": 1024,
                       "peakCallbackNs": 60100, "workerNs": 295100, "overBlockPeriod": 0,
                       "timelineDiscontinuities": 0, "prefixPrepared": True, "prefixFrames": 3120}

    def test_requires_both_correct_audio_and_observed_route(self):
        self.assertEqual(replay.check(self.window, self.capture, self.worker, self.routes,
                                      late=False)["status"], "verified")
        self.routes[2]["route"] = "prepared"
        finding, = replay.check(self.window, self.capture, self.worker, self.routes, late=False)["diagnostics"]
        self.assertEqual(finding["code"], "worker-route-mismatch")

    def test_late_control_requires_entire_silent_third_pass(self):
        self.worker.update(requestFrame=10240, readinessObservedFrame=11264, adoptedFrame=0)
        self.routes[-1]["route"] = "silence"
        start = replay.SWITCH * 8
        capture = self.capture[:start] + bytes(len(self.capture) - start)
        result = replay.check(self.window, capture, self.worker, self.routes, late=True)
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["comparison"]["diagnostics"][0]["passNumber"], 3)
        for changed, code in ((capture[:-8], "worker-capture-length"),
                              (capture[:start] + pack("<ff", 0, .25) + capture[start + 8:],
                               "worker-late-control-pcm")):
            finding, = replay.check(self.window, changed, self.worker, self.routes, late=True)["diagnostics"]
            self.assertEqual(finding["code"], code)

    def test_refuses_late_readiness_and_observed_timing_violation(self):
        late = {**self.worker, "readinessObservedFrame": replay.SWITCH + 1}
        slow = {**self.worker, "overBlockPeriod": 1}
        for worker, code in ((late, "worker-switch-frame"), (slow, "worker-callback-observation")):
            finding, = replay.check(self.window, self.capture, worker, self.routes, late=False)["diagnostics"]
            self.assertEqual(finding["code"], code)

    def test_stale_release_pair_aligns_both_channels_to_admission(self):
        self.worker.update(admissionCode="stale-transport-event", admissionFrame=9168,
                           queuedGeneration=1, activeGeneration=3)
        control_worker = {**self.worker, "admissionCode": "accepted"}
        start = replay.SWITCH * 8
        control = self.capture[:start] + pack("<ff", .125, -.125) + self.capture[start + 8:]
        filtered = (self.capture, self.worker, self.routes)
        result = replay.check_admission_pair(self.window, filtered, (control, control_worker, self.routes))
        self.assertEqual(result["firstDifferenceFrameByChannel"], [9168, 9168])
        shifted = self.capture[:start + 8] + pack("<ff", .125, -.125) + self.capture[start + 16:]
        finding, = replay.check_admission_pair(self.window, filtered, (shifted, control_worker, self.routes))[
            "diagnostics"]
        self.assertEqual(finding["code"], "worker-admission-wave-boundary")
        wrong = {**control_worker, "queuedGeneration": 3}
        finding, = replay.check_admission_pair(self.window, filtered, (control, wrong, self.routes))["diagnostics"]
        self.assertEqual(finding["code"], "worker-admission-observation")

    def test_host_decision_requires_matching_native_midi_delivery(self):
        worker = {**self.worker, "admissionCode": "delegated", "externalRelease": True,
                  "receivedReleaseCount": 0, "receivedReleaseFrame": 0}
        control_worker = {**worker, "receivedReleaseCount": 1, "receivedReleaseFrame": 9168}
        decision = {"admissionFrame": 9168, "queuedGeneration": 1, "activeGeneration": 3,
                    "blockStartFrame": 8192, "sampleOffset": 976, "forwarded": False}
        control_decision = {**decision, "forwarded": True}
        start = replay.SWITCH * 8
        control = self.capture[:start] + pack("<ff", .125, -.125) + self.capture[start + 8:]
        filtered = (self.capture, worker, self.routes)
        unfiltered = (control, control_worker, self.routes)
        result = replay.check_admission_pair(self.window, filtered, unfiltered,
                                             host_decisions=(decision, control_decision))
        self.assertEqual(result["firstDifferenceFrameByChannel"], [9168, 9168])
        shifted = {**control_decision, "sampleOffset": 975}
        finding, = replay.check_admission_pair(self.window, filtered, unfiltered,
                                               host_decisions=(decision, shifted))["diagnostics"]
        self.assertEqual(finding["code"], "worker-host-decision")
        missing = (control, worker, self.routes)
        finding, = replay.check_admission_pair(self.window, filtered, missing,
                                               host_decisions=(decision, control_decision))["diagnostics"]
        self.assertEqual(finding["code"], "worker-host-midi-delivery")
