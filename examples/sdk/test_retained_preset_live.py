# SPDX-License-Identifier: MIT
"""Acceptance verifier controls using synthetic callback observations."""

from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree.ElementTree import fromstring, tostring
from zipfile import ZipFile
import wave

live = import_module("replay-retained-preset-live")
callback = import_module("retained_preset_callback_replay")


class PresetLiveReplayTest(unittest.TestCase):
    def setUp(self):
        self.scratch = TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.directory = Path(self.scratch.name)
        stream = BytesIO()
        with wave.open(stream, "wb") as wav:
            wav.setparams((1, 2, 48000, 2, "NONE", "not compressed"))
            wav.writeframes(pack("<hh", 8192, -16384))
        self.wave = stream.getvalue()
        self.source = {
            "archive": self.put("recovery.ostfp", b"archive bytes"),
            "review": self.put("recovery-receipt.json", b"review bytes"),
            "preset": self.put("external-preset.bin", b"preset bytes"),
            "wave": live.identity(self.wave), "targetId": "effect", "range": [2, 4],
        }
        self.put("missing-inventory.json", b"inventory")
        self.project = self.put("recovered.project", b"saved project")
        self.capture = {"format": "OSTF-RetainedPresetMaster-1", "source": self.source,
                        "host": "synthetic test", "audioBackend": "test scheduler",
                        "sampleRateHz": 48000, "channels": 2, "frames": 5, "phases": {}}
        for pid, name in enumerate(live.PHASES, start=1):
            armed = name != "withdrawn"
            pcm = pack("<10f", 0, 0, 0, 0, .25, .25, -.5, -.5, 0, 0) if armed else bytes(40)
            self.capture["phases"][name] = {
                "processId": pid, "readyFrame": 1 if armed else -1, "admitted": armed,
                "project": self.project, "discontinuities": 0, "frames": 5,
                "sampleRateHz": 48000, "blockFrames": 2,
                "pcm": self.put(f"{name}.f32le", pcm),
            }
        restore = ({"status": "retained-audio", "targetFrameRange": [2, 4],
                    "targetId": "effect"}, self.wave)
        withdraw = ({"code": "HANDOFF_PREVIEW_BLOCKED", "findings": [
            {"code": "SDK.UNRESOLVED_RESOURCE", "targetId": "required-preset"}]}, None)
        prepare = patch.object(live.receiver, "prepare", side_effect=[restore, withdraw])
        self.prepare = prepare.start()
        self.addCleanup(prepare.stop)

    def put(self, name, data):
        (self.directory / name).write_bytes(data)
        return live.identity(data)

    def run_replay(self, archive=None):
        raw = json.dumps(self.capture).encode()
        capture = self.put("capture.json", raw)
        return live.replay(self.directory, archive or self.source["archive"]["sha256"],
                           self.source["review"]["sha256"], capture["sha256"])

    def test_three_independent_phases(self):
        result = self.run_replay()
        self.assertTrue(result["phases"]["reopened"]["admitted"])
        self.assertFalse(result["phases"]["withdrawn"]["admitted"])
        self.assertEqual(5, result["phases"]["restored"]["matchedStereoFrames"])

    def test_wrong_archive_refused_before_prepare(self):
        with self.assertRaisesRegex(ValueError, "OSTFP differs"):
            self.run_replay("0" * 64)
        self.prepare.assert_not_called()

    def test_late_receipt_is_refused(self):
        self.capture["phases"]["restored"]["readyFrame"] = 2
        with self.assertRaisesRegex(ValueError, "invalid boundary admission"):
            self.run_replay()

    def test_reused_reopen_process_is_refused(self):
        self.capture["phases"]["reopened"]["processId"] = 1
        with self.assertRaisesRegex(ValueError, "invalid boundary admission"):
            self.run_replay()

    def test_same_pcm_identity_does_not_qualify_shifted_playback(self):
        row = self.capture["phases"]["restored"]
        row["pcm"] = self.put("restored.f32le", pack("<10f", 0, 0, 0, 0, 0, 0, .25, .25, -.5, -.5))
        with self.assertRaisesRegex(ValueError, "differs at frame 2"):
            self.run_replay()

    def test_reopened_clock_mismatch_is_refused(self):
        self.capture["phases"]["reopened"]["sampleRateHz"] = 44100
        with self.assertRaisesRegex(ValueError, "invalid boundary admission"):
            self.run_replay()

    def test_tiny_master_residue_is_allowed_in_silence(self):
        row = self.capture["phases"]["withdrawn"]
        row["pcm"] = self.put("withdrawn.f32le", pack("<10f", *([1.5e-16] * 10)))
        peak = self.run_replay()["phases"]["withdrawn"]["silencePeak"]
        self.assertGreater(peak, 0)
        self.assertLessEqual(peak, live.MAX_SILENCE_PEAK)

    def test_silence_above_limit_is_refused(self):
        row = self.capture["phases"]["withdrawn"]
        row["pcm"] = self.put("withdrawn.f32le", pack("<10f", *([1e-14] * 10)))
        with self.assertRaisesRegex(ValueError, "withdrawn: master PCM"):
            self.run_replay()

    def test_nonzero_samples_must_be_exact(self):
        row = self.capture["phases"]["restored"]
        pcm = pack("<10f", 0, 0, 0, 0, .25000003, .25, -.5, -.5, 0, 0)
        row["pcm"] = self.put("restored.f32le", pcm)
        with self.assertRaisesRegex(ValueError, "differs at frame 2"):
            self.run_replay()

    def test_withdrawal_with_wrongly_latched_audio_fails(self):
        pcm = (self.directory / "restored.f32le").read_bytes()
        self.capture["phases"]["withdrawn"]["pcm"] = self.put("withdrawn.f32le", pcm)
        with self.assertRaisesRegex(ValueError, "withdrawn: master PCM"):
            self.run_replay()


