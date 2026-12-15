# SPDX-License-Identifier: MIT

from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

from check import fixture_selection, sha256
from check_native_velocity_edit import projected_notes
from check_ostfp_reference import prepare_reference_member, select_package_reference
from check_split_package_audio import source_wave
from companion_edit_fixtures import write_routing_package
from host import capture_proposal_input
from replay_embedded_archive_history import PHASES, PROJECT_PHASES, compare_peers, verify_history_stacks
from stage_ostfp_reference_velocity import stage_reference_note_edit
from test_saved_reference_persistence import package_with_fixture_document
from test_select_discovered_tool import reference
from tool import for_split
from verify_archive_edit_apply import bind_preview, verify_apply


APPLIED = ("applied", "reopened-applied", "redone", "reopened-redone")


def write_json(directory, name, value):
    (directory / name).write_bytes(json.dumps(value).encode())


def reencode_candidate(candidate):
    buffer = BytesIO()
    with ZipFile(BytesIO(candidate)) as original, ZipFile(buffer, "w") as alternate:
        for name in original.namelist():
            alternate.writestr(name, original.read(name), compress_type=ZIP_STORED if name == "mimetype" else ZIP_DEFLATED)
    return buffer.getvalue()


def capture_fixture(folder, host, source, selection, proposal, *, reencode=False):
    folder.mkdir()
    instance = "vocal.velocity"
    _, before_score, before = select_package_reference(source, instance)
    candidate = stage_reference_note_edit(source, sha256(source), selection, proposal, instance)
    if reencode:
        candidate = reencode_candidate(candidate)
    _, edited_score, after = select_package_reference(candidate, instance)
    features = ["edit-transaction", "project-owned-ostfp", "shared-archive-note-undo"]
    profile = b'{"fixture":true}'
    project_hashes = {}
    for phase in PROJECT_PHASES:
        data = f"fixture project from {host}: {phase}".encode()
        (folder / f"{phase}.bin").write_bytes(data)
        project_hashes[phase] = sha256(data)
    write_json(folder, "origin.json", {"version": 1, "instanceId": instance, "hostBuild": host,
               "os": "fixture", "architecture": "fixture", "hostExecutableSha256": sha256(host.encode()),
               "projectSha256": project_hashes})
    for phase in PHASES:
        archive, score = (candidate, edited_score) if phase in APPLIED else (source, before_score)
        notes = [",".join(map(str, note)) for note in projected_notes(score, selection)]
        (folder / f"{phase}.csv").write_bytes(("\n".join([f"take-{host}", *notes]) + "\n").encode())
        (folder / f"{phase}.ostfp").write_bytes(archive)
    edit, branch = f"split-{host}", f"rename-{host}"
    (folder / "history.tsv").write_bytes((f"before\t\t\napplied\t{edit}\t\nundone\t\t{edit}\n"
                                         f"redone\t{edit}\t\nbefore-branch\t\t{edit}\nafter-branch\t{branch}\t\n").encode())
    preflight = {"status": "eligible", "mode": "embedded-project", "source": before, "candidate": after}
    before_notes = (folder / "before.csv").read_bytes()
    binding = bind_preview(preflight, host, "1", before_notes) | {"profileSha256": sha256(profile)}
    for name, raw in {"source.ostfp": source, "candidate.ostfp": candidate, "preview.ostf": edited_score,
                      "proposal.json": proposal, "profile.json": profile}.items():
        (folder / name).write_bytes(raw)
    write_json(folder, "selection.json", selection)
    write_json(folder, "host-features.json", features)
    write_json(folder, "apply-binding.json", binding)
    write_json(folder, "apply-result.json", verify_apply(binding, "embedded-project", features, host, "1", before_notes,
                                                        source, candidate, profile=profile))


class EmbeddedHistoryPeerTests(TestCase):
    def test_native_undo_stacks_require_one_step_and_discarded_redo(self):
        base = ["create clip", "attach source"]
        applied = {"undo": [*base, "apply edit"], "canRedo": False}
        undone = {"undo": base, "canRedo": True}
        observations = {
            "before": {"undo": base, "canRedo": False},
            "applied": applied, "undone": undone, "redone": applied, "before-branch": undone,
            "after-branch": {"undo": [*base, "rename track"], "canRedo": False},
        }
        self.assertEqual(verify_history_stacks(json.dumps({"version": 1, "observations": observations}).encode()),
                         observations)
        for stage, bad in (
            ("applied", {"undo": [*base, "edit note", "update archive"], "canRedo": False}),
            ("after-branch", {"undo": [*base, "rename track"], "canRedo": True}),
            ("undone", {"undo": base, "canRedo": False}),
        ):
            with self.subTest(stage=stage), self.assertRaisesRegex(ValueError, "one edit and an invalidated Redo"):
                verify_history_stacks(json.dumps({"version": 1, "observations": observations | {stage: bad}}).encode())

    def test_compare_complete_fixture_histories_and_refuse_non_equivalent_peers(self):
        with TemporaryDirectory() as location:
            root = Path(location)
            path = root / "reference.ostfp"
            write_routing_package(path, instrumental=True, audio=source_wave(0))
            clean = path.read_bytes()
            instance = reference() | {"requiredOperations": [{"operation": "split-notes", "target": "note-selection"}]}
            prepared = prepare_reference_member(clean, [instance])
            source = package_with_fixture_document(clean, prepared["memberUtf8"].encode(),
                                                   descriptor_updates=prepared["declaration"])
            selection = fixture_selection("split-notes", "preview", False)
            _, score, _ = select_package_reference(source, instance["instanceId"])
            _, payload = capture_proposal_input(score, selection)
            proposal = for_split(json.loads(payload)[0], "preview")
            wire = json.dumps(proposal).encode()
            left, right = root / "left", root / "right"
            capture_fixture(left, "fixture-A", source, selection, wire)
            capture_fixture(right, "fixture-B", source, selection | {"newNoteIds": ["py.split.1"]},
                            json.dumps(proposal, indent=2).encode(), reencode=True)

            result = compare_peers(left, right)
            self.assertFalse(result["candidateZipBytesMatch"])
            self.assertEqual(result["operation"], "split-notes")
            self.assertEqual(result["nativeNotes"]["reopened-redone"][:2], [[0, 480, 0, 77, 72], [960, 1920, 0, 77, 88]])
            self.assertEqual(result["nativeNotes"]["before"], result["nativeNotes"]["reopened-branched"])
            with self.assertRaisesRegex(ValueError, "same host executable"):
                compare_peers(left, left)

            alternate = root / "other-ids"
            capture_fixture(alternate, "fixture-C", source, selection | {"newNoteIds": ["other.split.1"]}, wire)
            with self.assertRaisesRegex(ValueError, "Manifests or member inventories differ"):
                compare_peers(left, alternate)

            changed = root / "other-proposal"
            proposal[0]["strokes"][0]["velocity"] = 73
            capture_fixture(changed, "fixture-D", source, selection, json.dumps(proposal).encode())
            with self.assertRaisesRegex(ValueError, "proposals differ"):
                compare_peers(left, changed)

            (right / "reopened-undone.ostfp").write_bytes((right / "candidate.ostfp").read_bytes())
            with self.assertRaisesRegex(ValueError, "reopened-undone"):
                compare_peers(left, right)
