"""Revision-1 piano-roll Tools adapter for the score workspace host."""

from dataclasses import asdict
from hashlib import sha256
import json

from . import MAX_SAFE_INTEGER, SdkError
from ._json import parse_json
from .core import (
    CoreNotePlacement, read_core_midi_event_window, read_core_note_window,
    stage_core_midi_event_values, stage_core_note_edits, stage_core_note_placements,
)
from .tools import encode_draft_tool_proposal_request, parse_draft_tool_description


READ = "read-piano-roll"
PLACE = "place-notes"
EDIT = "edit-note-gates"
MIDI = "edit-midi-event-values"
TARGETS = {READ: "piano-roll-range", PLACE: "empty-note-clip",
           EDIT: "note-selection", MIDI: "midi-event-selection"}
EDITS = (PLACE, EDIT, MIDI)
HOST = {"revisions": [1], "operations": [
    {"operation": operation, "target": target,
     "requiredHostFeatures": [] if operation == READ else ["edit-transaction"]}
    for operation, target in TARGETS.items()
]}
_MAX_CHECKS = 100_000
_MIDI_TYPES = {"controlChange", "programChange", "pitchBend", "channelPressure", "polyPressure"}


def _require(condition, message):
    if not condition:
        raise SdkError("SDK.INVALID_ARGUMENT", message)


def _integer(value):
    _require(type(value) in (int, float) and 0 <= value <= MAX_SAFE_INTEGER and value == int(value),
             "Expected a nonnegative safe integer.")
    return int(value)


def _wire(row):
    # Dataclass fields use Python spelling. The Tools contract uses lower camel case.
    return {name.split("_")[0] + "".join(word.capitalize() for word in name.split("_")[1:]): value
            for name, value in asdict(row).items() if value is not None}


def request(args, source, kind, state, descriptor, limit):
    if kind != ".ostf":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Piano-roll Tools revision 1 requires standalone Core.")
    operation = args.operation
    _require(args.track and args.clip and args.ticks, "Select a Track, Clip and source-tick range.")
    start, end = map(_integer, args.ticks)
    _require(start < end, "The source-tick range must be nonempty.")
    selected = args.event if operation == MIDI else args.note
    _require((operation == MIDI or not args.event) and (operation != MIDI or not args.note),
             "Use --event for MIDI value edits and --note for note gate edits.")
    ids = args.new_id if operation == PLACE else selected
    _require(not (operation == PLACE and selected) and not (operation != PLACE and args.new_id)
             and (not ids if operation == READ else 1 <= len(ids) <= 64)
             and all(ids) and len(set(ids)) == len(ids), "Invalid or duplicate selection or reserved Note IDs.")
    selection = dict(trackId=args.track, clipId=args.clip, startTick=start, endTick=end, ids=ids)
    view = {}
    if operation != MIDI:
        notes = read_core_note_window(source, start, end, limit, _MAX_CHECKS, args.track, args.clip)
        if operation == EDIT:
            notes = [note for note in notes if note.id in selected]
            _require({note.id for note in notes if note.pitch is not None} == set(selected),
                     "The selection must contain only pitched Notes intersecting the range.")
        view["notes"] = [_wire(note) for note in notes]
    if operation in (READ, MIDI):
        events = read_core_midi_event_window(source, args.track, args.clip, start, end, limit, _MAX_CHECKS)
        if operation == MIDI:
            events = [event for event in events if event.id in selected]
            _require({event.id for event in events if event.type in _MIDI_TYPES} == set(selected),
                     "The selection must contain only editable saved MIDI events in the range.")
        view["midiEvents"] = [_wire(event) for event in events]
    payload = json.dumps(dict(base=state["base"], selection=selection, **view),
                         ensure_ascii=True, separators=(",", ":"), allow_nan=False).encode()
    wire = encode_draft_tool_proposal_request(HOST, parse_draft_tool_description(descriptor),
                                              TARGETS[operation], ["edit-transaction"], operation, payload)
    return wire, selection


def stage(operation, source, state, wire, selection, proposal, limit):
    response = parse_json(proposal, require_number_round_trip=True)
    _require(isinstance(response, dict) and response.keys() == {"requestSha256", "changes"},
             "Expected requestSha256 and changes in the Tool proposal.")
    if response["requestSha256"] != sha256(wire).hexdigest():
        raise SdkError("SDK.STALE_ARTIFACT", "The Tool proposal refers to a different request.")
    changes = response["changes"]
    _require(isinstance(changes, list) and 1 <= len(changes) <= 64, "Expected 1–64 changes.")
    ids = selection["ids"]
    start, end = selection["startTick"], selection["endTick"]
    fields = dict(track_id=selection["trackId"], clip_id=selection["clipId"],
                  expected_sha256=state["sha256"], max_input_bytes=limit, max_checks=_MAX_CHECKS)

    if operation == MIDI:
        edits = {}
        for row in changes:
            _require(isinstance(row, dict) and row.keys() == {"eventId", "before", "after"}
                     and isinstance(row["eventId"], str) and row["eventId"] in ids and row["eventId"] not in edits,
                     "Expected a distinct selected eventId, before and after.")
            edits[row["eventId"]] = (_integer(row["before"]), _integer(row["after"]))
        return stage_core_midi_event_values(source, edits, start_tick=start, end_tick=end,
                                            selected_event_ids=ids, **fields).copy_bytes()

    notes = []
    gates = {}
    for row in changes:
        _require(isinstance(row, dict) and isinstance(row.get("noteId"), str), "Expected a Note change.")
        note_id = row["noteId"]
        _require(note_id in ids and note_id not in gates, "Expected a distinct selected or reserved Note ID.")
        if operation == EDIT and row.keys() == {"noteId", "delete"} and row["delete"] is True:
            gates[note_id] = None
            continue
        expected = {"noteId", "startTick", "endTick"}
        if operation == PLACE:
            expected.add("pitch")
        _require(row.keys() == expected, "Unexpected fields in Note change.")
        first, last = _integer(row["startTick"]), _integer(row["endTick"])
        _require(start <= first < last <= end, "Note gate exceeds the authorized range.")
        gates[note_id] = (first, last)
        if operation == PLACE:
            notes.append(CoreNotePlacement(note_id, first, last, _integer(row["pitch"])))
    if operation == PLACE:
        return stage_core_note_placements(source, notes, **fields).copy_bytes()
    return stage_core_note_edits(source, gates, selected_note_ids=ids, **fields).copy_bytes()
