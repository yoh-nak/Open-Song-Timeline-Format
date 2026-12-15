# SPDX-License-Identifier: MIT

from importlib import import_module
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
from warnings import catch_warnings, simplefilter
from zipfile import ZipFile

check = import_module("check-addressed-note-reopen")
mpe = import_module("check-addressed-note-mpe-route")
ump = import_module("check-addressed-note-ump-route")
capture = import_module("check-addressed-note-ump-capture")
file_reopen = import_module("check-addressed-ump-file-reopen")


class AddressedReopenTests(TestCase):
    def test_saved_gate_loss_is_reported_at_the_intended_note(self):
        intended = [{"noteId": "first", "startFrame": 0, "endFrame": 4800, "channel": 0, "pitch": 69, "velocity": 64},
                    {"noteId": "second", "startFrame": 2400, "endFrame": 7200, "channel": 0, "pitch": 69, "velocity": 96}]
        actual = check.saved_gate_observation(b"0,4800,0,69,64\n2400,4800,0,69,96\n", intended)
        self.assertEqual(actual["diagnostics"], [{"code": "saved-note-field-mismatch", "targetId": "second",
                                                 "pointer": "/notes/1/endFrame", "expected": 7200, "actual": 4800}])

    def test_reopen_can_renumber_ids_but_must_keep_the_expression_address(self):
        def trace(first, second, target):
            return [{"type": kind, "noteId": note, "port": 0, "channel": 0, "key": 69,
                     "expression": 6 if kind == 4 else -1, "value": .25, "transportFlags": 20,
                     "transportSecondsQ31": round(frame * (1 << 31) / check.RATE),
                     "transportOffset": 0, "offset": 0}
                    for kind, note, frame in ((0, first, 0), (0, second, 2400), (4, target, 3600),
                                              (1, first, 4800), (1, second, 7200))]

        original = check.event_signature(trace(5, 17, 5))
        self.assertEqual(original, check.event_signature(trace(70, 86, 70)))
        self.assertNotEqual(original, check.event_signature(trace(70, 86, 86)))
        self.assertNotEqual(original, check.event_signature(trace(-1, -1, -1)))

    def test_fixed_mpe_audition_targets_one_of_two_overlapping_notes(self):
        plan = mpe.fixture_plan((mpe.HERE / "stacked-notes.ostf").read_bytes())
        self.assertEqual(len(plan), 7)
        self.assertIn((3600, "first-a", "pressure", [0xd1, 32]), plan)
        self.assertEqual(plan[-1][:2], (7200, "second-a"))
        self.assertEqual(plan[-1][3], [0x82, 69, 0])

    def test_ump_uses_the_same_gate_and_pressure_frames_as_mpe(self):
        score = (mpe.HERE / "stacked-notes.ostf").read_bytes()
        packets, losses = ump.prepare(score)
        addresses = {(frame, kind): message[0] & 0xf
                     for frame, _, kind, message in mpe.fixture_plan(score) if kind != "initial-pressure"}
        kinds = {8: "note-off", 9: "note-on", 10: "pressure"}
        for frame, header, _ in packets:
            opcode = (header >> 20) & 0xf
            if opcode in kinds:
                self.assertEqual((header >> 8) & 0xff, addresses.pop((frame, kinds[opcode])) - 1)
        self.assertEqual(addresses, {})
        self.assertEqual([item["code"] for item in losses], ["UMP_SCORE_IDS_OMITTED"])

    def test_ump_clip_retains_the_packet_order_and_requires_the_audition_clock(self):
        score = (mpe.HERE / "stacked-notes.ostf").read_bytes()
        packets, _ = ump.prepare(score)
        clip = ump.clip_bytes(packets)
        self.assertEqual(ump.read_clip(clip), packets)
        tempo_10ns = struct.unpack_from(">I", clip, len(ump.CLIP_MAGIC) + 16)[0]
        self.assertEqual(tempo_10ns * 10 * check.RATE, 1_000_000_000 * 24_000)
        legacy = bytearray(clip)
        struct.pack_into(">I", legacy, len(ump.CLIP_MAGIC) + 16, 5_000_000)
        with self.assertRaisesRegex(ValueError, "tempo"):
            ump.read_clip(legacy)
        self.assertEqual(ump.read_clip(legacy, allow_legacy_capture_clock=True), packets)
        body = len(ump.CLIP_MAGIC) + 4 * len(ump.CLIP_HEADER)
        # A single Delta Clockstamp can cover simultaneous messages.
        simultaneous_delta = body + 12
        self.assertEqual(ump.read_clip(clip[:simultaneous_delta] + clip[simultaneous_delta + 4:]), packets)
        changed = bytearray(clip)
        struct.pack_into(">I", changed, len(ump.CLIP_MAGIC) + 4, 0x003001e0)
        with self.assertRaisesRegex(ValueError, "timing resolution"):
            ump.read_clip(changed)
        with self.assertRaisesRegex(ValueError, "end frame"):
            ump.read_clip(clip[:-4])

    def test_clap_ump_host_claim_and_event_delivery_are_independent(self):
        trace = {"sampleRate": 48000, "omitted": 0, "noteDialects": {"plugin": 8, "host": 3},
                 "callbackTiming": {"omitted": 0, "blocks": [[128, 80, 1]]}, "events": []}
        expected = [(0, 0x44920003, 0x80008a00)]
        report = capture.inspect(expected, trace, None)
        self.assertEqual([entry["code"] for entry in report["diagnostics"]],
                         ["CLAP_HOST_MIDI2_UNADVERTISED", "CLAP_MIDI2_DELIVERY_ABSENT"])
        trace["noteDialects"]["host"] = 8
        trace["events"] = [{"type": 10, "port": 0, "frame": 0, "offset": 0, "midi": [0x90, 69, 64]}]
        report = capture.inspect(expected, trace, None)
        self.assertEqual([entry["code"] for entry in report["diagnostics"]],
                         ["CLAP_MIDI2_CONVERTED_OR_OTHER_DIALECT"])
        self.assertEqual(report["observedMidi1"], [{"frame": 0, "offset": 0, "bytes": [0x90, 69, 64]}])

    def test_clap_ump_capture_checks_offsets_against_callback_boundaries(self):
        expected, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        block_frames = 1000
        frames = ump.native.FRAMES
        trace = {"sampleRate": 48000, "omitted": 0, "noteDialects": {"plugin": 8, "host": 8},
                 "callbackTiming": {"omitted": 0, "blocks": [[block_frames, 80, 1]] * (frames // block_frames)},
                 "callbackPcm": {"frames": frames}, "events": []}
        for frame, header, value in expected:
            start = frame // block_frames * block_frames
            trace["events"].append({
                "frame": frame, "type": 12, "port": 0, "ump": [header, value, 0, 0],
                "transportFlags": 20, "transportOffset": 0, "offset": frame - start,
                "transportSecondsQ31": round(start * 2**31 / 48000),
            })
        pcm = b"".join(struct.pack("<ff", sample / 8, sample / 8) for (sample,) in ump.expected_signal())
        with patch.object(ump.native.pcm_reader, "read_callback_pcm", return_value=pcm):
            self.assertEqual(capture.inspect(expected, trace, None)["status"], "matched")
            event = trace["events"][2]
            offset = event["offset"]
            # Shift both offsets together so the derived project-frame coordinate stays intact.
            event.update(offset=offset + 1, transportOffset=1)
            result = capture.inspect(expected, trace, None)
            self.assertEqual(result["observedPackets"], expected)
            self.assertEqual(result["diagnostics"], [{
                "code": "CLAP_MIDI2_CALLBACK_OFFSET_MISMATCH", "targetId": "lead", "pointer": "/events/2/offset",
                "cause": "The UMP offset does not locate its frame in the recorded callback.",
                "callbackIndex": 2, "callbackStartFrame": 2000, "capturedFrame": 2400, "observedOffset": 401,
            }])
            event.update(offset=offset, transportOffset=0)
            transport = {key: event[key] for key in ("transportFlags", "transportOffset", "transportSecondsQ31")}
            event.update(transportFlags=0, transportOffset=0, transportSecondsQ31=0)
            with self.assertRaisesRegex(ValueError, "playing CLAP seconds timeline"):
                capture.inspect(expected, trace, None)
            self.assertEqual(capture.inspect(expected, trace, None, callback_origin=0)["status"], "matched")
            wrong_origin = capture.inspect(expected, trace, None, callback_origin=1)
            self.assertEqual(wrong_origin["diagnostics"][0]["code"], "CLAP_MIDI2_DELIVERY_MISMATCH")
            event.update(transport)
            trace["events"].append({"type": 10, "port": 0, "frame": 0, "offset": 0, "midi": [0x90, 69, 64]})
            mixed = capture.inspect(expected, trace, None)
            self.assertEqual(mixed["diagnostics"][0]["code"], "CLAP_MIDI2_MIXED_DELIVERY")
            trace["events"].pop()
            trace["callbackTiming"]["blocks"] = trace["callbackTiming"]["blocks"][:-1]
            with self.assertRaisesRegex(ValueError, "different frame counts"):
                capture.inspect(expected, trace, None)

    def test_native_midi1_control_requires_bound_trace_and_a_paired_note(self):
        trace = {"sampleRate": 48000, "omitted": 0, "noteDialects": {"plugin": 10, "host": None},
                 "callbackTiming": {"omitted": 0, "blocks": [[32, 80, 1]]}, "events": [
                     {"type": 10, "port": 0, "frame": 0, "offset": 0, "midi": [0x90, 69, 64]},
                     {"type": 10, "port": 0, "frame": 24, "offset": 24, "midi": [0x80, 69, 0]},
                 ]}
        identity = ump.native.playback.identify
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, retained = root / "source", root / "retained"
            source.mkdir()
            project = b"opaque project"
            (source / "project.native").write_bytes(project)
            report = {"scope": "native-midi1-control",
                      "host": {"name": "Test", "version": "1", "os": "Windows", "architecture": "x64", "driver": "test"},
                      "savedProject": identity(project), "hostBinary": identity(b"host"), "module": identity(b"plugin"),
                      "observations": {}}
            receipt = source / "host.json"
            for phase in ("before", "reopened"):
                payload = json.dumps(trace).encode()
                (source / f"{phase}.json").write_bytes(payload)
                report["observations"][phase] = identity(payload)
            receipt.write_text(json.dumps(report), encoding="utf-8")
            replay = capture.replay_midi1_control(source, retained)
            self.assertEqual(replay, capture.replay_midi1_control(retained))
            self.assertEqual(replay["phases"]["before"]["observedMidi1"][0]["bytes"], [0x90, 69, 64])
            trace["events"][-1]["midi"][1] = 70
            modified = json.dumps(trace).encode()
            (source / "reopened.json").write_bytes(modified)
            with self.assertRaisesRegex(ValueError, "trace differs from its receipt"):
                capture.replay_midi1_control(source)
            report["observations"]["reopened"] = identity(modified)
            receipt.write_text(json.dumps(report), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "located MIDI 1.0 note messages"):
                capture.replay_midi1_control(source)

    def test_file_reopen_distinguishes_stable_loss_from_a_changed_reopen(self):
        expected, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        original = ump.clip_bytes(expected)
        remap = [(frame, header & ~0xf000000, value) for frame, header, value in expected]
        changed_clip = ump.clip_bytes(remap)
        end_size = 4 * 4
        with_name = changed_clip[:-end_size] + struct.pack(
            ">IIII", 0xd0000103, 0x74657374, 0, 0) + changed_clip[-end_size:]
        stable = file_reopen.compare(original, changed_clip, with_name)
        self.assertEqual(stable["status"], "stable")
        self.assertFalse(stable["exportBytesEqual"])
        self.assertFalse(stable["losslessAudition"])
        self.assertEqual(stable["reopened"]["diagnostics"][0]["code"], "UMP_GESTURE_WORDS_CHANGED")
        self.assertTrue(file_reopen.compare(original, original, original)["losslessAudition"])
        moved_pressure = [(frame + (frame == 3600), header, value) for frame, header, value in remap]
        moved = file_reopen.compare(original, changed_clip, ump.clip_bytes(moved_pressure))
        self.assertEqual(moved["status"], "changed")
        self.assertTrue(any(row.get("frameError") == "1" for row in moved["reopened"]["diagnostics"]))

    def test_detailed_ump_losses_locate_reset_pitch_and_inserted_controls(self):
        expected, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        source = ump.clip_bytes(expected)
        export = [(0, 0x44b20700, 0x80000000)]
        for index, (frame, header, value) in enumerate(expected):
            if index == 0:
                continue
            if (header >> 20) & 15 == 9:
                header, value = header & ~255, value & 0xffff0000
            export.append((frame, header, value))
        changed = ump.clip_bytes(export)
        report = file_reopen.compare(source, changed, changed, detailed=True)
        self.assertEqual(report["status"], "stable")
        self.assertFalse(report["losslessAudition"])
        rows = report["reopened"]["packetDiagnostics"]
        self.assertEqual([row["code"] for row in rows],
                         ["UMP_NOTE_PITCH_ATTRIBUTE_OMITTED", "UMP_NOTE_PITCH_ATTRIBUTE_OMITTED",
                          "UMP_NOTE_MANAGEMENT_OMITTED", "UMP_CHANNEL_PACKET_ADDED"])
        reset = rows[2]
        self.assertEqual((reset["frame"], reset["pointer"], reset["target"]),
                         ("0", "/sourcePackets/0", {"group": 4, "channel": 3, "noteIndex": 0}))
        self.assertNotIn("noteIndex", rows[3]["target"])
        swapped = ump.clip_bytes([expected[1], expected[0], *expected[2:]])
        reordered = file_reopen.compare(source, source, swapped, detailed=True)
        self.assertEqual(reordered["status"], "changed")
        self.assertEqual(reordered["reopened"]["packetDiagnostics"][0]["code"], "UMP_PACKET_ORDER_CHANGED")

    def test_file_reopen_capture_rejects_extra_changes_in_the_pressure_control(self):
        expected, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        original = ump.clip_bytes(expected)
        remap = [(frame, header & ~0xf000000, value) for frame, header, value in expected]
        converted = ump.clip_bytes(remap)
        retargeted = [(frame, header ^ (0x100 if frame == 3600 else 0), value) for frame, header, value in remap]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            capture_dir = root / "capture"
            native_folder = capture_dir / "native"
            native_folder.mkdir(parents=True)
            (native_folder / "project.fixture").write_bytes(b"native example")
            for name, data in zip(file_reopen.CAPTURE_CLIPS, (original, converted, converted, ump.clip_bytes(retargeted))):
                (capture_dir / name).write_bytes(data)
            saved = root / "saved"
            result = file_reopen.replay_capture(capture_dir, saved)
            self.assertEqual(result, file_reopen.replay_capture(saved, expected_packets=expected))
            self.assertEqual(result["pressureControl"]["changedIndex"], 1)
            self.assertIn("project.fixture", result["nativeFiles"])
            # Mutating the evidence's source would otherwise rebase the entire comparison.
            (saved / "source.midi2").write_bytes(converted)
            with self.assertRaises(ump.ClipPacketMismatch) as mismatch:
                file_reopen.replay_capture(saved, expected_packets=expected)
            self.assertEqual(mismatch.exception.diagnostic["pointer"], "/packets/0")
            self.assertEqual(mismatch.exception.diagnostic["targetId"], "note-index-0")
            (saved / "source.midi2").write_bytes(original)
            moved = [(frame + (frame == 3600), header, value) for frame, header, value in retargeted]
            (saved / "retargeted.midi2").write_bytes(ump.clip_bytes(moved))
            refused = root / "refused"
            with self.assertRaisesRegex(ValueError, "change only the reopened pressure Note Index"):
                file_reopen.replay_capture(saved, refused)
            self.assertFalse(refused.exists())

    def test_file_reopen_retains_exports_that_lose_the_pressure_address(self):
        expected, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        original = ump.clip_bytes(expected)
        without_pressure = ump.clip_bytes([event for event in expected if (event[1] >> 20) & 15 != 10])
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            capture_dir = root / "capture"
            native_folder = capture_dir / "native"
            native_folder.mkdir(parents=True)
            (native_folder / "project.fixture").write_bytes(b"native example")
            (capture_dir / "source.midi2").write_bytes(original)
            (capture_dir / "before.midi2").write_bytes(without_pressure)
            (capture_dir / "reopened.midi2").write_bytes(without_pressure)
            saved = root / "saved"
            report = file_reopen.replay_capture(capture_dir, saved, detailed=True)
            self.assertEqual(report, file_reopen.replay_capture(saved, detailed=True))
            self.assertEqual(report["status"], "stable")
            self.assertFalse(report["losslessAudition"])
            self.assertEqual(report["pressureControl"]["status"], "unavailable")
            self.assertEqual(report["pressureControl"]["observedPressurePackets"], 0)
            self.assertFalse((saved / "retargeted.midi2").exists())

            # An addressable pair still requires a real negative control.
            (capture_dir / "before.midi2").write_bytes(original)
            (capture_dir / "reopened.midi2").write_bytes(original)
            with self.assertRaisesRegex(ValueError, "require the retargeted.midi2 negative control"):
                file_reopen.replay_capture(capture_dir)

    def test_saved_clip_separates_stored_bytes_from_timed_packets(self):
        expected, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        clip = ump.clip_bytes(expected)
        simultaneous = len(ump.CLIP_MAGIC) + 4 * len(ump.CLIP_HEADER) + 12
        reencoded = clip[:simultaneous] + clip[simultaneous + 4:]
        changed = [(frame, header ^ (1 << 8) if frame == 3600 else header, value)
                   for frame, header, value in expected]
        with TemporaryDirectory() as temporary:
            project = Path(temporary) / "saved.zip"
            member = "clips/notes.midi2"
            with ZipFile(project, "w") as package:
                package.writestr(member, reencoded)
            original = project.read_bytes()
            identity, result = capture.inspect_saved_clip(project, member, clip, expected)
            self.assertEqual(identity, check.playback.identify(original))
            self.assertEqual(result, {"member": member, "identity": check.playback.identify(reencoded),
                                      "packetCount": 7, "sameBytesAsInputClip": False})
            self.assertEqual(project.read_bytes(), original)
            with self.assertRaisesRegex(ValueError, "exactly one project member"):
                capture.inspect_saved_clip(project, "absent.midi2", clip, expected)
            with ZipFile(project, "w") as package:
                package.writestr(member, ump.clip_bytes(changed))
                package.writestr("unrelated.midi2", clip)
            with self.assertRaises(ump.ClipPacketMismatch) as mismatch:
                capture.inspect_saved_clip(project, member, clip, expected)
            self.assertEqual(mismatch.exception.diagnostic["memberPath"], member)
            self.assertEqual(mismatch.exception.diagnostic["pointer"], "/packets/4")
            self.assertEqual(mismatch.exception.diagnostic["frame"], 3600)
            with ZipFile(project, "a") as package, catch_warnings():
                simplefilter("ignore", UserWarning)
                package.writestr(member, clip)
            with self.assertRaisesRegex(ValueError, "exactly one project member"):
                capture.inspect_saved_clip(project, member, clip, expected)

    def test_file_reopen_pressure_requires_both_active_addresses_on_its_route(self):
        packets, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        pressure_frame, pressure_header, value = next(row for row in packets if (row[1] >> 20) & 15 == 10)
        originals = ump.clip_bytes(packets)
        causes = ((pressure_frame, pressure_header ^ (1 << 24)),
                  (pressure_frame, pressure_header ^ (1 << 16)),
                  (5000, pressure_header))
        with TemporaryDirectory() as temporary:
            directory = Path(temporary)
            (directory / "native").mkdir()
            (directory / "native/project.fixture").write_bytes(b"native example")
            (directory / "source.midi2").write_bytes(originals)
            for frame, header in causes:
                with self.subTest(frame=frame, header=header):
                    moved = [(frame, header, value) if row == (pressure_frame, pressure_header, value) else row
                             for row in packets]
                    changed = ump.clip_bytes(sorted(moved, key=lambda row: row[0]))
                    for name in ("before.midi2", "reopened.midi2"):
                        (directory / name).write_bytes(changed)
                    report = file_reopen.replay_capture(directory)
                    control = report["pressureControl"]
                    self.assertEqual(report["status"], "stable")
                    self.assertFalse(report["losslessAudition"])
                    self.assertEqual((control["code"], control["frame"]),
                                     ("UMP_PRESSURE_CONTROL_UNAVAILABLE", str(frame)))
                    self.assertEqual(control["target"], {
                        "group": (header >> 24) & 15,
                        "channel": 1 + ((header >> 16) & 15),
                        "noteIndex": (header >> 8) & 127,
                    })

    def test_ump_contrast_keeps_delivery_and_refusal_separate_on_replay(self):
        expected, _ = ump.prepare((mpe.HERE / "stacked-notes.ostf").read_bytes())
        signal = b"".join(struct.pack("<ff", sample / 8, sample / 8) for (sample,) in ump.expected_signal())
        events = [{"type": 12, "port": 0, "frame": frame, "ump": [hi, lo, 0, 0],
                   "transportFlags": 20, "transportSecondsQ31": 0,
                   "transportOffset": 0, "offset": frame} for frame, hi, lo in expected]
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, retained = root / "capture", root / "retained"
            source.mkdir()
            (source / "intent.midi2").write_bytes(ump.clip_bytes(expected))
            (source / "captured.rpp").write_bytes(b"fixture project")
            for case, host, rows, pcm in (("reference", 8, events, signal), ("independent", 3, [], bytes(len(signal)))):
                for phase in ("before", "reopened"):
                    directory = source / case / phase
                    directory.mkdir(parents=True)
                    trace = {"sampleRate": check.RATE, "omitted": 0, "noteDialects": {"plugin": 8, "host": host},
                             "callbackTiming": {"omitted": 0, "blocks": [[check.FRAMES, 0, 1]]},
                             "callbackPcm": {"file": "notes-0.f32", "encoding": "float32-interleaved", "byteOrder": "little",
                                             "channels": 2, "frames": check.FRAMES, "activationFrames": check.FRAMES,
                                             "written": True}, "events": rows}
                    (directory / "notes-0.json").write_text(json.dumps(trace), encoding="utf-8")
                    (directory / "notes-0.f32").write_bytes(pcm)
            report = capture.replay_contrast(source, retained)
            self.assertEqual(report, capture.replay_contrast(retained))
            self.assertEqual(report["reference"]["status"], "matched")
            self.assertEqual(report["independent"]["status"], "refused")
            reopened = retained / "independent/reopened/notes-0.json"
            trace = json.loads(reopened.read_bytes())
            trace["noteDialects"]["host"] = 8
            reopened.write_text(json.dumps(trace), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "independent reopened capture"):
                capture.replay_contrast(retained)

    def test_dual_mpe_capture_reports_only_unassigned_raw_midi_as_outside_route(self):
        member = {"type": 10, "port": 0, "midi": [0x91, 69, 64]}
        other = {"type": 10, "port": 0, "midi": [0x98, 69, 100]}
        ump_row = {"type": 12, "port": 0}
        admitted, diagnostics = mpe.member_events([member, other, ump_row])
        self.assertEqual(admitted, [member, ump_row])
        self.assertEqual(diagnostics[0]["code"], "CLAP_MIDI_OUTSIDE_MPE_ROUTE")
        self.assertEqual(diagnostics[0]["pointer"], "/events/1")
        self.assertEqual(diagnostics[0]["channel"], 9)

    def test_pressure_control_preserves_timing_and_every_other_message(self):
        event = {"type": 10, "port": 0, "midi": [0xd1, 32, 0], "transportFlags": 20,
                 "transportSecondsQ31": 0, "transportOffset": 0, "offset": 3600}
        plan = [(3600, "first-a", "pressure", [0xd1, 32])]
        original = {"events": [event], "omitted": 0}
        altered = {**original, "events": [{**event, "midi": [0xd8, 32, 0]}]}
        mpe.verify_pressure_control(original, altered, plan)
        self.assertEqual(original["events"][0]["midi"], [0xd1, 32, 0])
        altered["events"][0]["offset"] += 1
        with self.assertRaisesRegex(ValueError, "change only"):
            mpe.verify_pressure_control(original, altered, plan)

    def test_capture_receipt_binds_native_project_and_two_sessions(self):
        with TemporaryDirectory() as scratch:
            root = Path(scratch)
            def artifact(name):
                target = root / name
                target.write_bytes(name.encode())
                return target

            host, module = artifact("host.exe"), artifact("sine.clap")
            project = capture.native.playback.binary_identity(artifact("saved.project"))
            before = artifact("before.json"), artifact("before.pcm")
            reopened = artifact("reopened.json"), artifact("reopened.pcm")
            identify = capture.native.playback.binary_identity
            def observation(action, session, pair):
                return {"action": action, "sessionId": session, "project": project,
                        "trace": identify(pair[0]), "pcm": identify(pair[1])}

            receipt = {"format": "OSTF-ClapMidi2ReopenCapture-1", "project": project,
                       "hostBinary": identify(host), "module": identify(module),
                       "host": {"name": "Fixture host", "version": "1", "os": "Windows", "architecture": "x64"},
                       "observations": {"before": observation("before-save", "a", before),
                                        "reopened": observation("opened-saved-project", "b", reopened)}}
            def verify():
                return capture.verify_reopen_binding(receipt, project, host, module, before, reopened)
            self.assertEqual(verify()["sessions"], ["a", "b"])
            for path, pointer in ((host, "/hostBinary"), (module, "/module"),
                                  (reopened[0], "/observations/reopened/trace"),
                                  (reopened[1], "/observations/reopened/pcm")):
                with self.subTest(pointer=pointer):
                    original = path.read_bytes()
                    path.write_bytes(original[::-1])
                    with self.assertRaises(capture.CaptureBindingError) as failure:
                        verify()
                    self.assertEqual(failure.exception.diagnostic["pointer"], pointer)
                    path.write_bytes(original)
            receipt["observations"]["reopened"]["project"] = identify(artifact("unrelated.project"))
            with self.assertRaises(capture.CaptureBindingError) as failure:
                verify()
            self.assertEqual(failure.exception.diagnostic["pointer"], "/observations/reopened/project")
            receipt["observations"]["reopened"].update(project=project, sessionId="a")
            with self.assertRaises(capture.CaptureBindingError) as failure:
                verify()
            self.assertEqual(failure.exception.diagnostic["code"], "CLAP_REOPEN_SESSION_INVALID")

    def test_identical_reopen_observations_do_not_mask_delivery_or_audio_failure(self):
        good = {"events": {"observed": [1], "status": "matched"},
                "pcm": {"identity": "audio", "firstDifference": None}}
        self.assertEqual(mpe.assess_route([], good, good)["selectedRoute"], "mpe-member-channels")
        failures = (
            {**good, "events": {**good["events"], "status": "mismatch"}},
            {**good, "pcm": {**good["pcm"], "firstDifference": {"frame": 3601}}},
        )
        for observation in failures:
            with self.subTest(observation=observation):
                self.assertIsNone(mpe.assess_route([], observation, observation)["selectedRoute"])
        changed_pcm = {**good, "pcm": {**good["pcm"], "identity": "other-audio"}}
        self.assertIsNone(mpe.assess_route([], good, changed_pcm)["selectedRoute"])


if __name__ == "__main__":
    main()
