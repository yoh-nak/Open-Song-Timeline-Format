# SPDX-License-Identifier: MIT
"""Check stream-clock diagnostics separately from copied-frame continuity."""

from importlib import import_module
import unittest

packet_clock = import_module("check-wasapi-packet-clock")


def receipt(rows, *, timestamp_errors=0):
    return {"processId": 1, "sampleRateHz": 48000, "channels": 2, "frames": 480 * len(rows),
            "packets": len(rows), "discontinuities": 0, "timestampErrors": timestamp_errors,
            "packetClock": {"version": 1, "omitted": 0, "rows": rows}}


class PacketClockTests(unittest.TestCase):
    def test_distinguishes_timestamp_overlap_from_copied_pcm_coverage(self):
        trace = receipt([[0, 480, 0, 0, 700000], [480, 480, 0, 480, 799700]])
        pcm = bytes(960 * 8)
        observation = packet_clock.inspect(trace, pcm, [0], device_window=(20, 900))
        self.assertEqual(observation["copiedFrames"], 960)
        device = observation["devicePositionWindow"]
        self.assertEqual(device["status"], "continuous")
        self.assertEqual(device["deviceFrameRange"], [20, 900])
        with self.assertRaisesRegex(packet_clock.PacketTimestampOverlap, "timestamp mapping overlaps"):
            packet_clock.compare_master(trace, pcm, observation["anchors"][0], pcm, 0, (0, 960))

    def test_device_window_distinguishes_position_gaps_flags_and_unobserved_position(self):
        pcm = bytes(1440 * 8)
        for second_position, expected in ((481, "device-position-gap"), (479, "device-position-overlap")):
            with self.subTest(second_position=second_position):
                trace = receipt([[0, 480, 0, 0, 700000], [480, 480, 0, second_position, 800000],
                                 [960, 480, 0, second_position + 480, 900000]])
                window = packet_clock.inspect(trace, pcm, device_window=(240, 1200))["devicePositionWindow"]
                self.assertEqual((window["status"], window["issueCodes"]), ("discontinuous", [expected]))
                self.assertIsNone(window["deviceFrameRange"])
        trace = receipt([[0, 480, 1, 0, 700000], [480, 480, 0, 480, 800000],
                         [960, 480, 1, 960, 900000]])
        trace["discontinuities"] = 1
        continuous = packet_clock.inspect(trace, pcm, device_window=(0, 960))["devicePositionWindow"]
        self.assertEqual(continuous["deviceFrameRange"], [0, 960])
        flagged = packet_clock.inspect(trace, pcm, device_window=(0, 961))["devicePositionWindow"]
        self.assertEqual(flagged["discontinuityBoundaries"], [960])
        self.assertEqual(flagged["status"], "discontinuous")
        trace = receipt([[0, 480, 0, 0, 700000], [480, 480, 4, 0, 0], [960, 480, 0, 0, 900000]],
                        timestamp_errors=1)
        unknown = packet_clock.inspect(trace, pcm, device_window=(240, 1200))["devicePositionWindow"]
        self.assertEqual(unknown["status"], "unverified")
        self.assertEqual(unknown["unreliablePositionPackets"], [480])
        self.assertEqual(unknown["issueCodes"], ["unreliable-device-position", "device-position-static"])

    def test_96_khz_packet_clock_maps_480_frames_to_five_milliseconds(self):
        trace = receipt([[0, 480, 2, 0, 700000], [480, 480, 0, 480, 750000]])
        trace["sampleRateHz"] = 96000
        pcm = bytes(960 * 8)
        observation = packet_clock.inspect(trace, pcm, [0])
        result = packet_clock.compare_master(trace, pcm, observation["anchors"][0], pcm, 0, (0, 960),
                                             require_continuity=True)
        self.assertTrue(result["continuity"]["matches"])
        self.assertEqual(result["equalFrames"], 960)

    def test_continuous_pcm_can_have_unflagged_device_and_qpc_gap(self):
        trace = receipt([[0, 480, 2, 0, 700000], [480, 480, 0, 960, 900000], [960, 480, 0, 1440, 1000000]])
        result = packet_clock.inspect(trace, bytes(1440 * 8), [500])
        self.assertEqual(result["devicePositionDifferences"], [{"copiedFrame": 480, "differenceFrames": 480}])
        self.assertEqual(result["qpcStepErrorFrames"], [0, 480])
        self.assertEqual(result["qpcStepsAtLeastOneFrame"], [{"copiedFrame": 480, "differenceFrames": 480}])
        self.assertEqual(result["anchors"], [{"copiedFrame": 500, "packetCopiedFrame": 480, "flags": 0,
                                              "deviceFrame": 980, "packetQpc100ns": 900000}])

    def test_qpc_master_mapping_preserves_gap_and_localizes_changed_pcm(self):
        trace = receipt([[0, 480, 2, 0, 700000], [480, 480, 0, 960, 900000], [960, 480, 0, 1440, 1000000]])
        pcm = bytearray(1440 * 8)
        pcm[700 * 8] = 1
        observation = packet_clock.inspect(trace, pcm, [0, 480, 960], 480)
        self.assertEqual([row["copiedCadenceErrorFrames"] for row in observation["anchorCadence"]], [0, 0, 0])
        self.assertEqual([row["qpcCadenceErrorFrames"] for row in observation["anchorCadence"]], [0, 480, 480])
        comparison = packet_clock.compare_master(trace, pcm, observation["anchors"][0], bytes(1920 * 8), 0, (0, 1920))
        self.assertEqual(comparison["unobservedMasterRanges"], [[480, 960]])
        self.assertEqual(comparison["equalFrames"], 1439)
        self.assertEqual(comparison["waveformDifferences"], [{"masterFrame": 1180, "copiedFrame": 700,
                                                            "differingFramesInPacket": 1}])
        self.assertNotIn("continuity", comparison)
        strict = packet_clock.compare_master(trace, pcm, observation["anchors"][0], bytes(1920 * 8), 0,
                                            (0, 1920), require_continuity=True)
        self.assertEqual(strict["continuity"]["issueCodes"],
                         ["master-window-unobserved-frames", "master-window-differing-pcm"])

    def test_master_gate_only_checks_discontinuities_inside_requested_window(self):
        pcm = bytes(1440 * 8)
        trace = receipt([[0, 480, 1, 0, 700000], [480, 480, 0, 480, 800000], [960, 480, 1, 960, 900000]])
        trace["discontinuities"] = 1
        anchor = packet_clock.inspect(trace, pcm, [100])["anchors"][0]
        for end, expected in ((960, True), (1440, False)):
            with self.subTest(end=end):
                outcome = packet_clock.compare_master(trace, pcm, anchor, pcm, 100, (50, end),
                                                      require_continuity=True)
                self.assertEqual(outcome["continuity"]["matches"], expected)
                self.assertEqual(outcome["differingFrames"], 0)
                self.assertEqual(outcome["unobservedMasterRanges"], [])
                self.assertEqual(outcome["continuity"]["flaggedBoundaries"],
                                 [] if expected else [{"masterFrame": 960, "copiedFrame": 960}])

    def test_constant_device_position_and_invalid_timestamp_do_not_imply_gap(self):
        trace = receipt([[0, 480, 0, 0, 700000], [480, 480, 4, 0, 0], [960, 480, 0, 0, 900000]],
                        timestamp_errors=1)
        result = packet_clock.inspect(trace, bytes(1440 * 8), [481])
        self.assertFalse(result["deviceClockAdvances"])
        self.assertEqual(result["devicePositionDifferences"], [])
        self.assertIsNone(result["qpcStepErrorFrames"])
        self.assertIsNone(result["anchors"][0]["deviceFrame"])
        self.assertIsNone(result["anchors"][0]["packetQpc100ns"])

    def test_acquisition_clock_reports_age_and_worker_delay_at_gap(self):
        trace = receipt([[0, 480, 0, 0, 100000, 11000], [480, 480, 0, 0, 300000, 35000]])
        trace["packetClock"].update(version=2, qpcFrequencyHz=1_000_000, waitMode="event", audioWakeups=2)
        result = packet_clock.inspect(trace, bytes(960 * 8))
        self.assertEqual(result["acquisition"], {
            "waitMode": "event", "audioWakeups": 2, "packetAgeMs": [1, 5], "largestAcquireStepMs": 24,
            "atQpcSteps": [{"copiedFrame": 480, "differenceFrames": 480, "packetAgeMs": 5, "acquireStepMs": 24}],
        })
        trace["packetClock"]["rows"][1][5] = 9000
        with self.assertRaisesRegex(ValueError, "monotonic"):
            packet_clock.inspect(trace, bytes(960 * 8))

    def test_ready_clock_binds_play_and_controlled_pause_between_reads(self):
        trace = receipt([[0, 480, 0, 0, 100000, 11000], [480, 480, 0, 0, 300000, 35000]])
        pause = {"requestedAfterFrames": 480, "requestedMs": 10, "copiedFrames": 480, "startQpc": 12000, "endQpc": 23000}
        clock = trace["packetClock"]
        clock.update(version=2, qpcFrequencyHz=1_000_000, waitMode="event", audioWakeups=2,
                     captureReadyQpc=8000, drainPause=pause)
        result = packet_clock.inspect(trace, bytes(960 * 8))
        self.assertEqual(result["acquisition"]["firstAcquisitionMsFromReady"], 3)
        self.assertEqual(result["acquisition"]["drainPause"]["observedMs"], 11)
        launch = {"captureReadyQpc": 8000, "qpcFrequencyHz": 1_000_000, "playSentQpc": 9000, "playReplyQpc": 10000}
        self.assertEqual(packet_clock.compare_launch_clock(clock, launch),
                         {"playSentMsFromReady": 1, "playReplyMsFromReady": 2})
        with self.assertRaisesRegex(ValueError, "follow capture readiness"):
            packet_clock.compare_launch_clock(clock, {**launch, "playSentQpc": 7999})
        pause["endQpc"] = 36000
        with self.assertRaisesRegex(ValueError, "overlaps packet acquisition"):
            packet_clock.inspect(trace, bytes(960 * 8))

    def test_refuses_bad_coverage_silent_sample_and_incomplete_packet_trace(self):
        pcm = bytes(960 * 8)
        with self.assertRaisesRegex(ValueError, "copied-frame order"):
            packet_clock.inspect(receipt([[0, 480, 0, 0, 0], [481, 480, 0, 480, 100000]]), pcm)
        trace = receipt([[0, 480, 2, 0, 0], [480, 480, 0, 480, 100000]])
        with self.assertRaisesRegex(ValueError, "silent"):
            packet_clock.inspect(trace, b"\x01" + pcm[1:])
        trace["packetClock"]["omitted"] = 1
        with self.assertRaisesRegex(ValueError, "complete packet-clock"):
            packet_clock.inspect(trace, pcm)


if __name__ == "__main__":
    unittest.main()
