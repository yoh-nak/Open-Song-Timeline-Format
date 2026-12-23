"""Python reference host for the Editing Profile test fixture."""

import argparse
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile

from preflight_editing_profile import check_description_subset, index_description_operations, sdk


LIMIT = 1_000_000
LIMITS = sdk.OstfpLimits(LIMIT, 64, LIMIT)
FEATURE = "edit-transaction"
OPERATIONS = {
    "split-notes": "note-selection",
    "edit-scale": "harmony-range",
    "edit-note-velocity": "note-selection",
}
HOST = {"revisions": [1], "operations": [
    {"operation": name, "target": target, "requiredHostFeatures": []}
    for name, target in OPERATIONS.items()
]}
PRE_COMMIT_REFUSALS = {"dependency-review-required", "source-review-required",
                      "stale-before-proposal", "stale-before-preview", "stale-reviewed-score", "asset-recovery-required",
                      "project-read-refused"}


def tool(mode, selection, output, request=None):
    executable = "node"
    if "native" in selection:
        args = [Path(__file__).with_name("vst3-transport.mjs"), *selection["native"]]
        if request is not None:
            args.append(output / "request.json")
    elif "stdioToolCommand" in selection:
        executable, *prefix = selection["stdioToolCommand"]
        args = [*prefix, mode]
    else:
        args = [selection.get("stdioTool", Path(__file__).with_name("tool.mjs")), mode]
    result = subprocess.run([executable, *args], input=request, stdout=subprocess.PIPE,
                            check=True, timeout=15)
    if len(result.stdout) > 65536:
        raise ValueError("Fixture reply exceeds the proposal byte limit.")
    return result.stdout


def read_project(path, max_bytes):
    with path.open("rb") as project:
        return project.read(max_bytes + 1)


def project_matches(path, expected):
    try:
        return read_project(path, len(expected)) == expected
    except OSError:
        return False


def open_score(path, content, assets=None):
    if path.suffix == ".ostfp":
        project = (sdk.inspect_edition_ostfp(content, LIMITS, external_assets=assets)
                   if assets is not None else sdk.inspect_native_ostfp_candidate(content, LIMITS))
        return project.score.original.copy_bytes()
    return sdk.inspect_native_core_candidate(content, LIMIT).original.copy_bytes()


def package_edit_dependencies(content, external_assets=None):
    scope = sdk.inspect_ostfp_tools_edit_scope(content, LIMITS, candidate=True, external_assets=external_assets)
    return {
        "packageReviewRequired": scope.package_review_required,
        "reviews": [{"memberPath": review.document_path, "role": review.role, "reasons": list(review.reasons)}
                    for review in scope.reviews],
    }


def check_split_source(score, selection):
    target = selection["target"]
    identity = sdk.ByteSequence.capture(score, LIMIT).identify()
    # Empty strokes exercise source and selection validation without drafting an edit.
    sdk.write_draft_core_note_splits(score, identity, LIMIT, target["trackId"], target["clipId"],
                                    selection["noteIds"], b"[]", [])


def capture_notes(core, selection):
    target = selection.get("target")
    if not isinstance(target, dict):
        raise sdk.SdkError("SDK.INVALID_ARGUMENT", "Expected a Track and Clip target.")
    tracks = [row for row in core["tracks"] if row["id"] == target.get("trackId")]
    clips = ([row for row in tracks[0].get("clips", []) if row["id"] == target.get("clipId")]
             if len(tracks) == 1 else [])
    if len(clips) != 1:
        raise sdk.SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Clip owner.")
    clip = clips[0]
    ids = set(selection["noteIds"])
    notes = [note for note in clip.get("notes", []) if note.get("id") in ids]
    if len(notes) != len(ids) or {note["id"] for note in notes} != ids:
        raise sdk.SdkError("SDK.INVALID_ARGUMENT", "Incomplete note selection.")
    return clip["start"], notes


def capture_proposal_input(score, selection):
    operation = selection["operation"]
    if OPERATIONS[operation] == "harmony-range":
        context = sdk.read_draft_scale_context(score, LIMIT, selection["startTick"], selection["endTick"])
        return [], sdk.encode_draft_scale_context(context)
    offset, notes = capture_notes(json.loads(score), selection)
    ids = [note["id"] for note in notes]
    if operation == "split-notes":
        rows = [{"noteId": row["id"], "startTick": offset + row["start"],
                 "endTick": offset + row["start"] + row["duration"]} for row in notes]
    else:
        rows = [{"noteId": row["id"], "before": row.get("velocity")} for row in notes]
    return ids, json.dumps(rows, separators=(",", ":")).encode("utf-8")


