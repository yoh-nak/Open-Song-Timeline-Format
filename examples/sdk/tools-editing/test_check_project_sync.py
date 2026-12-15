"""Regression cases for the external DAW Project Sync evidence checker."""

import copy
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZIP_DEFLATED, ZipFile

import check_project_sync as checker


def view(identifier, revision, payload):
    return {"subscriptionId": identifier, "minimumRevision": revision, "projectRevision": revision, "view": payload}


def export_edit(output, original, replacements=None, *, edit_score_bytes=None, velocity=90):
    manifest = json.loads(original.read("manifest.json"))
    score_path = manifest["score"]["path"]
    score = json.loads(original.read(score_path))
    checker.selected_note(score)["velocity"] = velocity
    score_bytes = json.dumps(score).encode()
    if edit_score_bytes is not None:
        score_bytes = edit_score_bytes(score_bytes)
    manifest["score"]["sha256"] = checker.sha256(score_bytes)
    production = json.loads(original.read("production.json"))
    production["score"]["sha256"] = checker.sha256(score_bytes)
    audio_path = manifest["assets"][0]["path"]
    if replacements and audio_path in replacements:
        audio = replacements[audio_path]
        manifest["assets"][0].update(sha256=checker.sha256(audio), sizeBytes=len(audio))
        production["assets"][0].update(sha256=checker.sha256(audio), byteLength=len(audio))
    production_bytes = json.dumps(production).encode()
    manifest["documents"][0]["sha256"] = checker.sha256(production_bytes)
    changed = {"manifest.json": json.dumps(manifest).encode(), score_path: score_bytes,
               "production.json": production_bytes, **(replacements or {})}
    with ZipFile(output, "w") as package:
        for member in original.namelist():
            package.writestr(member, changed.get(member, original.read(member)))


