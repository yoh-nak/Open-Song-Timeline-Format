"""Check the distinction between byte equality and output-level agreement."""

from importlib import import_module
import json
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

CHECK = import_module("check-vst3-native-id-device")
RESTART = import_module("check-vst3-native-id-restart")
HANDOFF = import_module("check-vst3-live-handoff-device")
HOST_SEEK = import_module("check-vst3-host-seek-device")
MASTER = import_module("check-vst3-host-seek-master")


def capture(level_db, output):
    process = pack("<2f", .25, -.125) * CHECK.FRAMES
    endpoint = pack("<2f", *output) * CHECK.FRAMES
    report = {"process": {"outputLevelDb": 0}, "endpoint": {"outputLevelDb": level_db}}
    return {"runs": [report, report]}, [{"process": process, "endpoint": endpoint}] * 2


class DeviceNativeIdTests(unittest.TestCase):
    def test_each_endpoint_is_compared_at_its_recorded_level(self):
        primary = capture(0, (.25, -.125))
        peer = capture(20, (2.5, -1.25))
        comparison = CHECK.compare_playback([primary, peer])
        self.assertTrue(comparison["process"]["samePcmBytes"])
        self.assertFalse(comparison["endpoint"]["samePcmBytes"])
        self.assertEqual(comparison["endpoint"]["levelAdjustedMaxAbsoluteDifference"], 0)

    def test_endpoint_at_wrong_recorded_level_is_refused(self):
        primary = capture(0, (.25, -.125))
        peer = capture(10, (2.5, -1.25))
        with self.assertRaisesRegex(ValueError, "endpoint windows differ"):
            CHECK.compare_playback([primary, peer])

    def test_host_and_project_digests_cannot_be_disguised_by_reported_size(self):
        def observation(host_sha, project_sha, size, pid):
            run = {"host": {"sha256": host_sha, "byteLength": size},
                   "savedProject": {"sha256": project_sha, "byteLength": size},
                   "processId": pid}
            return {"runs": [run, {**run, "processId": pid + 1}]}, []

        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            for host_sha, project_sha in (("a" * 64, "3" * 64), ("b" * 64, "2" * 64)):
                with (
                        self.subTest(host_sha=host_sha, project_sha=project_sha),
                        patch.object(CHECK, "layout", return_value=(CHECK.ROLES, CHECK.PROJECTS)),
                        patch.object(CHECK, "identity", return_value={}),
                        patch.object(CHECK, "verify_host", side_effect=[
                            observation("a" * 64, "2" * 64, 100, 1),
                            observation(host_sha, project_sha, 101, 3),
                        ])):
                    with self.assertRaisesRegex(ValueError, "distinct host binaries and saved projects"):
                        CHECK.verify(root)


