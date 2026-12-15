# SPDX-License-Identifier: MIT
"""Prepare a bounded CLAP fixture state from a linear OSTF note and Pitch Bend selection."""

from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from struct import pack

from ostf_sdk import (
    SdkError, read_core_midi_event_window, read_core_note_window, read_core_source_frame_positions,
    read_core_visit_note_window,
)

RATE = 48000
INPUT_LIMIT = 65536
CHECK_LIMIT = 5000
SOURCE_END = (1 << 53) - 1
FRAME_LIMIT = RATE * 120
EVENT_KINDS = {"note-on": 0, "note-off": 1, "tuning": 2}
EVENT_ORDER = {"note-off": 0, "note-on": 1, "tuning": 2}
MIN_CAPTURE_FRAMES = 10_000
MAX_CAPTURE_FRAMES = 96_000
RELEASE_FRAMES = 480


class ProjectionRefused(ValueError):
    def __init__(self, code, cause, *, target_id=None, source_tick=None):
        super().__init__(cause)
        self.diagnostic = {"code": code, "cause": cause, "targetId": target_id, "sourceTick": source_tick}


def encode(events):
    binary = b"OSTFTUN1" + pack("<I", len(events))
    return binary + b"".join(pack("<IHBBd", e["frame"], e["noteId"], EVENT_KINDS[e["kind"]],
                                  e["pitch"], e["value"]) for e in events)


def capture_frames(events):
    last = max((e["frame"] for e in events if e["kind"] == "note-off"), default=0)
    return max(MIN_CAPTURE_FRAMES, last + RELEASE_FRAMES + 1)


def prepare(core, track, clip, bend_range):
    if not 0 < bend_range <= 120:
        raise ProjectionRefused("REFERENCE.TUNING_BEND_RANGE", "Supply a positive receiver bend range up to 120 semitones.")
    notes = read_core_note_window(core, 0, SOURCE_END, INPUT_LIMIT, CHECK_LIMIT, track, clip)
    controls = read_core_midi_event_window(core, track, clip, 0, SOURCE_END, INPUT_LIMIT, CHECK_LIMIT)
    if not 1 <= len(notes) <= 8 or len(notes) * 2 + len(controls) > 128:
        raise ProjectionRefused("REFERENCE.TUNING_EVENT_LIMIT", "The fixture allows eight notes and 128 total events.")
    indices = {note.id: (index, note) for index, note in enumerate(notes, start=1)}
    if len(indices) != len(notes):
        raise ProjectionRefused("REFERENCE.TUNING_NOTE_ID", "The selected notes must have distinct IDs.")
    ticks = sorted({tick for note in notes for tick in (note.start_tick, note.end_tick)} |
                   {event.start_tick for event in controls})
    positions = read_core_source_frame_positions(core, ticks, RATE, INPUT_LIMIT, CHECK_LIMIT)
    frames = {tick: pos.sample_frame for tick, pos in zip(ticks, positions, strict=True)}
    events = []

    def append(note, kind, tick, value):
        events.append({"frame": frames[tick], "sourceTick": tick, "sourceNoteId": note.id,
                       "noteId": indices[note.id][0], "kind": kind, "pitch": note.pitch, "value": value})

    for note in notes:
        if (note.pitch is None or note.probability != 1 or note.velocity is None or not 0 < note.velocity <= 127
                or not 0 <= frames[note.start_tick] < frames[note.end_tick] < FRAME_LIMIT):
            raise ProjectionRefused("REFERENCE.TUNING_NOTE", "Expected an audible deterministic pitched gate within two minutes.",
                                    target_id=note.id, source_tick=note.start_tick)
        append(note, "note-on", note.start_tick, note.velocity / 127)
        append(note, "note-off", note.end_tick, 0)
    for control in controls:
        if control.type != "pitchBend" or control.target_note_id not in indices or control.channel not in (None, 1):
            raise ProjectionRefused("REFERENCE.TUNING_CONTROL_UNSUPPORTED",
                                    "Only explicitly targeted Pitch Bend on the fixture's MIDI channel can be transferred.",
                                    target_id=control.id, source_tick=control.start_tick)
        _, note = indices[control.target_note_id]
        if not (note.start_tick <= control.start_tick < note.end_tick and
                frames[note.start_tick] <= frames[control.start_tick] < frames[note.end_tick]):
            raise ProjectionRefused("REFERENCE.TUNING_OUTSIDE_GATE", "The control lies outside its held note.",
                                    target_id=control.id, source_tick=control.start_tick)
        offset = control.value14 - 8192
        semitones = bend_range * offset / (8192 if offset < 0 else 8191)
        if 440 * 2 ** ((note.pitch - 69 + semitones) / 12) >= RATE / 2:
            raise ProjectionRefused("REFERENCE.TUNING_ABOVE_NYQUIST", "The bent frequency reaches or exceeds Nyquist.",
                                    target_id=control.id, source_tick=control.start_tick)
        append(note, "tuning", control.start_tick, semitones / 240 + .5)

    events.sort(key=lambda event: (event["frame"], EVENT_ORDER[event["kind"]], event["sourceTick"]))
    binary = encode(events)
    return binary, {"status": "prepared", "scope": "selected-core-clip-linear-vst3-reference",
                    "scoreSha256": sha256(core).hexdigest(), "stateSha256": sha256(binary).hexdigest(),
                    "trackId": track, "clipId": clip, "sampleRateHz": RATE,
                    "bendRangeSemitones": bend_range, "events": events}


