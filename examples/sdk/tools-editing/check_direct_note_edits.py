# SPDX-License-Identifier: MIT
"""Verify direct Note movement, resizing, deletion and reference refusals."""

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if len(sys.argv) > 1:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))

from ostf_sdk import ByteSequence, SdkError
from ostf_sdk.core import read_core_note_window, stage_core_note_edits


ROOT = Path(__file__).resolve().parents[3]
LIMIT = 10_000
SELECTED = ("first-a", "second-a")


def identity(source):
    return ByteSequence.capture(source, LIMIT).identify().sha256


def refuse(code, call, **kwargs):
    try:
        call(**kwargs)
    except SdkError as error:
        assert error.diagnostic.code == code, error.diagnostic
    else:
        raise AssertionError(f"Expected {code}")


def main():
    example = (ROOT / "examples/sdk/stacked-notes.ostf").read_bytes()
    score = json.loads(example)
    plans = score.pop("performancePlans")
    clip = score["tracks"][0]["clips"][0]
    midi = clip.pop("midiEvents")
    clip["start"] = 8
    score["timeline"]["duration"] = 16
    source = json.dumps(score, indent=2).encode().replace(b'"velocity": 64', b'"velocity": 6.40e1')
    mutable = bytearray(source)
    params = dict(track_id="lead", clip_id="stacked", selected_note_ids=SELECTED,
                  expected_sha256=identity(source), max_input_bytes=LIMIT, max_checks=100)

    def stage(changes=None, **options):
        return stage_core_note_edits(mutable, changes or {"first-a": (9, 13)}, **{**params, **options}).copy_bytes()

    moved = stage()
    assert moved == source.replace(b'"start": 0,\n              "duration": 4', b'"start": 1,\n              "duration": 4')
    resized = stage({"second-a": (10, 16)})
    assert resized == source.replace(b'"start": 2,\n              "duration": 4', b'"start": 2,\n              "duration": 6')
    assert stage({"first-a": (8, 12)}) == source
    assert b'"velocity": 6.40e1' in moved
    mixed = stage({"first-a": (9, 14), "second-a": None})
    assert json.loads(stage(dict.fromkeys(SELECTED)))["tracks"][0]["clips"][0]["notes"] == []
    with TemporaryDirectory() as temporary:
        output = Path(temporary, "candidate.ostf")
        output.write_bytes(mixed)
        note, = read_core_note_window(output.read_bytes(), 8, 16, LIMIT, 100, "lead", "stacked")
        assert (note.id, note.start_tick, note.end_tick, note.velocity) == ("first-a", 9, 14, 64)
        output.write_bytes(source)  # The host owns persistence and Undo.
        assert output.read_bytes() == source

    refuse("SDK.STALE_ARTIFACT", stage, expected_sha256=identity(moved))
    refuse("SDK.RESOURCE_LIMIT", stage, max_checks=1)
    refuse("SDK.INVALID_ARGUMENT", stage, selected_note_ids=("second-a",))
    refuse("SDK.INVALID_ARGUMENT", stage, selected_note_ids=("first-a", "first-a"))
    refuse("SDK.UNRESOLVED_RESOURCE", stage, selected_note_ids=("first-a", "missing"))
    for gate in ((7, 9), (9, 17), (12, 12), (True, 12)):
        refuse("SDK.INVALID_ARGUMENT", stage, changes={"first-a": gate})

    def with_dependencies(value):
        data = json.dumps(value).encode()
        refuse("SDK.UNSUPPORTED_FORMAT", lambda: stage_core_note_edits(
            data, {"first-a": None}, **{**params, "expected_sha256": identity(data)}))

    with_dependencies({**score, "performancePlans": plans})
    clip["midiEvents"] = midi
    with_dependencies(score)
    del clip["midiEvents"]
    with_dependencies({**score, "extensions": {"test.review": {"status": "current", "dependencies": {"scope": "score"}}}})
    vocal = (ROOT / "examples/sdk/lyric-window/chorus.ostf").read_bytes()
    vocal_track = json.loads(vocal)["tracks"][0]
    vocal_clip = next(row for row in vocal_track["clips"] if row["notes"])
    vocal_note = vocal_clip["notes"][0]["id"]
    refuse("SDK.UNSUPPORTED_FORMAT", lambda: stage_core_note_edits(
        vocal, {vocal_note: None}, track_id=vocal_track["id"], clip_id=vocal_clip["id"],
        selected_note_ids=(vocal_note,), expected_sha256=identity(vocal), max_input_bytes=LIMIT, max_checks=100))
    assert mutable == source
    print("PASS direct Note move, resize, batch deletion, byte preservation, save/Undo and 13 refusals")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    main()