def stage(path, original, score, selection, selected, payload, reply, *, assets=None, reviewed_score=None):
    stamp = sdk.ByteSequence.capture(original, LIMIT).identify()
    packaged = path.suffix == ".ostfp"
    action = selection["operation"]
    if action == "edit-scale":
        start, end = selection["startTick"], selection["endTick"]
        if packaged:
            return sdk.write_ostfp_scale_additions(original, stamp, LIMITS, start, end, reply,
                                                   candidate=True).copy_bytes()
        return sdk.write_draft_core_scale_additions(score, stamp, LIMIT, start, end, reply).output.copy_bytes()

    target = selection["target"]
    track_id, clip_id = target["trackId"], target["clipId"]
    if action == "edit-note-velocity":
        changes = sdk.parse_draft_velocity_changes(reply)
        fields = dict(track_id=track_id, clip_id=clip_id, selected_note_ids=selected, changes=changes)
        if packaged:
            if reviewed_score is not None:
                fields.update(external_assets=assets, reviewed_score=reviewed_score)
            result = sdk.write_ostfp_note_velocities(original, stamp, LIMITS, **fields, candidate=True)
        else:
            result = sdk.write_draft_core_note_velocities(score, LIMIT, **fields).output
        if all(change.before == change.after for change in changes):
            return original
        return result.copy_bytes()

    split = sdk.parse_draft_note_splits(reply, json.loads(payload))
    count = sum(max(0, len(row["strokes"]) - 1) for row in split)
    ids = selection.get("newNoteIds", [f"py.split.{index + 1}" for index in range(count)])
    if not isinstance(ids, list) or any(not isinstance(identifier, str) or not identifier for identifier in ids):
        raise ValueError("Expected a list of reserved note IDs.")
    if packaged:
        return sdk.write_ostfp_note_splits(original, stamp, LIMITS, track_id, clip_id,
                                           selected, reply, ids, candidate=True).copy_bytes()
    return sdk.write_draft_core_note_splits(score, stamp, LIMIT, track_id, clip_id,
                                            selected, reply, ids).output.copy_bytes()


def replace(path, data):
    with NamedTemporaryFile(dir=path.parent, delete=False) as file:
        staged = Path(file.name)
        file.write(data)
    try:
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)


class SqliteProject:
    """Reopen the store for each stage of a reference host transaction."""

    def __init__(self, output):
        self.database = output / "host.sqlite"

    def write(self, namespace, revision, data):
        with closing(sdk.SqliteEfficientCheckpointStorage(self.database, LIMIT)) as connection:
            return connection.replace(namespace, revision, sdk.ByteSequence.capture(data, LIMIT))

    def read(self):
        with closing(sdk.SqliteEfficientCheckpointStorage(self.database, LIMIT)) as connection:
            project = connection.read("project")
        assert project is not None
        return project

    def prepare(self, original):
        project = self.write("project", None, original)
        unrelated = self.write("unrelated", None, b"unrelated project")
        assert project.state == unrelated.state == "saved"
        return self.read().revision


def publish_sqlite(path, original, edited, selection, output, undo_stack, observation, database, expected, assets=None):
    if "concurrent" in selection:
        competitor = Path(selection["concurrent"]).read_bytes()
        competing_save = database.write("project", expected, competitor)
        assert competing_save.state == "saved"
    result = database.write("project", expected, edited)
    if result.state == "conflict":
        current = database.read()
        if "concurrent" in selection:
            assert current.bytes.copy_bytes() == competitor
        if selection["mode"] in {"preview-stale", "preview-apply"}:
            observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/revision",
                               expectedProjectRevision=expected, currentProjectRevision=current.revision)
        return "stale"

    assert result.state == "saved"
    undo_stack.append(original)
    observation["undoDepth"][1:] = [len(undo_stack)] * 2
    committed = database.read()
    saved = committed.bytes.copy_bytes()
    assert saved == edited and committed.revision == result.revision
    (output / "reopened.ostf").write_bytes(open_score(path, saved, assets))
    (output / ("saved" + path.suffix)).write_bytes(saved)
    if "concurrentUndo" in selection:
        competitor = Path(selection["concurrentUndo"]).read_bytes()
        competing_save = database.write("project", committed.revision, competitor)
        assert competing_save.state == "saved"
    undo = database.write("project", committed.revision, undo_stack[-1])
    if undo.state == "conflict":
        if "concurrentUndo" in selection:
            assert database.read().bytes.copy_bytes() == competitor
        return "undo-stale"
    assert undo.state == "saved"
    undo_stack.pop()
    observation["undoDepth"][2] = len(undo_stack)
    restored = database.read().bytes.copy_bytes()
    assert restored == original
    open_score(path, restored, assets)
    return "committed-and-undone"


