# SPDX-License-Identifier: MIT
"""Replay a piano-roll controller edit through the public Python SDK."""

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if len(sys.argv) > 1:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))

from ostf_sdk import ByteSequence, SdkError, describe_capabilities
from ostf_sdk.core import read_core_midi_event_window, read_core_note_window, stage_core_midi_event_values
from ostf_sdk.tools import encode_draft_tool_proposal_request, parse_draft_tool_proposal_request


ROOT = Path(__file__).resolve().parents[3]
FIXTURE = json.loads((ROOT / "sdk/fixtures/core-midi-event-window.json").read_bytes())
TRACK, CLIP = FIXTURE["trackId"], FIXTURE["clipId"]
MAX_BYTES, MAX_CHECKS = 100_000, 2000
OPERATION, TARGET = "edit-midi-event-values", "midi-event-selection"
CAPABILITIES = {"revisions": [1], "operations": [
    {"operation": OPERATION, "target": TARGET, "requiredHostFeatures": ["edit-transaction"]},
]}


def digest(source):
    return ByteSequence.capture(source, MAX_BYTES).identify().sha256


def points(source):
    return read_core_midi_event_window(source, TRACK, CLIP, 3700, 3841, MAX_BYTES, MAX_CHECKS)


def refused(code, edit, **kwargs):
    try:
        edit(**kwargs)
    except SdkError as error:
        assert error.diagnostic.code == code, error.diagnostic
    else:
        raise AssertionError(f"Expected {code}")


def reference_tool(request):
    """A fixture Tool that consumes the common proposal envelope."""
    parsed = parse_draft_tool_proposal_request(request)
    assert (parsed["revision"], parsed["operation"], parsed["target"]) == (1, OPERATION, TARGET)
    desired = {"bank": 2, "patch": 4, "bend": 16383, "hand": 60, "key": 61}
    values = parsed["input"]["values"]
    assert all(type(value) in (int, float) and 0 <= value <= 16383 and int(value) == value
               for value in values.values())
    return [{"eventId": key, "before": int(before), "after": desired[key]} for key, before in values.items()]


def main():
    profile = json.loads(describe_capabilities())
    claim, = (row for row in profile["claims"] if row["id"] == "core-midi-value-staging")
    assert claim["module"] == "midi" and claim["actions"] == ["edit"]
    assert any(claim["id"] in offer["claimIds"] for offer in profile["offers"])
    score = json.loads((ROOT / FIXTURE["source"]).read_bytes())
    track = next(row for row in score["tracks"] if row["id"] == TRACK)
    clip = next(row for row in track["clips"] if row["id"] == CLIP)
    clip["midiEvents"] = [
        {"id": "bank", "type": "controlChange", "controller": 0, "value": 1, "start": -120, "order": -3},
        {"id": "patch", "type": "programChange", "program": 3, "start": -120, "order": -2},
        {"id": "bend", "type": "pitchBend", "value14": 8192, "start": 0},
        {"id": "hand", "type": "channelPressure", "value": 20, "start": 0},
        {"id": "key", "type": "polyPressure", "pitch": 62, "value": 21, "start": 0,
         "targetNoteId": "lite.note.2.1"},
        {"id": "mode", "type": "channelMode", "controller": 123, "value": 0, "start": 0},
    ]
    original = json.dumps(score, ensure_ascii=False, indent=2).encode()
    source = bytearray(original)
    changes = {"bank": (1, 2), "patch": (3, 4), "bend": (8192, 16383), "hand": (20, 60), "key": (21, 61)}
    parameters = dict(track_id=TRACK, clip_id=CLIP, start_tick=3700, end_tick=3841,
                      selected_event_ids=tuple(changes), expected_sha256=digest(original),
                      max_input_bytes=MAX_BYTES, max_checks=MAX_CHECKS)

    def stage(**overrides):
        args = {**parameters, "changes": changes, **overrides}
        return stage_core_midi_event_values(source, **args).copy_bytes()

    values = {point.id: next(value for value in (point.value, point.program, point.value14) if value is not None)
              for point in points(original) if point.id in changes}
    request_input = json.dumps({"trackId": TRACK, "clipId": CLIP, "values": values}).encode()
    refused("SDK.INVALID_ARGUMENT", lambda: encode_draft_tool_proposal_request(
        CAPABILITIES, CAPABILITIES, TARGET, [], OPERATION, request_input))
    request = encode_draft_tool_proposal_request(
        CAPABILITIES, CAPABILITIES, TARGET, ["edit-transaction"], OPERATION, request_input)
    proposal = reference_tool(request)
    negotiated_changes = {row["eventId"]: (row["before"], row["after"]) for row in proposal}
    assert len(negotiated_changes) == len(proposal) and negotiated_changes == changes
    candidate = stage(changes=negotiated_changes)
    for row in clip["midiEvents"][:5]:
        field = {"programChange": "program", "pitchBend": "value14"}.get(row["type"], "value")
        row[field] = changes[row["id"]][1]
    assert candidate == json.dumps(score, ensure_ascii=False, indent=2).encode()
    assert source == original and stage(changes={"patch": (3, 3)}) == original
    refused("SDK.STALE_ARTIFACT", stage, expected_sha256=digest(candidate))
    refused("SDK.STALE_ARTIFACT", stage, changes={**changes, "key": (22, 61)})
    refused("SDK.INVALID_ARGUMENT", stage, changes={"patch": (3, True)})
    refused("SDK.INVALID_ARGUMENT", stage, changes={"bend": (8192, 16384)})
    refused("SDK.INVALID_ARGUMENT", stage, selected_event_ids=("bank", "bank"))
    refused("SDK.INVALID_ARGUMENT", stage, selected_event_ids=("patch",))
    refused("SDK.UNRESOLVED_RESOURCE", stage, end_tick=3840)
    refused("SDK.RESOURCE_LIMIT", stage, max_checks=1)
    refused("SDK.RESOURCE_LIMIT", stage, max_input_bytes=len(original) - 1)
    refused("SDK.RESOURCE_LIMIT", stage, max_input_bytes=len(original))
    refused("SDK.UNSUPPORTED_FORMAT", stage, selected_event_ids=("mode",), changes={"mode": (0, 1)})
    extended = json.loads(original)
    extended["extensions"] = {"review.example": {"status": "current", "dependencies": {"scope": "score"}}}
    extension_source = json.dumps(extended).encode()
    refused("SDK.UNSUPPORTED_FORMAT", lambda: stage_core_midi_event_values(
        extension_source, changes, **{**parameters, "expected_sha256": digest(extension_source)}))
    assert source == original
    before = read_core_note_window(original, 3700, 4800, MAX_BYTES, MAX_CHECKS, TRACK, CLIP)
    assert before
    with TemporaryDirectory() as work:
        path = Path(work, "preview.ostf")
        path.write_bytes(candidate)  # The reference host chooses when to commit.
        reread = path.read_bytes()
        assert [point.id for point in points(reread)] == [point.id for point in points(original)]
        assert read_core_note_window(reread, 3700, 4800, MAX_BYTES, MAX_CHECKS, TRACK, CLIP) == before
        path.write_bytes(original)  # Host-owned Undo.
        assert path.read_bytes() == original and points(path.read_bytes()) == points(original)
    print("Headless Core MIDI edit passed: negotiated proposal, five lanes, save/reopen, byte-exact Undo and 13 refusals")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    main()