def prepare_visits(core, track, clip, bend_range, plan_id):
    _, linear = prepare(core, track, clip, bend_range)
    plans = [plan for plan in json.loads(core).get("performancePlans", []) if plan["id"] == plan_id]
    if len(plans) != 1:
        raise ProjectionRefused("REFERENCE.TUNING_PLAN", "Select one existing performance plan.", target_id=plan_id)
    plan = plans[0]
    visits = plan.get("visits", [])
    if (plan.get("mode") != "orderedFinite" or plan.get("defaultRealization") != "fixed"
            or not 1 <= len(visits) <= 8 or any(visit.get("parts") != [] or "sourceRange" not in visit
                                               for visit in visits)):
        raise ProjectionRefused("REFERENCE.TUNING_VISIT_SCOPE", "Use finite, fixed Visits with one source range each.",
                                target_id=plan_id)
    gates = read_core_visit_note_window(core, plan_id, 0, SOURCE_END, INPUT_LIMIT, CHECK_LIMIT)
    starts = {e["sourceNoteId"]: e["sourceTick"] for e in linear["events"] if e["kind"] == "note-on"}
    ends = {e["sourceNoteId"]: e["sourceTick"] for e in linear["events"] if e["kind"] == "note-off"}
    ticks = {e["sourceTick"] for e in linear["events"]}
    ranges = []
    for visit in sorted(visits, key=lambda row: row["ordinal"]):
        source = visit["sourceRange"]
        start, end = source["start"], source["start"] + source["duration"]
        ranges.append((visit["id"], start, end))
        ticks.update((start, end))
    positions = read_core_source_frame_positions(core, sorted(ticks), RATE, INPUT_LIMIT, CHECK_LIMIT)
    frame = {row.source_tick: Fraction(int(row.numerator), int(row.denominator)) for row in positions}
    events = []
    visit_frame, visit_tick, next_id = Fraction(), 0, 1
    for visit_id, start, end in ranges:
        selected = [gate for gate in gates if gate.visit_id == visit_id
                    and (gate.note.track_id, gate.note.clip_id) == (track, clip)]
        ids = {}
        for gate in selected:
            note_id = gate.note.id
            if (note_id not in starts or not start <= starts[note_id] < ends[note_id] <= end
                    or gate.performance_start_tick != visit_tick + starts[note_id] - start
                    or gate.performance_end_tick != visit_tick + ends[note_id] - start):
                raise ProjectionRefused("REFERENCE.TUNING_VISIT_GATE", "A Visit changes or truncates the selected gate.",
                                        target_id=note_id, source_tick=gate.note.start_tick)
            ids[note_id] = next_id
            next_id += 1
        for event in linear["events"]:
            note_id, tick = event["sourceNoteId"], event["sourceTick"]
            if note_id not in ids:
                continue
            events.append({**event, "visitId": visit_id, "noteId": ids[note_id],
                           "performanceTick": visit_tick + tick - start,
                           "frame": round(visit_frame + frame[tick] - frame[start])})
        visit_tick += end - start
        visit_frame += frame[end] - frame[start]
    if not events or next_id > 9 or len(events) > 128 or capture_frames(events) > MAX_CAPTURE_FRAMES:
        raise ProjectionRefused("REFERENCE.TUNING_EVENT_LIMIT", "The audition allows up to eight gates and two seconds.",
                                target_id=plan_id)
    events.sort(key=lambda e: (e["frame"], EVENT_ORDER[e["kind"]], e["performanceTick"]))
    # A fractional Visit offset can collapse formerly distinct positions after rounding.
    gates_by_id = {e["noteId"]: e["frame"] for e in events if e["kind"] == "note-off"}
    for e in events:
        if e["kind"] != "note-off" and e["frame"] >= gates_by_id[e["noteId"]]:
            raise ProjectionRefused("REFERENCE.TUNING_VISIT_FRAME", "The resolved event reaches the gate end.",
                                    target_id=e["sourceNoteId"], source_tick=e["sourceTick"])
    binary = encode(events)
    return binary, {**linear, "scope": "selected-core-clip-visit-tuning-reference", "planId": plan_id,
                    "stateSha256": sha256(binary).hexdigest(), "events": events}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("state", type=Path)
    parser.add_argument("--track", default="lead")
    parser.add_argument("--clip", default="stacked")
    parser.add_argument("--bend-range", required=True, type=float)
    parser.add_argument("--performance-plan", help="Resolve a bounded ordered finite plan instead of written playback")
    args = parser.parse_args()
    try:
        with args.score.open("rb") as stream:
            core = stream.read(INPUT_LIMIT + 1)
        binary, report = (prepare_visits(core, args.track, args.clip, args.bend_range, args.performance_plan)
                          if args.performance_plan else prepare(core, args.track, args.clip, args.bend_range))
        with args.state.open("xb") as stream:
            stream.write(binary)
    except ProjectionRefused as error:
        print(json.dumps({"status": "refused", "diagnostic": error.diagnostic}))
        return 1
    except SdkError as error:
        print(json.dumps({"status": "refused", "diagnostic": {"code": error.diagnostic.code, "cause": str(error)}}))
        return 1
    except OSError as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