def supports_edit(description, kind, features, operation):
    if FEATURE not in features:
        return False
    agreement = sdk.negotiate_draft_tool(HOST, description, kind, features)
    return agreement is not None and operation in agreement["operations"]


def inspect_project_source(path, original, selection, observation, asset_paths=None, *, review_dependencies=False):
    operation = selection["operation"]
    assets = None
    if operation in OPERATIONS and path.suffix == ".ostfp":
        if asset_paths is not None:
            assets = {}
            remaining = LIMITS.max_expanded_bytes
            for identifier, filename in asset_paths.items():
                pointer = f"/suppliedAssets/{len(assets)}"
                if len(assets) == LIMITS.max_members:
                    observation.update(diagnostic="SDK.RESOURCE_LIMIT", pointer=pointer, targetId=identifier)
                    return None, "asset-recovery-required", None
                try:
                    with Path(filename).open("rb") as stream:
                        data = stream.read(remaining + 1)
                except OSError:
                    observation.update(diagnostic="SDK.UNRESOLVED_RESOURCE", pointer=pointer, targetId=identifier)
                    return None, "asset-recovery-required", None
                if len(data) > remaining:
                    observation.update(diagnostic="SDK.RESOURCE_LIMIT", pointer=pointer, targetId=identifier)
                    return None, "asset-recovery-required", None
                remaining -= len(data)
                assets[identifier] = data
            opening = sdk.preflight_edition_ostfp(original, LIMITS, external_assets=assets)
            observation["opening"] = opening
            if opening["operations"]["read"]["status"] != "ready":
                return None, "asset-recovery-required", None
        dependencies = package_edit_dependencies(original, assets)
        if dependencies["reviews"] or (dependencies["packageReviewRequired"] and not review_dependencies):
            observation.update(diagnostic="TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK", packageDependencies=dependencies)
            return None, "dependency-review-required", None
    score = open_score(path, original, assets)
    if operation == "edit-note-velocity":
        capture_notes(json.loads(score), selection)
    if review_dependencies:
        target = selection["target"]
        _, notes = capture_notes(json.loads(score), selection)
        probe = next((note for note in notes if "velocity" in note), None)
        if probe is None:
            observation.update(diagnostic="TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK", pointer="/project/score")
            return None, "dependency-review-required", None
        # A no-op exercises the exact writer's dependency boundary before contacting the Tool.
        before = probe["velocity"]
        try:
            sdk.write_ostfp_note_velocities(
                original, sdk.ByteSequence.capture(original, LIMIT).identify(), LIMITS,
                track_id=target["trackId"], clip_id=target["clipId"], selected_note_ids=selection["noteIds"],
                changes=[sdk.DraftVelocityChange(probe["id"], before, before)], candidate=True,
                external_assets=assets, reviewed_score=sdk.ByteSequence.capture(score, LIMIT).identify(),
            )
        except sdk.SdkError as error:
            observation.update(diagnostic=error.diagnostic.code, pointer=error.pointer, cause=error.diagnostic.message)
            return None, "dependency-review-required", None
    if operation == "split-notes":
        try:
            check_split_source(score, selection)
        except sdk.SdkError as error:
            observation.update(diagnostic=error.diagnostic.code, cause=error.diagnostic.message,
                               pointer="/project/score" + (error.pointer or ""), targetId=selection["target"]["clipId"])
            return None, "source-review-required", None
    return score, None, assets


def stale_checkpoint(observation, expected, current):
    observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/revision",
                       expectedProjectRevision=expected, currentProjectRevision=current)