class RestartClockTests(unittest.TestCase):
    def test_cancelled_worker_prefix_is_partial_and_never_publishes(self):
        decisions = [
            dict(renderFrame=15872, hostFrame=17760, targetFrame=20832, requestedGeneration=2,
                 activeGeneration=1, sourceBefore=15872, sourceAfter=15872, slot=1, status="requested"),
            dict(renderFrame=17408, hostFrame=10128, targetFrame=13200, requestedGeneration=3,
                 activeGeneration=1, sourceBefore=17408, sourceAfter=17408, slot=1, status="requested"),
            dict(renderFrame=20480, hostFrame=13200, targetFrame=13200, requestedGeneration=3,
                 activeGeneration=3, sourceBefore=20480, sourceAfter=13200, slot=2, status="accepted"),
        ]
        preparations = [
            dict(generation=2, targetFrame=20832, preparedFrames=12288, slot=2, status="cancelled"),
            dict(generation=3, targetFrame=13200, preparedFrames=13200, slot=2, status="published"),
        ]
        handoff = dict(format="OSTF-Vst3HostSeekHandoff-1", processId=30, sampleRateHz=48000,
                       receipts=1, omitted=0, decisions=decisions, preparations=preparations, preparationOmitted=0)
        blocks = {row["renderFrame"]: 256 for row in decisions}
        self.assertEqual(HOST_SEEK.schedule(handoff, 30, blocks), [(0, 0), (20480, 13200)])
        self.assertEqual(HOST_SEEK.preparation_prefixes(handoff), [12288, 13200])
        preparations[1]["preparedFrames"] -= 128
        with self.assertRaisesRegex(ValueError, "complete preparation"):
            HOST_SEEK.preparation_prefixes(handoff)
        preparations[1]["preparedFrames"] += 128
        preparations[0]["preparedFrames"] = 20832
        with self.assertRaisesRegex(ValueError, "partial cancellation"):
            HOST_SEEK.preparation_prefixes(handoff)
        handoff["receipts"] = 2
        with self.assertRaisesRegex(ValueError, "reclaimed"):
            HOST_SEEK.schedule(handoff, 30, blocks)

    def test_host_seek_replay_rejects_stale_adoption_and_missed_boundary(self):
        frames = [
            (16320, 17760, 23520, 2, 1, 16320, 1, "requested"),
            (22080, 10128, 15888, 3, 1, 22080, 1, "requested"),
            (22560, 10608, 15888, 3, 1, 22560, 1, "stale-seek-generation"),
            (27840, 15888, 15888, 3, 3, 15888, 2, "accepted"),
        ]
        decisions = [
            dict(renderFrame=render, hostFrame=host, targetFrame=target, requestedGeneration=request,
                 activeGeneration=active, sourceBefore=render, sourceAfter=source, slot=slot, status=status)
            for render, host, target, request, active, source, slot, status in frames
        ]
        blocks = {row["renderFrame"]: 480 for row in decisions}
        handoff = dict(format="OSTF-Vst3HostSeekHandoff-1", processId=30, sampleRateHz=48000,
                       receipts=2, omitted=0, decisions=decisions)
        self.assertEqual(HOST_SEEK.schedule(handoff, 30, blocks), [(0, 0), (27840, 15888)])
        decisions[2]["activeGeneration"] = 2
        with self.assertRaisesRegex(ValueError, "wrong generation"):
            HOST_SEEK.schedule(handoff, 30, blocks)
        decisions[2]["activeGeneration"] = 1
        decisions[3].update(renderFrame=28320, hostFrame=16368)
        blocks[28320] = 480
        with self.assertRaisesRegex(ValueError, "exact latest boundary"):
            HOST_SEEK.schedule(handoff, 30, blocks)
        decisions[3].update(status="seek-target-missed-boundary", sourceBefore=28320, sourceAfter=28320,
                            activeGeneration=1, slot=1)
        with self.assertRaisesRegex(ValueError, "supersede"):
            HOST_SEEK.schedule(handoff, 30, blocks)
        self.assertEqual(HOST_SEEK.schedule(handoff, 30, blocks, allow_missed=True), [(0, 0)])

    def test_master_comparison_reports_disjoint_half_open_spans(self):
        expected = [(0.0, 0.0), (.5, -.5), (.25, .5), (-.5, .25), (0.0, 0.0), (.25, 0.0)]
        observed = [(0.0, 0.0), (.25, -.25), (0, .25), (0, .125), (0.0, 0.0), (.25, 0.0)]
        self.assertEqual(MASTER.difference(expected, observed, .5), {
            "maxAbsoluteError": .25, "differentFrames": 3, "differenceSpans": [[2, 4], [5, 6]],
        })

    def test_positions_use_absolute_rounded_device_frames(self):
        timeline = RESTART.Timeline(44100)
        self.assertEqual(timeline.lead, 11025)
        self.assertEqual(timeline.frames, 9188)
        self.assertEqual(timeline.events, [(11025, 0, 17), (13230, 0, 23), (14333, 4, 17),
                                           (15435, 1, 17), (17640, 1, 23)])
        self.assertEqual(RESTART.Timeline(48000).events,
                         [(12000, 0, 17), (14400, 0, 23), (15600, 4, 17), (16800, 1, 17), (19200, 1, 23)])
        self.assertEqual(RESTART.convert_frame(12005, 44100), 11030)

    def test_running_clock_changes_only_at_acceptance(self):
        fixture_rows = [
            (14400, 14400, 14400, 1, 1, "seek-target-not-ready"),
            (15840, 15840, 16000, 2, 2, "accepted"),
            (21600, 21760, 21760, 2, 2, "seek-target-not-ready"),
            (23040, 23200, 14400, 3, 1, "accepted"),
        ]
        keys = ("hostFrame", "sourceBefore", "sourceAfter", "generation", "slot", "status")
        handoff = {"format": "OSTF-Vst3LiveSeekHandoff-1", "processId": 1, "sampleRateHz": 48000, "receipts": 2,
                   "decisions": [dict(zip(keys, row, strict=True)) for row in fixture_rows]}
        self.assertEqual(HANDOFF.schedule(handoff, 1), [(0, 0), (15840, 16000), (23040, 14400)])
        handoff["decisions"][2]["sourceAfter"] = 14400
        with self.assertRaisesRegex(ValueError, "wrong source frame"):
            HANDOFF.schedule(handoff, 1)


class ActivityTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.path = Path(scratch.name) / "activity.json"
        self.activity = {"format": "OSTF-Vst3DeviceProcessActivity-1", "processId": 3, "qpcFrequency": 1_000_000,
                         "calibrated": True, "omitted": 0, "controlAllocations": 1, "controlFrees": 1,
                         "controlReadOperations": 1, "rows": [
                             [0, 480, 9, 200, 215, 0, 0, 0, 0, 0, True],
                             [480, 480, 9, 10200, 10230, 0, 0, 0, 0, 2, True],
                             [960, 480, 9, 20200, 20240, 0, 0, 0, 0, 1, True],
                         ]}
        # The reported copied window starts at frame 480 in both streams.
        packets = {"qpcFrequencyHz": 1_000_000, "rows": [[0, 480, 0, 0, 0, 1000],
                   [480, 480, 0, 0, 0, 11500], [960, 480, 0, 0, 0, 21500]]}
        self.receipt = {"packetClock": packets, "endpoint": {"packetClock": packets}}

    def replay(self):
        self.path.write_text(json.dumps(self.activity), encoding="utf-8")
        return CHECK.verify_activity(self.path, 3, 480, 960, 48000, {"events": [{"frame": 500}]},
                                     self.receipt, {"process": {"captureStartFrame": 480},
                                                    "endpoint": {"captureStartFrame": 480}})

    def test_separate_scoped_heap_and_process_wide_io(self):
        report = self.replay()
        self.assertEqual(report["callbackCount"], 2)
        self.assertEqual(report["debugCrt"]["allocations"], 0)
        self.assertEqual(report["hostProcessIo"]["other"], 3)
        self.assertEqual(report["maxCallbackNs"], 40_000)

    def test_allocation_and_uncovered_audio_are_refused(self):
        self.activity["rows"][1][5] = 1
        with self.assertRaisesRegex(ValueError, "CRT observed allocation"):
            self.replay()
        self.activity["rows"][1][5] = 0
        self.activity["rows"].pop()
        with self.assertRaisesRegex(ValueError, "complete playback window"):
            self.replay()

    def test_missing_calibration_and_clock_mismatch_are_refused(self):
        self.activity["controlReadOperations"] = 0
        with self.assertRaisesRegex(ValueError, "Expected calibrated"):
            self.replay()
        self.activity["controlReadOperations"] = 1
        self.receipt["packetClock"]["rows"][-1][5] = 20100
        with self.assertRaisesRegex(ValueError, "did not precede acquisition"):
            self.replay()
