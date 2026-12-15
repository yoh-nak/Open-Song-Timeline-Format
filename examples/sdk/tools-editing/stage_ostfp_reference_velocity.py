# SPDX-License-Identifier: MIT
"""Stage a note edit in the draft project-bound Tool companion experiment."""

from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from check import read_artifact, read_wire, sha256
from check_ostfp_reference import PROPOSED_FAMILY, inspect_reference_member, open_reference_package, select_package_reference
from host import LIMITS, capture_proposal_input, sdk, stage


def package_bytes(project, manifest, member_path, member):
    """Compose inspected members with a replacement Manifest and one explicit member change."""
    target = BytesIO()
    with ZipFile(target, "w") as archive:
        archive.writestr(ZipInfo("mimetype"), project.read_member("mimetype").copy_bytes())
        archive.writestr(ZipInfo("manifest.json"), json.dumps(manifest, ensure_ascii=False, allow_nan=False).encode("utf-8"))
        for name in project.member_paths:
            if name not in {"mimetype", "manifest.json", member_path}:
                archive.writestr(ZipInfo(name), project.read_member(name).copy_bytes())
        if member is not None:
            archive.writestr(ZipInfo(member_path), member)
    return target.getvalue()


def stage_reference_note_edit(source, expected_sha256, selection, proposal, instance_id):
    """Use the existing scoped writer and retain one explicitly validated companion."""
    if sha256(source) != expected_sha256:
        raise sdk.SdkError("SDK.STALE_ARTIFACT", "The selected OSTFP bytes changed.")
    operation = selection["operation"]
    if operation not in ("edit-note-velocity", "split-notes"):
        raise ValueError("The draft companion writer accepts only note velocity and split edits.")
    note_ids = selection.get("noteIds")
    if (not isinstance(note_ids, list) or not note_ids or not all(isinstance(note, str) and note for note in note_ids)
            or len(note_ids) != len(set(note_ids))):
        raise ValueError("Expected unique nonempty note IDs.")
    project, manifest = open_reference_package(source)
    if manifest["packageVersion"] != "2.0.0":
        raise ValueError("The draft companion writer accepts only Manifest 2.0.0.")
    reference = inspect_reference_member(project, manifest, PROPOSED_FAMILY)
    if reference["status"] != "matched":
        raise ValueError(f"The draft companion is outside the write scope: {reference['status']}.")
    instance = next((row for row in reference["instances"] if row["instanceId"] == instance_id), None)
    if instance is None or {"operation": operation, "target": "note-selection"} not in instance["requiredOperations"]:
        raise ValueError(f"The saved instance does not declare the requested {'velocity edit' if operation == 'edit-note-velocity' else 'note split'}.")
    path = reference["path"]
    member = project.read_member(path).copy_bytes()
    if read_wire(member).keys() != {"companionVersion", "projectId", "instances"}:
        raise ValueError("The companion contains fields that require write review.")
    if any(set(row) - {"instanceId", "toolId", "profileRevision", "versionRange", "requiredOperations", "settings"}
           for row in reference["instances"]):
        raise ValueError("A saved instance contains fields that require write review.")
    if any(row["documentPath"] == path for row in manifest["bindings"]):
        raise ValueError("The companion has additional resource bindings that require write review.")

    documents = manifest["documents"]
    index = next(i for i, row in enumerate(documents) if row["path"] == path)
    declaration = documents[index]
    projected_manifest = {**manifest, "documents": documents[:index] + documents[index + 1:]}
    projected = package_bytes(project, projected_manifest, path, None)
    score = project.score.original.copy_bytes()
    selected, payload = capture_proposal_input(score, selection)
    changed = stage(Path("project.ostfp"), projected, score, selection, selected, payload, proposal)
    if changed == projected:
        return source
    edited = sdk.inspect_native_ostfp_candidate(changed, LIMITS)
    edited_manifest = read_wire(edited.read_member("manifest.json").copy_bytes())
    edited_manifest["documents"].insert(index, declaration)
    candidate = package_bytes(edited, edited_manifest, path, member)
    reopened, reopened_manifest = open_reference_package(candidate)
    assert reopened_manifest == edited_manifest
    assert set(reopened.member_paths) == set(project.member_paths)
    assert reopened.read_member(path).copy_bytes() == member
    assert reopened.score.original.copy_bytes() == edited.score.original.copy_bytes()
    return candidate


def stage_reference_velocity(source, expected_sha256, selection, proposal, instance_id):
    if sha256(source) != expected_sha256:
        raise sdk.SdkError("SDK.STALE_ARTIFACT", "The selected OSTFP bytes changed.")
    if selection["operation"] != "edit-note-velocity":
        raise ValueError("The draft companion writer accepts only note velocity edits.")
    return stage_reference_note_edit(source, expected_sha256, selection, proposal, instance_id)


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("source", "selection", "proposal", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--instance-id", required=True)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--operation", choices=("edit-note-velocity", "split-notes"), default="edit-note-velocity")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    try:
        source = read_artifact(args.source)
        if sha256(source) != args.expected_sha256:
            raise sdk.SdkError("SDK.STALE_ARTIFACT", "The selected OSTFP bytes changed.")
        selection = read_wire(read_artifact(args.selection))
        if selection["operation"] != args.operation:
            raise ValueError(f"The selection must declare {args.operation}.")
        candidate = stage_reference_note_edit(source, args.expected_sha256, selection,
                                              read_artifact(args.proposal), args.instance_id)
        _, _, binding = select_package_reference(candidate, args.instance_id)
        if read_artifact(args.source) != source:
            raise sdk.SdkError("SDK.STALE_ARTIFACT", "The source changed during proposal staging.")
        with args.output.open("xb") as output:
            output.write(candidate)
    except (OSError, ValueError, KeyError, TypeError, StopIteration, sdk.SdkError) as error:
        if isinstance(error, sdk.SdkError):
            parser.exit(1, f"{error.diagnostic.code}: {error.diagnostic.message}\n")
        parser.exit(1, f"{error}\n")
    print(json.dumps({"sourceSha256": args.expected_sha256, "candidate": binding}, indent=2))


if __name__ == "__main__":
    main()
