# SPDX-License-Identifier: MIT
"""Exercise level comparison separately from missing or shifted device frames."""

from importlib import import_module
import json
from math import log10
from pathlib import Path
from struct import iter_unpack, pack
from tempfile import TemporaryDirectory
import unittest

CHECK = import_module("check-vst3-sidechain-marked-wasapi")
HOSTS = import_module("compare-vst3-sidechain-marked-wasapi-hosts")


class MarkedWasapiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.expected = CHECK.fixture()
        cls.pcm = b"".join(pack("<ff", x * 0.25, 0) for (x,) in iter_unpack("<f", cls.expected))

    def analyze(self, data, endpoint_db=20 * log10(0.25), level_end=4000):
        receipt = {"playbackLevels": {"version": 1, "unavailable": 0,
                                      "rows": [[100, 101, endpoint_db, False, 1, False],
                                               [level_end, level_end + 1, endpoint_db, False, 1, False]]},
                   "packetClock": {"rows": [[0, len(data) // 8, 0, 0, 0, 1500]]}}
        return CHECK.endpoint_analysis(receipt, data, self.expected)

    def test_observed_gain_covers_every_frame(self):
        result = self.analyze(bytes(800) + self.pcm + bytes(800))
        self.assertEqual(result["fixtureAnchors"], result["matchedAnchors"])
        self.assertEqual(result["constantOffsetWindow"]["captureFrame"], 100)
        self.assertEqual(result["constantOffsetWindow"]["framesOutsideTolerance"], 0)

    def test_removed_frames_change_marker_offset(self):
        position = 480 * 110
        data = self.pcm[:position * 8] + self.pcm[(position + 96) * 8:]
        result = self.analyze(data)
        self.assertEqual(result["observedOffsetChanges"][0]["offsetDeltaFrames"], -96)
        self.assertIn(position, result["missingReferenceAnchors"])
        self.assertIsNone(result["constantOffsetWindow"])

    def test_sample_change_between_anchors_is_still_detected(self):
        position = 200 * 8
        data = self.pcm[:position] + bytes(8) + self.pcm[position + 8:]
        result = self.analyze(data)
        self.assertEqual(result["fixtureAnchors"], result["matchedAnchors"])
        self.assertEqual(result["constantOffsetWindow"]["framesOutsideTolerance"], 1)

    def test_incorrect_recorded_gain_does_not_fit_the_endpoint(self):
        result = self.analyze(self.pcm, endpoint_db=0)
        self.assertEqual(result["constantOffsetWindow"]["framesOutsideTolerance"], CHECK.FRAMES)

    def test_stale_level_samples_do_not_explain_the_endpoint(self):
        with self.assertRaisesRegex(ValueError, "do not span"):
            self.analyze(self.pcm, level_end=1000)

    def test_unflagged_timestamp_gap_is_reported_without_device_position(self):
        trace = {"qpcFrequency": 10_000_000, "blocks": [
            {"offset": i * 480, "qpcStart": 100_000 + i * 100_000} for i in range(4)]}
        receipt = {"sampleRateHz": 48000, "packetClock": {"version": 2, "qpcFrequencyHz": 10_000_000,
                   "rows": [[0, 480, 0, 0, 200_000, 210_000], [480, 480, 0, 0, 500_000, 510_000]]}}
        markers = {"firstMatchedPosition": [0, 0], "lastMatchedPosition": [1440, 480],
                   "observedOffsetChanges": [{"referenceFrame": 1440, "captureFrame": 480,
                                              "previousReferenceFrame": 0, "previousCaptureFrame": 0,
                                              "offsetDeltaFrames": -960}]}
        result = CHECK.correlate_clocks(trace, receipt, markers)
        shift, = result["positionShifts"]
        self.assertFalse(result["deviceClockAdvances"])
        self.assertEqual(shift["maxProcessorStartGapMs"], 10)
        self.assertEqual(shift["packetSteps"], [{"copiedFrame": 480, "flags": 0,
                                                "devicePositionStepFrames": None, "packetTimeStepFrames": 960}])
        trace["qpcFrequency"] *= 2
        with self.assertRaisesRegex(ValueError, "share a QPC frequency"):
            CHECK.correlate_clocks(trace, receipt, markers)

    def test_scope_allows_stopped_transport_only_after_reference(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            module, host, trace, pcm = (root / name for name in ("module", "host", "trace", "pcm"))
            module.write_bytes(b"fixture")
            verifier = CHECK.BASE.TRACE
            observation = {"nullAudio": False, "processes": [{"pid": 1}],
                           "module": verifier["PROBE"]["identity"](module),
                           "sampleRateHz": 48000, "frames": 2, "projectStartFrame": 4096}
            host.write_text(json.dumps(observation), encoding="utf-8")
            rows = [{"offset": i * 2, "frames": 2, "qpcStart": 10 + i * 10, "qpcEnd": 14 + i * 10,
                     "threadId": 1, "projectFrame": 4096 if i == 0 else 0, "processMode": 0, "playing": i == 0}
                    for i in range(2)]
            evidence = {"format": "OSTF-Vst3SidechainCallbackTrace-1", "processId": 1, "sampleRateHz": 48000,
                        "frames": 4, "omitted": 0, "qpcFrequency": 10_000_000, "blocks": rows}
            reference = pack("<ff", 0.25, -0.125)
            pcm.write_bytes(reference + bytes(8))
            trace.write_text(json.dumps(evidence), encoding="utf-8")
            result = verifier["verify_window"](host, module, trace, pcm, reference, software_only=False)
            self.assertEqual(result["callbackCount"], 1)
            rows[0]["playing"] = False
            trace.write_text(json.dumps(evidence), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "discontinuous realtime"):
                verifier["verify_window"](host, module, trace, pcm, reference, software_only=False)

    def test_leading_ramp_is_a_diagnostic_without_rewriting_reference(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            reference = pack("<8f", *([0.25] * 8))
            process = root / "process.f32le"
            process.write_bytes(b"".join(pack("<ff", 0.25 * min(1, i / 4), 0) for i in range(8)))
            call = {"processor": {"blockSizes": [4]},
                    "processMarkers": {"observedOffsetChanges": [], "firstMatchedPosition": [1, 1]}}
            result = HOSTS.leading_ramp(root, "process", call, reference)
            self.assertTrue(result["matchesOneBlockLinearRamp"])
            self.assertEqual(result["framesOutsideToleranceWithoutRamp"], 4)


if __name__ == "__main__":
    unittest.main()
