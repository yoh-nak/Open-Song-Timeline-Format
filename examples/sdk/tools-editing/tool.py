"""Python reference Tool for the standard-I/O Editing Profile fixture."""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
from ostf_sdk import parse_draft_tool_proposal_request


OPERATIONS = {"edit-note-velocity": "note-selection", "split-notes": "note-selection", "edit-scale": "harmony-range"}


def for_harmony(context, mode):
    assert context["chords"][0]["label"] == "Am"
    first, stop = context["startTick"], context["endTick"]
    scale = {"id": "profile.scale", "start": first - (mode == "invalid"), "duration": stop - first,
             "tonic": {"step": "A", "alter": 0}, "intervals": [0, 2, 3, 5, 7, 8, 10]}
    return [scale, scale | {"id": "profile.overlap"}] if mode == "conflict" else [scale]


def for_velocity(note, following, mode):
    before = note["before"]
    change = {"noteId": note["noteId"], "before": before, "after": before if mode == "noop" else before - 10}
    if mode == "invalid":
        return [change, {"noteId": "unselected", "before": 88, "after": 40}]
    if mode == "conflict":
        return [change, {"noteId": following["noteId"], "before": following["before"] - 1, "after": 40}]
    return [change]


def for_split(note, mode):
    start = note["startTick"]
    strokes = [] if mode == "noop" else [
        {"startTick": start, "endTick": start + 480, "velocity": 72},
        {"startTick": start + (240 if mode == "conflict" else 960),
         "endTick": note["endTick"] + (mode == "invalid"), "velocity": 88},
    ]
    return [{"noteId": note["noteId"], "strokes": strokes}]


def main(mode):
    if mode == "describe":
        print(json.dumps({"revisions": [1, 2], "operations": [
            {"operation": operation, "target": target, "requiredHostFeatures": ["edit-transaction"]}
            for operation, target in OPERATIONS.items()
        ]}))
        return
    request = parse_draft_tool_proposal_request(sys.stdin.buffer.read(65537))
    operation, target = request["operation"], request["target"]
    assert request["revision"] == 1 and OPERATIONS.get(operation) == target
    if mode == "decline":
        return
    context = request["input"]
    if operation == "edit-scale":
        proposal = for_harmony(context, mode)
    else:
        assert [note["noteId"] for note in context] == ["lite.note.2.1", "lite.note.2.2"]
        first, following = context
        proposal = for_velocity(first, following, mode) if operation == "edit-note-velocity" else for_split(first, mode)
    print(json.dumps(proposal, separators=(",", ":")))


if __name__ == "__main__":
    main(*sys.argv[1:])