class ProjectSyncEvidenceTests(unittest.TestCase):
    def setUp(self):
        with ZipFile(checker.FIXTURE) as original:
            path = json.loads(original.read("manifest.json"))["score"]["path"]
            self.note = checker.selected_note(json.loads(original.read(path)))
        original = {"notes": [self.note]}
        changed = {"notes": [{**self.note, "velocity": 90}]}
        pitch = {"pitch": 77}
        initial = {"editor": "A", "observer": "B"}
        narrowed = {"editor": "A", "observer": "C"}
        reopened = {"editor": "D", "observer": "E"}

        def notices(ids, revision):
            return [{"subscriptionId": identifier, "projectRevision": revision} for identifier in ids]

        def row(stage, revision, subscriptions, reads=(), announced=(), **extra):
            return {"stage": stage, "revision": revision, "subscriptions": subscriptions,
                    "notices": list(announced), "reads": list(reads), **extra}

        self.trace = {"traceVersion": 1, "stages": [
            row("open", 1, initial, [view("B", 1, original), view("A", 1, original)]),
            row("edit", 2, initial, [view("A", 2, changed), view("B", 2, changed)], notices(("B", "A"), 2),
                attempt={"subscriptionId": "A", "proposalId": "edit", "outcome": "committed",
                         "proposal": checker.VELOCITY_PROPOSAL}),
            row("narrow", 2, narrowed, [view("C", 2, pitch)]),
            row("late", 2, narrowed, replayed={
                "notice": {"subscriptionId": "B", "projectRevision": 2},
                "reply": {"subscriptionId": "B", "projectRevision": 2, "view": changed},
            }),
            row("save", 2, narrowed),
            row("undo", 3, narrowed, [view("A", 3, original), view("C", 3, pitch)], notices(("A", "C"), 3)),
            row("denied", 3, narrowed, attempt={"subscriptionId": "C", "proposalId": "denied",
                                               "outcome": "not-authorized", "proposal": checker.VELOCITY_PROPOSAL}),
            row("redo", 4, narrowed, [view("A", 4, changed), view("C", 4, pitch)], notices(("A", "C"), 4)),
            row("reopen", 1, reopened, [view("D", 1, changed), view("E", 1, pitch)]),
        ]}

    def test_valid_transcript(self):
        checker.check_trace(self.trace, self.note)

    def test_transcript_does_not_treat_boolean_as_a_note_position(self):
        trace = copy.deepcopy(self.trace)
        trace["stages"][0]["reads"][0]["view"]["notes"][0]["start"] = False
        with self.assertRaisesRegex(ValueError, "open: wrong view"):
            checker.check_trace(trace, self.note)
        trace["stages"][0]["reads"][0]["view"]["notes"][0]["start"] = 0.0
        checker.check_trace(trace, self.note)

    def test_rejects_an_unrelated_tempo_change_beyond_binary64_precision(self):
        fixture = BytesIO()
        with ZipFile(checker.FIXTURE) as original:
            export_edit(fixture, original, velocity=100, edit_score_bytes=lambda data:
                        data.replace(b'"bpm": 128', b'"bpm": 128.5'))
        package = BytesIO()
        with ZipFile(fixture) as original:
            export_edit(package, original, edit_score_bytes=lambda data:
                        data.replace(b'"bpm": 128.5', b'"bpm": 128.50000000000000000001'))
            with self.assertRaisesRegex(ValueError, "unexpected Score edit"):
                checker.check_package("saved.ostfp", package.getvalue(), original, edited=True)
            equivalent = BytesIO()
            export_edit(equivalent, original, edit_score_bytes=lambda data:
                        data.replace(b'"bpm": 128.5', b'"bpm": 128.5000'))
            checker.check_package("saved.ostfp", equivalent.getvalue(), original, edited=True)

    def test_native_wire_matches_negotiated_selection_and_committed_edit(self):
        fixture = checker.FIXTURE.read_bytes()
        package = BytesIO()
        with ZipFile(BytesIO(fixture)) as original:
            export_edit(package, original)
        operation, target = "edit-note-velocity", "note-selection"
        descriptor = {"revisions": [1], "operations": [
            {"operation": operation, "target": target, "requiredHostFeatures": ["edit-transaction"]},
        ]}
        request = {"revision": 1, "operation": operation, "target": target, "input": [
            {"noteId": checker.NOTE_ID, "before": 100},
        ]}
        exports = {name: package.getvalue() for name in checker.PACKAGES}
        exports["project-sync.json"] = json.dumps(self.trace).encode()
        exports.update({name: json.dumps(value).encode() for name, value in
                        zip(checker.VST3_WIRE, (descriptor, request, checker.VELOCITY_PROPOSAL), strict=True)})
        checks = {"require_native_wire": True, "selected_note_ids": [checker.NOTE_ID]}
        self.assertEqual(checker.check_exports(exports, fixture, **checks), self.trace)
        changed_response = [{**checker.VELOCITY_PROPOSAL[0], "after": 89}]
        for name, body, message in (
            (checker.VST3_WIRE[0], {"revisions": [2], "operations": descriptor["operations"]}, "does not agree"),
            (checker.VST3_WIRE[1], {**request, "input": []}, "request differs"),
            (checker.VST3_WIRE[2], changed_response, "response differs"),
        ):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, message):
                checker.check_exports({**exports, name: json.dumps(body).encode()}, fixture, **checks)

    def stale_trace(self):
        trace = copy.deepcopy(self.trace)
        trace["traceVersion"] = 3
        trace["stages"].insert(6, {
            "stage": "stale", "revision": 3, "subscriptions": {"editor": "A", "observer": "C"},
            "notices": [], "reads": [], "attempt": {
                "subscriptionId": "A", "proposalId": "stale-velocity-edit", "baseRevision": 1,
                "outcome": "stale-revision", "proposal": checker.VELOCITY_PROPOSAL,
            },
        })
        return trace

    def test_stale_proposal_preserves_views_and_the_undo_checkpoint(self):
        trace = self.stale_trace()
        checker.check_trace(trace, self.note)
        for field, invalid, message in (
            ("baseRevision", 3, "wrong stale proposal"),
            ("proposalId", "edit", "fresh proposal ID"),
            ("outcome", "not-authorized", "wrong stale proposal"),
        ):
            with self.subTest(field=field):
                changed = copy.deepcopy(trace)
                changed["stages"][6]["attempt"][field] = invalid
                with self.assertRaisesRegex(ValueError, message):
                    checker.check_trace(changed, self.note)
        for field, entry, message in (("reads", view("A", 3, {"notes": [self.note]}), "wrong reads"),
                                      ("notices", {"subscriptionId": "A", "projectRevision": 3}, "unexpected notification")):
            with self.subTest(field=field):
                changed = copy.deepcopy(trace)
                changed["stages"][6][field].append(entry)
                with self.assertRaisesRegex(ValueError, f"stale: {message}"):
                    checker.check_trace(changed, self.note)
        original_bytes = checker.FIXTURE.read_bytes()
        edited = BytesIO()
        with ZipFile(BytesIO(original_bytes)) as original:
            export_edit(edited, original)
        exports = dict.fromkeys(checker.PACKAGES, edited.getvalue())
        exports.update({"project-sync.json": json.dumps(trace).encode(), "undone.ostfp": original_bytes,
                        "denied.ostfp": original_bytes, "redone.ostfp": edited.getvalue()})
        with self.assertRaisesRegex(ValueError, "export set"):
            checker.check_exports(exports, original_bytes, require_stale=True)
        with self.assertRaisesRegex(ValueError, "stale proposal changed the saved checkpoint"):
            checker.check_exports(exports | {"stale.ostfp": edited.getvalue()}, original_bytes, require_stale=True)
        self.assertEqual(checker.check_exports(exports | {"stale.ostfp": original_bytes},
                                               original_bytes, require_stale=True), trace)

    def reopen_trace(self):
        trace = self.stale_trace()
        trace["traceVersion"] = 4
        retired = {
            "stage": "retired", "revision": 1, "subscriptions": {"editor": "D", "observer": "E"},
            "notices": [], "reads": [], "attempt": {
                "subscriptionId": "A", "proposalId": "retired-velocity-edit", "baseRevision": 1,
                "outcome": "stale-subscription", "proposal": checker.REOPEN_PROPOSAL,
            },
        }
        trace["stages"].append(retired)
        return trace

    def test_reopen_rejects_a_retired_editor_at_the_matching_revision(self):
        trace = self.reopen_trace()
        checker.check_trace(trace, self.note)
        for field, invalid, message in (
            ("subscriptionId", "D", "wrong retired subscription"),
            ("baseRevision", 3, "wrong retired subscription"),
            ("proposalId", "edit", "fresh proposal ID"),
            ("proposal", checker.VELOCITY_PROPOSAL, "wrong retired subscription"),
            ("outcome", "stale-revision", "wrong retired subscription"),
        ):
            with self.subTest(field=field):
                changed = copy.deepcopy(trace)
                changed["stages"][-1]["attempt"][field] = invalid
                with self.assertRaisesRegex(ValueError, message):
                    checker.check_trace(changed, self.note)
        for field, entry, message in (("reads", view("D", 1, {"notes": [self.note]}), "wrong reads"),
                                      ("notices", {"subscriptionId": "D", "projectRevision": 1}, "notification")):
            with self.subTest(field=field):
                changed = copy.deepcopy(trace)
                changed["stages"][-1][field].append(entry)
                with self.assertRaisesRegex(ValueError, message):
                    checker.check_trace(changed, self.note)
        fixture = checker.FIXTURE.read_bytes()
        edited = BytesIO()
        with ZipFile(BytesIO(fixture)) as original:
            export_edit(edited, original)
        changed_score = edited.getvalue()
        exports = dict.fromkeys((*checker.PACKAGES, "redone.ostfp"), changed_score)
        exports.update(dict.fromkeys(("undone.ostfp", "denied.ostfp", "stale.ostfp"), fixture))
        exports["project-sync.json"] = json.dumps(trace).encode()
        with self.assertRaisesRegex(ValueError, "export set"):
            checker.check_exports(exports, fixture, require_reopen_isolation=True)
        with self.assertRaisesRegex(ValueError, "retired subscription changed the saved checkpoint"):
            checker.check_exports(exports | {"retired.ostfp": fixture}, fixture, require_reopen_isolation=True)
        self.assertEqual(checker.check_exports(exports | {"retired.ostfp": changed_score},
                                               fixture, require_reopen_isolation=True), trace)
        with self.assertRaisesRegex(ValueError, "requires Project Sync trace version 4"):
            checker.trace_version(self.stale_trace(), require_reopen_isolation=True)

    def storage_fixture(self):
        trace = self.reopen_trace()
        trace["traceVersion"] = 5
        fixture = checker.FIXTURE.read_bytes()
        edited = BytesIO()
        with ZipFile(BytesIO(fixture)) as original:
            export_edit(edited, original)
        exports = dict.fromkeys((*checker.PACKAGES, "redone.ostfp", "retired.ostfp"), edited.getvalue())
        exports.update(dict.fromkeys(("undone.ostfp", "denied.ostfp", "stale.ostfp"), fixture))
        revisions = {
            "saved.ostfp": "save:alpha", "undone.ostfp": "save:beta", "stale.ostfp": "save:beta",
            "denied.ostfp": "save:beta", "redone.ostfp": "save:gamma",
            "reopened.ostfp": "save:gamma", "retired.ostfp": "save:gamma",
        }
        trace["checkpoints"] = {name: {"revision": token, "sha256": checker.sha256(exports[name])}
                                for name, token in revisions.items()}
        return trace, exports, fixture

    def test_host_transactions_match_the_saved_checkpoint_and_refusal_results(self):
        trace, exports, _ = self.storage_fixture()
        host_build = "Mock DAW transaction fixture"
        log = {"format": "OSTF-Tools-Project-Sync-Host-Transactions", "version": 1, "hostBuild": host_build,
               "events": [
                   {"stage": "edit", "projectRevision": 2, "proposalId": "edit", "outcome": "committed"},
                   {"stage": "save", "projectRevision": 2, "export": "saved.ostfp", "storageRevision": "save:alpha"},
                   {"stage": "undo", "projectRevision": 3, "export": "undone.ostfp", "storageRevision": "save:beta"},
                   {"stage": "stale", "projectRevision": 3, "export": "stale.ostfp", "storageRevision": "save:beta",
                    "outcome": "stale-revision"},
                   {"stage": "denied", "projectRevision": 3, "export": "denied.ostfp", "storageRevision": "save:beta",
                    "proposalId": "denied", "outcome": "not-authorized"},
                   {"stage": "redo", "projectRevision": 4, "export": "redone.ostfp", "storageRevision": "save:gamma"},
                   {"stage": "reopen", "projectRevision": 1, "export": "reopened.ostfp", "storageRevision": "save:gamma"},
                   {"stage": "retired", "projectRevision": 1, "export": "retired.ostfp", "storageRevision": "save:gamma",
                    "proposalId": "retired-velocity-edit", "outcome": "stale-subscription"},
               ]}
        log["events"][3]["proposalId"] = next(row["attempt"]["proposalId"] for row in trace["stages"] if row["stage"] == "stale")
        for event in log["events"][1:]:
            event["sha256"] = checker.sha256(exports[event["export"]])
        with TemporaryDirectory() as directory:
            root = Path(directory)
            log_file = root / "host-transactions.json"
            for name, content in exports.items():
                (root / name).write_bytes(content)
            (root / "project-sync.json").write_bytes(json.dumps(trace).encode())
            evidence = root / "verified.json"
            capture = [sys.executable, checker.__file__, "--from-exports", "--artifacts", root,
                       "--host-build", host_build, "--require-host-transactions", "--evidence"]
            inputs = ["--host-evidence", sys.executable, log_file]
            log_file.write_bytes(json.dumps(log).encode())
            subprocess.run([*capture, evidence, *inputs], capture_output=True, check=True, timeout=15)
            report = json.loads(evidence.read_bytes())
            self.assertEqual(report["hostTransactionAudit"], {"formatVersion": 1, "eventsChecked": 8})
            replay = [sys.executable, checker.__file__, "--verify-evidence", evidence, "--artifacts", root]
            subprocess.run([*replay, *inputs], capture_output=True, check=True, timeout=15)
            result = subprocess.run(replay, capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"requires the original DAW log and executable", result.stderr)
            for index, field, value in ((1, "sha256", "0" * 64), (3, "storageRevision", "unexpected-save"),
                                        (4, "outcome", "committed"), (6, "projectRevision", True)):
                with self.subTest(field=field):
                    changed = copy.deepcopy(log)
                    changed["events"][index][field] = value
                    log_file.write_bytes(json.dumps(changed).encode())
                    refused = root / "refused.json"
                    result = subprocess.run([*capture, refused, *inputs], capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(b"DAW transaction differs from the checked trace or checkpoint", result.stderr)
                    self.assertFalse(refused.exists())

    def test_verified_storage_revisions_catch_refusal_writes_with_identical_bytes(self):
        trace, exports, fixture = self.storage_fixture()

        def verify(observed, **changed_exports):
            return checker.check_exports({**exports, **changed_exports, "project-sync.json": json.dumps(observed).encode()},
                                         fixture, require_storage_revisions=True)

        self.assertEqual(verify(trace), trace)
        for name in ("stale.ostfp", "denied.ostfp", "reopened.ostfp", "retired.ostfp"):
            with self.subTest(name=name):
                changed = copy.deepcopy(trace)
                changed["checkpoints"][name]["revision"] = "unreported-save"
                with self.assertRaisesRegex(ValueError, "storage revision differs"):
                    verify(changed)
        changed = copy.deepcopy(trace)
        for name in ("redone.ostfp", "reopened.ostfp", "retired.ostfp"):
            changed["checkpoints"][name]["revision"] = "save:alpha"
        with self.assertRaisesRegex(ValueError, "must have distinct storage revisions"):
            verify(changed)
        changed = copy.deepcopy(trace)
        changed["checkpoints"].pop("retired.ostfp")
        with self.assertRaisesRegex(ValueError, "one storage observation"):
            verify(changed)
        changed = copy.deepcopy(trace)
        changed["checkpoints"]["stale.ostfp"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "observed checkpoint digest differs"):
            verify(changed)
        changed = copy.deepcopy(trace)
        changed["checkpoints"]["reopened.ostfp"]["sha256"] = checker.sha256(fixture)
        with self.assertRaisesRegex(ValueError, "reopened checkpoint bytes differ"):
            verify(changed, **{"reopened.ostfp": fixture})
        with self.assertRaisesRegex(ValueError, "requires Project Sync trace version 5"):
            checker.trace_version(self.reopen_trace(), require_storage_revisions=True)

    def test_grant_replacement_evidence_matches_the_project_and_saved_checkpoints(self):
        trace, exports, fixture = self.storage_fixture()
        report = {
            "projectRevision": 3,
            "retiredWrite": "SDK.STALE_ARTIFACT",
            "readOnlyWrite": "SDK.INVALID_ARGUMENT",
            "undoArchiveSha256": checker.sha256(exports["undone.ostfp"]),
            "redoArchiveSha256": checker.sha256(exports["redone.ostfp"]),
            "reopenArchiveSha256": checker.sha256(exports["reopened.ostfp"]),
        }

        def verify(observed):
            captured = {
                **exports,
                "project-sync.json": json.dumps(trace).encode(),
                checker.GRANT_REPLACEMENT: json.dumps(observed).encode(),
            }
            return checker.check_exports(captured, fixture, require_storage_revisions=True)

        self.assertEqual(verify(report), trace)
        for field, modified in (
            ("projectRevision", 4),
            ("readOnlyWrite", "SDK.STALE_ARTIFACT"),
            ("reopenArchiveSha256", report["undoArchiveSha256"]),
        ):
            with self.subTest(field=field):
                with self.assertRaisesRegex(ValueError, "Grant replacement results differ"):
                    verify({**report, field: modified})

    def test_checked_undo_and_redo_archives_cannot_be_swapped_or_omitted(self):
        original_bytes = checker.FIXTURE.read_bytes()
        edited = BytesIO()
        with ZipFile(BytesIO(original_bytes)) as original:
            export_edit(edited, original)
        exports = dict.fromkeys(checker.PACKAGES, edited.getvalue())
        exports["project-sync.json"] = json.dumps(self.trace).encode()
        with self.assertRaisesRegex(ValueError, "require Project Sync trace version 2"):
            checker.check_exports(exports, original_bytes, require_history=True)
        trace = {**self.trace, "traceVersion": 2}
        exports["project-sync.json"] = json.dumps(trace).encode()
        with self.assertRaisesRegex(ValueError, "export set"):
            checker.check_exports(exports | {"redone.ostfp": edited.getvalue()}, original_bytes, require_history=True)
        exports.update({"undone.ostfp": original_bytes, "denied.ostfp": original_bytes, "redone.ostfp": edited.getvalue()})
        self.assertEqual(checker.check_exports(exports, original_bytes, require_history=True), trace)
        for member, wrong_bytes in (("undone.ostfp", edited.getvalue()), ("redone.ostfp", original_bytes)):
            with self.subTest(member=member):
                with self.assertRaisesRegex(ValueError, f"{member}: unexpected Score edit"):
                    checker.check_exports(exports | {member: wrong_bytes}, original_bytes, require_history=True)
        with self.assertRaisesRegex(ValueError, "rejected edit changed the saved checkpoint"):
            checker.check_exports(exports | {"denied.ostfp": edited.getvalue()}, original_bytes, require_history=True)
        with TemporaryDirectory() as folder:
            directory = Path(folder)
            for name, content in exports.items():
                (directory / name).write_bytes(content)
            self.assertEqual(checker.read_exports(directory, require_history=True), exports)

    def test_rejects_scope_leak_late_read_and_extra_save_notice(self):
        for index, key, value, diagnostic in (
            (2, "reads", [view("C", 2, {"pitch": 77, "velocity": 90})], "outside the grant"),
            (3, "reads", [view("B", 2, {"notes": [self.note]})], "wrong reads"),
            (4, "notices", [{"subscriptionId": "C", "projectRevision": 2}], "notification"),
            (8, "subscriptions", {"editor": "D", "observer": "B"}, "reused an old ID"),
        ):
            with self.subTest(index=index, key=key):
                evidence = copy.deepcopy(self.trace)
                evidence["stages"][index][key] = value
                with self.assertRaisesRegex(ValueError, diagnostic):
                    checker.check_trace(evidence, self.note)

    def test_saved_project_preserves_audio_and_both_score_bindings(self):
        with TemporaryDirectory() as directory, ZipFile(checker.FIXTURE) as original:
            output = Path(directory) / "saved.ostfp"
            export_edit(output, original)
            checker.check_package(output.name, output.read_bytes(), original, edited=True)
            audio = original.read("assets/phrase.wav")
            export_edit(output, original, {"assets/phrase.wav": audio[:-1] + bytes([audio[-1] ^ 1])})
            with self.assertRaisesRegex(ValueError, "changed member"):
                checker.check_package(output.name, output.read_bytes(), original, edited=True)
            export_edit(output, original, {"production.json": original.read("production.json")})
            with self.assertRaisesRegex(ValueError, "export cannot be reopened as OSTFP"):
                checker.check_package(output.name, output.read_bytes(), original, edited=True)

    def test_rejects_archive_and_expanded_size_over_the_fixture_limits(self):
        with TemporaryDirectory() as directory, ZipFile(checker.FIXTURE) as original:
            root = Path(directory)
            limit = checker.SYNC_EXPORT_LIMITS.max_archive_bytes
            (root / "saved.ostfp").write_bytes(b"0" * (limit + 1))
            with self.assertRaisesRegex(ValueError, "saved.ostfp: export exceeds the OSTFP archive limit"):
                checker.read_exports(root)
            valid = BytesIO()
            export_edit(valid, original)
            expanded = BytesIO()
            with ZipFile(valid) as expected, ZipFile(expanded, "w") as oversized:
                for name in expected.namelist():
                    oversized.writestr(name, expected.read(name))
                oversized.writestr("large.txt", b"0" * checker.SYNC_EXPORT_LIMITS.max_expanded_bytes, ZIP_DEFLATED)
            self.assertLess(len(expanded.getvalue()), limit)
            with self.assertRaisesRegex(ValueError, r"reopened.ostfp: .*SDK\.RESOURCE_LIMIT"):
                checker.check_package("reopened.ostfp", expanded.getvalue(), original, edited=True)

    def test_rejects_exports_with_valid_members_but_invalid_ostfp_layout(self):
        valid = BytesIO()
        with ZipFile(checker.FIXTURE) as original:
            export_edit(valid, original)
            reordered = BytesIO()
            with ZipFile(valid) as expected, ZipFile(reordered, "w") as invalid:
                for name in reversed(expected.namelist()):
                    invalid.writestr(name, expected.read(name))
            with self.assertRaisesRegex(ValueError, "reopened.ostfp: export cannot be reopened as OSTFP"):
                checker.check_package("reopened.ostfp", reordered.getvalue(), original, edited=True)

    def test_cli_writes_report_only_for_checked_outputs(self):
        with TemporaryDirectory() as directory, ZipFile(checker.FIXTURE) as original:
            root = Path(directory)
            edited = root / "expected.ostfp"
            export_edit(edited, original)
            trace_path = root / "trace.json"
            trace_path.write_text(json.dumps(self.trace), encoding="utf-8")
            adapter = root / "mock_adapter.py"
            adapter.write_text(
                "import json, shutil, sys\n"
                "from pathlib import Path\n"
                "source, trace, *logs, working, case, directory = map(Path, sys.argv[1:])\n"
                "selection = json.loads(case.read_text())\n"
                "assert working.is_file() and selection['mode'] == 'project-sync'\n"
                "if 'vst3State' in selection:\n"
                "    assert selection['noteIds'] == ['lite.note.2.1']\n"
                "    assert selection['vst3State']['classId'] == 'A' * 32\n"
                "    assert Path(selection['vst3State']['path']).read_bytes() == b'test state'\n"
                "shutil.copyfile(trace, directory / 'project-sync.json')\n"
                "for name in ('saved.ostfp', 'reopened.ostfp'):\n"
                "    shutil.copyfile(source, directory / name)\n"
                "for log in logs:\n"
                "    with log.open('ab') as stream:\n"
                "        stream.write(b'fresh transaction\\n')\n",
                encoding="utf-8",
            )
            command = [
                sys.executable, checker.__file__, "--vst3", str(adapter), str(adapter),
                "--host-adapter", sys.executable, "--adapter-script", str(adapter),
                "--adapter-arg", str(edited), "--adapter-arg", str(trace_path), "--host-build", "Mock adapter",
            ]
            evidence = root / "valid.json"
            exports = root / "exports"
            source_commit = "a" * 40
            result = subprocess.run([*command, "--evidence", evidence, "--artifacts", exports],
                                    capture_output=True, check=True, timeout=15)
            self.assertIn(b"9 Project Sync stages", result.stdout)
            report = json.loads(evidence.read_bytes())
            self.assertEqual(report["trace"], self.trace)
            self.assertEqual(report["outputs"]["reopened.ostfp"], checker.sha256(edited.read_bytes()))
            self.assertEqual({path.name for path in exports.iterdir()}, set(checker.EXPORTS))
            offline = [sys.executable, checker.__file__, "--verify-evidence", evidence, "--artifacts", exports]
            result = subprocess.run(offline, capture_output=True, check=True, timeout=15)
            self.assertIn(b"verified offline", result.stdout)
            imported = root / "imported.json"
            import_command = [sys.executable, checker.__file__, "--from-exports", "--artifacts", exports,
                              "--host-build", "Externally supplied export", "--evidence"]
            subprocess.run([*import_command, imported], capture_output=True, check=True, timeout=15)
            imported_report = json.loads(imported.read_bytes())
            self.assertEqual(imported_report["captureMode"], "imported-exports")
            self.assertEqual(imported_report["outputs"], report["outputs"])
            self.assertEqual(imported_report["trace"], self.trace)
            self.assertNotIn("adapterSha256", imported_report)
            self.assertNotIn("toolSha256", imported_report)
            subprocess.run([sys.executable, checker.__file__, "--verify-evidence", imported, "--artifacts", exports],
                           capture_output=True, check=True, timeout=15)
            trace_export = exports / "project-sync.json"
            original_trace = trace_export.read_bytes()
            invalid_traces = (
                (b'{"traceVersion": 5, ' + original_trace[1:], b"SDK.DUPLICATE_KEY"),
                (original_trace.replace(b'"pitch": 77', b'"pitch": 77.000000000000001', 1), b"SDK.NUMBER_RANGE"),
            )
            for invalid_trace, diagnostic in invalid_traces:
                with self.subTest(diagnostic=diagnostic):
                    self.assertNotEqual(invalid_trace, original_trace)
                    trace_export.write_bytes(invalid_trace)
                    ambiguous = root / "ambiguous-import.json"
                    result = subprocess.run([*import_command, ambiguous], capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(diagnostic, result.stderr)
                    self.assertFalse(ambiguous.exists())
            trace_export.write_bytes(original_trace)
            ambiguous_report = root / "ambiguous-report.json"
            ambiguous_report.write_bytes(b'{"hostBuild": "Conflicting build", ' + imported.read_bytes()[1:])
            result = subprocess.run([sys.executable, checker.__file__, "--verify-evidence", ambiguous_report,
                                     "--artifacts", exports], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"SDK.DUPLICATE_KEY", result.stderr)
            self.assertNotIn("hostExecutableSha256", imported_report)
            self.assertNotIn("hostTransactionLogSha256", imported_report)
            host_log = root / "daw-transactions.log"
            host_evidence = ["--host-evidence", sys.executable, str(host_log)]
            host_log.touch()
            empty_capture = root / "empty-host-log.json"
            result = subprocess.run([*import_command, empty_capture, *host_evidence], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Expected a nonempty DAW transaction log", result.stderr)
            self.assertFalse(empty_capture.exists())
            host_log.write_bytes(b"commit velocity; save; reopen; undo; redo\n")
            captured = root / "imported-with-host.json"
            subprocess.run([*import_command, captured, *host_evidence], capture_output=True, check=True, timeout=15)
            capture_report = json.loads(captured.read_bytes())
            for field, path in (("hostExecutableSha256", Path(sys.executable)),
                                ("hostTransactionLogSha256", host_log)):
                self.assertEqual(capture_report[field], checker.sha256(path.read_bytes()))
            replay = [sys.executable, checker.__file__, "--verify-evidence", captured, "--artifacts", exports]
            subprocess.run([*replay, *host_evidence], capture_output=True, check=True, timeout=15)
            result = subprocess.run([*replay, "--host-evidence", str(adapter), str(host_log)],
                                    capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"The supplied file differs from recorded hostExecutableSha256", result.stderr)
            host_log.write_bytes(host_log.read_bytes() + b"another transaction\n")
            result = subprocess.run([*replay, *host_evidence], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"The supplied file differs from recorded hostTransactionLogSha256", result.stderr)
            rejected = root / "rejected-import.json"
            result = subprocess.run([*import_command, rejected, "--require-native-wire"], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Missing native wire export", result.stderr)
            self.assertFalse(rejected.exists())
            subprocess.run([*offline, "--verify-adapter-executable", sys.executable, "--adapter-script", adapter,
                            "--verify-native", adapter, adapter], capture_output=True, check=True, timeout=15)
            self.assertEqual(report["adapterScriptSha256"], checker.sha256(adapter.read_bytes()))
            for args, digest in (
                (["--verify-adapter-executable", trace_path], b"adapterSha256"),
                (["--adapter-script", trace_path], b"adapterScriptSha256"),
                (["--verify-native", trace_path, adapter], b"loaderSha256"),
                (["--verify-native", adapter, trace_path], b"toolSha256"),
            ):
                with self.subTest(args=args):
                    result = subprocess.run([*offline, *args], capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(b"supplied file differs from recorded " + digest, result.stderr)
            bound_evidence = root / "commit-bound.json"
            state = root / "tool.state"
            state.write_bytes(b"test state")
            stale_evidence = root / "stale-host-log.json"
            stale_exports = root / "stale-host-exports"
            result = subprocess.run([*command, "--evidence", stale_evidence, "--artifacts", stale_exports, *host_evidence],
                                    capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"The DAW transaction log did not change", result.stderr)
            self.assertFalse(stale_evidence.exists())
            self.assertFalse(stale_exports.exists())
            subprocess.run([*command, "--vst3-state", "a" * 32, state, "--single-note",
                            "--evidence", bound_evidence, "--source-commit", source_commit, *host_evidence,
                            "--adapter-arg", host_log],
                           capture_output=True, check=True, timeout=15)
            strict = [sys.executable, checker.__file__, "--verify-evidence", bound_evidence,
                      "--artifacts", exports, "--source-commit"]
            subprocess.run([*strict, source_commit, "--vst3-state", "a" * 32, state, *host_evidence],
                           capture_output=True, check=True, timeout=15)
            state_report = json.loads(bound_evidence.read_bytes())
            self.assertEqual(state_report["vst3ClassId"], "A" * 32)
            self.assertEqual(state_report["vst3StateSha256"], checker.sha256(state.read_bytes()))
            self.assertEqual(state_report["hostTransactionLogSha256"], checker.sha256(host_log.read_bytes()))
            self.assertEqual(state_report["selectedNoteIds"], [checker.NOTE_ID])
            for class_id, file, diagnostic in (
                ("b" * 32, state, b"vst3ClassId"),
                ("a" * 32, trace_path, b"vst3StateSha256"),
            ):
                result = subprocess.run([*strict, source_commit, "--vst3-state", class_id, file],
                                        capture_output=True, timeout=15)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(diagnostic, result.stderr)
            for path, commit, diagnostic in (
                (bound_evidence, "b" * 40, b"Recorded source commit differs"),
                (bound_evidence, "latest", b"requires a 40-digit lowercase Git SHA"),
                (evidence, source_commit, b"Recorded source commit differs"),
            ):
                with self.subTest(path=path, commit=commit):
                    result = subprocess.run([sys.executable, checker.__file__, "--verify-evidence", path,
                                             "--artifacts", exports, "--source-commit", commit],
                                            capture_output=True, timeout=15)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(diagnostic, result.stderr)
            bound = json.loads(bound_evidence.read_bytes())
            bound["checkerSha256"] = "0" * 64
            bound_evidence.write_text(json.dumps(bound), encoding="utf-8")
            result = subprocess.run([*strict, source_commit], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Recorded checker differs", result.stderr)
            reopened = exports / "reopened.ostfp"
            reopened.write_bytes(reopened.read_bytes() + b"extra bytes")
            result = subprocess.run(offline, capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"SHA-256 differs", result.stderr)
            audio = original.read("assets/phrase.wav")
            export_edit(reopened, original, {"assets/phrase.wav": audio[:-1] + bytes([audio[-1] ^ 1])})
            altered_report = copy.deepcopy(report)
            altered_report["outputs"]["reopened.ostfp"] = checker.sha256(reopened.read_bytes())
            evidence.write_text(json.dumps(altered_report), encoding="utf-8")
            result = subprocess.run(offline, capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"changed member assets/phrase.wav", result.stderr)
            reopened.write_bytes(edited.read_bytes())
            report["trace"]["stages"][0]["revision"] = 2
            evidence.write_text(json.dumps(report), encoding="utf-8")
            result = subprocess.run(offline, capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Embedded trace differs", result.stderr)
            self.trace["stages"][4]["notices"] = [{"subscriptionId": "C", "projectRevision": 2}]
            trace_path.write_text(json.dumps(self.trace), encoding="utf-8")
            failed_evidence = root / "invalid.json"
            result = subprocess.run([*command, "--evidence", failed_evidence], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"save: unexpected notification", result.stderr)
            self.assertFalse(failed_evidence.exists())

    def test_live_run_refuses_script_changed_after_launch(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            script = root / "changing.py"
            script.write_text(
                "import sys\n"
                "from pathlib import Path\n"
                "for name in ('saved.ostfp', 'reopened.ostfp', 'project-sync.json'):\n"
                "    (Path(sys.argv[-1]) / name).touch()\n"
                "Path(__file__).write_text('# changed')\n",
                encoding="utf-8",
            )
            evidence = root / "report.json"
            result = subprocess.run([
                sys.executable, checker.__file__, "--vst3", sys.executable, sys.executable,
                "--host-adapter", sys.executable, "--adapter-script", script, "--host-build", "Mock adapter",
                "--evidence", evidence,
            ], capture_output=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"changed during Project Sync verification", result.stderr)
            self.assertFalse(evidence.exists())


if __name__ == "__main__":
    unittest.main()
