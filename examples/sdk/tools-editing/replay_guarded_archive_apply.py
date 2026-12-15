# SPDX-License-Identifier: MIT
"""Replay an origin-pinned guarded OSTFP preview and its observed refusal cases."""

from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
from re import fullmatch
from zipfile import ZipFile

from archive_edit_profile import assess
from check_native_velocity_edit import parse_snapshot, projected_notes
from check_ostfp_reference import select_package_reference
from check_project_sync import (
    CLIP_ID, NOTE_IDS, TRACK_ID, VELOCITY_PROPOSAL, check_package, equal_observation, load_evidence_json, require,
    selected_clip, sha256,
)
from preflight_editing_profile import ARCHIVE_EDIT_MODES, NATIVE_REVISION_GUARD, preflight_archive_edit, sdk
from verify_archive_edit_apply import bind_preview, verify_apply


FORMAT = "OSTF-Guarded-Archive-Apply-Evidence-1"
MANIFEST = "guarded-apply-capture.json"
MODE = "embedded-project"
FILES = (
    "source.ostfp", "candidate.ostfp", "selected-notes.csv", "binding.json", "profile.json", "legacy-profile.json",
    "observed-apply.json", "observed-unavailable.json", "tool-initialize.json", "tool-shutdown.json",
    "tool-descriptor.json", "tool-request.json", "tool-proposal.json",
)


def read_member(directory, name):
    path = directory / name
    require(path.is_file() and path.resolve(strict=True) == path, f"Expected an ordinary evidence file for {name}.")
    limit = 1_000_000 if path.suffix == ".ostfp" else 65_536
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, f"{name}: guarded archive evidence exceeds its size limit.")
    return data


def check_preview(inputs, binding, observed, note_rows):
    source, candidate = inputs["source.ostfp"], inputs["candidate.ostfp"]
    instance = binding["preflight"]["source"]["instanceId"]
    source_reference, score, source_binding = select_package_reference(source, instance)
    candidate_reference, _, candidate_binding = select_package_reference(candidate, instance)
    require(equal_observation(source_reference, candidate_reference), "The saved Tool reference changed in the preview.")
    guarded = list(ARCHIVE_EDIT_MODES[MODE]) + [NATIVE_REVISION_GUARD]
    preflight = {**preflight_archive_edit(MODE, guarded, instance, require_native_revision_guard=True),
                 "source": source_binding, "candidate": candidate_binding}
    expected_binding = bind_preview(preflight, binding["nativeProjectId"], binding["nativeRevision"],
                                    inputs["selected-notes.csv"])
    expected_binding["profileSha256"] = sha256(inputs["profile.json"])
    require(equal_observation(binding, expected_binding), "The guarded preview binding differs from the retained inputs.")
    selection = {"target": {"trackId": TRACK_ID, "clipId": CLIP_ID}}
    require(note_rows == projected_notes(score, selection), "The native preview selection differs from the source Score.")
    with ZipFile(BytesIO(source)) as original:
        check_package("guarded candidate", candidate, original, edited=True)

    prepared = observed["prepared"]
    require(prepared["status"] == "previewed" and prepared["undoDepth"] == [0, 0, 0] and
            prepared["selectedNotesSha256"] == binding["selectionSha256"] and
            equal_observation(prepared["archiveEditPreflight"], preflight),
            "The recorded preview differs from the guarded binding.")
    initialize = load_evidence_json(inputs["tool-initialize.json"], "tool-initialize.json")
    shutdown = load_evidence_json(inputs["tool-shutdown.json"], "tool-shutdown.json")
    require(prepared["initializeSha256"] == sha256(inputs["tool-initialize.json"]) and
            prepared["shutdownSha256"] == sha256(inputs["tool-shutdown.json"]),
            "The Tool initialization or shutdown message changed.")
    reply = initialize["response"]["result"]
    descriptor = sdk.parse_draft_tool_description(inputs["tool-descriptor.json"])
    require(initialize["request"]["method"] == "initialize" and initialize["response"]["status"] == "ok" and
            reply["toolId"] == source_reference["toolId"] == prepared["discoverySelection"]["toolId"] and
            reply["version"] == prepared["discoverySelection"]["version"] and
            equal_observation(reply["capabilities"], descriptor) and shutdown["request"]["method"] == "shutdown" and
            shutdown["response"]["status"] == "ok", "The retained Tool conversation differs from the preview.")
    operation, target = "edit-note-velocity", "note-selection"
    offer = {"revisions": [1], "operations": [
        {"operation": operation, "target": target, "requiredHostFeatures": []},
    ]}
    agreement = sdk.negotiate_draft_tool(offer, descriptor, target, {"edit-transaction"})
    require(agreement is not None and operation in agreement["operations"], "The Tool did not agree to velocity editing.")
    notes = {note["id"]: note for note in selected_clip(load_evidence_json(score, "source Score"))["notes"]}
    request = sdk.parse_draft_tool_proposal_request(inputs["tool-request.json"])
    require(equal_observation(request, {"revision": agreement["revision"], "operation": operation, "target": target,
                                       "input": [{"noteId": n, "before": notes[n]["velocity"]} for n in NOTE_IDS]}),
            "The Tool request differs from the selected Score notes.")
    changes = sdk.parse_draft_velocity_changes(inputs["tool-proposal.json"])
    require(equal_observation([{"noteId": c.note_id, "before": c.before, "after": c.after} for c in changes],
                              VELOCITY_PROPOSAL), "The Tool response differs from the previewed edit.")
    return guarded, instance


