# SPDX-License-Identifier: MIT
"""Replay native edit interleavings and separate a recheck from an atomic commit."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check_native_velocity_edit import projected_notes
from check_ostfp_reference import select_package_reference
from check_project_sync import CLIP_ID, TRACK_ID, load_evidence_json, require, selected_clip, sha256
from preflight_editing_profile import ARCHIVE_EDIT_MODES, sdk
from verify_archive_edit_apply import bind_preview, verify_apply


MODE = "embedded-project"
FEATURES = ARCHIVE_EDIT_MODES[MODE]
CASES = ("unchecked", "selection-changed", "selection-restored")


def note_rows(state):
    return [[n["start"], n["start"] + n["length"], n["channel"], n["pitch"], n["velocity"]]
            for n in state["notes"]]


def snapshot_key(state):
    """Hash the observed notes and history for this test adapter's local recheck."""
    return sha256(json.dumps(state, sort_keys=True, separators=(",", ":")).encode())


def selection_bytes(state):
    return json.dumps(note_rows(state), separators=(",", ":")).encode()


def context(source, candidate, instance, project_id, reviewed):
    _, score, old = select_package_reference(source, instance)
    _, updated, new = select_package_reference(candidate, instance)
    preflight = {"status": "eligible", "mode": MODE, "source": old, "candidate": new}
    binding = bind_preview(preflight, project_id, snapshot_key(reviewed), selection_bytes(reviewed))
    selection = {"target": {"trackId": TRACK_ID, "clipId": CLIP_ID}}
    require(note_rows(reviewed) == projected_notes(score, selection), "The reviewed native selection differs from the score")
    return binding, projected_notes(updated, selection)


def decision(binding, source, candidate, project_id, observed, *, require_guard=False):
    return verify_apply(binding, MODE, list(FEATURES), project_id, snapshot_key(observed), selection_bytes(observed),
                        source, candidate, require_native_revision_guard=require_guard)


def replay(directory):
    report = load_evidence_json((directory / "report.json").read_bytes(), "native interleaving report")
    require(report["format"] == "OSTF-Native-Apply-Interleaving-1" and set(report["cases"]) == set(CASES),
            "Unexpected native interleaving report")
    source = (directory / "source.ostfp").read_bytes()
    candidate = (directory / "candidate.ostfp").read_bytes()
    proposal = (directory / "proposal.json").read_bytes()
    require(report["inputSha256"] == {"source": sha256(source), "candidate": sha256(candidate), "proposal": sha256(proposal)},
            "The native interleaving inputs differ from their recorded hashes")
    change, = sdk.parse_draft_velocity_changes(proposal)
    _, score, _ = select_package_reference(source, report["instanceId"])
    selected = selected_clip(load_evidence_json(score, "interleaving source Score"))["notes"]
    require(change.note_id == selected[0]["id"], "The proposed note ID is outside the edited row of the native selection")
    outcomes = {}
    for name in CASES:
        states = report["cases"][name]
        reviewed, competed, final = (states[key] for key in ("reviewed", "competed", "final"))
        before = note_rows(reviewed)
        project_id = states["projectId"]
        binding, expected = context(source, candidate, report["instanceId"], project_id, reviewed)
        initial = decision(binding, source, candidate, project_id, reviewed)
        guarded = decision(binding, source, candidate, project_id, reviewed, require_guard=True)
        require(initial == states["initialCheck"] and initial["status"] == "eligible" and
                guarded == states["mandatoryGuardCheck"] and guarded["status"] == "refused" and
                guarded["diagnostic"]["missingHostFeatures"] == ["native-revision-guard"],
                f"{name}: Apply eligibility or missing transaction capability changed")
        require(before[0][-1] == change.before and expected[0][-1] == change.after and
                before[0][:-1] == expected[0][:-1] and before[1:] == expected[1:],
                "Candidate does not match the velocity proposal")
        restored = name == "selection-restored"
        writes = 2 if restored else 1
        before_history, competing_history = reviewed["history"]["undo"], competed["history"]["undo"]
        require(len(competing_history) == len(before_history) + writes and competing_history[:-writes] == before_history,
                f"{name}: missing competing history entries")
        competing_notes = note_rows(competed)
        require(competing_notes[0][:-1] == before[0][:-1] and competing_notes[1:] == before[1:],
                f"{name}: the competing edit changed fields other than the first velocity")
        competing_velocity = competing_notes[0][-1]
        require(competing_velocity == change.before if restored else competing_velocity not in (change.before, change.after),
                f"{name}: the competing velocity does not distinguish the two Apply cases")
        rechecked = decision(binding, source, candidate, project_id, competed)
        pointer = "/project/revision" if restored else "/project/selection"
        require(rechecked == states["recheck"] and rechecked["diagnostic"]["code"] == "SDK.STALE_ARTIFACT" and
                rechecked["diagnostic"]["pointer"] == pointer, f"{name}: invalid recheck")
        saved = sha256((directory / f"{name}.bin").read_bytes())
        require(saved == states["savedBeforeSha256"] == states["savedAfterSha256"],
                f"{name}: the competing on-disk checkpoint changed")
        if name == "unchecked":
            final_history = final["history"]["undo"]
            require(states["dispatched"] is True and note_rows(final) == expected and
                    len(final_history) == len(competing_history) + 1 and final_history[:-1] == competing_history and
                    note_rows(states["undone"]) == note_rows(competed) and
                    states["undone"]["history"]["undo"] == competed["history"]["undo"] and
                    states["undone"]["history"]["can_redo"] is True,
                    "The unguarded control did not overwrite and then restore the competing edit")
            outcomes[name] = "competing-edit-overwritten"
        else:
            require(states["dispatched"] is False and final == competed, f"{name}: refusal changed native state")
            outcomes[name] = pointer
    return {"status": "matched", "hostExecutableSha256": report["hostExecutableSha256"],
            "nativeRevisionGuardQualified": False, "cases": outcomes}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    print(json.dumps(replay(args.directory), indent=2))


if __name__ == "__main__":
    main()
