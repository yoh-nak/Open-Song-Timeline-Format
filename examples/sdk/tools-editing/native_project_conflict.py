# SPDX-License-Identifier: MIT
"""Capture or replay a native revision race during a reviewed OSTFP velocity edit."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check_project_sync import CLIP_ID, FIXTURE, NOTE_IDS, TRACK_ID, equal_observation, load_evidence_json, require, sha256
from native_project_sync import (
    NativeSnapshot, SdkError, checked_native_notes, encode, native_tool, notes_from_archive, sdk, stage_velocities,
    velocity_rows,
)
from ostf_sdk.tools import negotiate_draft_tool, parse_draft_tool_description, parse_draft_tool_proposal_request
from project_sync_pitch_observer import PitchObserver, PitchWatch


FORMAT = "OSTF-Native-Project-Sync-Conflict-1"
TARGET = {"trackId": TRACK_ID, "clipId": CLIP_ID}
OPERATION = "edit-note-velocity"
COMPETING = [{"noteId": NOTE_IDS[0], "before": 100, "after": 75}]


def observed(snapshot):
    return {"instance": snapshot.instance, "revision": snapshot.revision, "sha256": sha256(snapshot.archive),
            "notes": [[pitch, velocity] for pitch, velocity in snapshot.notes]}


def saved(checkpoint):
    return {"revision": checkpoint.revision, "sha256": sha256(checkpoint.project.archive)}


def prepare(directory, name, selection, snapshot, expected, ids):
    target = directory / name
    target.mkdir()
    notes = checked_native_notes(snapshot, expected, NOTE_IDS)
    chosen = [note for note in notes if note["id"] in ids]
    changes = native_tool(selection["native"], target, selection, chosen)
    return stage_velocities(expected, TARGET, list(ids), changes), velocity_rows(changes)


def capture(native, selection, directory, *, observer=None):
    """The backend applies a separate edit and rechecks the native revision inside commit."""
    source = FIXTURE.read_bytes()
    initial = native.open(source, notes_from_archive(source, NOTE_IDS))
    stale_candidate, stale_change = prepare(directory, "preview", selection, initial, source, NOTE_IDS)
    watch = PitchWatch(observer, initial) if observer else None
    competing_archive = stage_velocities(source, TARGET, [NOTE_IDS[0]], sdk.parse_draft_velocity_changes(encode(COMPETING)))
    winning = native.commit_competing(initial.revision, competing_archive, COMPETING)
    checked_native_notes(winning, competing_archive, NOTE_IDS)
    if watch:
        watch.committed("competing", winning)
    checkpoint = native.save("competing")
    before = native.read()
    before_history = native.history()
    require(before == checkpoint.project, "The checkpoint differs from the current project before the stale attempt.")
    try:
        native.commit(initial.revision, stale_candidate, stale_change)
    except SdkError as error:
        require(error.diagnostic.code == "SDK.STALE_ARTIFACT", "The native revision race returned a different code.")
    else:
        raise ValueError("The native backend applied the stale preview.")
    after = native.read()
    after_history = native.history()
    stale_checkpoint = native.saved()
    require(after == before and after_history == before_history and stale_checkpoint == checkpoint,
            "The stale proposal changed the native project, Undo history or saved checkpoint.")
    if watch:
        watch.refused()

    updated, refreshed_change = prepare(directory, "refresh", selection, after, competing_archive, (NOTE_IDS[0],))
    committed = native.commit(after.revision, updated, refreshed_change)
    checked_native_notes(committed, updated, NOTE_IDS)
    if watch:
        watch.committed("refreshed", committed)
    undone = native.undo(committed.revision)
    checked_native_notes(undone, competing_archive, NOTE_IDS)
    if watch:
        watch.committed("undo", undone)
    undone_checkpoint = native.save("undone")
    redone = native.redo(undone_checkpoint.project.revision)
    checked_native_notes(redone, updated, NOTE_IDS)
    if watch:
        watch.committed("redo", redone)
    redone_checkpoint = native.save("redone")
    reopened = native.reopen()
    checked_native_notes(reopened.project, updated, NOTE_IDS)
    if watch:
        watch.reopened(reopened.project)
    for name, value in (("competing.ostfp", checkpoint.project.archive),
                        ("undone.ostfp", undone_checkpoint.project.archive), ("redone.ostfp", redone_checkpoint.project.archive),
                        ("reopened.ostfp", reopened.project.archive)):
        (directory / name).write_bytes(value)
    report = {
        "format": FORMAT, "sdkVersion": sdk.SDK_VERSION, "sourceSha256": sha256(source),
        "open": observed(initial), "competing": observed(before),
        "stale": {"code": "SDK.STALE_ARTIFACT", "expectedRevision": initial.revision,
                  "currentRevision": before.revision, "stateAfter": observed(after),
                  "historyBefore": list(before_history), "historyAfter": list(after_history),
                  "checkpointAfter": saved(stale_checkpoint)},
        "refreshed": observed(committed), "undo": observed(undone), "redo": observed(redone),
        "reopen": observed(reopened.project),
        "checkpoints": {"competing": saved(checkpoint), "undo": saved(undone_checkpoint),
                        "redo": saved(redone_checkpoint), "reopen": saved(reopened)},
    }
    if watch:
        transcript = encode(observer.transcript)
        (directory / "observer.json").write_bytes(transcript)
        report["observerSha256"] = sha256(transcript)
    (directory / "conflict.json").write_bytes(encode(report))
    return verify(directory)


def read(directory, name, limit=1_000_000):
    with (directory / name).open("rb") as stream:
        content = stream.read(limit + 1)
    require(len(content) <= limit, f"{name}: conflict evidence exceeds its size limit.")
    return content


def check_wire(directory, name, notes, expected):
    folder = directory / name
    descriptor, request, proposal = (read(folder, f"vst3-{part}.json", 65_536)
                                     for part in ("descriptor", "request", "proposal"))
    offer = {"revisions": [1], "operations": [
        {"operation": OPERATION, "target": "note-selection", "requiredHostFeatures": []},
    ]}
    agreement = negotiate_draft_tool(offer, parse_draft_tool_description(descriptor), "note-selection", {"edit-transaction"})
    require(agreement is not None and OPERATION in agreement["operations"], f"{name}: velocity operation was not agreed.")
    require(parse_draft_tool_proposal_request(request) == {
        "revision": agreement["revision"], "operation": OPERATION, "target": "note-selection",
        "input": [{"noteId": note["id"], "before": note["velocity"]} for note in notes],
    }, f"{name}: Tool request does not match the observed note selection.")
    changes = sdk.parse_draft_velocity_changes(proposal)
    require(velocity_rows(changes) == expected, f"{name}: Tool proposal differs from the fixture.")
    return changes


def check_observer(report, transcript, command=None):
    class SavedExchange:
        def __init__(self, live=None):
            self.rows = iter(transcript)
            self.live = live

        def exchange(self, stage, type_, message, expected):
            expected_row = {"stage": stage, "request": {"type": type_, "message": message}, "response": expected}
            require(equal_observation(next(self.rows, None), expected_row),
                    f"{stage}: observer transcript differs from the measured scope.")
            if self.live:
                self.live.exchange(stage, type_, message, expected)

    def replay(wire):
        def snapshot(stage):
            row = report[stage]
            return NativeSnapshot(row["instance"], row["revision"], b"", tuple(tuple(note) for note in row["notes"]))

        watch = PitchWatch(wire, snapshot("open"))
        for stage in ("competing", "refreshed", "undo", "redo"):
            watch.committed(stage, snapshot(stage))
        watch.reopened(snapshot("reopen"))
        require(next(wire.rows, None) is None, "Unexpected observer messages after reopen.")

    require(isinstance(transcript, list), "The observer transcript must be an array.")
    if command:
        with PitchObserver(command) as live:
            replay(SavedExchange(live))
    else:
        replay(SavedExchange())


def verify(directory, observer_command=None):
    report = load_evidence_json(read(directory, "conflict.json"), "conflict.json")
    source = FIXTURE.read_bytes()
    require(report["format"] == FORMAT and report["sourceSha256"] == sha256(source), "Unexpected conflict fixture.")
    check_wire(directory, "preview", notes_from_archive(source, NOTE_IDS),
               [{"noteId": NOTE_IDS[0], "before": 100, "after": 90}])
    competing = stage_velocities(source, TARGET, [NOTE_IDS[0]], sdk.parse_draft_velocity_changes(encode(COMPETING)))
    change = check_wire(directory, "refresh", notes_from_archive(competing, (NOTE_IDS[0],)),
                        [{"noteId": NOTE_IDS[0], "before": 75, "after": 65}])
    refreshed = stage_velocities(competing, TARGET, [NOTE_IDS[0]], change)
    for name, archive in (("open", source), ("competing", competing), ("refreshed", refreshed),
                          ("undo", competing), ("redo", refreshed), ("reopen", refreshed)):
        state = report[name]
        expected_notes = [[note["pitch"], note["velocity"]] for note in notes_from_archive(archive, NOTE_IDS)]
        require(state["sha256"] == sha256(archive) and equal_observation(state["notes"], expected_notes),
                f"{name}: the native notes or archive differ from the replay.")
        require(all(isinstance(state[key], str) and state[key] for key in ("instance", "revision")),
                f"{name}: native identity is missing.")
    opened, winner, stale = (report[key] for key in ("open", "competing", "stale"))
    require(len({report[name]["instance"] for name in ("open", "competing", "refreshed", "undo", "redo")}) == 1
            and len({report[name]["revision"] for name in ("open", "competing", "refreshed", "undo", "redo")}) == 5
            and report["reopen"]["instance"] != opened["instance"], "Native revisions or project instance are ambiguous.")
    require(stale["code"] == "SDK.STALE_ARTIFACT" and stale["expectedRevision"] == opened["revision"]
            and stale["currentRevision"] == winner["revision"] and stale["stateAfter"] == winner
            and stale["historyBefore"] == stale["historyAfter"], "The stale attempt changed the live project or history.")
    checkpoints = report["checkpoints"]
    for stage, file, archive in (("competing", "competing", competing), ("undo", "undone", competing),
                                 ("redo", "redone", refreshed), ("reopen", "reopened", refreshed)):
        require(read(directory, file + ".ostfp") == archive and checkpoints[stage]["sha256"] == sha256(archive),
                f"{stage}: the checkpoint differs from its observed project.")
    require(checkpoints["competing"] == stale["checkpointAfter"] and checkpoints["redo"] == checkpoints["reopen"]
            and len({checkpoints[name]["revision"] for name in ("competing", "undo", "redo")}) == 3,
            "The stale attempt changed storage or the reopened checkpoint differs.")
    if "observerSha256" in report:
        transcript = read(directory, "observer.json", 65_536)
        require(sha256(transcript) == report["observerSha256"], "The observer transcript differs from the conflict report.")
        check_observer(report, load_evidence_json(transcript, "observer.json"), observer_command)
    else:
        require(observer_command is None, "This capture has no independent observer transcript to replay.")
    return report


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--observer", nargs=2, metavar=("RUNTIME", "CLIENT"))
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.directory, args.observer), indent=2))
    except (KeyError, OSError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not replay the native revision race: {error}\n")
