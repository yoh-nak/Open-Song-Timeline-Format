# SPDX-License-Identifier: MIT
from importlib import import_module
from copy import deepcopy
from dataclasses import asdict
from io import BytesIO
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree.ElementTree import fromstring
from zipfile import ZipFile

from ostf_sdk import SdkError, inspect_edition_ostfp, replace_ostfp_sidechain_gain

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools-editing"))

exporter = import_module("export-sidechain-dawproject")
replayer = import_module("replay-sidechain-dawproject-receiver")
native_replayer = import_module("replay-native-sidechain-host")
master_check = import_module("check-native-sidechain-master-playback")
live_replayer = import_module("replay-native-sidechain-live-import")
from prepare_native_sidechain_host_inputs import prepare_host_inputs
from native_dsp_preflight import reference_graph
from stage_native_sidechain_restore import stage_native_restore
from stage_native_sidechain_fallback import REVIEW_FORMAT, encode, render_subjects, stage_retained_restore
from review_native_sidechain_resume import OBSERVATION_FORMAT, review_resume
from sidechain_resume_boundary import admit_sidechain_boundary
from test_receive_ostfp_sidechain import PORT, STATE, fixture, prepare, with_external_preset


class SidechainHandoffTest(unittest.TestCase):
    def test_saved_graph_binds_reference_audio_and_rejects_a_different_preset(self):
        vectors = import_module("check-dsp-parameter-contract")
        original = fixture()
        with ZipFile(BytesIO(original)) as package:
            members = {name: package.read(name) for name in package.namelist()}
        manifest = json.loads(members["manifest.json"])
        production, = (row for row in manifest["documents"] if row["role"] == "productionSession")
        graph = reference_graph("mono-sidechain-compressor", 48000, 2)
        graph["nodes"][0].update(thresholdDb=-18, ratio=4, releaseFrames=2400)
        graph["nodes"].reverse()
        entry = {"id": "dsp", "role": "dsp", "path": "dsp.json", "family": "OSTF-Portable-DSP",
                 "version": "1.1.0", "required": False}
        manifest["documents"].append(entry)
        document = {"profile": entry["family"], "profileVersion": entry["version"], "id": entry["id"],
                    "score": {"formatVersion": "6.0.0", "sha256": manifest["score"]["sha256"]},
                    "productionSha256": production["sha256"], "graphs": [graph], "resources": []}
        archive = vectors.encode_project(members, manifest, entry, document)
        previous, previous_media = exporter.describe(original, "detector", PORT, 2, 48000, 4)
        review, media = exporter.describe(archive, "detector", PORT, 2, 48000, 4, graph_id=graph["id"])
        self.assertEqual(exporter.write_bundle(review, media), exporter.write_bundle(previous, previous_media))
        reference = review["portableGraph"]
        self.assertEqual(reference["memberPath"], entry["path"])
        self.assertNotEqual(reference["activePcmF32le"], reference["detectorSilentPcmF32le"])
        receipt, inputs = prepare_host_inputs(
            archive, "detector", PORT, 2, 48000, 4, expected_sha256=exporter.identity(archive)["sha256"],
            graph_id=graph["id"],
        )
        self.assertEqual(receipt["portableGraph"], reference)
        evidence = {**inputs, "source.ostfp": archive, "receipt.json": json.dumps(receipt).encode()}
        self.assertEqual(native_replayer.verified_preparation(evidence), receipt)
        recovered = with_external_preset(archive, STATE.data)
        authorized = ("reviewed-preset", STATE.data)
        linked, linked_media = prepare_host_inputs(
            recovered, "detector", PORT, 2, 48000, 4, expected_sha256=exporter.identity(recovered)["sha256"],
            graph_id=graph["id"], external_preset=authorized,
        )
        self.assertEqual(linked["portableGraph"], reference)
        self.assertEqual(linked_media, inputs)
        recovered_files = {**linked_media, "source.ostfp": recovered, "receipt.json": json.dumps(linked).encode()}
        self.assertEqual(native_replayer.verified_preparation(recovered_files, external_preset=authorized), linked)
        self.assertEqual(replayer.checker.reference_pcm(recovered, linked, external_preset=authorized),
                         replayer.checker.reference_pcm(archive, receipt))
        tampered = deepcopy(receipt)
        tampered["portableGraph"]["activePcmF32le"]["sha256"] = "0" * 64
        evidence["receipt.json"] = json.dumps(tampered).encode()
        with self.assertRaisesRegex(ValueError, "saved receipt"):
            native_replayer.verified_preparation(evidence)
        graph["nodes"][1]["ratio"] = 2
        changed = vectors.encode_project(members, manifest, entry, document)
        with self.assertRaises(SdkError) as rejected:
            exporter.describe(changed, "detector", PORT, 2, 48000, 4, graph_id=graph["id"])
        self.assertEqual(rejected.exception.diagnostic.code, "HANDOFF.GRAPH_STATE_MISMATCH")
        self.assertEqual(rejected.exception.pointer, "/graphs/0/nodes/1/ratio")

    def test_recovery_replays_older_receipt_without_changing_its_provenance(self):
        archive = with_external_preset(fixture(), STATE.data)
        authorized = ("reviewed-preset", STATE.data)
        receipt, inputs = prepare_host_inputs(
            archive, "detector", PORT, 2, 48000, 4, expected_sha256=exporter.identity(archive)["sha256"],
            external_preset=authorized,
        )
        original = {**receipt, "sdkVersion": "1.1.19"}
        files = {**inputs, "source.ostfp": archive, "receipt.json": json.dumps(original).encode()}
        self.assertEqual(native_replayer.verified_preparation(files, external_preset=authorized), original)
        for version in ("1.999.0", "2.0.0", "invalid"):
            with self.subTest(version=version), self.assertRaisesRegex(ValueError, "unsupported SDK version"):
                changed = {**original, "sdkVersion": version}
                native_replayer.verified_preparation(
                    {**files, "receipt.json": json.dumps(changed).encode()}, external_preset=authorized,
                )

    def test_vst3_replicated_detector_requires_the_actual_samples_and_accepted_callback(self):
        archive = fixture()
        receipt, _, program, detector = prepare(archive, "detector", PORT, 2, 48000, 4)
        trace = {"format": "OSTF-Vst3SidechainInputs-1", "processId": 20, "sampleRateHz": 48000,
                 "frames": 5, "omitted": 0,
                 "blocks": [{"offset": 0, "frames": 5, "detectorChannels": 2, "accepted": True}]}
        pcm = bytes(16) + b"".join(struct.pack("<ffff", left, right, key, key)
                                  for left, right, key in zip(program[::2], program[1::2], detector, strict=True))

        def verify(observed, captured):
            raw = json.dumps(observed).encode()
            active = {"processId": 20, "inputCapture": {"trace": native_replayer.identity(raw),
                                                       "pcm": native_replayer.identity(captured)}}
            files = {"source.ostfp": archive, "active-vst3-input.json": raw, "active-vst3-input.f32le": captured}
            return native_replayer.verify_vst3_inputs(files, receipt, active, "duplicate")

        self.assertEqual(verify(trace, pcm), {"encoding": "duplicate", "frames": 4, "extraSignalFrames": 3})
        changed = bytearray(pcm)
        struct.pack_into("<f", changed, 16 + 12, 0.125)
        with self.assertRaisesRegex(ValueError, "input sample differs"):
            verify(trace, bytes(changed))
        rejected = deepcopy(trace)
        rejected["blocks"][0]["accepted"] = False
        with self.assertRaisesRegex(ValueError, "input was not processed"):
            verify(rejected, pcm)

    def test_master_only_clock_requires_measured_rate_length_and_fresh_process(self):
        clock = {"sampleRateHz": 44100, "frames": 720}
        observed = {"audioBackend": "Dummy Audio", "phases": {
            phase: {**clock, "processId": index}
            for index, phase in enumerate(live_replayer.native.PHASES, start=1)
        }}
        self.assertEqual(live_replayer.verify_master_clock({"masterClock": observed}, clock), observed)
        for field, value, reason in (
            ("sampleRateHz", 48000, "clock or captured frame count"),
            ("frames", 719, "clock or captured frame count"),
            ("processId", observed["phases"]["active"]["processId"], "fresh host process"),
        ):
            with self.subTest(field=field):
                invalid = deepcopy(observed)
                invalid["phases"]["reopened"][field] = value
                with self.assertRaisesRegex(ValueError, reason):
                    live_replayer.verify_master_clock({"masterClock": invalid}, clock)

    def test_master_and_loopback_observations_distinguish_missing_signal_and_a_gap(self):
        clock = {"sampleRateHz": 48000, "frames": 5}
        reference = struct.pack("<10f", 0, 0, 0.25, -0.25, 0.5, -0.5, 0.25, 0.25, 0, 0)
        matched = master_check.compare_stream(bytes(16) + reference, reference, clock)
        self.assertEqual((matched["status"], matched["windowStartFrame"]), ("match", 2))
        absent = master_check.compare_stream(bytes(80), reference, clock)
        self.assertEqual(absent["status"], "no-signal")
        gap = master_check.compare_stream(reference[:16] + bytes(8) + reference[24:], reference, clock)
        self.assertEqual(gap["differences"], [{"kind": "unexpected-silence", "startFrame": 2, "endFrameExclusive": 3}])

    def test_isolated_endpoint_receipt_has_its_own_observation(self):
        source = fixture()
        receipt, _ = prepare_host_inputs(
            source, "detector", PORT, 2, 48000, 4, expected_sha256=exporter.identity(source)["sha256"],
        )
        _, expected = master_check.wave.reference_pcm(source, receipt)
        with TemporaryDirectory() as temporary:
            folder = Path(temporary)
            master_json, master_pcm, device_json, device_pcm, project = (
                folder / name for name in ("master.json", "master.f32", "device.json", "device.f32le", "saved.project")
            )
            master_json.write_text(json.dumps({"sampleRate": 48000, "callbackPcm": {
                "file": master_pcm.name, "frames": 4, "activationFrames": 4, "channels": 2, "written": True,
                "encoding": "float32-interleaved", "byteOrder": "little",
            }}), encoding="utf-8")
            device_json.write_text(json.dumps({
                "processId": 123, "sampleRateHz": 48000, "channels": 2, "frames": 4, "packets": 1,
                "discontinuities": 0, "timestampErrors": 0,
                "packetClock": {"version": 1, "omitted": 0, "rows": [[0, 4, 2, 0, 0]]},
            }), encoding="utf-8")
            master_pcm.write_bytes(expected)
            device_pcm.write_bytes(bytes(len(expected)))
            project.write_bytes(b"saved test fixture")
            verified = {"source.ostfp": source, "receipt.json": json.dumps(receipt).encode()}
            with patch.object(master_check.native, "replay", return_value=({}, verified)):
                observed = master_check.diagnose(folder, master_json, master_pcm, device_json, device_pcm, project,
                                                 capture_kind="endpoint")
            self.assertEqual(observed["master"]["status"], "match")
            self.assertEqual(observed["endpoint"]["status"], "no-signal")
            self.assertNotIn("process", observed)

    def test_observed_master_blocks_cover_the_entire_aligned_window(self):
        project = exporter.identity(b"saved project")
        master = exporter.identity(b"master pcm")
        route = {"hostStartFrame": 4096, "clock": {"frames": 4},
                 "phases": {phase: {"project": project, "pcm": master} for phase in native_replayer.PHASES}}
        files = {"routing.json": json.dumps(route).encode()}
        entry = {"project": project, "master": master, "nominalBlockFrames": 3,
                 "rows": [[4095, 3], [4098, 3]]}
        trace = {"format": "OSTF-NativeSidechainHostBlocks-1",
                 "routing": exporter.identity(files["routing.json"]),
                 "phases": {phase: deepcopy(entry) for phase in native_replayer.PHASES}}
        files["blocks.json"] = json.dumps(trace).encode()
        observed = live_replayer.verify_blocks(files, route)
        self.assertEqual(observed["active"]["windowPartitions"], [2, 2])
        self.assertEqual(observed["active"]["observedBlockSizes"], [3])
        trace["phases"]["active"]["rows"][1][0] = 4099
        files["blocks.json"] = json.dumps(trace).encode()
        with self.assertRaisesRegex(ValueError, "cover the master window"):
            live_replayer.verify_blocks(files, route)

    def test_vst3_disconnected_detector_keeps_the_saved_gain(self):
        from check_vst3_archive_receiver import VST3_REFERENCE_PLUGIN, author
        from native_plugin_state_package import NativeState
        from ostf_sdk import OstfpNativeSidechainPort

        state = NativeState("vst3", VST3_REFERENCE_PLUGIN, struct.pack("<8sd", b"V3GP\x01\0\0\0", 0.5))
        port = OstfpNativeSidechainPort("vst3-effect", state.format, state.plugin_id, "vst3-input.1", 1)
        archive = author(state, 2, 48000)
        report, _, program, _ = prepare(archive, "vst3-key", port, 2, 48000, 720)
        detached, active = replayer.checker.reference_pcm(archive, report)
        self.assertEqual(detached, struct.pack("<1440f", *(sample * 0.5 for sample in program)))
        self.assertNotEqual(active, detached)

        mono_archive = author(state, 1, 48000)
        mono_report, _, mono_program, _ = prepare(mono_archive, "vst3-key", port, 1, 48000, 720)
        with self.assertRaisesRegex(ValueError, "outside the supported"):
            replayer.checker.reference_pcm(mono_archive, mono_report)
        mono_detached, _ = replayer.checker.reference_pcm(mono_archive, mono_report, output_layout="mono-to-left")
        self.assertEqual(list(struct.iter_unpack("<ff", mono_detached)), [(sample * 0.5, 0) for sample in mono_program])

        prepared, materials = prepare_host_inputs(
            archive, "vst3-key", port, 2, 48000, 720,
            expected_sha256=exporter.identity(archive)["sha256"], export_reference_preset=True,
        )
        preset = materials["device-state.vstpreset"]
        self.assertEqual(preset[48:80], state.data * 2)
        self.assertEqual(prepared["files"]["device-state.vstpreset"], exporter.identity(preset))
        retained = {**materials, "source.ostfp": archive, "receipt.json": json.dumps(prepared).encode()}
        self.assertEqual(native_replayer.verified_preparation(retained), prepared)
        retained["device-state.vstpreset"] = preset[:-1] + b"x"
        with self.assertRaisesRegex(ValueError, "prepared input bytes differ"):
            native_replayer.verified_preparation(retained)

    def test_native_inputs_match_the_archive_and_reject_a_stale_identity(self):
        archive = fixture()
        sha256 = exporter.identity(archive)["sha256"]
        receipt, files = prepare_host_inputs(archive, "detector", PORT, 2, 48000, 4, expected_sha256=sha256)
        _, handoff = exporter.describe(archive, "detector", PORT, 2, 48000, 4)
        self.assertEqual(set(files), {"program.wav", "detector.wav", "device-state.bin"})
        self.assertEqual(receipt["clock"], {"sampleRateHz": 48000, "startFrame": 0, "frames": 4})
        self.assertEqual(receipt["archive"]["sha256"], sha256)
        self.assertEqual(receipt["files"], {name: exporter.identity(data) for name, data in files.items()})
        self.assertEqual(receipt["nativeState"], receipt["files"]["device-state.bin"])
        self.assertEqual(files["program.wav"], handoff["audio/program.wav"])
        self.assertEqual(files["detector.wav"], handoff["audio/detector.wav"])
        with self.assertRaises(exporter.SdkError) as stale:
            prepare_host_inputs(archive, "detector", PORT, 2, 48000, 4, expected_sha256="0" * 64)
        self.assertEqual(stale.exception.diagnostic.code, "RECEIVER.STALE_ARCHIVE")

    def test_native_host_replay_requires_fresh_local_preset_authorization(self):
        original = fixture()
        archive = with_external_preset(original, STATE.data)
        preset = ("reviewed-preset", STATE.data)
        receipt, media = prepare_host_inputs(
            archive, "detector", PORT, 2, 48000, 4,
            expected_sha256=exporter.identity(archive)["sha256"], external_preset=preset,
        )
        self.assertEqual(set(media), {"program.wav", "detector.wav", "device-state.bin"})
        self.assertEqual(receipt["verifiedPreset"]["identity"], receipt["nativeState"])
        self.assertEqual(receipt["verifiedPreset"]["deviceId"], PORT.device_id)
        self.assertNotIn("LOCAL_FILE", json.dumps(receipt))
        files = {**media, "source.ostfp": archive, "receipt.json": json.dumps(receipt).encode()}
        with self.assertRaisesRegex(ValueError, "requires local authorization"):
            native_replayer.verified_preparation(files)
        with self.assertRaisesRegex(ValueError, "preset ID differs"):
            native_replayer.verified_preparation(files, external_preset=("wrong-id", STATE.data))
        with self.assertRaises(SdkError) as wrong_bytes:
            native_replayer.verified_preparation(files, external_preset=(preset[0], b"wrong"))
        self.assertEqual(wrong_bytes.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        self.assertEqual(native_replayer.verified_preparation(files, external_preset=preset), receipt)

        baseline, _ = prepare_host_inputs(
            original, "detector", PORT, 2, 48000, 4,
            expected_sha256=exporter.identity(original)["sha256"],
        )
        self.assertEqual(replayer.checker.reference_pcm(archive, receipt, external_preset=preset),
                         replayer.checker.reference_pcm(original, baseline))
        modified = deepcopy(receipt)
        modified["verifiedPreset"]["deviceId"] = "different-device"
        altered_files = {**files, "receipt.json": json.dumps(modified).encode()}
        with self.assertRaisesRegex(ValueError, "prepared input bytes differ"):
            native_replayer.verified_preparation(altered_files, external_preset=preset)
        with self.assertRaisesRegex(ValueError, "prepared input bytes differ"):
            native_replayer.verified_preparation({**files, "device-state.bin": b"different-state"}, external_preset=preset)

    def test_packaged_vst3_external_preset_audition_requires_local_authorization(self):
        direct = import_module("replay-direct-sidechain-auditions")
        archive = Path(__file__).resolve().parent / "fixtures/reviewed-vst3-preset-audition.zip"
        case = "vst3-external"
        names = {"cases.json"} | {f"{case}/{name}" for name in (
            "project.ostfp", "receipt.json", "output.f32le", "reopened.json", "reopened.f32le",
        )}
        with TemporaryDirectory() as directory, ZipFile(archive) as fixture_bundle:
            root = Path(directory)
            (root / case).mkdir()
            self.assertCountEqual(fixture_bundle.namelist(), names)
            for name in names:
                (root / name).write_bytes(fixture_bundle.read(name))
            # The synthetic fixture deliberately uses the captured state bytes for the external preset.
            receipt = json.loads((root / case / "receipt.json").read_bytes())
            preset = root / "authorized-preset.bin"
            preset.write_bytes(bytes.fromhex(receipt["live"]["postProcessStateHex"]))
            with self.assertRaisesRegex(ValueError, "requires local authorization"):
                direct.replay(root, require_vst3_reopen=True)
            with self.assertRaisesRegex(ValueError, "outside this audition inventory"):
                direct.replay(root, preset_files={"wrong-case": ("reviewed-preset", preset)})
            report, retained = direct.replay(
                root, require_vst3_reopen=True, preset_files={case: ("reviewed-preset", preset)},
            )
            self.assertEqual(report["cases"][case]["verifiedPreset"]["identity"], receipt["nativeState"])
            self.assertEqual(report["cases"][case]["maxAbsoluteError"], 0.0)
            self.assertEqual(report["cases"][case]["clock"]["frames"], 2400)
            self.assertEqual(len(set(report["nativeVst3ReopenedPcm"][case]["processes"])), 2)
            self.assertEqual(retained.keys(), names)

    def test_packaged_external_preset_host_evidence_replays(self):
        fixtures = Path(__file__).resolve().parent / "fixtures"
        names = {"source.ostfp", "receipt.json", "routing.json", "device-state.bin", "program.wav", "detector.wav"}
        names.update(f"{phase}.{ext}" for phase in native_replayer.PHASES for ext in ("wav", "project"))
        for filename, extra, layout in (
            ("reviewed-sidechain-preset-host-acceptance.zip", set(), None),
            ("reviewed-vst3-preset-host-acceptance.zip", {native_replayer.REFERENCE_VST3_PRESET}, "mono-to-left"),
        ):
            with self.subTest(fixture=filename), TemporaryDirectory() as directory, ZipFile(fixtures / filename) as bundle:
                root = Path(directory)
                members = names | extra
                self.assertCountEqual(bundle.namelist(), members)
                for name in members:
                    (root / name).write_bytes(bundle.read(name))
                with self.assertRaisesRegex(ValueError, "requires local authorization"):
                    native_replayer.replay(root)
                result, _ = native_replayer.replay(root, preset_file=("reviewed-preset", root / "device-state.bin"))
                self.assertEqual(result.get("hostOutputLayout"), layout)
                self.assertEqual(result["clock"]["frames"], 2400)
                self.assertEqual(result["verifiedPreset"]["assetId"], "reviewed-preset")
                self.assertTrue(result["comparison"]["matches"])
                self.assertFalse(result["comparison"]["activeUndoReopenSameBytes"])
                for observation in result["comparison"]["captures"].values():
                    self.assertEqual(observation["maxAbsoluteError"], 0.0)

    def test_native_restore_preserves_material_and_separates_detector_from_main(self):
        source = fixture()
        sha256 = exporter.identity(source)["sha256"]
        receipt, expected = prepare_host_inputs(source, "detector", PORT, 2, 48000, 4, expected_sha256=sha256)
        plan, materials = stage_native_restore(source, "detector", PORT, 2, 48000, 4, expected_sha256=sha256)
        self.assertEqual(materials, expected)
        self.assertEqual(plan["files"], receipt["files"])
        program, detector = plan["inputs"]
        self.assertTrue(program["mainOutput"])
        self.assertFalse(detector["mainOutput"])
        self.assertEqual(plan["device"]["trackId"], program["id"])
        self.assertEqual(plan["auxiliaryRoute"], {"sourceId": detector["id"], "deviceId": PORT.device_id,
                         "portId": PORT.port_id, "channels": 1, "gainDb": 0})

    def test_native_restore_ignores_disabled_route_and_refuses_stale_archive(self):
        source = fixture(enabled=False, bound=False)
        plan, _ = stage_native_restore(source, "detector", PORT, 2, 48000, 4,
                                       expected_sha256=exporter.identity(source)["sha256"])
        self.assertEqual(plan["detectorMode"], "disabled")
        self.assertIsNone(plan["auxiliaryRoute"])
        self.assertFalse(plan["inputs"][1]["mainOutput"])
        with self.assertRaises(exporter.SdkError) as stale:
            stage_native_restore(source, "detector", PORT, 2, 48000, 4, expected_sha256="0" * 64)
        self.assertEqual(stale.exception.diagnostic.code, "RECEIVER.STALE_ARCHIVE")

    def test_retained_restore_binds_source_state_and_exact_render_window(self):
        source = fixture()
        sha256 = exporter.identity(source)["sha256"]
        plan, original = stage_native_restore(source, "detector", PORT, 2, 48000, 4, expected_sha256=sha256)
        receipt, state, program, detector = prepare(source, "detector", PORT, 2, 48000, 4)
        wet = tuple(replayer.checker.direct.clap_reference(state.data, program, detector, receipt["clock"]))

        def wave(samples):
            return exporter.float_wave(struct.pack(f"<{len(samples)}f", *samples), 2, 48000)

        retained = wave(wet)
        review = {"format": REVIEW_FORMAT, "subjects": render_subjects(plan), "renderWav": exporter.identity(retained)}

        def receive(record, audio, pin=None):
            data = encode(record)
            return stage_retained_restore(source, "detector", PORT, 2, 48000, 4, data, audio,
                                          expected_sha256=sha256, unavailable="device-unavailable",
                                          review_sha256=pin or exporter.identity(data)["sha256"])

        report, files = receive(review, retained)
        self.assertEqual(report["selectedSource"], "retained-audio")
        self.assertEqual(report["playback"]["media"], "retained.wav")
        self.assertEqual(files["source.ostfp"], source)
        self.assertEqual(files["device-state.bin"], original["device-state.bin"])
        self.assertEqual(json.loads(files["native-plan.json"]), plan)

        with self.assertRaises(exporter.SdkError) as altered:
            receive(review, wave(wet[:-2]))
        self.assertEqual(altered.exception.pointer, "/review/subjects")
        with self.assertRaises(exporter.SdkError) as stale:
            receive(review, retained, pin="0" * 64)
        self.assertEqual(stale.exception.pointer, "/review")

        trimmed = wave(wet[:-2])
        with self.assertRaises(exporter.SdkError) as wrong_window:
            receive({**review, "renderWav": exporter.identity(trimmed)}, trimmed)
        self.assertEqual(wrong_window.exception.pointer, "/retained/clock")
        wrong_inputs = deepcopy(review)
        wrong_inputs["subjects"]["inputsAndState"]["detector.wav"]["sha256"] = "0" * 64
        with self.assertRaises(exporter.SdkError) as wrong_detector:
            receive(wrong_inputs, retained)
        self.assertEqual(wrong_detector.exception.pointer, "/review/subjects")

        with TemporaryDirectory() as temporary:
            folder = Path(temporary)
            for name, payload in {**files, "receipt.json": encode(report)}.items():
                (folder / name).write_bytes(payload)
            prepared = b"native trial project"
            state_bytes = files["device-state.bin"]
            observation = {
                "format": OBSERVATION_FORMAT, "subjects": render_subjects(plan), "port": asdict(PORT),
                "preparedProject": exporter.identity(prepared), "deviceState": exporter.identity(state_bytes),
                "audition": exporter.identity(retained),
            }
            pin = exporter.identity(encode(review))["sha256"]

            def resume(current, project=prepared, state=state_bytes, audio=retained):
                return review_resume(folder, PORT, current, project, state, audio,
                                     archive_sha256=sha256, review_sha256=pin)

            accepted = resume(observation)
            self.assertEqual(accepted["status"], "eligible")
            self.assertEqual(accepted["selectedSource"], "retained-audio")
            self.assertEqual(accepted["nativeCandidate"]["preparedProject"], exporter.identity(prepared))
            self.assertEqual(resume(observation, project=b"changed project")["diagnostic"]["pointer"],
                             "/observation/preparedProject")
            silence = wave([0.0] * len(wet))
            mismatched = resume({**observation, "audition": exporter.identity(silence)}, audio=silence)
            self.assertEqual(mismatched["status"], "refused")
            self.assertEqual(mismatched["selectedSource"], "retained-audio")
            self.assertEqual(mismatched["diagnostic"]["code"], "RECEIVER.OUTPUT_MISMATCH")

            boundary = {"route_activation": "activation-1", "generation": 9, "playback_start_frame": 48_000,
                        "boundary_frame": 48_002, "prepared_generation": 9, "ready_frame": 48_001}
            live_project = exporter.identity(prepared)
            self.assertEqual(admit_sidechain_boundary(accepted, report, live_project, **boundary),
                             {"selectedSource": "native", "diagnostics": []})
            for change, expected_code in (({"ready_frame": 48_002}, "restore-ready-too-late"),
                                          ({"prepared_generation": 8}, "wrong-transport-generation")):
                decision = admit_sidechain_boundary(accepted, report, live_project, **(boundary | change))
                self.assertEqual(decision["selectedSource"], "retained")
                self.assertEqual(decision["diagnostics"][0]["code"], expected_code)
            decision = admit_sidechain_boundary(accepted, report, exporter.identity(b"stale project"), **boundary)
            self.assertEqual(decision["diagnostics"][0]["code"], "wrong-prepared-project")
            unready = boundary | {"ready_frame": None, "prepared_generation": None}
            self.assertEqual(admit_sidechain_boundary(accepted, report, live_project, **unready)["selectedSource"],
                             "retained")
            self.assertEqual(admit_sidechain_boundary(mismatched, report, live_project, **boundary)["diagnostics"][0]["code"],
                             "native-audition-unqualified")

    def test_replay_native_import_binds_prepared_state_and_saved_routes(self):
        source = fixture()
        receipt, files = prepare_host_inputs(
            source, "detector", PORT, 2, 48000, 4, expected_sha256=exporter.identity(source)["sha256"],
        )
        _, state, dry, detector = prepare(source, "detector", PORT, 2, 48000, 4)
        dry_wav = files["program.wav"]
        wet = tuple(replayer.checker.direct.clap_reference(state.data, dry, detector, receipt["clock"]))
        wet_wav = exporter.float_wave(struct.pack("<8f", *wet), 2, 48000)
        files.update({"source.ostfp": source, "receipt.json": json.dumps(receipt).encode()})
        phases = {}
        for phase in native_replayer.PHASES:
            project = phase.encode()
            wav = dry_wav if phase == "detached" else wet_wav
            files.update({f"{phase}.project": project, f"{phase}.wav": wav})
            phases[phase] = {
                "project": exporter.identity(project), "pcm": exporter.identity(wav),
                "tracks": {"program": "p", "detector": "d"},
                "detector": {"output": "none", "muted": False, "faderGainDb": 0, "pan": 0, "otherDestinations": []},
                "device": {"format": PORT.format, "pluginId": PORT.plugin_id, "state": receipt["nativeState"]},
                "route": None if phase == "detached" else
                    {"sourceTrackId": "d", "destination": "device-sidechain", "tapPoint": "postFader"},
            }
        observation = {
            "format": native_replayer.FORMAT, "archive": receipt["archive"], "clock": receipt["clock"],
            "preparation": exporter.identity(files["receipt.json"]), "phases": phases,
            "host": {"name": "Reference receiver", "version": "1.0", "os": "Test", "architecture": "x64"},
        }
        files["routing.json"] = json.dumps(observation).encode()
        with TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for filename, data in files.items():
                (directory / filename).write_bytes(data)
            result, retained = native_replayer.replay(directory)
            self.assertTrue(result["comparison"]["matches"])
            self.assertEqual(retained, files)
            self.assertNotIn("playback", result)
            playback = {"format": native_replayer.PLAYBACK_FORMAT, "routing": exporter.identity(files["routing.json"]),
                        "phases": {}}
            for process_id, phase in enumerate(native_replayer.PHASES, start=1):
                reference = dry if phase == "detached" else wet
                pcm = bytes(8) + struct.pack("<8f", *reference) + bytes(8)
                facts = {"processId": process_id, "sampleRateHz": 48000, "channels": 2,
                         "frames": 6, "packets": 1, "discontinuities": 0, "timestampErrors": 0}
                if phase == "reopened":
                    facts["packets"] = 2
                    facts["packetClock"] = {"version": 1, "omitted": 0,
                                            "rows": [[0, 3, 0, 100, 1000], [3, 3, 0, 103, 1625]]}
                capture = json.dumps(facts).encode()
                (directory / f"{phase}-process.f32le").write_bytes(pcm)
                (directory / f"{phase}-process.json").write_bytes(capture)
                playback["phases"][phase] = {"project": phases[phase]["project"], "pcm": exporter.identity(pcm),
                                              "capture": exporter.identity(capture), "startFrame": 1}
            playback_path = directory / "playback.json"
            playback_path.write_text(json.dumps(playback), encoding="utf-8")
            measured, _ = native_replayer.replay(directory)
            self.assertEqual(set(measured["playback"]["captures"]), set(native_replayer.PHASES))
            self.assertTrue(all(row["matches"] for row in measured["playback"]["captures"].values()))
            reopened = measured["playback"]["captures"]["reopened"]["packetClock"]
            self.assertEqual([anchor["deviceFrame"] for anchor in reopened["anchors"]], [101, 104])
            bad_facts = json.loads(capture)
            bad_facts["packetClock"]["rows"][1][0] = 4
            bad_capture = json.dumps(bad_facts).encode()
            reopened_receipt = directory / "reopened-process.json"
            reopened_receipt.write_bytes(bad_capture)
            playback["phases"]["reopened"]["capture"] = exporter.identity(bad_capture)
            playback_path.write_text(json.dumps(playback), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "copied-frame order"):
                native_replayer.replay(directory)
            reopened_receipt.write_bytes(capture)
            playback["phases"]["reopened"]["capture"] = exporter.identity(capture)
            playback["phases"]["reopened"]["startFrame"] = 2
            playback_path.write_text(json.dumps(playback), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "live playback PCM differs"):
                native_replayer.replay(directory)
            playback["phases"]["reopened"]["startFrame"] = 1
            playback_path.write_text(json.dumps(playback), encoding="utf-8")
            peer = deepcopy(observation)
            peer.update(format=live_replayer.FORMAT, hostStartFrame=4096)
            peer_playback = deepcopy(playback)
            for phase in native_replayer.PHASES:
                master = struct.pack("<8f", *(dry if phase == "detached" else wet))
                (directory / f"{phase}-master.f32le").write_bytes(master)
                peer["phases"][phase]["pcm"] = exporter.identity(master)
            route_path = directory / "routing.json"
            route_path.write_text(json.dumps(peer), encoding="utf-8")
            peer_playback["routing"] = exporter.identity(route_path.read_bytes())
            playback_path.write_text(json.dumps(peer_playback), encoding="utf-8")
            live, _ = live_replayer.replay(directory)
            self.assertEqual(live["hostStartFrame"], 4096)
            self.assertTrue(live["master"]["reopened"]["matches"])
            (directory / "reopened-master.f32le").write_bytes(bytes(32))
            with self.assertRaisesRegex(ValueError, "master PCM differs"):
                live_replayer.replay(directory)
            route_path.write_text(json.dumps(observation), encoding="utf-8")
            playback_path.write_text(json.dumps(playback), encoding="utf-8")
            (directory / "device-state.bin").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "prepared input bytes differ"):
                native_replayer.replay(directory)
            (directory / "device-state.bin").write_bytes(state.data)
            observation["phases"]["reopened"]["route"] = None
            (directory / "routing.json").write_text(json.dumps(observation), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "requested sidechain"):
                native_replayer.replay(directory)

    def test_receiver_receipt_checks_bound_route_and_native_project(self):
        report, media = exporter.describe(fixture(), "detector", PORT, 2, 48000, 4)
        report["dawproject"] = exporter.identity(exporter.write_bundle(report, media))
        tracks = {"program": "p", "detector": "d"}
        device = {"format": PORT.format, "pluginId": PORT.plugin_id, "state": report["nativeState"]}
        route = {"sourceTrackId": "d", "destination": "device-sidechain", "tapPoint": "postFader"}
        observed = {key: report[key] for key in ("archive", "dawproject", "clock")}
        host = {"name": "Reference receiver", "version": "1.0", "os": "Test", "architecture": "x64"}
        observed.update(format=replayer.FORMAT, host=host, phases={})
        captured = {"savedProjects": {}, "captures": {}}
        for phase in replayer.PHASES:
            project_id = exporter.identity(phase.encode())
            pcm_id = exporter.identity((phase + "-pcm").encode())
            captured["savedProjects"][phase] = project_id
            captured["captures"][phase] = {"output": pcm_id}
            imported = phase == "mutedImport"
            observed["phases"][phase] = {
                "project": project_id, "pcm": pcm_id, "tracks": tracks,
                "detector": {"output": "main" if imported else "none", "muted": imported,
                             "faderGainDb": 0, "pan": 0, "otherDestinations": []},
                "device": None if imported else device,
                "route": route if phase in ("active", "undo", "reopened") else None,
            }
        self.assertEqual(replayer.verify_route(observed, report, captured), host)
        for key, value, message in (("project", captured["savedProjects"]["active"], "does not identify"),
                                    ("route", None, "requested sidechain"),
                                    ("device", {**device, "state": exporter.identity(b"other")}, "saved state")):
            with self.subTest(key=key):
                changed = deepcopy(observed)
                changed["phases"]["reopened"][key] = value
                with self.assertRaisesRegex(ValueError, message):
                    replayer.verify_route(changed, report, captured)

    def test_program_and_detector_media_are_independent_and_muted_on_import(self):
        report, media = exporter.describe(fixture(), "detector", PORT, 2, 48000, 4)
        bundle = exporter.write_bundle(report, media)
        with ZipFile(BytesIO(bundle)) as zip_file:
            self.assertEqual(set(zip_file.namelist()),
                             {"project.xml", "metadata.xml", "audio/program.wav", "audio/detector.wav"})
            project = fromstring(zip_file.read("project.xml"))
            for track in report["tracks"]:
                lane = project.find(f".//Lanes[@track='{track['id']}']")
                clip = lane.find("Clips/Clip")
                self.assertEqual((clip.get("time"), round(float(clip.get("duration")) * 48000)), ("0", 4))
                self.assertEqual(clip.find("Audio/File").get("path"), track["wavePath"])
                self.assertEqual(exporter.identity(zip_file.read(track["wavePath"])), track["wave"])
            self.assertEqual(project.find(".//Track[@id='detector']/Channel/Mute").get("value"), "true")
            self.assertEqual(project.find(".//Track[@id='program']/Channel/Mute").get("value"), "false")
            self.assertEqual(project.findall(".//Devices") + project.findall(".//Sends"), [])
            self.assertEqual(struct.unpack("<4f", zip_file.read("audio/detector.wav")[-16:]), (0.25, -0.5, 0, 0.5))

    def test_preview_guard_and_existing_output_are_preserved(self):
        source = fixture()
        package = inspect_edition_ostfp(source, exporter.LIMITS)
        edited = replace_ostfp_sidechain_gain(source, package.original.identify(), exporter.LIMITS, "detector",
                                              PORT.device_id, -6.020599913279624).copy_bytes()
        report, original_media = exporter.describe(source, "detector", PORT, 2, 48000, 4)
        _, edited_media = exporter.describe(edited, "detector", PORT, 2, 48000, 4)
        self.assertEqual(original_media["audio/program.wav"], edited_media["audio/program.wav"])
        self.assertNotEqual(original_media["audio/detector.wav"], edited_media["audio/detector.wav"])
        with TemporaryDirectory() as temporary:
            directory = Path(temporary)
            input_path, receipt, target = (directory / name for name in ("source.ostfp", "preview.json", "out.dawproject"))
            receipt.write_text(json.dumps(report), encoding="utf-8")
            command = [sys.executable, "-B", str(Path(exporter.__file__)), str(input_path), "detector", PORT.device_id,
                       PORT.format, PORT.plugin_id, PORT.port_id, "--frames", "4", "--accept", str(receipt), "--output", str(target)]
            input_path.write_bytes(edited)
            result = subprocess.run(command, capture_output=True, timeout=30)
            self.assertEqual((result.returncode, json.loads(result.stdout)["diagnostic"]["code"]), (2, "HANDOFF.STALE_PREVIEW"))
            self.assertFalse(target.exists())
            self.assertEqual(input_path.read_bytes(), edited)
            input_path.write_bytes(source)
            self.assertEqual(subprocess.run(command, capture_output=True, timeout=30).returncode, 0)
            before = target.read_bytes()
            self.assertEqual(subprocess.run(command, capture_output=True, timeout=30).returncode, 2)
            self.assertEqual(target.read_bytes(), before)
            self.assertEqual(input_path.read_bytes(), source)


if __name__ == "__main__":
    unittest.main()
