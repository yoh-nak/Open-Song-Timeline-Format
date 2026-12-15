# SPDX-License-Identifier: MIT

from contextlib import closing
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase

from check import fixture_selection, sha256
from check_companion_edits import check_archive
from check_native_velocity_edit import projected_notes
from check_ostfp_reference import open_reference_package, prepare_reference_member
from check_split_package_audio import source_wave
from companion_edit_fixtures import write_routing_package
from host import LIMIT, capture_proposal_input, sdk
from prepare_discovered_velocity import compare_portable_candidate
from stage_ostfp_reference_velocity import stage_reference_note_edit, stage_reference_velocity
from test_saved_reference_persistence import package_with_fixture_document
from test_select_discovered_tool import reference
from tool import for_split


class DraftPackageVelocityTests(TestCase):
    def setUp(self):
        with TemporaryDirectory() as location:
            path = Path(location) / "reference.ostfp"
            write_routing_package(path, instrumental=True, audio=source_wave(0))
            self.clean = path.read_bytes()
        self.reference = reference()
        self.instance = self.reference["instanceId"]
        self.prepared = prepare_reference_member(self.clean, [self.reference])
        self.source = package_with_fixture_document(self.clean, self.prepared["memberUtf8"].encode("utf-8"),
                                                    descriptor_updates=self.prepared["declaration"])
        self.selection = fixture_selection("edit-note-velocity", "preview", False)
        self.reply = b'[{"noteId":"lite.note.2.1","before":100,"after":90}]'

    def stage(self, source=None, reply=None, expected=None, instance=None):
        source = self.source if source is None else source
        return stage_reference_velocity(source, expected or sha256(source), self.selection,
                                        self.reply if reply is None else reply, instance or self.instance)

    def test_update_score_and_production_digest_preserving_reference_and_audio(self):
        changed = self.stage()
        self.assertEqual(changed, self.stage())
        updated, _ = open_reference_package(changed)
        original, _ = open_reference_package(self.source)
        raw = updated.score.original.copy_bytes()
        check_archive(changed, self.source, raw)
        self.assertEqual(updated.inspect_native_audio_region_placement("retained-region", 4096),
                         original.inspect_native_audio_region_placement("retained-region", 4096))
        notes = json.loads(raw)["tracks"][0]["clips"][1]["notes"]
        self.assertEqual([row["velocity"] for row in notes], [90, 96])

    def test_noop_returns_exact_source_archive(self):
        self.assertEqual(self.stage(reply=self.reply.replace(b"90", b"100")), self.source)

    def test_split_requires_the_saved_capability_and_preserves_companion_and_audio(self):
        selection = fixture_selection("split-notes", "preview", False)
        score = open_reference_package(self.source)[0].score.original.copy_bytes()
        _, payload = capture_proposal_input(score, selection)
        proposal = json.dumps(for_split(json.loads(payload)[0], "preview")).encode()
        with self.assertRaisesRegex(ValueError, "does not declare the requested note split"):
            stage_reference_note_edit(self.source, sha256(self.source), selection, proposal, self.instance)

        reference = {**self.reference, "requiredOperations": [{"operation": "split-notes", "target": "note-selection"}]}
        prepared = prepare_reference_member(self.clean, [reference])
        source = package_with_fixture_document(self.clean, prepared["memberUtf8"].encode(),
                                               descriptor_updates=prepared["declaration"])
        candidate = stage_reference_note_edit(source, sha256(source), selection, proposal, self.instance)
        edited = open_reference_package(candidate)[0].score.original.copy_bytes()
        check_archive(candidate, source, edited)
        self.assertEqual(projected_notes(edited, selection),
                         [[0, 480, 0, 77, 72], [960, 1920, 0, 77, 88], [1920, 3840, 0, 76, 96]])
        binding = compare_portable_candidate(source, candidate, self.instance, {"packageSha256": sha256(source)},
                                             selection, proposal, edited)
        self.assertEqual(binding["memberSha256"], prepared["declaration"]["sha256"])

        with TemporaryDirectory() as directory:
            root = Path(directory)
            original, selected, request, output = (root / name for name in (
                "source.ostfp", "selection.json", "proposal.json", "output.ostfp",
            ))
            selected.write_text(json.dumps(selection), encoding="utf-8")
            request.write_bytes(proposal)

            def run(content, destination, operation="split-notes"):
                original.write_bytes(content)
                result = subprocess.run([
                    "node", str(Path(__file__).with_name("stage-ostfp-reference-velocity.mjs")),
                    str(original), str(selected), str(request), str(destination), "--instance-id", self.instance,
                    "--expected-sha256", sha256(content), "--operation", operation,
                ], capture_output=True, timeout=15)
                self.assertEqual(original.read_bytes(), content)
                return result

            result = run(source, output)
            self.assertEqual(result.returncode, 0, result.stderr)
            js_bytes = output.read_bytes()
            js_score = open_reference_package(js_bytes)[0].score.original.copy_bytes()
            check_archive(js_bytes, source, js_score)
            self.assertEqual(projected_notes(js_score, selection), projected_notes(edited, selection))
            expected_score = json.loads(edited)
            new_note = expected_score["tracks"][0]["clips"][1]["notes"][1]
            self.assertEqual(new_note["id"], "py.split.1")
            new_note["id"] = "js.split.1"
            self.assertEqual(json.loads(js_score), expected_score)
            self.assertEqual(json.loads(result.stdout)["candidate"]["memberSha256"], binding["memberSha256"])

            shared = selection | {"newNoteIds": ["receiver.split.1"]}
            selected.write_text(json.dumps(shared), encoding="utf-8")
            shared_output = root / "shared.ostfp"
            result = run(source, shared_output)
            self.assertEqual(result.returncode, 0, result.stderr)
            shared_candidate = shared_output.read_bytes()
            shared_score = open_reference_package(shared_candidate)[0].score.original.copy_bytes()
            self.assertEqual(compare_portable_candidate(source, shared_candidate, self.instance,
                                                       {"packageSha256": sha256(source)}, shared, proposal,
                                                       shared_score)["memberSha256"], binding["memberSha256"])

            collision = selection | {"newNoteIds": ["lite.note.2.2"]}
            selected.write_text(json.dumps(collision), encoding="utf-8")
            with self.assertRaises(sdk.SdkError):
                stage_reference_note_edit(source, sha256(source), collision, proposal, self.instance)
            refused = root / "refused.ostfp"
            self.assertNotEqual(run(source, refused).returncode, 0)
            self.assertFalse(refused.exists())

            selected.write_text(json.dumps(selection), encoding="utf-8")
            self.assertIn(b"does not declare the requested note split", run(self.source, refused).stderr)
            self.assertIn(b"The selection must declare edit-note-velocity", run(source, refused, "edit-note-velocity").stderr)
            request.write_bytes(json.dumps(for_split(json.loads(payload)[0], "conflict")).encode())
            self.assertNotEqual(run(source, refused).returncode, 0)
            self.assertFalse(refused.exists())
            self.assertEqual(output.read_bytes(), js_bytes)

    def test_checkpoint_reopen_and_undo_keep_the_exact_archive(self):
        edited = self.stage()

        def capture(value):
            return sdk.ByteSequence.capture(value, LIMIT)

        with TemporaryDirectory() as location:
            path = Path(location) / "checkpoint.sqlite"
            with closing(sdk.SqliteEfficientCheckpointStorage(path, LIMIT)) as store:
                revision = store.replace("project", None, capture(self.source)).revision
                saved = store.replace("project", revision, capture(edited))
                self.assertEqual(saved.state, "saved")
            with closing(sdk.SqliteEfficientCheckpointStorage(path, LIMIT)) as store:
                self.assertEqual(store.read("project").bytes.copy_bytes(), edited)
                self.assertEqual(store.replace("project", revision, capture(self.source)).state, "conflict")
                self.assertEqual(store.read("project").bytes.copy_bytes(), edited)
                self.assertEqual(store.replace("project", saved.revision, capture(self.source)).state, "saved")
            with closing(sdk.SqliteEfficientCheckpointStorage(path, LIMIT)) as store:
                self.assertEqual(store.read("project").bytes.copy_bytes(), self.source)

    def test_refuse_stale_source_or_missing_instance(self):
        with self.assertRaisesRegex(sdk.SdkError, "selected OSTFP bytes changed"):
            self.stage(expected=sha256(self.clean))
        with self.assertRaisesRegex(ValueError, "saved instance"):
            self.stage(instance="different-instance")

    def test_refuse_unknown_fields_in_companion(self):
        member = json.loads(self.prepared["memberUtf8"])
        member["scoreDependency"] = {"type": "unknown"}
        body = json.dumps(member).encode()
        modified = package_with_fixture_document(self.clean, body, descriptor_updates={
            **self.prepared["declaration"], "sha256": sha256(body),
        })
        with self.assertRaisesRegex(ValueError, "require write review"):
            self.stage(source=modified)

    def test_unrelated_opaque_dependency_still_refused_by_sdk_writer(self):
        with_attachment = package_with_fixture_document(self.source, b"{}", descriptor_updates={
            "id": "other-doc", "path": "fixtures/other.json", "family": "org.example.other",
        })
        with self.assertRaises(sdk.SdkError) as refusal:
            self.stage(source=with_attachment)
        self.assertEqual(refusal.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_independent_javascript_stage_matches_and_refuses_unsafe_writes(self):
        python_archive, python_manifest = open_reference_package(self.stage())
        with TemporaryDirectory() as location:
            root = Path(location)
            source = root / "source.ostfp"
            selection = root / "selection.json"
            proposal = root / "proposal.json"
            output = root / "output.ostfp"
            source.write_bytes(self.source)
            selection.write_text(json.dumps(self.selection), encoding="utf-8")
            proposal.write_bytes(self.reply)
            script = Path(__file__).with_name("stage-ostfp-reference-velocity.mjs")

            def run(destination, *, expected=None, instance=None):
                return subprocess.run([
                    "node", str(script), str(source), str(selection), str(proposal), str(destination),
                    "--instance-id", instance or self.instance, "--expected-sha256", expected or sha256(source.read_bytes()),
                ], capture_output=True, check=False, timeout=15)

            result = run(output)
            self.assertEqual(result.returncode, 0, result.stderr)
            js_bytes = output.read_bytes()
            js_archive, js_manifest = open_reference_package(js_bytes)
            self.assertEqual(js_manifest, python_manifest)
            self.assertEqual(set(js_archive.member_paths), set(python_archive.member_paths))
            for name in js_archive.member_paths:
                if name != "manifest.json":
                    self.assertEqual(js_archive.read_member(name).copy_bytes(), python_archive.read_member(name).copy_bytes(), name)
            self.assertEqual(json.loads(result.stdout)["candidate"]["packageSha256"], sha256(js_bytes))
            self.assertEqual(source.read_bytes(), self.source)
            self.assertNotEqual(run(output).returncode, 0)
            self.assertEqual(output.read_bytes(), js_bytes)

            absent = root / "refused.ostfp"
            self.assertIn(b"SDK.STALE_ARTIFACT", run(absent, expected=sha256(self.clean)).stderr)
            self.assertIn(b"saved instance", run(absent, instance="different-instance").stderr)
            proposal.write_bytes(self.reply.replace(b"90", b"100"))
            noop = root / "noop.ostfp"
            result = run(noop)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(noop.read_bytes(), self.source)
            self.assertFalse(absent.exists())

            proposal.write_bytes(self.reply)
            source.write_bytes(package_with_fixture_document(self.source, b"{}", descriptor_updates={
                "id": "other-doc", "path": "fixtures/other.json", "family": "org.example.other",
            }))
            self.assertIn(b"SDK.UNSUPPORTED_FORMAT", run(absent).stderr)
            self.assertFalse(absent.exists())

            for change in ("wrong-project", "invalid-version", "unknown-field"):
                with self.subTest(change=change):
                    member = json.loads(self.prepared["memberUtf8"])
                    if change == "wrong-project":
                        member["projectId"] = "different-project"
                        expected_error = b"project-bound"
                    elif change == "invalid-version":
                        member["instances"][0]["versionRange"] = {"exact": "1.0.0-01"}
                        expected_error = b"SemVer"
                    else:
                        member["unreviewed"] = True
                        expected_error = b"require write review"
                    body = json.dumps(member).encode()
                    modified = package_with_fixture_document(self.clean, body, descriptor_updates={
                        **self.prepared["declaration"], "sha256": sha256(body),
                    })
                    source.write_bytes(modified)
                    with self.assertRaises(ValueError):
                        self.stage(source=modified)
                    self.assertIn(expected_error, run(absent).stderr)
                    self.assertFalse(absent.exists())
                    self.assertEqual(source.read_bytes(), modified)
