# SPDX-License-Identifier: MIT
"""Verify that CLAP loopback checks compression as well as marker alignment."""

from importlib import import_module
import json
from pathlib import Path
from struct import iter_unpack, pack
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

CHECK = import_module("check-clap-sidechain-marked-wasapi")
REPLAY = import_module("replay-clap-sidechain-marked-wasapi")
STEREO = import_module("check-clap-stereo-sidechain")


class MarkedClapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.reference = CHECK.fixture()
        cls.stereo = b"".join(pack("<ff", value, 0.0) for (value,) in iter_unpack("<f", cls.reference))
        cls.guard = bytes(128 * 8)

    def assess(self, payload):
        pcm = self.guard + payload + self.guard
        frames = len(pcm) // 8
        receipt = {"processId": 1, "sampleRateHz": CHECK.RATE, "channels": 2, "frames": frames, "packets": 1,
                   "discontinuities": 0, "timestampErrors": 0,
                   "packetClock": {"version": 2, "omitted": 0, "qpcFrequencyHz": 10_000_000, "waitMode": "event",
                                   "audioWakeups": 1, "rows": [[0, frames, 0, 0, 20, 30]]}}
        return CHECK.assess(receipt, pcm, self.reference)

    def test_exact_playback_matches(self):
        result = self.assess(self.stereo)
        self.assertTrue(result["conforms"])
        self.assertTrue(result["comparison"]["referencePcmByteEqual"])

    def test_dry_signal_has_same_positions_but_fails_comparison(self):
        program, _ = CHECK.MARKED.position_inputs()
        result = self.assess(b"".join(pack("<ff", sample, 0.0) for sample in program))
        self.assertEqual(result["markers"]["fixtureAnchors"], result["markers"]["matchedAnchors"])
        self.assertFalse(result["conforms"])

    def test_missing_frames_break_continuity(self):
        offset = 480 * 120 * 8
        result = self.assess(self.stereo[:offset] + self.stereo[offset + 480 * 8:])
        self.assertEqual(result["markers"]["observedOffsetChanges"][0]["offsetDeltaFrames"], -480)
        self.assertFalse(result["conforms"])


class CallbackPartitionTests(unittest.TestCase):
    def test_clips_first_and_last_blocks_without_shifting_boundaries(self):
        record = {"window": [6, 16], "qpc": {"windows": [[0, 4], [4, 4], [8, 5], [13, 5], [18, 4]]}}
        self.assertEqual(REPLAY.callback_partition(record), [2, 5, 3])

    def test_refuses_gaps_overlaps_and_missing_end(self):
        for windows in ([[4, 4], [9, 7]], [[4, 4], [7, 9]], [[4, 4], [8, 6]]):
            with self.subTest(windows=windows), self.assertRaises(ValueError):
                REPLAY.callback_partition({"window": [6, 16], "qpc": {"windows": windows}})

    def test_native_stereo_partition_uses_the_observed_window(self):
        record = {"projectWindow": [6, 16], "qpc": {"windows": [[0, 4], [4, 4], [8, 5], [13, 5], [18, 4]]}}
        self.assertEqual(STEREO.callback_partition(record), [2, 5, 3])
        for rows in ([[4, 4], [9, 7]], [[4, 4], [7, 9]], [[4, 4], [8, 6]]):
            with self.subTest(rows=rows), self.assertRaisesRegex(ValueError, "callback gap or overlap|entire stereo fixture"):
                STEREO.callback_partition({**record, "qpc": {"windows": rows}})


class StereoSdkVersionTests(unittest.TestCase):
    def test_rejects_mixed_sdk_versions_even_when_pcm_matches(self):
        graphs = import_module("check-dsp-parameter-contract")
        waveform = {"status": "complete", "pcm": [0.0]}
        for sdk_version in (graphs.SDK_VERSION, "0.0.0", None):
            with self.subTest(sdk_version=sdk_version), TemporaryDirectory() as root:
                response = {"outcomes": [waveform]}
                if sdk_version is not None:
                    response["sdkVersion"] = sdk_version
                process = CompletedProcess([], 0, stdout=json.dumps(response).encode())
                with patch.object(graphs.subprocess, "run", return_value=process) as run:
                    if sdk_version == graphs.SDK_VERSION:
                        self.assertEqual(graphs.render_javascript(Path(root), [], expected_sdk_version=graphs.SDK_VERSION),
                                         [waveform])
                    else:
                        with self.assertRaisesRegex(ValueError, "differs from Python SDK"):
                            graphs.render_javascript(Path(root), [], expected_sdk_version=graphs.SDK_VERSION)
                    self.assertEqual(run.call_args.args[0][-1], "--with-sdk-version")


class StereoFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.program, _, cls.expected, _, _ = STEREO.fixture()
        cls.processed = list(iter_unpack("<ff", cls.expected))

    def test_stereo_fixture_rejects_fold_swap_duplication_and_dry_signal(self):
        wrong = {
            "fold": [((left + right) / 2,) * 2 for left, right in self.processed],
            "swap": [(right, left) for left, right in self.processed],
            "duplicate-left": [(left, left) for left, _ in self.processed],
            "detector-disconnected": self.program,
        }
        for label, stereo in wrong.items():
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, "PCM mismatch"):
                STEREO.check_pcm([sample for frame in stereo for sample in frame], self.expected)

    def test_stereo_fixture_rejects_one_frame_displacement(self):
        shifted = [self.processed[-1], *self.processed[:-1]]
        with self.assertRaisesRegex(ValueError, "PCM mismatch"):
            STEREO.check_pcm([sample for frame in shifted for sample in frame], self.expected)


class StereoDeviceClockTests(unittest.TestCase):
    def test_processor_pair_rejects_reused_capture_or_changed_transport_range(self):
        comparison = {"sha256": "pcm", "float32ByteEqual": True}
        first = {"fixture": "fixture", "sampleRateHz": 44100, "projectWindow": [4096, 12287],
                 "qpc": {"processId": 10}, "trace": "first", "comparison": comparison}
        peer = {**first, "qpc": {"processId": 12}, "trace": "peer"}
        self.assertTrue(STEREO.compare_callbacks(first, peer)["sameFloat32Pcm"])
        with self.assertRaisesRegex(ValueError, "distinct calibrated"):
            STEREO.compare_callbacks(first, {**peer, "qpc": first["qpc"]})
        with self.assertRaisesRegex(ValueError, "transport range"):
            STEREO.compare_callbacks(first, {**peer, "projectWindow": [4097, 12288]})

    def test_refuses_a_control_with_an_effect_or_different_device(self):
        with TemporaryDirectory() as root:
            directory = Path(root)
            (directory / "device.json").write_text('"device-a"', encoding="utf-8")
            control = {"format": "OSTF-ClapStereoSidechainPlaybackControl-1", "sampleRateHz": STEREO.RATE,
                       "projectStartFrame": STEREO.ORIGIN, "frames": STEREO.FRAMES,
                       "effectCount": 0, "device": "device-a"}
            for change in ({"effectCount": 1}, {"device": "device-b"}):
                with self.subTest(change=change):
                    (directory / "control.json").write_text(json.dumps(control | change), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, "effect-free control on the same selected device"):
                        STEREO.compare_playback_control(None, None, directory, directory, b"", b"")

    def test_binds_capture_clocks_independently_of_the_processor_rate(self):
        ready = {"qpcFrequencyHz": 10_000_000, "captureReadyQpc": 100}
        callback = {"sampleRateHz": 44100, "qpc": {"processId": 42, "frequencyHz": 10_000_000,
                                                  "windows": [[4096, 441, 1, 110, 120]]}}
        capture = {"sampleRateHz": 48000, "processId": 42, "packetClock": {**ready, "version": 2}}
        STEREO.bind_device_clocks(callback, capture, capture, ready)
        bad_streams = (
            {**capture, "processId": 43},
            {**capture, "packetClock": {**capture["packetClock"], "captureReadyQpc": 99}},
            {**capture, "packetClock": {**capture["packetClock"], "qpcFrequencyHz": 20_000_000}},
        )
        for stream in bad_streams:
            with self.subTest(stream=stream), self.assertRaisesRegex(ValueError, "launch clock"):
                STEREO.bind_device_clocks(callback, capture, stream, ready)
        with self.assertRaisesRegex(ValueError, "precede"):
            STEREO.bind_device_clocks(callback, capture, capture, {**ready, "captureReadyQpc": 111})


if __name__ == "__main__":
    unittest.main()
