# SPDX-License-Identifier: MIT

from importlib import import_module
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from unittest import TestCase
import wave


device = import_module("check-saved-gain-device")
rate_control = import_module("check-saved-gain-rate-control")
rate_replay = import_module("replay-saved-gain-rate-controls")


def receipt(start_tick, *, ready=500000):
    rows = [[offset, 480, 0, offset, start_tick + offset // 480 * 100000,
             start_tick + (offset // 480 + 1) * 100000] for offset in (0, 480)]
    return {"processId": 42, "sampleRateHz": 48000, "channels": 2, "frames": 960, "packets": 2,
            "discontinuities": 0, "timestampErrors": 0, "packetClock": {
                "version": 2, "omitted": 0, "waitMode": "event", "audioWakeups": 2,
                "qpcFrequencyHz": 10000000, "captureReadyQpc": ready, "rows": rows,
            }}


class SavedGainDeviceTests(TestCase):
    def test_reference_host_route_checks_recorded_abi_and_pcm_coverage(self):
        with TemporaryDirectory() as location:
            active, control = Path(location) / "active", Path(location) / "control"
            active.mkdir()
            control.mkdir()
            common = {"status": "observed", "abiVersion": 1, "sampleRateHz": 44100, "endpointMixRateHz": 48000,
                      "sharedModeRateConversion": True, "channels": 2, "silentSubmission": False,
                      "preparedPcmMatched": True}
            (active / "native.json").write_text(json.dumps(common | {
                "fixture": "clap-gain-filter-delay", "savedGraphFrames": 88200}), encoding="utf-8")
            reference = common | {"fixture": "saved-graph-reference-pcm", "savedGraphFrames": 30}
            target = control / "native.json"
            target.write_text(json.dumps(reference), encoding="utf-8")
            bindings = {"abi": 1, "rate": 44100, "output_rate": 48000, "control_frames": 30}
            self.assertEqual(rate_replay.reference_host_receipts(active, control, **bindings)["control"], reference)
            for change in ({"abiVersion": 2}, {"savedGraphFrames": 29}, {"endpointMixRateHz": 44100}):
                target.write_text(json.dumps(reference | change), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "control reference host receipt"):
                    rate_replay.reference_host_receipts(active, control, **bindings)

    def test_rate_converted_control_distinguishes_equal_coverage_and_small_float_differences(self):
        active = struct.pack("<ff", 0.001, -0.002)
        nearby = struct.pack("<ff", 0.001000001, -0.002)
        mismatch = struct.pack("<ff", 0.00101, -0.002)
        self.assertTrue(rate_control.compare_output_signals(active, active)["byteExact"])
        compared = rate_control.compare_output_signals(active, nearby)
        self.assertFalse(compared["byteExact"])
        self.assertTrue(compared["withinTolerance"])
        self.assertFalse(rate_control.compare_output_signals(active, mismatch)["withinTolerance"])
        self.assertFalse(rate_control.compare_output_signals(active, nearby * 2)["sameFrameCount"])
        self.assertFalse(rate_control.compare_output_signals(b"", b"")["withinTolerance"])
        with TemporaryDirectory() as location:
            path = Path(location) / "control.wav"
            rate_control.write_wave(path, active, 44100)
            self.assertEqual(rate_control.wave.float32_wave(path.read_bytes(), 2, 44100), (1, active))
            with self.assertRaises(FileExistsError):
                rate_control.write_wave(path, nearby, 44100)

    def test_peer_verification_rejects_duplicate_captures_and_changed_references(self):
        signal = {"status": "matched", "projectSampleRateHz": 48000, "projectSignalSha256": "expected",
                  "processSignalSha256": "expected", "processPcmSha256": "capture-one"}
        first = {"scope": "saved-gain-windows-process-observation", "projectOrigin": 24000,
                 "callback": {"projectPcmSha256": "callback"}, "processComparison": signal}
        second = first | {"processComparison": signal | {"processPcmSha256": "capture-two"}}
        self.assertEqual(device.compare_process_peers(first, second)["status"], "matched")
        with self.assertRaisesRegex(ValueError, "same process capture"):
            device.compare_process_peers(first, first)
        same_pcm = first | {"callback": first["callback"] | {"timing": {"blocks": 2}}}
        self.assertEqual(device.compare_process_peers(first, same_pcm)["status"], "matched")
        with self.assertRaisesRegex(ValueError, "same project schedule"):
            device.compare_process_peers(first, second | {"projectOrigin": 22050})
        refusal = second | {"processComparison": second["processComparison"] | {"status": "pcm-mismatch"}}
        self.assertEqual(device.compare_process_peers(first, refusal)["status"], "refused")

    def test_project_comparison_keeps_rate_and_pcm_diagnostics_separate(self):
        signal = struct.pack("<ffff", 0.25, -0.5, 0.125, -0.25)
        process_pcm = bytes(510 * 8) + signal + bytes(448 * 8)
        ref = bytes(8) + signal + bytes(8)
        trace = receipt(700000)
        matched = device.compare_stream_reference(trace, process_pcm, ref, 48000, 22050)
        self.assertEqual(matched["status"], "matched")
        self.assertEqual(matched["projectSignalRange"], [22051, 22053])
        self.assertEqual(matched["processSignalRange"], (510, 512))
        self.assertTrue(matched["onsetAlignedSignalExact"])
        different_rate = device.compare_stream_reference(trace, process_pcm, ref, 44100, 22050)
        self.assertEqual(different_rate["status"], "rate-mismatch")
        self.assertIsNone(different_rate["onsetAlignedSignalExact"])
        self.assertTrue(different_rate["packetComparison"]["continuity"]["matches"])
        changed = struct.pack("<ffff", 0.25, -0.5, 0.125, -0.125)
        mismatch = device.compare_stream_reference(trace, process_pcm, changed, 48000, 0)
        self.assertEqual(mismatch["status"], "pcm-mismatch")
        self.assertEqual(mismatch["firstDifferenceFrameFromSignalOnset"], 1)

        endpoint = device.compare_stream_reference(trace, bytes(len(process_pcm)), ref, 48000, 0,
                                                   stream_name="endpoint")
        self.assertEqual(endpoint["status"], "no-signal")
        self.assertIsNone(endpoint["endpointSignalRange"])
        self.assertIsNone(endpoint["packetComparison"])
        self.assertIsNone(endpoint["activeSignal"])
        self.assertNotIn("processSignalRange", endpoint)

    def test_endpoint_separates_qpc_overlap_from_device_position_and_pcm(self):
        trace = receipt(700000)
        trace["packetClock"]["rows"][1][4] -= 1000
        first = struct.pack("<ff", 0.125, -0.25)
        reference = first * 2
        pcm = bytes(479 * 8) + reference + bytes(479 * 8)
        result = device.compare_stream_reference(trace, pcm, reference, 48000, 0, stream_name="endpoint")
        self.assertEqual(result["status"], "clock-refused")
        self.assertTrue(result["activeSignal"]["devicePositionContinuous"])
        self.assertTrue(result["activeSignal"]["qpcStepsAtLeastOneFrame"])
        self.assertTrue(result["onsetAlignedSignalExact"])
        self.assertEqual(result["activeSignal"]["peakAmplitude"], 0.25)
        trace["packetClock"]["rows"][1][3] += 1
        result = device.compare_stream_reference(trace, pcm, reference, 48000, 0, stream_name="endpoint")
        self.assertFalse(result["activeSignal"]["devicePositionContinuous"])
        self.assertEqual(result["activeSignal"]["devicePositionDifferences"],
                         [{"copiedFrame": 480, "differenceFrames": 1}])

    def test_timestamp_alignment_and_silent_output_refusal(self):
        signal = struct.pack("<ffff", 0.25, -0.5, 0.125, -0.25)
        process_pcm = bytes(510 * 8) + signal + bytes(448 * 8)
        endpoint_pcm = bytes(30 * 8) + signal + bytes(928 * 8)
        process, endpoint = receipt(700000), receipt(800000)
        matched = device.compare_outputs(process, process_pcm, endpoint, endpoint_pcm)
        self.assertEqual(matched["processSignalRange"], (510, 512))
        self.assertEqual(matched["endpointSignalRange"], (30, 32))
        self.assertTrue(matched["comparison"]["continuity"]["matches"])

        mismatch = device.compare_outputs(process, process_pcm, endpoint, bytes(len(endpoint_pcm)))
        self.assertIsNone(mismatch["endpointSignalRange"])
        self.assertEqual(mismatch["comparison"]["differingFrames"], 2)
        self.assertEqual(mismatch["comparison"]["continuity"]["issueCodes"], ["master-window-differing-pcm"])

        with self.assertRaisesRegex(ValueError, "same capture rate and start clock"):
            device.compare_outputs(process, process_pcm, receipt(800000, ready=500001), endpoint_pcm)
        with self.assertRaisesRegex(ValueError, "No endpoint packet overlaps"):
            device.compare_outputs(process, process_pcm, receipt(1000000), endpoint_pcm)

    def test_playback_level_prediction_uses_unchanged_bracketing_observations(self):
        trace = receipt(700000)
        trace["playbackLevels"] = {
            "version": 1, "unavailable": 0,
            "rows": [[710000, 720000, 0.0, False, 0.5, False],
                     [810000, 820000, 0.0, False, 0.5, False]],
        }
        ref = struct.pack("<ff", 0.25, -0.5)
        signal = struct.pack("<ff", 0.125, -0.25)
        pcm = bytes(480 * 8) + signal + bytes(479 * 8)
        result = device.compare_stream_reference(trace, pcm, ref, 48000, 0, stream_name="endpoint")
        self.assertEqual(result["status"], "pcm-mismatch")
        comparison = result["playbackLevelComparison"]
        self.assertEqual(comparison["status"], "compared")
        self.assertEqual(comparison["predictedScale"], 0.5)
        self.assertEqual(comparison["maximumAbsoluteError"], 0)
        self.assertTrue(comparison["predictedFloat32ByteExact"])

        levels = trace["playbackLevels"]
        levels["rows"][1][4] = 0.25
        self.assertEqual(device.compare_playback_levels(trace, (480, 481), ref, signal)["status"], "levels-changed")
        levels["rows"].pop()
        self.assertEqual(device.compare_playback_levels(trace, (480, 481), ref, signal)["status"], "unbracketed-signal")
        levels["rows"][0][4] = True
        with self.assertRaisesRegex(ValueError, "Invalid endpoint playback level sample"):
            device.compare_playback_levels(trace, (480, 481), ref, signal)

    def test_control_detects_a_live_stream_that_differs_from_the_authored_signal(self):
        with TemporaryDirectory() as location:
            root = Path(location)
            wav = root / "control.wav"
            with wave.open(str(wav), "wb") as stream:
                stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
                stream.writeframes(bytes(16) + struct.pack("<hh", 8192, -16384) + bytes(16))
            signal = struct.pack("<ff", 0.25, -0.5)
            for name, start, offset in (("process", 700000, 510), ("endpoint", 800000, 30)):
                (root / f"{name}.json").write_text(json.dumps(receipt(start)), encoding="utf-8")
                (root / f"{name}.f32le").write_bytes(bytes(offset * 8) + signal + bytes((959 - offset) * 8))
            self.assertEqual(device.verify_control(root, wav)["status"], "matched")

            attenuated = struct.pack("<ff", 0.125, -0.25)
            (root / "endpoint.f32le").write_bytes(bytes(240) + attenuated + bytes(929 * 8))
            observation = device.verify_control(root, wav)
            self.assertEqual(observation["status"], "refused")
            self.assertEqual(observation["captures"]["endpoint"]["signalRange"], (30, 31))
            self.assertFalse(observation["captures"]["endpoint"]["onsetAlignedSignalExact"])
            self.assertTrue(observation["captures"]["process"]["onsetAlignedSignalExact"])
            endpoint = device.verify_control(root, wav, stream_name="endpoint")
            self.assertEqual(endpoint["status"], "refused")
            self.assertEqual(endpoint["sourcePeakAmplitude"], 0.5)
            self.assertEqual(endpoint["captures"]["endpoint"]["amplitudeScaleFit"],
                             {"scale": 0.5, "maximumAbsoluteResidual": 0.0})

            (root / "endpoint.json").unlink()
            (root / "endpoint.f32le").unlink()
            standalone = device.verify_control(root, wav, stream_name="process")
            self.assertEqual(standalone["status"], "matched")
            self.assertEqual(set(standalone["captures"]), {"process"})
            self.assertTrue(standalone["standalonePacketComparison"]["continuity"]["matches"])

            trace = receipt(700000)
            trace["packetClock"]["rows"][1][2] = 4
            trace["timestampErrors"] = 1
            (root / "process.json").write_text(json.dumps(trace), encoding="utf-8")
            bad_clock = device.verify_control(root, wav, stream_name="process")
            self.assertEqual(bad_clock["status"], "refused")
            self.assertTrue(bad_clock["captures"]["process"]["onsetAlignedSignalExact"])
            self.assertIn("valid clock anchor", bad_clock["standalonePacketComparison"]["refusal"])
