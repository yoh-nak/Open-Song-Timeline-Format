"""Exercise the bounded WAV export checker and exact frame alignment."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from check_prepared_sidechain_host import main as prepared_main
from check_sidechain_daw_wave import (
    FORMAT, PCM_GUID, ROUTE_FORMAT, automation_scales, compare, compare_playback, float_wave, identity, read_wave, routed_wet,
    verified_route_record,
)


def pcm24_wave(values, rate):
    width = 6
    fmt = struct.pack("<HHIIHHHHI16s", 0xfffe, 2, rate, rate * width, width, 24, 22, 24, 3, PCM_GUID)
    samples = b"".join(round(sample * (1 << 23)).to_bytes(3, "little", signed=True) for sample in values)
    body = b"WAVEfmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(samples)) + samples
    return b"RIFF" + struct.pack("<I", len(body)) + body


class SidechainDawWaveTests(unittest.TestCase):
    def test_saved_automation_interpolates_block_endpoints_in_linear_amplitude(self):
        control = {"interpolation": "linear-amplitude-per-block",
                   "blockFrames": {"offline": 4, "playback": 2},
                   "points": [{"frame": 0, "gainDb": 0}, {"frame": 2, "gainDb": 0},
                              {"frame": 3, "gainDb": -20}]}
        for actual, expected in zip(automation_scales(control, 4, "playback"), (1, 1, 1, .1), strict=True):
            self.assertAlmostEqual(actual, expected)
        for actual, expected in zip(automation_scales(control, 4, "offline"), (1, .7, .4, .1), strict=True):
            self.assertAlmostEqual(actual, expected)
        with self.assertRaisesRegex(ValueError, "ordered source frames"):
            list(automation_scales({**control, "points": list(reversed(control["points"]))}, 4, "offline"))
        with self.assertRaisesRegex(ValueError, "explicit offline and playback"):
            list(automation_scales({**control, "blockFrames": {"offline": 4}}, 4, "offline"))

    def test_variable_partition_checks_coverage_and_single_frame_blocks(self):
        curve = {"interpolation": "linear-amplitude-per-block",
                 "blockFrames": {"offline": [1, 3, 1], "playback": [2, 1, 2]},
                 "points": [{"frame": 0, "gainDb": 0}, {"frame": 2, "gainDb": -20},
                            {"frame": 4, "gainDb": 0}]}
        offline = list(automation_scales(curve, 5, "offline"))
        playback = list(automation_scales(curve, 5, "playback"))
        for actual, expected in zip(offline, (1, 10**-.5, 10**-.5, 10**-.5, 1), strict=True):
            self.assertAlmostEqual(actual, expected)
        for actual, expected in zip(playback, (1, 10**-.5, .1, 10**-.5, 1), strict=True):
            self.assertAlmostEqual(actual, expected)
        for partition in ([2, 2], [2, 0, 3], [True, 4], [6], []):
            with self.subTest(partition=partition), self.assertRaisesRegex(ValueError, "cover the fixture"):
                list(automation_scales({**curve, "blockFrames": {"offline": partition, "playback": 1}}, 5, "offline"))

    def test_fader_only_changes_post_fader_key_and_keeps_the_program_unchanged(self):
        manifest = {"frames": 2, "processor": {"thresholdDbFs": -18, "ratio": 4, "releaseFrames": 2400}}
        dry = struct.pack("<4f", .5, -.25, .5, -.25)
        key = struct.pack("<2f", .5, .5)
        files = {"program.wav": float_wave(dry, 2, 48000), "detector.wav": float_wave(key, 1, 48000)}
        baseline_gain = (.5 / 10**(-18/20)) ** -.75
        result = struct.pack("<4f", .5 * baseline_gain, -.25 * baseline_gain,
                             .5 * baseline_gain, -.25 * baseline_gain)
        point = {"tapPoint": "preFader", "detectorGainDb": -6.020599913279624}
        self.assertEqual(routed_wet(manifest, files, result, point), result)
        post = routed_wet(manifest, files, result, {**point, "tapPoint": "postFader"})
        expected_gain = (.25 / 10**(-18/20)) ** -.75
        self.assertAlmostEqual(struct.unpack("<4f", post)[0], .5 * expected_gain)
        self.assertLess(struct.unpack("<4f", result)[0], struct.unpack("<4f", post)[0])
        self.assertLess(struct.unpack("<4f", post)[0], struct.unpack("<4f", dry)[0])

    def test_saved_route_identifies_project_plugin_state_source_route_and_input_media(self):
        source_id, state_id = identity(b"source bytes"), identity(b"device state")
        device = {"channelId": "mix", "deviceId": "duck", "pluginId": "plugin.test", "state": state_id}
        observed = {"openedArchive": source_id, "device": device, "capture": {"sha256": "reference"},
                    "detector": {"sourceChannelId": "key", "routeId": "key-route", "livePortId": "port.2"}}
        manifest = {"sourceArchive": source_id, "device": device, "referenceFloat32": "reference",
                    "frames": 2, "sampleRateHz": 48000}
        files = {"program.wav": float_wave(struct.pack("<4f", .5, -.25, .5, -.25), 2, 48000),
                 "detector.wav": float_wave(struct.pack("<2f", .5, 0), 1, 48000)}
        with TemporaryDirectory() as temporary, patch(
                "check_sidechain_daw_wave.read_verified_native_detector_inputs",
                return_value=(observed, None, None, None)):
            root = Path(temporary)
            route, program, detector, host, module = (
                root / name for name in ("route.json", "program.wav", "detector.wav", "host.exe", "effect.clap"))
            for path, data in ((program, files["program.wav"]), (detector, files["detector.wav"]),
                               (host, b"host executable"), (module, b"plug-in module")):
                path.write_bytes(data)
            project_id = identity(b"host project")
            record = {
                "format": ROUTE_FORMAT, "savedProject": project_id, "pluginState": state_id,
                "source": {"archive": source_id, "programChannelId": "mix", "detectorChannelId": "key",
                           "deviceId": "duck", "routeId": "key-route", "portId": "port.2", "pluginId": "plugin.test"},
                "binaries": {"hostExecutable": identity(host.read_bytes()),
                             "processorModule": identity(module.read_bytes())},
                "hostMedia": {"program": identity(program.read_bytes()), "detector": identity(detector.read_bytes())},
                "hostRoute": {"programTrackId": "2", "detectorTrackId": "1", "keyFromTrackId": "1",
                              "keyToTrackId": "2", "keyToPortId": "port.2", "enabled": True, "tapPoint": "postFader",
                              "keyGainDb": 0, "detectorGainDb": 0, "detectorTrimDb": 0, "detectorMuted": False,
                              "detectorDirectOutput": False},
            }
            route.write_text(json.dumps(record), encoding="utf-8")
            paths = (program, detector, host, module)
            self.assertEqual(verified_route_record(root, manifest, files, project_id, route, paths)["scope"],
                             "prepared-input-media")
            with self.assertRaisesRegex(ValueError, "saved project"):
                verified_route_record(root, manifest, files, identity(b"other project"), route, paths)
            route.write_text(json.dumps({**record, "hostRoute": {**record["hostRoute"], "keyFromTrackId": "3"}}),
                             encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "program key input"):
                verified_route_record(root, manifest, files, project_id, route, paths)
            route.write_text(json.dumps(record), encoding="utf-8")
            detector.write_bytes(float_wave(bytes(8), 1, 48000))
            with self.assertRaisesRegex(ValueError, "host detector WAV"):
                verified_route_record(root, manifest, files, project_id, route, paths)

    def test_process_capture_requires_exact_alignment_and_continuous_receipt(self):
        manifest = {"sampleRateHz": 48000, "frames": 2}
        wet = struct.pack("<4f", .5, -.25, .125, -.0625)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            pcm, receipt = root / "capture.f32le", root / "capture.json"
            pcm.write_bytes(bytes(8) + wet + bytes(8))
            record = {"processId": 12, "sampleRateHz": 48000, "channels": 2, "frames": 4,
                      "packets": 1, "discontinuities": 0, "timestampErrors": 0}
            receipt.write_text(json.dumps(record), encoding="utf-8")
            self.assertTrue(compare_playback(manifest, pcm, receipt, 1, wet)["matches"])
            self.assertFalse(compare_playback(manifest, pcm, receipt, 0, wet)["matches"])
            with self.assertRaisesRegex(ValueError, "range exceeds"):
                compare_playback(manifest, pcm, receipt, 3, wet)
            receipt.write_text(json.dumps({**record, "discontinuities": 1}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "continuous stereo"):
                compare_playback(manifest, pcm, receipt, 1, wet)
            receipt.write_text(json.dumps(record), encoding="utf-8")
            pcm.write_bytes(pcm.read_bytes()[:-1])
            with self.assertRaisesRegex(ValueError, "frame count"):
                compare_playback(manifest, pcm, receipt, 1, wet)

    def test_prepared_fixture_accepts_pcm24_and_requires_unchanged_inputs(self):
        wet = struct.pack("<4f", .5, -.25, .125, -.0625)
        dry = struct.pack("<4f", .5, -.25, .5, -.25)
        manifest = {"format": "OSTF-PreparedSidechainHostWave-1", "sampleRateHz": 48000, "frames": 2,
                    "graphBinding": {"targetId": "mono-sidechain-compressor"}}
        files = {"program.wav": float_wave(dry, 2, 48000),
                 "detector.wav": float_wave(struct.pack("<2f", 0, 4), 1, 48000)}
        with TemporaryDirectory() as temporary, patch("check_prepared_sidechain_host.fixture",
                                                     return_value=(manifest, files, wet, dry)):
            root = Path(temporary)
            bundle = root / "fixture"
            project = root / "test-host-project"
            project.write_bytes(b"opaque project")
            active, control = root / "active.wav", root / "silenced.wav"
            active.write_bytes(pcm24_wave((.5, -.25, .125, -.0625), 48000))
            control.write_bytes(float_wave(dry, 2, 48000))
            command = ["checker", "source.ostfp", "native-library", str(bundle), "--rate", "48000"]
            with patch("sys.argv", [*command, "prepare"]):
                self.assertEqual(prepared_main(), 0)
            compare_args = [*command, "compare", str(active), str(active), str(control), str(project), "test host"]
            with patch("sys.argv", compare_args), redirect_stdout(StringIO()) as result:
                self.assertEqual(prepared_main(), 0)
                self.assertTrue(json.loads(result.getvalue())["matches"])
            control.write_bytes(float_wave(wet, 2, 48000))
            with patch("sys.argv", compare_args), redirect_stdout(StringIO()) as result:
                self.assertEqual(prepared_main(), 1)
                report = json.loads(result.getvalue())
                self.assertEqual(report["captures"]["silentDetector"]["firstDifference"]["frame"], 1)
                self.assertTrue(report["captures"]["reopened"]["matches"])
                self.assertEqual(report["findings"][0]["code"], "pcm-mismatch")
            control.write_bytes(float_wave(dry, 2, 44100))
            with patch("sys.argv", compare_args), redirect_stdout(StringIO()) as result:
                self.assertEqual(prepared_main(), 1)
                report = json.loads(result.getvalue())
                self.assertEqual(report["findings"][0]["code"], "invalid-capture")
                self.assertEqual(report["findings"][0]["pointer"], "/captures/silentDetector")
                self.assertIn("sample rate", report["findings"][0]["cause"])
                self.assertTrue(report["captures"]["reopened"]["matches"])
            control.rename(root / "moved.wav")
            with patch("sys.argv", compare_args), redirect_stdout(StringIO()) as result:
                self.assertEqual(prepared_main(), 1)
                finding, = json.loads(result.getvalue())["findings"]
                self.assertEqual(finding["targetId"], "silentDetector")
                self.assertNotIn(str(root), finding["cause"])
            (bundle / "detector.wav").write_bytes(b"changed")
            with patch("sys.argv", compare_args), self.assertRaisesRegex(ValueError, "prepared fixture changed"):
                prepared_main()

    def test_extensible_pcm24_and_classic_float32(self):
        samples = (.5, -.25, -.125, .25)
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "capture.wav"
            path.write_bytes(pcm24_wave(samples, 48000))
            self.assertEqual(read_wave(path)[:2], (48000, samples))
            self.assertEqual(read_wave(path)[3], "pcm24")
            path.write_bytes(float_wave(struct.pack("<4f", *samples), 2, 48000))
            self.assertEqual(read_wave(path)[:2], (48000, samples))
            self.assertEqual(read_wave(path)[3], "float32")

    def test_refuses_mono_nonfinite_and_truncated_wav(self):
        copies = (
            (float_wave(struct.pack("<2f", .5, -.25), 1, 48000), "Expected stereo"),
            (float_wave(struct.pack("<2f", float("nan"), -.25), 2, 48000), "non-finite"),
            (float_wave(struct.pack("<2f", .5, -.25), 2, 48000)[:-1], "complete RIFF"),
        )
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "capture.wav"
            for payload, reason in copies:
                with self.subTest(reason=reason):
                    path.write_bytes(payload)
                    with self.assertRaisesRegex(ValueError, reason):
                        read_wave(path)

    def test_preserves_frame_zero_and_reports_first_channel_mismatch(self):
        wet = struct.pack("<4f", .5, -.25, .125, -.0625)
        files = {"reference-wet.wav": float_wave(wet, 2, 48000)}
        record = {"format": FORMAT, "sampleRateHz": 48000, "frames": 2, "files": {
            name: identity(data) for name, data in files.items()}}
        with TemporaryDirectory() as temporary, patch("check_sidechain_daw_wave.fixture", return_value=(record, files, wet)):
            root = Path(temporary)
            (root / "fixture.json").write_text(json.dumps(record), encoding="utf-8")
            (root / "reference-wet.wav").write_bytes(files["reference-wet.wav"])
            path = root / "capture.wav"
            path.write_bytes(pcm24_wave((.5, -.25, .125, -.0625), 48000))
            self.assertTrue(compare(root, root, path, "Test", "1")["matches"])
            path.write_bytes(pcm24_wave((.5, -.25, .125, .0625), 48000))
            observed = compare(root, root, path, "Test", "1")
            self.assertFalse(observed["matches"])
            self.assertEqual(observed["firstDifference"], {"frame": 1, "channel": "right", "absoluteError": .125})
            path.write_bytes(pcm24_wave((0, 0, .5, -.25, .125, -.0625), 48000))
            with self.assertRaisesRegex(ValueError, "frame count"):
                compare(root, root, path, "Test", "1")

    def test_reopened_detector_route_accepts_wet_and_rejects_wet_as_control(self):
        wet = struct.pack("<4f", .5, -.25, .125, -.0625)
        dry = struct.pack("<4f", .5, -.25, .5, -.25)
        files = {"program.wav": float_wave(dry, 2, 48000), "reference-wet.wav": float_wave(wet, 2, 48000)}
        record = {"sampleRateHz": 48000, "frames": 2}
        with TemporaryDirectory() as temporary, patch("check_sidechain_daw_wave.fixture", return_value=(record, files, wet)):
            root = Path(temporary)
            (root / "fixture.json").write_text(json.dumps(record), encoding="utf-8")
            for name, data in files.items():
                (root / name).write_bytes(data)
            before = root / "reference-wet.wav"
            reopened = root / "reopened.wav"
            off = root / "detector-off.wav"
            reopened.write_bytes(pcm24_wave((.5, -.25, .125, -.0625), 48000))
            off.write_bytes(files["program.wav"])
            result = compare(root, root, before, "Test", "1", reopened=reopened, detector_off=off)
            self.assertTrue(result["matches"])
            self.assertTrue(result["detectorOff"]["matches"])
            with self.assertRaisesRegex(ValueError, "both"):
                compare(root, root, before, "Test", "1", reopened=reopened)
            off.write_bytes(files["reference-wet.wav"])
            result = compare(root, root, before, "Test", "1", reopened=reopened, detector_off=off)
            self.assertFalse(result["matches"])
            self.assertEqual(result["detectorOff"]["firstDifference"]["frame"], 1)

            project, route = root / "host-project", root / "routing-record"
            project.write_bytes(b"test project")
            route.write_bytes(b"test routing")
            off.write_bytes(files["program.wav"])
            result = compare(root, root, before, "Test", "1", reopened=reopened, detector_off=off,
                             saved_project=project, routing_record=route)
            self.assertTrue(result["matches"])
            self.assertEqual(result["hostArtifacts"], {
                "savedProject": identity(b"test project"), "routingRecord": identity(b"test routing"),
                "verification": "byte-identity-only",
            })
            with self.assertRaisesRegex(ValueError, "together"):
                compare(root, root, before, "Test", "1", reopened=reopened, detector_off=off,
                        saved_project=project)
            with self.assertRaisesRegex(ValueError, "separate artifacts"):
                compare(root, root, before, "Test", "1", reopened=reopened, detector_off=off,
                        saved_project=before, routing_record=route)
            result = compare(root, root, before, "Test", "1", reopened=root / "program.wav", detector_off=off)
            self.assertFalse(result["reopened"]["matches"])


if __name__ == "__main__":
    unittest.main()
