# SPDX-License-Identifier: MIT
"""Reference adapter for explicit group attacks in empty Core clips."""
from pathlib import Path
import sys
from types import SimpleNamespace

from ostf_sdk import ByteSequence
from ostf_sdk._json import _append_validated_array_members
from ostf_sdk._melody_generation import _chord_pitches, _validate_selection
from ostf_sdk._validation import _inspect_edition_core

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/grouped-meter"))
try:
    from grouped_meter import group_spans
finally:
    sys.path.pop(0)


def check_meter_map(score, stop):
    previous = None
    for m in score["timeline"]["meterChanges"]:
        at, n, d = m["at"], m["numerator"], m["denominator"]
        if (any(type(x) is not int for x in (at, n, d)) or not 1 <= n <= 64
                or d not in (1, 2, 4, 8, 16, 32, 64)
                or (at != 0 if previous is None else at <= previous or
                    (at < stop and (at - previous) % width))):
            raise ValueError("invalid meter map")
        width, remainder = divmod(score["ppq"] * 4 * n, d)
        if at < stop and (remainder or width <= 0):
            raise ValueError("fractional bar")
        previous = at
    if previous is None or stop > score["timeline"].get("duration", stop):
        raise ValueError("invalid timeline")


def free_window(track, target, at, until):
    """Reserve both edges for authored notes in other clips, including disabled notes."""
    left, right = at, until
    for clip in track["clips"]:
        if clip["id"] == target:
            continue
        for note in clip["notes"]:
            start = clip["start"] + note["start"]
            stop = start + note["duration"]
            if at <= start and stop <= until:
                raise ValueError("interior note in another clip")
            if start < at < stop:
                left = max(left, stop)
            if start < until < stop:
                right = min(right, start)
    if left >= right:
        raise ValueError("no room between sustained notes")
    return left, right


def grouped_part(source, score, req, role, until, spans, roots, provider, limit, *, indices=None, gates=None, reserve_edges=False, infill=False):
    if (_inspect_edition_core(ByteSequence.capture(source, limit)).version != "6.0.0"
            or any(k in score for k in ("clipChoices", "takeGroups", "generation", "extensions"))):
        raise ValueError("unsupported score dependencies")
    part = role.capitalize()
    at = req.start_tick
    left, right = at, until
    if infill and not reserve_edges:
        raise ValueError('infill requires timed pitched gates')
    if reserve_edges:
        track = next(t for t in score["tracks"] if t["id"] == req.track_id)
        left, right = free_window(track, req.clip_id, at, until)
        if any(g and not (left <= at+g[0] and at+g[0]+g[1] <= right) for g in gates):
            raise ValueError("gate overlaps sustained note")
    # The caller has checked protected gates. Validate all other clips and the
    # original byte stream as usual, then check IDs against the retained notes too.
    selection = score
    if infill:
        target = next(c for c in track["clips"] if c["id"] == req.clip_id)
        clips = [dict(c, notes=[]) if c is target else c for c in track["clips"]]
        selection = dict(score, tracks=[dict(t, clips=clips) if t is track else t for t in score["tracks"]])
    ti, ci, origin, ids, _ = _validate_selection(source, selection, req, left, right, limit, part, len(spans))
    if infill and any(n["id"] in ids for n in target["notes"]):
        raise ValueError("generated note ID already exists")
    if origin > at or origin + score["tracks"][ti]["clips"][ci]["duration"] < until:
        raise ValueError("target clip must span the bar")
    if role == "rhythm":
        track = score["tracks"][ti]
        slots = [req.kick_slot_id, req.snare_slot_id, req.hat_slot_id]
        kits = [k for k in score["drumKits"] if k["id"] == track["drumKitId"]]
        if len(kits) != 1 or len(set(slots)) != 3:
            raise ValueError("ambiguous kit or slots")
        members = kits[0]["soundSlotIds"]
        if (len(set(members)) != len(members) or not set(slots) <= set(members)
                or not set(members) <= {s["id"] for s in score["soundSlots"]}
                or any(n.get("soundSlotId") not in members for c in track["clips"] for n in c["notes"])):
            raise ValueError("invalid kit members")
    else:
        octave = req.root_pitch - roots[0]
        if len(roots) == 1:
            roots = roots * len(spans)
        triads = [_chord_pitches(score["harmony"], at+offset, at+offset+length,
                                 octave + roots[i], part)
                  for i, (offset, length) in enumerate(spans)]
        if indices is not None:
            choices = indices
        elif role == "melody":
            choices = provider(SimpleNamespace(beats_per_bar=len(spans), group_triads=triads)).pitch_indices
        else:
            choices = [0, 2, 0]
    notes = []
    for i, (offset, length) in enumerate(spans):
        if gates is not None:
            if gates[i] is None:
                continue
            offset, length = gates[i]
        note = dict(id=ids[i], start=at-origin+offset, duration=length)
        if role == "rhythm":
            note.update(soundSlotId=slots[i % 2 if indices is None else indices[i]], duration=length if gates is not None else max(1, score["ppq"] // 4))
        else:
            note.update(pitch=triads[i][choices[i]])
        note["velocity"] = req.velocity
        notes.append(note)
    if not notes:
        return source, None
    output = _append_validated_array_members(source, ("tracks", ti, "clips", ci, "notes"), notes, limit)
    _inspect_edition_core(output)
    return output.copy_bytes(), notes[-1].get("pitch")
