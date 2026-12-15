# SPDX-License-Identifier: MIT
"""Acceptance controls for the process-mix marker comparer."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_wasapi_marker import (DELAY, FRAME, GUARD, PEAK, PREROLL_FRAMES, SIDECHAIN, SOURCE_FRAMES,
                                STALL_BLOCK, STALL_MS, assess_capture, compare, correlate_capture_clock,
                                expected_marker)


class WasapiMarkerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.samples = b"".join(FRAME.pack(*pair) for pair in expected_marker())
        cls.silence = bytes(FRAME.size * GUARD)
        cls.capture = cls.silence + cls.samples + cls.silence

    def verify(self, capture):
        return compare(capture, len(capture) // FRAME.size)

    def test_match_with_silence_on_both_sides(self):
        result = self.verify(self.capture)
        self.assertEqual(result["firstMarkerFrame"], GUARD)
        self.assertEqual(result["sourceFramesMatched"], SOURCE_FRAMES)

    def test_at_44100_the_marker_uses_the_same_frame_sequence(self):
        result = compare(self.capture, len(self.capture) // FRAME.size, sample_rate=44100)
        self.assertEqual(result["sourceFramesMatched"], SOURCE_FRAMES)

    def test_sidechain_marker_refuses_an_unattenuated_pulse(self):
        samples = list(expected_marker(SIDECHAIN))
        self.assertEqual(abs(samples[32][0]), PEAK)
        self.assertEqual(samples[33], (0.0, 0.0))
        self.assertEqual(abs(samples[64][0]), PEAK / 2)
        for gain, expected in ((1, None), (2, "marker-relative frame 64")):
            left, right = samples[64]
            content = samples.copy()
            content[64] = (gain * left, gain * right)
            captured = self.silence + b"".join(FRAME.pack(*frame) for frame in content) + self.silence
            if expected:
                with self.assertRaisesRegex(ValueError, expected):
                    compare(captured, len(captured) // FRAME.size, fixture=SIDECHAIN)
            else:
                result = compare(captured, len(captured) // FRAME.size, fixture=SIDECHAIN)
                self.assertEqual(result["firstMarkerFrame"], GUARD)

    def test_marker_packet_clock_maps_fractional_qpc_and_stall_window(self):
        observation = {
            "processLoopback": {"sampleRateHz": 48000, "frames": 960, "packets": 2,
                                "packetPositions": [[0, 480, 1, 1000000], [480, 480, 0, 1100000]]},
            "traceWindows": {"frequencyHz": 1000000,
                             "deviceClock": [[2000, 1100000, 0], [0, 0, 1], [3000, 1200000, 0]]},
            "markerControl": {"qpc": [110020, 110021]},
        }
        result = correlate_capture_clock(observation, 481)
        self.assertEqual(result["estimatedSampleQpc100ns"], 1100208)
        self.assertEqual(result["hardwareAtOrBefore"], [2000, 1100000])
        self.assertEqual(result["hardwareAtOrAfter"], [3000, 1200000])
        self.assertTrue(result["estimatedSampleDuringStall"])
        self.assertIsNone(correlate_capture_clock(observation, 479)["hardwareAtOrBefore"])
        exact = correlate_capture_clock(observation, 480)
        self.assertEqual(exact["hardwareAtOrBefore"], exact["hardwareAtOrAfter"])
        self.assertFalse(exact["estimatedSampleDuringStall"])
        for bad in ([479, 480, 0, 1100000], [480, 480, 4, 1100000], [480, 479, 0, 1100000],
                    [480, 480, 0, 999999]):
            with self.subTest(packet=bad), self.assertRaises(ValueError):
                observation["processLoopback"]["packetPositions"][1] = bad
                correlate_capture_clock(observation, 481)

    def test_refuses_changed_channel(self):
        offset = (GUARD + DELAY + 32) * FRAME.size
        left, _ = FRAME.unpack_from(self.capture, offset)
        altered = self.capture[:offset] + FRAME.pack(left, left) + self.capture[offset + FRAME.size:]
        with self.assertRaisesRegex(ValueError, "marker-relative frame 35"):
            self.verify(altered)

    def test_refuses_one_dropped_frame_with_unchanged_file_length(self):
        offset = (GUARD + DELAY + 2) * FRAME.size
        altered = self.capture[:offset] + self.capture[offset + FRAME.size:] + bytes(FRAME.size)
        with self.assertRaisesRegex(ValueError, "marker-relative frame 34"):
            self.verify(altered)

    def test_refuses_missing_silence_and_empty_signal(self):
        for altered, reason in ((self.capture[FRAME.size:] + bytes(FRAME.size), "silence guards"),
                                (bytes(len(self.capture)), "did not contain")):
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                self.verify(altered)

    def test_stall_control_requires_nearby_pcm_difference_and_timing(self):
        blocks = 250
        source = (STALL_BLOCK - 1) * 480
        window_offset = source - PREROLL_FRAMES
        changes_at = (GUARD + window_offset + DELAY) * FRAME.size
        render, dsp = [], []
        for block in range(1, blocks + 1):
            wake = block * 10000 + (65000 if block > STALL_BLOCK else 0)
            begin = wake + (65000 if block == STALL_BLOCK else 0) + 100
            render.append([wake, wake, begin + 300, 0 if block == STALL_BLOCK else 480])
            dsp.append([begin, begin + 200])
        wake = render[STALL_BLOCK - 1][0]
        observation = {
            "status": "observed", "fixture": "gain-filter-delay", "abiVersion": 1, "detectorChannels": 0,
            "renderBlocks": blocks, "sampleRateHz": 48000, "channels": 2, "endpointBufferFrames": 960,
            "submittedFrames": (blocks + 1) * 480, "audioClockAdvance": blocks * 480,
            "audioClockFrequency": 48000, "devicePeriod100ns": 100000, "streamLatency100ns": 100000,
            "zeroPaddingObservations": 1, "processingOverBlockDuration": 0,
            "maxProcessingUs": 200, "maxEventGapUs": 75000, "silentSubmission": False, "preparedPcmMatched": True,
            "endpointMixRateHz": 48000, "sharedModeRateConversion": False,
            "minBlockFrames": 480, "maxBlockFrames": 960,
            "traceWindows": {"clock": "windows-qpc", "frequencyHz": 1000000, "processId": 1, "threadId": 2,
                             "waitControl": [1, 2], "render": render, "dsp": dsp},
            "processLoopback": {"frames": SOURCE_FRAMES + 2 * GUARD, "packets": 250, "discontinuitiesAfterFirst": 0,
                                "timestampErrors": 0, "markerFrames": SOURCE_FRAMES, "prerollFrames": PREROLL_FRAMES},
            "markerControl": {"block": STALL_BLOCK, "sourceFrameBeforeBlock": source, "sleepMs": STALL_MS,
                              "qpc": [wake + 10, wake + 65010]},
        }
        with TemporaryDirectory() as directory:
            capture = Path(directory) / "capture.f32le"
            capture.write_bytes(self.capture[:changes_at] + bytes(FRAME.size) + self.capture[changes_at + FRAME.size:])
            result = assess_capture(observation, blocks, capture, expect_control=True)["processMixMarker"]
            self.assertEqual(result["firstDifference"]["markerRelativeFrame"], window_offset + DELAY)
            self.assertFalse(result["samplesExactlyMatched"])
            with self.assertRaisesRegex(ValueError, "requested mode"):
                assess_capture(observation, blocks, capture)
            control = {**observation["markerControl"], "sourceFrameBeforeBlock": source + 480}
            with self.assertRaisesRegex(ValueError, "does not match the control"):
                assess_capture({**observation, "markerControl": control}, blocks, capture, expect_control=True)
            capture.write_bytes(self.capture)
            with self.assertRaisesRegex(ValueError, "did not produce"):
                assess_capture(observation, blocks, capture, expect_control=True)


if __name__ == "__main__":
    unittest.main()
