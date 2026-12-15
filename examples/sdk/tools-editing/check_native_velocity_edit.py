# SPDX-License-Identifier: MIT
"""Check a DAW note-velocity transaction against the bounded Editing Profile fixture."""

from argparse import ArgumentParser
from pathlib import Path
import json
import platform
import sys

from check import fixture_selection, load_fixture_inputs, read_artifact
from check_sidechain_daw_wave import host_artifact_identity
from host import FEATURE, HOST, LIMIT, capture_proposal_input, stage
from preflight_editing_profile import sdk


def snapshot(path, note_count=2):
    return parse_snapshot(read_artifact(path), note_count)


def parse_snapshot(raw, note_count=2):
    data = raw.decode("utf-8").splitlines()
    if len(data) != note_count + 1 or not data[0]:
        raise ValueError(f"Expected a stable native take ID and {note_count} observed notes.")
    notes = [[int(value) for value in line.split(",")] for line in data[1:]]
    if any(len(note) != 5 for note in notes):
        raise ValueError("Expected native start, end, channel, pitch and velocity.")
    return data[0], notes


def projected_notes(score, selection):
    core = json.loads(score)
    assert core["ppq"] == 960
    track = next(row for row in core["tracks"] if row["id"] == selection["target"]["trackId"])
    clip = next(row for row in track["clips"] if row["id"] == selection["target"]["clipId"])
    return [[row["start"], row["start"] + row["duration"], 0, row["pitch"], row["velocity"]] for row in clip["notes"]]


def verify_preview(folder, operation):
    core, _, _ = load_fixture_inputs()
    source = read_artifact(folder / "source.ostf")
    assert json.loads(source) == core
    selection = fixture_selection(operation, "preview", False)
    ids, payload = capture_proposal_input(source, selection)
    description = sdk.parse_draft_tool_description(read_artifact(folder / "description.json"))
    request_bytes = read_artifact(folder / "request.json")
    expected_request = sdk.encode_draft_tool_proposal_request(HOST, description, "note-selection", {FEATURE},
                                                             operation, payload)
    assert request_bytes == expected_request
    request = sdk.parse_draft_tool_proposal_request(request_bytes)
    assert (request["revision"], request["operation"], request["target"], request["input"]) == (
        1, operation, "note-selection", json.loads(payload),
    )
    preview = stage(folder / "source.ostf", source, source, selection, ids, payload, read_artifact(folder / "proposal.json"))
    assert read_artifact(folder / "preview.ostf") == preview
    assert read_artifact(folder / "preview-working.ostf") == source
    return source, preview, selection


def verify(folder, host_executable):
    source, preview, selection = verify_preview(folder, "edit-note-velocity")
    before, after = projected_notes(source, selection), projected_notes(preview, selection)
    assert after[0] == [*before[0][:4], 90] and after[1] == before[1]
    take, observed = snapshot(folder / "before.csv")
    assert observed == before
    for name, expected in (("before-apply.csv", before), ("applied.csv", after), ("reopened.csv", after), ("undone.csv", before)):
        assert snapshot(folder / name) == (take, expected), name
    stale = snapshot(folder / "stale.csv")
    assert stale == (take, [[*before[0][:4], 101], before[1]])
    assert snapshot(folder / "stale-after.csv") == stale
    diagnostic = json.loads(read_artifact(folder / "stale-diagnostic.json"))
    assert diagnostic == {"code": "SDK.STALE_ARTIFACT", "pointer": "/project/selection",
                          "targetId": selection["target"]["clipId"]}
    files = ("source.ostf", "preview.ostf", "preview-working.ostf", "description.json", "request.json", "proposal.json",
             "before.csv", "before-apply.csv", "applied.csv", "reopened.csv", "undone.csv",
             "before.project", "applied.project", "undone.project", "stale.project", "stale.csv", "stale-after.csv",
             "stale-diagnostic.json")
    stale_undo = folder / "stale-undone-control.csv"
    if stale_undo.exists():
        assert snapshot(stale_undo) == (take, before)
        files += (stale_undo.name,)
    return {"format": "OSTF-Native-Note-Velocity-Edit-1", "operation": "edit-note-velocity",
            "sdkVersion": sdk.SDK_VERSION, "scope": "bridged-native-note-transaction", "take": take,
            "hostExecutable": host_artifact_identity(host_executable),
            "artifacts": {name: sdk.identify_bytes(read_artifact(folder / name), 4 * LIMIT).as_dict() for name in files},
            "observedVelocities": {"before": [row[4] for row in before], "saved": [row[4] for row in after]},
            "staleApply": diagnostic,
            "environment": {"os": platform.system(), "architecture": platform.machine()}}


def verify_peer(folder, report, peer_folder, peer_executable):
    peer = verify(peer_folder, peer_executable)
    assert report["hostExecutable"]["sha256"] != peer["hostExecutable"]["sha256"], "Expected two distinct host binaries."
    shared = ("source.ostf", "description.json", "request.json", "proposal.json", "preview.ostf")
    for name in shared:
        assert read_artifact(folder / name) == read_artifact(peer_folder / name), name
    return {"format": "OSTF-Native-Note-Velocity-Peer-1", "operation": report["operation"],
            "byteIdenticalInputsAndPreview": list(shared), "runs": [report, peer]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("host_executable", type=Path)
    parser.add_argument("--verify-report", type=Path, help="Compare with a retained report while checking the local inputs")
    parser.add_argument("--peer", type=Path, nargs=2, metavar=("FOLDER", "HOST_EXECUTABLE"),
                        help="Compare independently observed native runs using the same Tool proposal")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    report = verify(args.folder, args.host_executable)
    if args.verify_report is not None:
        saved = json.loads(read_artifact(args.verify_report))
        environment = saved.pop("environment")
        assert environment.keys() == report["environment"].keys()
        assert all(isinstance(value, str) and value for value in environment.values())
        report["environment"] = environment
        assert {**saved, "environment": environment} == report, "Retained native-transaction report differs."
    if args.peer is not None:
        report = verify_peer(args.folder, report, *args.peer)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