class RecordedPresetLiveTest(unittest.TestCase):
    def test_pinned_independent_master_capture(self):
        fixture = Path(__file__).resolve().parent / "fixtures" / "retained-preset-host-acceptance.zip"
        self.assertEqual(live.identity(fixture.read_bytes())["sha256"],
                         "4a16c4ec6209204a32ccb5f41ed6cfa70c12cdffa88a67480458a3a746ade5b9")
        with TemporaryDirectory() as folder, ZipFile(fixture) as capture:
            capture.extractall(folder)
            evidence = live.replay(
                Path(folder),
                "327f5ee24b2449683a97847a77da3bd92fea6b5fdc77333bb39059885cc0e3d1",
                "35fd4116ac5ca753fccf116a8a2ec07edef62821bfa0cf23871322e057a7fbb4",
                "3d210e3483bf4334f039ad52f9b59b06282bb5da9f953360587d8e2164fe9a43",
            )
            self.check_offline_import(Path(folder), evidence["source"])
            replay = callback.replay(Path(folder), evidence,
                                     "49b736f67ce70410181522e5eeb7a2c0908d681420e581e0e847e8b56b0d99fe")
            self.assertEqual({name: row["enabledFrame"] for name, row in replay["phases"].items()},
                             {"restored": 4096, "withdrawn": None, "reopened": 6656, "late": 18432})
            for phase in replay["phases"].values():
                self.assertEqual(phase["comparedStereoFrames"], 43000)
            activity = replay["activity"]
            self.assertEqual((activity["recordedCallbacks"], activity["playingCallbacks"]), (97, 88))
            self.assertEqual(activity["enabledFrame"], 18944)
            self.assertEqual(activity["resources"]["status"], "none-observed")
            self.assertEqual(activity["resources"]["blockingIo"], "not-measured")
            self.check_resource_observations(Path(folder), evidence)
            self.check_false_callback_observations(Path(folder), evidence)
        self.assertEqual(evidence["source"]["range"], [12000, 42000])
        self.assertEqual(evidence["sampleRateHz"], 48000)
        for phase, admitted in (("restored", True), ("withdrawn", False), ("reopened", True)):
            self.assertEqual(evidence["phases"][phase]["matchedStereoFrames"], 43000)
            self.assertIs(evidence["phases"][phase]["admitted"], admitted)

    def check_resource_observations(self, folder, evidence):
        root = folder / "callback"
        contract_file = root / "observation.json"
        trace_file, _ = callback.trace.playing_trace(root / "activity", "mix")
        contract = contract_file.read_bytes()
        raw = trace_file.read_bytes()
        try:
            for scenario in ("control failed", "allocation observed"):
                with self.subTest(scenario=scenario):
                    observation, edited = json.loads(contract), json.loads(raw)
                    activity = edited["callbackResourceActivity"]
                    if scenario == "control failed":
                        activity["control"][2] = 0
                    else:
                        start, _ = edited["playingTimeline"]["blocks"][0]
                        cursor = 0
                        for (frames, _, _), counts in zip(edited["callbackTiming"]["blocks"],
                                                          activity["blocks"], strict=True):
                            if cursor == start:
                                counts[0] = 1
                                break
                            cursor += frames
                        else:
                            self.fail("A playing callback must have a resource counter row.")
                    data = json.dumps(edited).encode()
                    trace_file.write_bytes(data)
                    observation["activity"]["trace"] = live.identity(data)
                    pin = json.dumps(observation).encode()
                    contract_file.write_bytes(pin)
                    if scenario == "control failed":
                        with self.assertRaisesRegex(ValueError, "uncalibrated"):
                            callback.replay(folder, evidence, live.identity(pin)["sha256"])
                    else:
                        resources = callback.replay(folder, evidence, live.identity(pin)["sha256"])["activity"]["resources"]
                        self.assertEqual(resources["status"], "activity-observed")
                        self.assertEqual(resources["totals"]["allocations"], 1)
        finally:
            trace_file.write_bytes(raw)
            contract_file.write_bytes(contract)

    def check_false_callback_observations(self, folder, evidence):
        root = folder / "callback"
        contract_file = root / "observation.json"
        trace_file, original = callback.trace.playing_trace(root / "late", "mix")
        for scenario in ("wrong event", "callback gap"):
            with self.subTest(scenario=scenario):
                observation = json.loads(contract_file.read_bytes())
                edited = json.loads(json.dumps(original))
                if scenario == "wrong event":
                    edited["events"][0]["transportSecondsQ31"] += 89478
                else:
                    edited["playingTimeline"]["blocks"][1][1] += 89478
                raw = json.dumps(edited).encode()
                trace_file.write_bytes(raw)
                observation["phases"]["late"]["trace"] = live.identity(raw)
                observation_raw = json.dumps(observation).encode()
                contract_file.write_bytes(observation_raw)
                with self.assertRaisesRegex(ValueError, "master PCM differs|incomplete or altered"):
                    callback.replay(folder, evidence, live.identity(observation_raw)["sha256"])

    def check_offline_import(self, folder, source):
        files = folder / "offline"
        report = json.loads((files / "observation.json").read_bytes())
        self.assertEqual(report["scope"], "offline-adapter-import")
        self.assertEqual(report["archiveSha256"], source["archive"]["sha256"])
        self.assertFalse(report["directAccepted"])
        self.assertTrue(report["sameStateAfterDirectAttempt"])
        self.assertTrue(report["preparedImportAccepted"])
        self.assertEqual([report["beforeTrackCount"], report["afterTrackCount"], report["preparedTrackCount"]],
                         [0, 0, 1])
        self.assertEqual(report["audioPlacement"], source["range"])
        review = (folder / "recovery-receipt.json").read_bytes()
        selected, wav = live.receiver.prepare(
            (folder / "recovery.ostfp").read_bytes(), review, source["review"]["sha256"],
            (folder / "missing-inventory.json").read_bytes(),
            external_preset=(folder / "external-preset.bin").read_bytes(),
        )
        self.assertEqual(selected["status"], "retained-audio")
        self.assertEqual(live.identity(wav), source["wave"])
        start, end = source["range"]
        exporter = import_module("export-retained-dawproject")
        regenerated = exporter.dawproject_payload(wav, start, end - start)
        with ZipFile(files / "prepared.dawproject") as recorded, ZipFile(BytesIO(regenerated)) as rebuilt:
            self.assertEqual(recorded.namelist(), rebuilt.namelist())
            for name in recorded.namelist():
                if name == "project.xml":
                    captured_project = fromstring(recorded.read(name))
                    rebuilt_project = fromstring(rebuilt.read(name))
                    self.assertEqual(captured_project.find("Application").attrib["version"], report["sdkVersion"])
                    application = rebuilt_project.find("Application")
                    self.assertEqual(application.attrib["version"], live.SDK_VERSION)
                    application.set("version", report["sdkVersion"])
                    self.assertEqual(tostring(captured_project), tostring(rebuilt_project))
                else:
                    self.assertEqual(recorded.read(name), rebuilt.read(name))
        capture = import_module("check-retained-dawproject-capture")
        frames, observed = capture.float32_wave((files / "restored.wav").read_bytes(), 2)
        self.assertEqual(frames, report["restoredFrames"])
        self.assertEqual(report["panCenterDb"], -3)
        with wave.open(BytesIO(wav), "rb") as stream:
            pcm = stream.readframes(end - start)
        peaks = []
        for channel in ("left", "right"):
            mismatch, peak = capture.compare_float_render(observed, pcm, 0, start, end, -3, channel)
            self.assertIsNone(mismatch)
            peaks.append(peak)
        self.assertAlmostEqual(max(peaks), report["maxFloat32Error"], places=12)


if __name__ == "__main__":
    unittest.main()