def run(path, selection, output, observation, database=None, *, exchange=tool, reopen=False,
        expected_source=None, expected_revision=None, expected_sha256=None, asset_paths=None,
        review_dependencies=False, reviewed_score_sha256=None, reviewed_proposal=None):
    operation, mode = selection["operation"], selection["mode"]
    if review_dependencies or reviewed_score_sha256 is not None or reviewed_proposal is not None:
        if (not review_dependencies or path.suffix != ".ostfp" or not expected_sha256 or asset_paths is None
                or operation != "edit-note-velocity" or mode not in {"preview", "preview-apply", "preview-stale"}
                or (mode == "preview") != (reviewed_score_sha256 is None)
                or (mode == "preview") != (reviewed_proposal is None)):
            raise ValueError("Recovered edits require an archive pin and dependency review. Preview first, then supply the proposal and reviewed Score for apply.")
    undo = []
    observation["undoDepth"] = [len(undo)] * 3
    if operation == "edit-note-velocity":
        ids = selection.get("noteIds")
        if (not isinstance(ids, list) or not ids or any(not isinstance(key, str) or not key for key in ids)
                or len(set(ids)) != len(ids)):
            raise sdk.SdkError("SDK.INVALID_ARGUMENT", "Expected unique selected Note IDs.")
    try:
        original = read_project(path, LIMIT)
    except OSError:
        observation.update(diagnostic="SDK.UNRESOLVED_RESOURCE", pointer="/project",
                           cause="The selected project could not be read.")
        return "project-read-refused"
    if len(original) > LIMIT:
        observation.update(diagnostic="SDK.RESOURCE_LIMIT", pointer="/project",
                           cause="The selected project exceeds the host byte limit.")
        return "project-read-refused"
    if ((expected_source is not None and original != expected_source)
            or (expected_sha256 is not None and sha256(original).hexdigest() != expected_sha256)):
        observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/sha256",
                           cause="The project changed while the Tool was opening.")
        return "stale-before-proposal"
    score, refusal, assets = inspect_project_source(path, original, selection, observation, asset_paths,
                                                    review_dependencies=review_dependencies)
    if refusal:
        return refusal
    expected = None
    if database is not None:
        if reopen:
            checkpoint = database.read()
            if expected_revision is not None and checkpoint.revision != expected_revision:
                stale_checkpoint(observation, expected_revision, checkpoint.revision)
                return "stale-before-proposal"
            if checkpoint.bytes.copy_bytes() != original:
                raise ValueError("working export differs from the reopened SQLite project")
            expected = checkpoint.revision
        elif not review_dependencies:
            expected = database.prepare(original)
    kind = OPERATIONS[operation]
    features = set() if mode == "unavailable" else {FEATURE}
    declared = None
    if selection.get("advertisedDescription"):
        with Path(selection["advertisedDescription"]).open("rb") as offer:
            advertised = offer.read(65537)
        declared = sdk.parse_draft_tool_description(advertised)
        try:
            index_description_operations(declared, "prelaunch")
        except ValueError:
            return "capability-mismatch"
        with (output / "advertised-description.json").open("xb") as evidence:
            evidence.write(advertised)
        if not supports_edit(declared, kind, features, operation):
            return "prelaunch-unavailable"
    description = exchange("describe", selection, output)
    if selection.get("recordDescription"):
        with (output / "description.json").open("xb") as evidence:
            evidence.write(description)
    descriptor = sdk.parse_draft_tool_description(description)
    if declared is not None:
        try:
            subset = check_description_subset(declared, descriptor)
        except ValueError:
            return "capability-mismatch"
        if not subset["compatible"]:
            return "capability-mismatch"
    if not supports_edit(descriptor, kind, features, operation):
        return "unavailable"

    ids, payload = capture_proposal_input(score, selection)

    request = sdk.encode_draft_tool_proposal_request(HOST, descriptor, kind, features, operation, payload)
    (output / "request.json").write_bytes(request)
    proposal = reviewed_proposal if reviewed_proposal is not None else exchange(mode, selection, output, request)
    if not proposal:
        return "declined"
    (output / "proposal.json").write_bytes(proposal)
    reviewed_score = None
    if review_dependencies:
        target = selection["target"]
        preview = sdk.write_draft_core_note_velocities(
            score, LIMIT, track_id=target["trackId"], clip_id=target["clipId"],
            selected_note_ids=ids, changes=sdk.parse_draft_velocity_changes(proposal),
        ).output
        reviewed_score = preview.identify()
        if not project_matches(path, original):
            observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/sha256")
            return "stale-before-preview"
        if database is not None and expected is not None:
            current = database.read().revision
            if current != expected:
                stale_checkpoint(observation, expected, current)
                return "stale-before-preview"
        if mode == "preview":
            (output / "preview.ostf").write_bytes(preview.copy_bytes())
            observation["reviewedScore"] = {"sha256": reviewed_score.sha256, "byteLength": reviewed_score.byte_length}
            return "previewed"
        if reviewed_score.sha256 != reviewed_score_sha256:
            observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/score")
            return "stale-reviewed-score"
    edited = stage(path, original, score, selection, ids, payload, proposal,
                   assets=assets if review_dependencies else None, reviewed_score=reviewed_score)
    if open_score(path, edited, assets) == score:
        return "noop"
    if review_dependencies and database is not None and expected is None:
        if not project_matches(path, original):
            observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/sha256")
            return "stale-before-preview"
        expected = database.prepare(original)
    if mode in {"preview", "preview-apply", "preview-stale"}:
        if database is None:
            if not project_matches(path, original):
                observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/sha256")
                return "stale-before-preview"
            working_during_preview = original
        else:
            snapshot = database.read()
            if snapshot.revision != expected:
                stale_checkpoint(observation, expected, snapshot.revision)
                return "stale-before-preview"
            working_during_preview = snapshot.bytes.copy_bytes()
        assert working_during_preview == original
        (output / ("preview" + path.suffix)).write_bytes(edited)
        (output / ("preview-working" + path.suffix)).write_bytes(working_during_preview)
        if mode == "preview":
            observation["undoDepth"][1:] = [len(undo)] * 2
            return "previewed"
        observation["previewUndoDepth"] = len(undo)

    if database is None and "native" in selection:
        database = SqliteProject(output)
        expected = database.prepare(original)
    if database is not None:
        return publish_sqlite(path, original, edited, selection, output, undo, observation, database, expected, assets)

    if "concurrent" in selection:
        replace(path, Path(selection["concurrent"]).read_bytes())
    if not project_matches(path, original):
        if mode == "preview-stale":
            observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/sha256")
        return "stale"
    replace(path, edited)
    undo.append(original)
    observation["undoDepth"][1:] = [len(undo)] * 2
    if not project_matches(path, edited):
        return "undo-stale"
    committed = edited
    (output / "reopened.ostf").write_bytes(open_score(path, committed, assets))
    (output / ("saved" + path.suffix)).write_bytes(committed)
    if "concurrentUndo" in selection:
        replace(path, Path(selection["concurrentUndo"]).read_bytes())
    if not project_matches(path, committed):
        return "undo-stale"
    replace(path, undo.pop())
    observation["undoDepth"][2] = len(undo)
    assert project_matches(path, original)
    assert open_score(path, original, assets) == score
    return "committed-and-undone"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sqlite", action="store_true", help="Use a SQLite checkpoint and export the final project")
    parser.add_argument("working_file", type=Path)
    parser.add_argument("case_file", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--project-sha256", help="Archive hash from the earlier opening assessment")
    parser.add_argument("--external-asset", action="append", default=[], metavar="ID=FILE")
    parser.add_argument("--review-external-dependencies", action="store_true",
                        help="Confirm the direct velocity edit's external dependency scope before contacting a Tool")
    parser.add_argument("--reviewed-score-sha256", help="SHA-256 of the approved preview.ostf")
    parser.add_argument("--reviewed-proposal", type=Path, help="The proposal.json retained from the approved preview")
    args = parser.parse_args()
    asset_paths = {}
    for entry in args.external_asset:
        identifier, delimiter, filename = entry.partition("=")
        if not identifier or not delimiter or not filename or identifier in asset_paths:
            parser.error("Pass one --external-asset ID=FILE per Manifest asset ID.")
        asset_paths[identifier] = filename
    if args.project_sha256 is not None or asset_paths:
        if not re.fullmatch(r"[a-f0-9]{64}", args.project_sha256 or "") or args.working_file.suffix != ".ostfp":
            parser.error("Supply an OSTFP and --project-sha256 from the opening assessment.")
    observation = {}
    database = SqliteProject(args.output_dir) if args.sqlite else None
    selection = json.loads(args.case_file.read_bytes())
    if args.reviewed_score_sha256 is not None and not re.fullmatch(r"[a-f0-9]{64}", args.reviewed_score_sha256):
        parser.error("Supply a SHA-256 for the reviewed Score.")
    reviewed_proposal = None
    if args.reviewed_proposal is not None:
        with args.reviewed_proposal.open("rb") as proposal:
            reviewed_proposal = proposal.read(65537)
        if not reviewed_proposal or len(reviewed_proposal) > 65536:
            parser.error("Supply a nonempty reviewed proposal within the 65536-byte limit.")
    try:
        observation["status"] = run(args.working_file, selection, args.output_dir, observation, database,
                                    expected_sha256=args.project_sha256,
                                    asset_paths=asset_paths if args.project_sha256 is not None else None,
                                    review_dependencies=args.review_external_dependencies,
                                    reviewed_score_sha256=args.reviewed_score_sha256,
                                    reviewed_proposal=reviewed_proposal)
    except sdk.SdkError as error:
        observation.update(status="rejected", diagnostic=error.diagnostic.code)
    if database is not None and database.database.exists() and observation["status"] not in PRE_COMMIT_REFUSALS:
        final_project = database.read().bytes.copy_bytes()
        if args.working_file.read_bytes() != final_project:
            replace(args.working_file, final_project)
    print(json.dumps(observation))
