"""Exercise the offline verifier against synthetic captures and specific defects."""

import json
from io import BytesIO
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from wave import open as open_wave
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

from ostf_sdk import open_project

from check_native_region_tempo import OVERDUB_PATH, make_recording_project
from check_daw_tempo_capture import (
    CAPTURE_FRAMES, PROFILE, PROFILES, REVIEW_PROOF_KIND, SAVE_TRACE_KIND, SOURCE_XML, CaptureDiagnostic,
    capture_request, check_archive, pcm_wave, read_pcm, run_capture_adapter, stage_reference_capture, verify_capture,
    verify_review_proof, verify_save_trace,
    write_reference_capture,
)
from review_native_region_tempo import accept_native_region_tempo, review_native_region_tempo
from stage_ostfp_initial_tempo import LIMITS
from test_ostfp_tempo_stage import ASSET_PATH, PRODUCTION_PATH, digest


def recompress(archive, replacements=None):
    replacements = replacements or {}
    output = BytesIO()
    with ZipFile(BytesIO(archive)) as original, ZipFile(output, "w", compression=ZIP_DEFLATED) as rebuilt:
        rebuilt.writestr("mimetype", original.read("mimetype"), compress_type=ZIP_STORED)
        rebuilt.writestr("manifest.json", replacements.get("manifest.json", original.read("manifest.json")))
        for name in reversed(original.namelist()[2:]):
            rebuilt.writestr(name, replacements.get(name, original.read(name)))
    return output.getvalue()


class DawTempoCaptureTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        write_reference_capture(self.folder)

    def verify_diagnostic(self, *options):
        command = [sys.executable, str(Path(__file__).with_name("check_daw_tempo_capture.py")), "verify",
                   str(self.folder), "--diagnostics-json", *options]
        result = subprocess.run(command, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
        return json.loads(result.stderr)

    def test_accepts_actual_staged_candidate_with_reference_wavs(self):
        trace = stage_reference_capture(self.folder)
        observed = verify_capture(self.folder, save_trace=self.folder / "save-trace.json",
                                  review_proof=self.folder / "review-proof.json")
        self.assertEqual(observed["source"], "reference")
        self.assertEqual(observed["nativeTimingCheckedWith"], ["Python"])
        self.assertEqual(len(observed["stages"]), 5)
        self.assertEqual(observed["stages"]["saved"]["channels"]["overdub"]["peakPcmError"], 0)
        steps = observed["reportedSaveTrace"]["steps"]
        self.assertEqual(steps[2]["storageRevision"], int(trace[0]["storageRevision"]))
        self.assertEqual(steps[3]["ostfpSha256"], trace[1]["sha256"])
        self.assertEqual(observed["reviewProof"]["afterConflict"]["ostfpSha256"], steps[3]["baseSha256"])

    def test_replay_requires_the_recorded_trace_and_review_proof(self):
        stage_reference_capture(self.folder)
        trace = self.folder / "save-trace.json"
        review = self.folder / "review-proof.json"
        observed = verify_capture(self.folder, save_trace=trace, review_proof=review)
        self.assertEqual(set(observed["evidenceFileSha256"]), {
            "capture.json", "save-trace.json", "review-proof.json", "tempo.musicxml"})
        report_path = self.folder / "retained.json"
        report_path.write_text(json.dumps(observed), encoding="utf-8")
        args = [sys.executable, str(Path(__file__).with_name("check_daw_tempo_capture.py")), "verify",
                str(self.folder), "--verify-evidence", str(report_path)]
        verified = subprocess.check_output(args, timeout=30)
        self.assertEqual(json.loads(verified), observed)
        original = trace.read_bytes()
        trace.unlink()
        diagnostic = self.verify_diagnostic("--verify-evidence", str(report_path))
        self.assertEqual((diagnostic["code"], diagnostic["missingFiles"]), ("capture-files-missing", ["save-trace.json"]))
        for path, content in ((trace, original), (review, review.read_bytes())):
            with self.subTest(path=path.name):
                path.write_bytes(content + b"\n")
                diagnostic = self.verify_diagnostic("--verify-evidence", str(report_path))
                self.assertEqual((diagnostic["code"], diagnostic["field"], diagnostic["file"]),
                                 ("capture-report-mismatch", "evidenceFileSha256", path.name))
                path.write_bytes(content)
        observed.pop("evidenceFileSha256")
        report_path.write_text(json.dumps(observed), encoding="utf-8")
        self.assertEqual(json.loads(subprocess.check_output(args, timeout=30))["reviewProof"], observed["reviewProof"])

    def test_replay_requires_the_recorded_host_evidence(self):
        host = self.folder / "host.exe"
        log = self.folder / "transactions.jsonl"
        host.write_bytes(b"fixture executable")
        log.write_bytes(b'{"save":"edited"}\n')
        commit = "a" * 40
        options = ["--host-evidence", str(host), str(log), "--source-commit", commit]
        checker = Path(__file__).with_name("check_daw_tempo_capture.py")
        args = [sys.executable, str(checker), "verify", str(self.folder)]
        report_bytes = subprocess.check_output([*args, *options], timeout=30)
        report = json.loads(report_bytes)
        self.assertEqual(report["hostExecutableSha256"], digest(host.read_bytes()))
        self.assertEqual(report["hostTransactionLogSha256"], digest(log.read_bytes()))
        self.assertEqual(report["sourceCommit"], commit)
        self.assertEqual(report["checkerSha256"], digest(checker.read_bytes()))
        retained = self.folder / "report.json"
        retained.write_bytes(report_bytes)
        replay = ["--verify-evidence", str(retained)]
        self.assertEqual(json.loads(subprocess.check_output([*args, *options, *replay], timeout=30)), report)

        diagnostic = self.verify_diagnostic(*replay)
        self.assertEqual((diagnostic["code"], diagnostic["field"]), ("capture-report-mismatch", "sourceCommit"))
        diagnostic = self.verify_diagnostic(*options[:-1], "b" * 40, *replay)
        self.assertEqual((diagnostic["code"], diagnostic["field"]), ("capture-report-mismatch", "sourceCommit"))
        log.write_bytes(b'{"save":"changed"}\n')
        diagnostic = self.verify_diagnostic(*options, *replay)
        self.assertEqual((diagnostic["code"], diagnostic["field"]),
                         ("capture-report-mismatch", "hostTransactionLogSha256"))
        self.assertEqual(retained.read_bytes(), report_bytes)

    def test_capture_request_maps_actions_to_the_exported_artifacts(self):
        stage_reference_capture(self.folder)
        seed = (self.folder / "seed.ostfp").read_bytes()
        request = capture_request(12000, seed)
        self.assertEqual(request["inputs"]["ostfp"], {"path": "seed.ostfp", "sha256": digest(seed)})
        self.assertEqual(request["inputs"]["musicXml"]["sha256"], digest((self.folder / "tempo.musicxml").read_bytes()))
        self.assertEqual(request["optionalReviewProof"]["receipts"], {"beforeConflict": "seed", "afterConflict": "peer"})
        operations = request["operations"]
        self.assertEqual([row["step"] for row in operations], ["seed", "peer", "conflict", "saved", "undo", "redo"])
        self.assertEqual(operations[2], {
            "step": "conflict", "expectedOutcome": "rejected", "baseStep": "seed", "latestSavedStep": "peer",
            "action": "save-stale-candidate", "candidateBasedOn": "seed", "capture": None,
        })
        self.assertEqual(operations[4]["restoreState"], "peer")
        self.assertEqual(operations[5]["restoreState"], "saved")
        listed = {path for row in operations if (files := row["capture"])
                  for path in (files["ostfp"], *files["stems"].values())}
        self.assertEqual(listed, {path.name for path in self.folder.iterdir() if path.suffix in (".ostfp", ".wav")})

    def prepare_adapter_input(self):
        source = self.folder / "input"
        source.mkdir()
        seed = (self.folder / "seed.ostfp").read_bytes()
        (source / "seed.ostfp").write_bytes(seed)
        (source / "tempo.musicxml").write_bytes(SOURCE_XML)
        request = capture_request(12000, seed)
        (source / "request.json").write_text(json.dumps(request), encoding="utf-8")
        return source

    def write_test_adapter(self, *extra_lines):
        adapter = self.folder / "capture_adapter.py"
        adapter.write_text(
            "import json, sys\n"
            "from pathlib import Path\n"
            f"sys.path.insert(0, {str(Path(__file__).resolve().parent)!r})\n"
            "from check_daw_tempo_capture import stage_reference_capture, write_reference_capture\n"
            "request_path, output = map(Path, sys.argv[1:])\n"
            "request = json.loads(request_path.read_bytes())\n"
            "write_reference_capture(output, request['pcm']['sampleRateHz'])\n"
            "seed = request_path.parent / request['inputs']['ostfp']['path']\n"
            "(output / 'seed.ostfp').write_bytes(seed.read_bytes())\n"
            "stage_reference_capture(output)\n"
            + "".join(line + "\n" for line in extra_lines),
            encoding="utf-8",
        )
        return adapter

    def test_local_adapter_exercises_the_request_and_keeps_reference_label(self):
        source = self.prepare_adapter_input()
        adapter = self.write_test_adapter()
        output = self.folder / "adapter-capture"
        host = self.folder / "daw.exe"
        host.write_bytes(b"fixture executable")
        commit = "a" * 40
        command = [sys.executable, str(Path(__file__).with_name("check_daw_tempo_capture.py")),
                   "run-adapter", str(source), str(output), "--adapter", str(adapter),
                   "--require-evidence", "--timeout", "30", "--source-commit", commit,
                   "--host-evidence", str(host), str(output / "save-trace.json")]
        result = json.loads(subprocess.check_output(command, timeout=45))
        self.assertEqual(result["source"], "reference")
        self.assertEqual(result["sourceCommit"], commit)
        self.assertEqual(result["hostExecutableSha256"], digest(host.read_bytes()))
        self.assertEqual(result["hostTransactionLogSha256"], digest((output / "save-trace.json").read_bytes()))
        self.assertEqual(result["adapterRun"]["adapterSha256"], digest(adapter.read_bytes()))
        self.assertEqual(result["adapterRun"]["requestSha256"], digest((source / "request.json").read_bytes()))
        self.assertIn("reportedSaveTrace", result)
        self.assertIn("reviewProof", result)
        self.assertEqual(result["stages"]["seed"]["ostfpSha256"], digest((source / "seed.ostfp").read_bytes()))
        with self.assertRaises(FileExistsError):
            run_capture_adapter(source, output, adapter, timeout=30)

    def test_local_adapter_success_exit_does_not_accept_a_stale_review(self):
        source = self.prepare_adapter_input()
        output = self.folder / "adapter-capture"
        adapter = self.write_test_adapter(
            "path = output / 'review-proof.json'",
            "record = json.loads(path.read_bytes())",
            "record['afterConflict'] = record['beforeConflict']",
            "path.write_text(json.dumps(record), encoding='utf-8')",
        )
        with self.assertRaisesRegex(ValueError, "afterConflict: review-changed"):
            run_capture_adapter(source, output, adapter, timeout=30)
        self.assertTrue((output / "review-proof.json").is_file())

    def test_partial_adapter_export_reports_the_missing_files(self):
        source = self.prepare_adapter_input()
        output = self.folder / "adapter-capture"
        adapter = self.write_test_adapter(
            "(output / 'undo.ostfp').unlink()",
            "(output / 'redo-overdub.wav').unlink()",
            "(output / 'tempo.musicxml').unlink()",
        )
        with self.assertRaisesRegex(ValueError, r"Missing capture files: undo\.ostfp, redo-overdub\.wav, tempo\.musicxml"):
            run_capture_adapter(source, output, adapter, timeout=30)
        self.assertTrue((output / "capture.json").is_file())

    def test_require_evidence_reports_all_omitted_files_in_cli_json(self):
        source = self.prepare_adapter_input()
        adapter = self.write_test_adapter(
            "for name in ('save-trace.json', 'review-proof.json', 'tempo.musicxml'):",
            "    (output / name).unlink()",
        )
        basic_output = self.folder / "basic-capture"
        basic = run_capture_adapter(source, basic_output, adapter, timeout=30)
        self.assertNotIn("reportedSaveTrace", basic)
        self.assertNotIn("reviewProof", basic)

        output = self.folder / "evidence-capture"
        script = Path(__file__).with_name("check_daw_tempo_capture.py")
        result = subprocess.run(
            [sys.executable, str(script), "run-adapter", str(source), str(output), "--adapter", str(adapter),
             "--require-evidence", "--diagnostics-json", "--timeout", "30"],
            capture_output=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
        diagnostic = json.loads(result.stderr)
        self.assertEqual(diagnostic["code"], "capture-files-missing")
        self.assertEqual(diagnostic["missingFiles"], ["save-trace.json", "review-proof.json", "tempo.musicxml"])
        self.assertTrue((output / "capture.json").is_file())

    def test_reports_adapter_timeout_and_nonzero_exit(self):
        source = self.prepare_adapter_input()
        adapter = self.folder / "incomplete_adapter.py"
        for label, command, timeout, message, code, details in [
            ("timeout", "import time\ntime.sleep(30)\n", 1, "exceeded the 1-second timeout",
             "adapter-timeout", {"timeoutSeconds": 1}),
            ("exit-status", "raise SystemExit(7)\n", 30, "returned exit status 7",
             "adapter-exit", {"exitStatus": 7}),
        ]:
            adapter.write_text(command, encoding="utf-8")
            output = self.folder / label
            with self.subTest(label=label), self.assertRaisesRegex(CaptureDiagnostic, message) as caught:
                run_capture_adapter(source, output, adapter, timeout=timeout)
            self.assertEqual(caught.exception.code, code)
            self.assertEqual(caught.exception.details, details)
            self.assertTrue(output.is_dir())
            self.assertFalse(any(output.iterdir()))

    def test_rejects_changed_adapter_input_before_launch_and_leaves_output_absent(self):
        source = self.prepare_adapter_input()
        (source / "tempo.musicxml").write_bytes(SOURCE_XML + b"\n")
        output = self.folder / "adapter-capture"
        with self.assertRaisesRegex(ValueError, "the request or its input files differ"):
            run_capture_adapter(source, output, self.folder / "missing.py", timeout=30)
        self.assertFalse(output.exists())

    def submitted_trace(self):
        archives = {label: digest((self.folder / f"{label}.ostfp").read_bytes())
                    for label in ("seed", "peer", "saved", "undo", "redo")}
        seed, peer, saved, undo, redo = (archives[key] for key in ("seed", "peer", "saved", "undo", "redo"))
        rows = [
            ("seed", "saved", None, 11, None, seed),
            ("peer", "saved", 11, 12, seed, peer),
            ("conflict", "rejected", 11, 12, seed, peer),
            ("saved", "saved", 12, 13, peer, saved),
            ("undo", "saved", 13, 14, saved, undo),
            ("redo", "saved", 14, 15, undo, redo),
        ]
        names = ("step", "outcome", "expectedStorageRevision", "storageRevision", "baseSha256", "ostfpSha256")
        trace = {"kind": SAVE_TRACE_KIND, "version": 1, "steps": [dict(zip(names, row, strict=True)) for row in rows]}
        return trace, {stage: {"ostfpSha256": checksum} for stage, checksum in archives.items()}

    def test_binds_submitted_history_to_actual_recompressed_undo(self):
        stage_reference_capture(self.folder)
        undo_path = self.folder / "undo.ostfp"
        undo_path.write_bytes(recompress(undo_path.read_bytes()))
        trace, _ = self.submitted_trace()
        self.assertNotEqual(trace["steps"][1]["ostfpSha256"], trace["steps"][4]["ostfpSha256"])
        path = self.folder / "save-trace.json"
        path.write_text(json.dumps(trace), encoding="utf-8")
        observed = verify_capture(self.folder, save_trace=path)
        self.assertEqual(observed["reportedSaveTrace"], trace)
        self.assertEqual(observed["source"], "reference")

    def submitted_proof(self):
        archives = {label: (self.folder / f"{label}.ostfp").read_bytes()
                    for label in ("seed", "peer", "saved", "redo")}
        proof = {"kind": REVIEW_PROOF_KIND, "version": 1}
        for label, stage in (("beforeConflict", "seed"), ("afterConflict", "peer")):
            review = review_native_region_tempo(SOURCE_XML, archives[stage], multiple=True)
            proof[label] = accept_native_region_tempo(SOURCE_XML, archives[stage], review["reviewSha256"], multiple=True)
        return proof, archives

    def test_verifies_the_two_review_receipts_against_submitted_ostfps(self):
        stage_reference_capture(self.folder)
        proof, _ = self.submitted_proof()
        proof_path = self.folder / "review-proof.json"
        proof_path.write_text(json.dumps(proof), encoding="utf-8")
        (self.folder / "tempo.musicxml").write_bytes(SOURCE_XML)
        result = verify_capture(self.folder, review_proof=proof_path)
        checked = result["reviewProof"]
        self.assertEqual(checked["sourceSha256"], digest(SOURCE_XML))
        self.assertEqual(checked["afterConflict"]["ostfpSha256"], result["stages"]["peer"]["ostfpSha256"])
        self.assertNotEqual(checked["beforeConflict"]["reviewSha256"], checked["afterConflict"]["reviewSha256"])

    def test_rejects_reusing_the_earlier_receipt_or_reviewing_different_xml_bytes(self):
        proof, archives = self.submitted_proof()
        reused = proof | {"afterConflict": proof["beforeConflict"]}
        with self.assertRaisesRegex(ValueError, "afterConflict: review-changed"):
            verify_review_proof(reused, SOURCE_XML, archives)
        with self.assertRaisesRegex(ValueError, "beforeConflict: review-changed"):
            verify_review_proof(proof, SOURCE_XML + b"\n", archives)
        with self.assertRaisesRegex(ValueError, "saved: saved recording timing differs"):
            verify_review_proof(proof, SOURCE_XML, archives | {"saved": archives["peer"]})

    def test_rejects_conflict_that_advances_storage_or_claims_success(self):
        for override, diagnostic in [
            ({"storageRevision": 13}, "conflict: invalid storage revision transition"),
            ({"outcome": "saved"}, "conflict: invalid step or outcome"),
        ]:
            trace, observed = self.submitted_trace()
            trace["steps"][2].update(override)
            with self.subTest(override=override), self.assertRaisesRegex(CaptureDiagnostic, diagnostic) as caught:
                verify_save_trace(trace, observed)
            self.assertEqual(caught.exception.code, "save-trace-mismatch")
            self.assertEqual(caught.exception.details["step"], "conflict")

    def test_rejects_stale_undo_even_when_the_reported_result_has_the_right_zip(self):
        for field, diagnostic in [
            ("expectedStorageRevision", "undo: wrong expected or resulting revision"),
            ("baseSha256", "undo: wrong base OSTFP"),
            ("ostfpSha256", "undo: ZIP digest differs"),
        ]:
            trace, observed = self.submitted_trace()
            trace["steps"][4][field] = trace["steps"][0]["ostfpSha256"] if field != "expectedStorageRevision" else 11
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, diagnostic):
                verify_save_trace(trace, observed)

    def test_accepts_recompressed_48_khz_candidate_and_reports_unmodified_wav_digests(self):
        write_reference_capture(self.folder, rate=48000)
        trace = stage_reference_capture(self.folder)
        candidate = (self.folder / "saved.ostfp").read_bytes()
        self.assertEqual(trace[0]["result"], "rejected")
        self.assertEqual(trace[1]["sha256"], digest(candidate))
        self.assertEqual(trace[2]["sha256"], digest((self.folder / "peer.ostfp").read_bytes()))
        self.assertEqual(trace[3]["sha256"], digest(candidate))
        report = verify_capture(self.folder)
        stored = report["stages"]["saved"]
        report_path = self.folder / "retained.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        rebuilt = recompress(candidate)
        self.assertNotEqual(rebuilt, candidate)
        (self.folder / "saved.ostfp").write_bytes(rebuilt)
        checked = verify_capture(self.folder)["stages"]["saved"]
        self.assertEqual(checked["ostfpSha256"], digest(rebuilt))
        self.assertNotEqual(checked["ostfpSha256"], stored["ostfpSha256"])
        self.assertEqual(checked["sourceAudioSha256"], stored["sourceAudioSha256"])
        self.assertEqual(checked["channels"], stored["channels"])
        diagnostic = self.verify_diagnostic("--verify-evidence", str(report_path))
        self.assertEqual((diagnostic["code"], diagnostic["field"], diagnostic["file"], diagnostic["stage"]),
                         ("capture-report-mismatch", "ostfpSha256", "saved.ostfp", "saved"))

    def test_rejects_valid_48_khz_package_with_a_replaced_source_wav(self):
        rate = 48000
        write_reference_capture(self.folder, rate)
        stage_reference_capture(self.folder)
        candidate = (self.folder / "saved.ostfp").read_bytes()
        saved = open_project(candidate, LIMITS)
        recording = saved.read_member(ASSET_PATH).copy_bytes()
        overdub = saved.read_member(OVERDUB_PATH).copy_bytes()
        replaced = overdub[:10000] + bytes([overdub[10000] ^ 1]) + overdub[10001:]
        changed, _ = make_recording_project(
            100, recording, later_tempos=[{"at": 960, "bpm": 144}], keep_mark=True, overdub_wave=replaced,
            overdub_start=720, sample_rate=rate, overdub_rate=rate, frame_scale=4,
        )
        open_project(changed, LIMITS)
        (self.folder / "saved.ostfp").write_bytes(changed)
        with self.assertRaisesRegex(ValueError, r"saved: source WAV audio/overdub\.wav for overdub changed"):
            verify_capture(self.folder)

    def test_identifies_the_other_channel_when_bound_wavs_are_swapped(self):
        seed = open_project((self.folder / "seed.ostfp").read_bytes(), LIMITS)
        recording = seed.read_member(ASSET_PATH).copy_bytes()
        overdub = seed.read_member(OVERDUB_PATH).copy_bytes()
        swapped, _ = make_recording_project(
            120, overdub, later_tempos=[{"at": 960, "bpm": 144}], keep_mark=True, overdub_wave=recording,
            sample_rate=12000, overdub_rate=12000,
        )
        (self.folder / "seed.ostfp").write_bytes(swapped)
        with self.assertRaisesRegex(ValueError, r"source WAV audio/source\.wav for recording changed .*matches source WAV for overdub"):
            verify_capture(self.folder)

    def test_identifies_matching_stems_for_a_wrong_channel_or_stage(self):
        path = self.folder / "saved-overdub.wav"
        for substitute, diagnostic in (
            ("saved-recording.wav", "PCM matches reference output for saved-recording.wav, redo-recording.wav"),
            ("peer-overdub.wav", "PCM matches reference output for peer-overdub.wav, undo-overdub.wav"),
        ):
            path.write_bytes((self.folder / substitute).read_bytes())
            with self.subTest(substitute=substitute), self.assertRaisesRegex(ValueError, diagnostic):
                verify_capture(self.folder)

    def test_rejects_restoring_older_placement_on_undo(self):
        (self.folder / "undo.ostfp").write_bytes((self.folder / "seed.ostfp").read_bytes())
        with self.assertRaisesRegex(ValueError, "undo: Production state differs; OSTFP matches reference state for seed.ostfp"):
            verify_capture(self.folder)

    def test_identifies_all_matching_stages_for_a_valid_archive_at_the_wrong_stage(self):
        path = self.folder / "saved.ostfp"
        path.write_bytes(recompress((self.folder / "peer.ostfp").read_bytes()))
        with self.assertRaisesRegex(ValueError, "saved: Core state differs; OSTFP matches reference state for peer.ostfp, undo.ostfp"):
            verify_capture(self.folder)

    def test_machine_diagnostic_for_wrong_stage_ostfp(self):
        path = self.folder / "saved.ostfp"
        path.write_bytes((self.folder / "peer.ostfp").read_bytes())
        diagnostic = self.verify_diagnostic()
        self.assertEqual(diagnostic["code"], "archive-state-mismatch")
        self.assertEqual(diagnostic["stage"], "saved")
        self.assertEqual(diagnostic["part"], "core")
        self.assertEqual(diagnostic["referenceMatches"], ["peer.ostfp", "undo.ostfp"])

    def test_machine_diagnostic_for_stale_undo_revision(self):
        trace, _ = self.submitted_trace()
        trace["steps"][4]["expectedStorageRevision"] = 12
        path = self.folder / "save-trace.json"
        path.write_text(json.dumps(trace), encoding="utf-8")
        diagnostic = self.verify_diagnostic("--save-trace", str(path))
        self.assertEqual(diagnostic["code"], "save-trace-mismatch")
        self.assertEqual(diagnostic["step"], "undo")
        self.assertEqual(diagnostic["field"], "expectedStorageRevision")
        self.assertEqual((diagnostic["expected"], diagnostic["observed"]), (13, 12))

    def test_machine_diagnostic_for_stale_review_receipt(self):
        proof, archives = self.submitted_proof()
        proof["afterConflict"] = proof["beforeConflict"]
        path = self.folder / "review-proof.json"
        path.write_text(json.dumps(proof), encoding="utf-8")
        (self.folder / "tempo.musicxml").write_bytes(SOURCE_XML)
        diagnostic = self.verify_diagnostic("--review-proof", str(path))
        self.assertEqual(diagnostic["code"], "review-acceptance-failed")
        self.assertEqual(diagnostic["step"], "afterConflict")
        self.assertEqual(diagnostic["stage"], "peer")
        self.assertEqual(diagnostic["reason"], "review-changed")
        self.assertEqual(diagnostic["expected"]["packageSha256"], digest(archives["peer"]))
        self.assertEqual(diagnostic["observed"]["packageSha256"], digest(archives["seed"]))

    def test_machine_pcm_diagnostic_lists_all_reference_matches(self):
        path = self.folder / "saved-overdub.wav"
        path.write_bytes((self.folder / "peer-overdub.wav").read_bytes())
        diagnostic = self.verify_diagnostic()
        self.assertEqual(diagnostic["code"], "stem-pcm-mismatch")
        self.assertEqual(diagnostic["stemPath"], path.name)
        self.assertEqual(diagnostic["stage"], "saved")
        self.assertEqual(diagnostic["channelId"], "overdub")
        self.assertEqual(diagnostic["frame"], 9000)
        self.assertEqual(diagnostic["segment"], "leading silence")
        self.assertEqual(diagnostic["referenceMatches"], ["peer-overdub.wav", "undo-overdub.wav"])

    def test_machine_diagnostic_for_incorrect_wav_format(self):
        path = self.folder / "seed-recording.wav"
        expected = {"sampleRateHz": 12000, "channels": 1, "bitsPerSample": 16, "frameCount": CAPTURE_FRAMES}
        for field, value in (("sampleRateHz", 48000), ("channels", 2), ("bitsPerSample", 24),
                             ("frameCount", CAPTURE_FRAMES - 1), ("frameCount", CAPTURE_FRAMES * 2)):
            settings = expected | {field: value}
            output = BytesIO()
            with open_wave(output, "wb") as wav:
                channels, width, frames = settings["channels"], settings["bitsPerSample"] // 8, settings["frameCount"]
                wav.setparams((channels, width, settings["sampleRateHz"], frames, "NONE", "not compressed"))
                wav.writeframes(bytes(frames * width * channels))
            path.write_bytes(output.getvalue())
            with self.subTest(field=field, value=value):
                diagnostic = self.verify_diagnostic()
                self.assertEqual(diagnostic["code"], "wav-format-mismatch")
                self.assertEqual(diagnostic["wavPath"], path.name)
                self.assertEqual(diagnostic["channelId"], "recording")
                self.assertEqual(diagnostic["mismatchedFields"], [field])
                self.assertEqual(diagnostic["expected"], expected)
                self.assertEqual(diagnostic["observed"], settings)

    def test_machine_diagnostic_distinguishes_malformed_and_truncated_wav(self):
        path = self.folder / "seed-recording.wav"
        original = path.read_bytes()
        path.write_bytes(original[:8])
        self.assertEqual(self.verify_diagnostic()["code"], "wav-invalid")
        path.write_bytes(original[:-2])
        diagnostic = self.verify_diagnostic()
        self.assertEqual(diagnostic["code"], "wav-truncated")
        self.assertEqual(diagnostic["expectedPcmBytes"], CAPTURE_FRAMES * 2)
        self.assertEqual(diagnostic["observedPcmBytes"], CAPTURE_FRAMES * 2 - 2)

    def test_machine_diagnostic_rejects_inconsistent_riff_with_unchanged_pcm(self):
        path = self.folder / "seed-recording.wav"
        original = path.read_bytes()

        def with_chunk(chunk):
            return original[:4] + struct.pack("<I", len(original) + len(chunk) - 8) + original[8:] + chunk

        for label, damaged in (
            ("incorrect byte rate", original[:28] + struct.pack("<I", 12000) + original[32:]),
            ("duplicate data chunk", with_chunk(b"data" + struct.pack("<I", 0))),
            ("bytes outside RIFF", original + b"extra"),
        ):
            with self.subTest(label=label):
                path.write_bytes(damaged)
                diagnostic = self.verify_diagnostic()
                self.assertEqual(diagnostic["code"], "wav-invalid")
                self.assertEqual(diagnostic["wavPath"], path.name)
                self.assertEqual(diagnostic["stage"], "seed")
                self.assertEqual(diagnostic["channelId"], "recording")

        path.write_bytes(with_chunk(b"JUNK" + struct.pack("<I", 1) + b"x\0"))
        checked = verify_capture(self.folder)
        self.assertEqual(checked["stages"]["seed"]["channels"]["recording"]["peakPcmError"], 0)

    def test_machine_diagnostic_lists_missing_files(self):
        (self.folder / "saved-recording.wav").unlink()
        (self.folder / "undo.ostfp").unlink()
        diagnostic = self.verify_diagnostic()
        self.assertEqual(diagnostic["code"], "capture-files-missing")
        self.assertEqual(diagnostic["missingFiles"], ["saved-recording.wav", "undo.ostfp"])

    def test_extensible_pcm_is_verified_without_rewriting_the_capture(self):
        path = self.folder / "seed-recording.wav"
        original = path.read_bytes()
        report_path = self.folder / "retained.json"
        report_path.write_text(json.dumps(verify_capture(self.folder)), encoding="utf-8")
        extension = struct.pack("<HHI", 22, 16, 4) + bytes.fromhex("0100000000001000800000aa00389b71")
        extended = (original[:4] + struct.pack("<I", len(original) - 8 + len(extension))
                    + original[8:16] + struct.pack("<IH", 40, 0xFFFE)
                    + original[22:36] + extension + original[36:])
        path.write_bytes(extended)
        channel = verify_capture(self.folder)["stages"]["seed"]["channels"]["recording"]
        self.assertEqual(channel["peakPcmError"], 0)
        self.assertEqual(channel["sha256"], digest(extended))
        self.assertEqual(path.read_bytes(), extended)
        diagnostic = self.verify_diagnostic("--verify-evidence", str(report_path))
        self.assertEqual((diagnostic["code"], diagnostic["field"], diagnostic["file"], diagnostic["stage"],
                          diagnostic["channelId"]), ("capture-report-mismatch", "sha256", path.name, "seed", "recording"))

        for offset, value in ((36, 23), (38, 12), (40, 3), (44, 3)):
            with self.subTest(offset=offset):
                damaged = bytearray(extended)
                damaged[offset] = value
                with self.assertRaises(CaptureDiagnostic) as rejection:
                    read_pcm(bytes(damaged), path.name, CAPTURE_FRAMES)
                self.assertEqual(rejection.exception.code, "wav-invalid")

    def test_machine_diagnostic_locates_malformed_capture_json(self):
        path = self.folder / "capture.json"
        path.write_bytes(b"{\n  ]}")
        diagnostic = self.verify_diagnostic()
        self.assertEqual(diagnostic["code"], "capture-json-invalid")
        self.assertEqual(diagnostic["file"], path.name)
        self.assertEqual((diagnostic["line"], diagnostic["column"], diagnostic["characterOffset"]), (2, 3, 4))

    def test_machine_diagnostic_locates_bad_encoding_in_optional_save_trace(self):
        path = self.folder / "trace.json"
        payload = b'{"producer":"\xff"}'
        path.write_bytes(b"\xef\xbb\xbf" + payload)
        diagnostic = self.verify_diagnostic("--save-trace", str(path))
        self.assertEqual(diagnostic["code"], "capture-json-encoding")
        self.assertEqual(diagnostic["file"], path.name)
        self.assertEqual(diagnostic["byteOffset"], 3 + payload.index(b"\xff"))

    def test_machine_diagnostic_keeps_oversized_evidence_bounded(self):
        path = self.folder / "review-proof.json"
        (self.folder / "tempo.musicxml").write_bytes(SOURCE_XML)
        path.write_bytes(b" " * 20000)
        diagnostic = self.verify_diagnostic("--review-proof", str(path))
        self.assertEqual(diagnostic["code"], "capture-file-too-large")
        self.assertEqual(diagnostic["file"], path.name)
        self.assertEqual(diagnostic["limitBytes"], 16384)
        self.assertEqual(diagnostic["observedAtLeastBytes"], 16385)

    def test_machine_diagnostic_remains_valid_json_for_nonfinite_input(self):
        path = self.folder / "trace.json"
        for token in ("NaN", "1e1000"):
            path.write_text('{"storageRevision": ' + token + '}', encoding="utf-8")
            with self.subTest(token=token):
                diagnostic = self.verify_diagnostic("--save-trace", str(path))
                self.assertEqual(diagnostic["code"], "capture-json-invalid")
                self.assertEqual(diagnostic["file"], path.name)

    def test_identifies_changed_region_asset_binding_with_the_same_wav_bytes(self):
        path = self.folder / "saved.ostfp"
        archive = path.read_bytes()
        project = open_project(archive, LIMITS)
        production = json.loads(project.read_member(PRODUCTION_PATH).copy_bytes())
        production["audioRegions"][1]["sourceAssetId"] = "recorded-audio"
        production_bytes = json.dumps(production).encode()
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        manifest["documents"][0]["sha256"] = digest(production_bytes)
        changed = recompress(archive, {"manifest.json": json.dumps(manifest).encode(), PRODUCTION_PATH: production_bytes})
        reopened = open_project(changed, LIMITS)
        for member in (ASSET_PATH, OVERDUB_PATH):
            self.assertEqual(reopened.read_member(member), project.read_member(member))
        path.write_bytes(changed)
        with self.assertRaisesRegex(
            ValueError, "saved: region overdub-region on overdub references source asset recorded-audio, expected overdub-audio",
        ):
            verify_capture(self.folder)

    def test_saved_metadata_keeps_boolean_and_numeric_values_distinct(self):
        archive = (self.folder / "saved.ostfp").read_bytes()
        project = open_project(archive, LIMITS)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())

        def reopen(flag, level):
            manifest["metadata"] = {"approved": flag, "level": level}
            return open_project(recompress(archive, {"manifest.json": json.dumps(manifest).encode()}), LIMITS)

        expected = reopen(True, 1)
        check_archive(reopen(True, 1.0), expected, "saved")
        with self.assertRaises(CaptureDiagnostic) as rejected:
            check_archive(reopen(1, 1.0), expected, "saved")
        self.assertEqual(rejected.exception.code, "archive-state-mismatch")
        self.assertEqual(rejected.exception.details["part"], "manifest")

    def test_rejects_one_frame_slip_or_audio_in_silent_tail(self):
        path = self.folder / "saved-overdub.wav"
        samples = read_pcm(path.read_bytes(), path.name, CAPTURE_FRAMES)
        self.assertEqual(samples[10799:10802], (0, -6860, -6920))
        self.assertEqual(samples[14800], 0)
        defects = (
            ((0,) + samples[:-1], r"first mismatch at frame 10800 \(source audio\), observed 0, expected -6860"),
            (samples[:15000] + (500,) + samples[15001:], r"first mismatch at frame 15000 \(silent tail\)"),
        )
        for faulty, diagnostic in defects:
            with self.subTest(), self.assertRaisesRegex(ValueError, diagnostic) as caught:
                path.write_bytes(pcm_wave(faulty))
                verify_capture(self.folder)
            self.assertNotIn("PCM matches", str(caught.exception))

    def test_regions_exhaust_before_the_end_of_the_audio_window(self):
        archive = open_project((self.folder / "saved.ostfp").read_bytes(), LIMITS)
        self.assertEqual(archive.score.ppq, 480)
        path = self.folder / "saved-recording.wav"
        samples = read_pcm(path.read_bytes(), path.name, CAPTURE_FRAMES)
        self.assertEqual(samples[7200], 3000)
        self.assertNotEqual(samples[15599], 0)
        self.assertFalse(any(samples[15600:]))

    def test_48_khz_preserves_the_seconds_and_scales_source_frames(self):
        rate = 48000
        write_reference_capture(self.folder, rate)
        report = verify_capture(self.folder)
        self.assertEqual(report["profile"], PROFILES[rate])
        path = self.folder / "saved-overdub.wav"
        samples = read_pcm(path.read_bytes(), path.name, 115200, rate)
        self.assertEqual(samples[43199:43205], (0, -6860, -6860, -6860, -6860, -6920))
        self.assertNotEqual(samples[59199], 0)
        self.assertFalse(any(samples[59200:]))
        metadata_path = self.folder / "capture.json"
        with metadata_path.open(encoding="utf-8") as metadata_file:
            metadata = json.load(metadata_file)
        metadata_path.write_text(json.dumps({**metadata, "profile": PROFILE}), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, r"seed: source WAV audio/source\.wav for recording changed"):
            verify_capture(self.folder)