def check_unavailable(inputs, note_rows):
    observed = load_evidence_json(inputs["observed-unavailable.json"], "observed-unavailable.json")
    result = observed["result"]
    legacy = list(ARCHIVE_EDIT_MODES[MODE])
    require(equal_observation(observed["features"], legacy), "The recorded host feature inventory differs.")
    target = result["diagnostic"]["targetId"]
    require(isinstance(target, str) and bool(target.strip()), "The refusal must identify the Tool instance.")
    refusal = preflight_archive_edit(MODE, legacy, target, require_native_revision_guard=True)
    require(equal_observation(result, {**refusal, "toolLaunched": False}),
            "The recorded refusal differs from the missing host feature.")
    before, after = observed["before"], observed["after"]
    notes = before["notes"]["notes"]
    require(equal_observation(before, after), "The unsupported host changed the native notes or Undo history.")
    require(equal_observation([[n["start"], n["start"] + n["length"], n["channel"], n["pitch"], n["velocity"]]
                               for n in notes], note_rows) and isinstance(before["history"]["undo"], list)
            and type(before["history"]["can_redo"]) is bool, "The refused native snapshot differs from the fixture.")
    return result


def replay(directory, pin, *, retain=None):
    raw_manifest = read_member(directory, MANIFEST)
    require(sha256(raw_manifest) == pin, "The guarded Apply manifest differs from the reviewed SHA-256.")
    manifest = load_evidence_json(raw_manifest, MANIFEST)
    inputs = {name: read_member(directory, name) for name in FILES}
    require(manifest == {"format": FORMAT, "inputs": {name: sha256(data) for name, data in inputs.items()}},
            "The guarded Apply inputs differ from the reviewed manifest.")
    binding = load_evidence_json(inputs["binding.json"], "binding.json")
    observed = load_evidence_json(inputs["observed-apply.json"], "observed-apply.json")
    _, note_rows = parse_snapshot(inputs["selected-notes.csv"])
    guarded, instance = check_preview(inputs, binding, observed, note_rows)
    unavailable = check_unavailable(inputs, note_rows)
    source, candidate, profile = (inputs[name] for name in ("source.ostfp", "candidate.ostfp", "profile.json"))
    profile_size = max(len(source), len(candidate))
    allowed_offer = assess(profile, MODE, MODE, profile_size, require_native_revision_guard=True)
    legacy_offer = assess(inputs["legacy-profile.json"], MODE, MODE, profile_size, require_native_revision_guard=True)
    require(equal_observation(allowed_offer, observed["prepared"]["archiveProfileAssessment"]) and
            allowed_offer["status"] == "requires-live-check" and legacy_offer["status"] == "refused",
            "The guarded or legacy Implementation Profile offer differs from the reviewed result.")
    common = {"native_project_id": binding["nativeProjectId"], "native_revision": binding["nativeRevision"],
              "notes": inputs["selected-notes.csv"], "source": source, "candidate": candidate, "profile": profile}
    eligible = verify_apply(binding, MODE, guarded, **common)
    require(eligible["status"] == "eligible" and eligible["targetId"] == instance and
            equal_observation(eligible, observed["allowed"]), "The guarded Apply check differs from the observation.")
    revoked = verify_apply(binding, MODE, list(ARCHIVE_EDIT_MODES[MODE]), **common)
    require(revoked["status"] == "refused" and equal_observation(revoked, observed["revokedAtApply"]),
            "Removing the guard at Apply differs from the recorded refusal.")
    stale = verify_apply(binding, MODE, guarded, **(common | {"native_revision": binding["nativeRevision"] + ":changed"}))
    require(stale["status"] == "refused" and stale["diagnostic"]["code"] == "SDK.STALE_ARTIFACT" and
            stale["diagnostic"]["pointer"] == "/project/revision", "An obsolete guarded revision was accepted.")
    if retain is not None:
        retain.mkdir()
        for name, content in {**inputs, MANIFEST: raw_manifest}.items():
            (retain / name).write_bytes(content)
    return {"evidenceScope": "recorded-guarded-preview-and-apply-preflight", "sdkVersion": sdk.SDK_VERSION,
            "manifestSha256": pin, "sourceSha256": sha256(source), "candidateSha256": sha256(candidate),
            "guardedOffer": allowed_offer["status"], "legacyOffer": legacy_offer["status"],
            "eligible": eligible, "revoked": revoked, "obsoleteRevisionReplay": stale,
            "unavailableAtPreview": unavailable}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--manifest-sha256", required=True)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    if not fullmatch(r"[0-9a-f]{64}", args.manifest_sha256):
        parser.error("The reviewed guarded Apply manifest needs a lowercase SHA-256.")
    try:
        report = replay(args.directory.resolve(strict=True), args.manifest_sha256, retain=args.retain)
        print(json.dumps(report, ensure_ascii=True))
    except (KeyError, OSError, TypeError, ValueError, sdk.SdkError) as error:
        parser.exit(1, f"Could not replay guarded Apply evidence: {error}\n")


if __name__ == "__main__":
    main()
