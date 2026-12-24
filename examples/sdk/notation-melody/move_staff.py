"""Stage a display-staff, beam or rest edit in an exact SDK piano score. No in-place writes."""
import argparse
import hashlib
import json
import sys

from ostf_sdk.core import CoreNotePlacement, SdkError, stage_notation_beams, stage_notation_rests, stage_notation_splits, stage_piano_score

LIMIT = 1024 * 1024


class StaffEditError(ValueError):
    pass


def _review_piano(source, expected_sha256):
    if not isinstance(source, bytes) or len(source) > LIMIT:
        raise StaffEditError("INVALID_SOURCE")
    if hashlib.sha256(source).hexdigest() != expected_sha256:
        raise StaffEditError("STALE_SOURCE")
    try:
        doc = json.loads(source)
        notation = doc["notation"]
        if len(notation["staves"]) != 2 or len(doc["tracks"]) != 2:
            raise StaffEditError("NOT_PIANO")
        count = len(notation["measures"])
        hands = [[CoreNotePlacement(n["id"], n["start"], n["start"] + n["duration"], n["pitch"])
                  for n in track["clips"][0]["notes"]] for track in doc["tracks"]]
        home = {n.id: staff for staff, hand in zip(("staff", "bass"), hands) for n in hand}
        # Match the whole first segment ID. A playback ID may itself contain colons.
        staff_by_event = {e["id"]: e["staffId"] for e in notation["events"] if e["kind"] == "note"}
        crossed = {key for key, staff in home.items() if staff_by_event[f"event:{key}:0"] != staff}
        # The SDK checks the original against its exact reconstruction before replacement.
        if stage_piano_score(count, *hands, sorted(crossed), source).copy_bytes() != source:
            raise StaffEditError("UNSUPPORTED_SOURCE")
    except StaffEditError:
        raise
    except (SdkError, KeyError, IndexError, TypeError, ValueError, RecursionError, OverflowError):
        raise StaffEditError("UNSUPPORTED_SOURCE") from None
    return doc, hands, home, crossed


def _beam_map(source, notation):
    events = {e["id"]: e for e in notation["events"]}
    # Default groups delimit legal adjacent attacks. Even two isolated notes
    # have a cut between them if they belong to the same default group.
    automatic = json.loads(stage_notation_beams(source).copy_bytes())["notation"]
    membership = {key: span["id"] for span in notation["spans"]
                  if span["kind"] == "beam" and span["beamLevel"] == 1
                  for key in span["eventIds"]}
    cuts = set()
    boundaries = {}
    heads = set()
    for span in automatic["spans"]:
        if span["kind"] != "beam" or span["beamLevel"] != 1:
            continue
        previous = current = chord = None
        for key in span["eventIds"]:
            group = events[key].get("chordGroup")
            if group is None or group != chord:
                previous, current, chord = current, key, group
                if previous is not None and (current not in membership
                                             or membership[current] != membership.get(previous)):
                    cuts.add(current)
            if previous is None:
                heads.add(key)
            else:
                boundaries[key] = current
    return boundaries, cuts, heads


def _ticks(q):
    # Exact SDK piano output uses 480 PPQ, including 160/96-tick tuplet steps.
    value, remainder = divmod(480 * q["numerator"], q["denominator"])
    if remainder:
        raise StaffEditError("UNSUPPORTED_SOURCE")
    return value


def _rest_edit(source, expected_sha256, event_ids, *, split=False, source_tick=None):
    doc, _, _, _ = _review_piano(source, expected_sha256)
    return _stage_rests(doc, source, expected_sha256, event_ids, split=split, source_tick=source_tick)


def _stage_rests(doc, source, expected_sha256, event_ids, *, split=False, source_tick=None):
    notation = doc["notation"]
    events = notation["events"]
    if (not isinstance(event_ids, list) or not (1 if split else 2) <= len(event_ids) <= len(events)
            or not all(isinstance(key, str) for key in event_ids)
            or len(set(event_ids)) != len(event_ids)):
        raise StaffEditError("INVALID_SELECTION")
    keys = set(event_ids)
    indices = [i for i, e in enumerate(events) if e["id"] in keys]
    if len(indices) != len(keys):
        raise StaffEditError("UNKNOWN_EVENT")
    selected = [events[i] for i in indices]
    if any(e["kind"] != "rest" for e in selected):
        raise StaffEditError("NOT_REST")
    if any("timeModification" in e["value"] for e in selected):
        raise StaffEditError("TUPLET_REST")
    if len({e["voiceId"] for e in selected}) != 1:
        raise StaffEditError("DIFFERENT_VOICE")
    if len({e["measureId"] for e in selected}) != 1:
        raise StaffEditError("DIFFERENT_MEASURE")
    index = indices[0]
    if indices[-1] - index + 1 != len(indices):
        raise StaffEditError("NONADJACENT_RESTS")
    measures = notation["measures"]
    orders = {m["id"]: i for i, m in enumerate(measures)}

    def row(e):
        track = "melody" if e["voiceId"] == "voice" else "lower"
        return track, orders[e["measureId"]], _ticks(e["offsetQuarter"]), _ticks(e["durationQuarter"])

    track, order, offset, duration = row(selected[0])
    for e in selected[1:]:
        _, _, next_offset, length = row(e)
        if next_offset != offset + duration:
            raise StaffEditError("NONADJACENT_RESTS")
        duration += length
    start = sum(_ticks(m["durationQuarter"]) for m in measures[:order]) + offset
    end = start + duration
    # Carry forward explicit groups from both voices, including dotted grids.
    kept = [row(e) for e in events if e["id"] not in keys and e["kind"] == "rest"
            and e["id"].removeprefix("lower-voice:").startswith(("rest-group:", "rest-groupd:"))]
    if split:
        if type(source_tick) is not int or not start < source_tick < end:
            raise StaffEditError("NOT_INSIDE_REST")
        left = source_tick - start
        wanted = [(track, order, offset, left), (track, order, offset + left, end - source_tick)]
        options = [wanted]
        report = {"eventId": event_ids[0], "splitTick": source_tick}
    else:
        wanted = [(track, order, offset, duration)]
        # First try automatic spelling (including a full-measure rest).
        # An explicit value can preserve neighbors when automatic spacing cannot.
        options = [[], wanted]
        report = {"eventIds": [e["id"] for e in selected]}

    for replacement in options:
        try:
            candidate = stage_notation_rests(source, kept + replacement).copy_bytes()
        except SdkError as exc:
            if exc.diagnostic.code == "SDK.INVALID_ARGUMENT":
                continue
            raise
        result = json.loads(candidate)
        updated = result["notation"]["events"]
        added = updated[index:index + len(wanted)]
        if (len(added) != len(wanted)
                or any(e["kind"] != "rest" or e["staffId"] != selected[0]["staffId"] for e in added)
                or [row(e) for e in added] != wanted):
            if not replacement:
                continue
            raise StaffEditError("UNEXPECTED_REST_CHANGE")
        updated[index:index + len(wanted)] = selected
        if result != doc:
            if not replacement:
                continue
            raise StaffEditError("UNEXPECTED_REST_CHANGE")
        return candidate, dict(report, sourceSha256=expected_sha256,
                               candidateSha256=hashlib.sha256(candidate).hexdigest(),
                               startTick=start, endTickExclusive=end, added=added)
    raise StaffEditError("UNSUPPORTED_REST_SPLIT" if split else "UNSUPPORTED_REST_JOIN")


def _note_groups(notation, starts):
    """Index chords and linked principal segments by written measure."""
    home = {v["id"]: v["defaultStaffId"] for v in notation["voices"]}
    incoming, outgoing = {}, {}
    for span in notation["spans"]:
        if span["kind"] == "tie":
            left, right = span["start"]["eventId"], span["end"]["eventId"]
            incoming[right], outgoing[left] = left, right
    linked, chords = {}, {}
    for event in notation["events"]:
        if event["kind"] != "note" or "grace" in event:
            continue
        key, voice = event["id"], event["voiceId"]
        # The exact SDK writer appends a segment number to the complete note ID.
        note_id = key.removeprefix("event:").rsplit(":", 1)[0]
        if "chordGroup" in event:
            groups = chords.setdefault(event["measureId"], {})
            identity = (voice, event["chordGroup"])
            if identity not in groups:
                groups[identity] = {"chordGroup": event["chordGroup"], "voiceId": voice,
                                    "sourceTick": starts[event["measureId"]] + _ticks(event["offsetQuarter"]),
                                    "homeStaffId": home[voice], "mixedStaves": False,
                                    "members": []}
            group = groups[identity]
            members = group["members"]
            if members and members[0]["staffId"] != event["staffId"]:
                group["mixedStaves"] = True
            members.append({"eventId": key, "noteId": note_id, "staffId": event["staffId"]})
        if key not in incoming and key not in outgoing and event["staffId"] == home[voice]:
            continue
        linked.setdefault(event["measureId"], []).append({
            "eventId": key, "noteId": note_id,
            "voiceId": voice, "homeStaffId": home[voice], "staffId": event["staffId"],
            "tieFromEventId": incoming.get(key), "tieToEventId": outgoing.get(key)})
    return linked, chords


def _measure_rows(doc):
    notation = doc["notation"]
    initial = notation["staves"][0]["initialAttributes"]
    printed = initial["meter"]
    # Exact SDK piano scores have fixed staff clefs and part-wide written keys.
    clefs = {s["id"]: s["initialAttributes"]["clef"] for s in notation["staves"]}
    # The exact piano writer applies one integral interval to both staves.
    transpose = initial.get("transpose")
    interval = None
    fifth_shift = 0
    if transpose:
        chromatic = transpose["chromatic"]["numerator"]
        interval = {"diatonic": transpose["diatonic"], "chromaticSemitones": chromatic,
                    "octaveChange": transpose["octaveChange"]}
        # Octave displacement changes register only. Preserve enharmonic spelling.
        fifth_shift = 7 * chromatic - 12 * transpose["diatonic"]
    key = initial.get("key")
    key_at = 0
    keys = {c["measureId"]: c["attributes"]["key"]
            for c in notation.get("attributeChanges", []) if "key" in c["attributes"]}
    # The numerator alone cannot distinguish 3+2 from 2+3.
    changes = {c["measureId"]: c["attributes"]["meter"]
               for c in notation.get("attributeChanges", []) if "meter" in c["attributes"]}
    measures = []
    meters = {m["at"]: m for m in doc["timeline"]["meterChanges"]}
    cursor = 0
    meter = meters[0]
    for measure in notation["measures"]:
        start = cursor
        if measure["id"] in keys:
            key, key_at = keys[measure["id"]], start
        printed = changes.get(measure["id"], printed)
        meter = meters.get(start, meter)
        nominal = 4 * doc["ppq"] * meter["numerator"] // meter["denominator"]
        duration = _ticks(measure["durationQuarter"])
        cursor += duration
        pickup = measure.get("implicit", False)
        # Pickup length and the final barline do not determine closing length.
        closing = measure is notation["measures"][-1] and not pickup and duration < nominal
        measures.append({"measureId": measure["id"], "label": measure["label"],
                         "startTick": start, "endTickExclusive": cursor,
                         "keySignature": {"fifths": key["fifths"], "at": key_at} if key else None,
                         "writtenToSounding": dict(interval) if interval else None,
                         "soundingKeySignature": ({"fifths": key["fifths"] + fifth_shift, "at": key_at}
                                                  if key else None),
                         "clefsByStaff": {staff: dict(clef) for staff, clef in clefs.items()},
                         "meter": {"numerator": meter["numerator"], "denominator": meter["denominator"],
                                   "printedBeats": list(printed["groups"][0]["beats"]),
                                   "at": meter["at"]},
                         "nominalTicks": nominal, "pickup": pickup, "shortFinal": closing,
                         "rightBarline": measure.get("rightBarline", "regular")})
    linked, chords = _note_groups(notation, {m["measureId"]: m["startTick"] for m in measures})
    for row in measures:
        row["linkedNotes"] = linked.get(row["measureId"], [])
        row["chordGroups"] = list(chords.get(row["measureId"], {}).values())
    return measures


def _rest_anchor(source, event_id):
    if not isinstance(source, bytes) or len(source) > LIMIT:
        raise StaffEditError("INVALID_SOURCE")
    revision = hashlib.sha256(source).hexdigest()
    doc, _, _, _ = _review_piano(source, revision)
    notation = doc["notation"]
    events = notation["events"]
    index = next((i for i, e in enumerate(events) if e["id"] == event_id), None)
    if index is None:
        raise StaffEditError("UNKNOWN_EVENT")
    anchor = events[index]
    if anchor["kind"] != "rest":
        raise StaffEditError("NOT_REST")
    measure = next(m for m in _measure_rows(doc) if m["measureId"] == anchor["measureId"])
    report = {"sourceSha256": revision, "eventId": event_id, "ppq": doc["ppq"],
              "measure": measure,
              "measureId": anchor["measureId"], "voiceId": anchor["voiceId"],
              "candidates": [], "excluded": [], "reason": None}
    if "timeModification" in anchor["value"]:
        report["reason"] = "TUPLET_REST"
    return doc, index, report


def inspect_rest_splits(source: bytes, event_id: str) -> dict:
    """Check every internal sixteenth-grid cut using the actual rest writer."""
    doc, index, report = _rest_anchor(source, event_id)
    notation = doc["notation"]
    anchor = notation["events"][index]
    origin = report["measure"]["startTick"]
    offset = _ticks(anchor["offsetQuarter"])
    start = origin + offset
    end = start + _ticks(anchor["durationQuarter"])
    step = doc["ppq"] // 4
    report.update(startTick=start, endTickExclusive=end, gridTicks=step, staffId=anchor["staffId"])
    if report["reason"]:
        return report
    # Explicit rest offsets use the measure grid, including in a pickup.
    for tick in range(start + step - offset % step, end, step):
        try:
            _, preview = _stage_rests(doc, source, report["sourceSha256"], [event_id],
                                      split=True, source_tick=tick)
        except StaffEditError as exc:
            report["excluded"].append({"splitTick": tick, "reason": str(exc)})
        else:
            report["candidates"].append(preview)
    if not report["candidates"]:
        report["reason"] = "NO_SUPPORTED_SPLIT" if report["excluded"] else "NO_INTERIOR_GRID_POINT"
    return report


def inspect_rest_joins(source: bytes, event_id: str) -> dict:
    """List every contiguous join containing this written rest, without adopting one."""
    doc, index, report = _rest_anchor(source, event_id)
    if report["reason"]:
        return report
    revision = report["sourceSha256"]
    events = doc["notation"]["events"]
    anchor = events[index]

    def limit(step):
        i = index
        while 0 <= i + step < len(events):
            neighbor = events[i + step]
            if neighbor["voiceId"] != anchor["voiceId"]:
                return i, "VOICE_EDGE"
            if neighbor["measureId"] != anchor["measureId"]:
                return i, "MEASURE_EDGE"
            if neighbor["kind"] != "rest":
                return i, "NOTE"
            if "timeModification" in neighbor["value"]:
                return i, "TUPLET_REST"
            i += step
        return i, "VOICE_EDGE"

    first, report["before"] = limit(-1)
    last, report["after"] = limit(1)
    if first == last:
        report["reason"] = "NO_ADJACENT_REST"
        return report

    # Keep looking past invalid pairs: a longer selection may form a full bar.
    for size in range(2, last - first + 2):
        for start in range(max(first, index - size + 1), min(index, last - size + 1) + 1):
            ids = [e["id"] for e in events[start:start + size]]
            try:
                _, preview = _stage_rests(doc, source, revision, ids)
            except StaffEditError as exc:
                report["excluded"].append({"eventIds": ids, "reason": str(exc)})
            else:
                report["candidates"].append(preview)
    if not report["candidates"]:
        report["reason"] = "NO_SUPPORTED_JOIN"
    return report


def _split_rest(source, expected_sha256, event_id, source_tick):
    return _rest_edit(source, expected_sha256, [event_id], split=True, source_tick=source_tick)


def join_rests(source: bytes, expected_sha256: str, event_ids: list[str]) -> bytes:
    """Join adjacent written rests in one piano voice and measure."""
    return _rest_edit(source, expected_sha256, event_ids)[0]


def preview_rest_join(source: bytes, expected_sha256: str, event_ids: list[str]) -> dict:
    """Review the ordered selection, candidate rest and hashes without adopting it."""
    return _rest_edit(source, expected_sha256, event_ids)[1]


def split_rest(source: bytes, expected_sha256: str, event_id: str, source_tick: int) -> bytes:
    """Split one written rest at an absolute Source Tick in a reviewed piano score."""
    return _split_rest(source, expected_sha256, event_id, source_tick)[0]


def preview_rest_split(source: bytes, expected_sha256: str, event_id: str, source_tick: int) -> dict:
    """Return both written rests and hashes for review without adopting the score."""
    return _split_rest(source, expected_sha256, event_id, source_tick)[1]


def inspect_beams(source: bytes) -> dict:
    """Read available primary beam edits at written events in an exact SDK piano score."""
    if not isinstance(source, bytes) or len(source) > LIMIT:
        raise StaffEditError("INVALID_SOURCE")
    revision = hashlib.sha256(source).hexdigest()
    doc, _, _, _ = _review_piano(source, revision)
    notation = doc["notation"]
    boundaries, cuts, heads = _beam_map(source, notation)

    measures = _measure_rows(doc)
    starts = {m["measureId"]: m["startTick"] for m in measures}
    rows = []
    for event in notation["events"]:
        key = event["id"]
        boundary = boundaries.get(key)
        action = reason = None
        if boundary is not None:
            action = "join" if boundary in cuts else "split"
        elif event["kind"] == "rest":
            reason = "REST"
        elif "grace" in event:
            reason = "GRACE"
        elif key in heads:
            reason = "GROUP_START"
        else:
            reason = "OUTSIDE_BEAM_GROUP"
        rows.append({"eventId": key, "measureId": event["measureId"],
                     "voiceId": event["voiceId"], "staffId": event["staffId"],
                     "sourceTick": starts[event["measureId"]] + _ticks(event["offsetQuarter"]),
                     "boundaryEventId": boundary, "action": action, "reason": reason})
    manual = [{"noteId": note_id, "sourceTick": tick}
              for (note_id, tick), owned in _tie_boundaries(doc).items() if owned]
    return {"sourceSha256": revision, "ppq": doc["ppq"], "measures": measures, "events": rows,
            "manualSplits": manual}


def _tie_boundaries(doc):
    """Map (playback ID, absolute tick) to manual ownership in an exact SDK score."""
    notation = doc["notation"]
    starts = {}
    tick = 0
    for bar in notation["measures"]:
        starts[bar["id"]] = tick
        tick += _ticks(bar["durationQuarter"])
    events = {e["id"]: e for e in notation["events"]}
    boundaries = {}
    for span in notation["spans"]:
        if span["kind"] != "tie":
            continue
        event = events[span["end"]["eventId"]]
        note_id = event["id"].removeprefix("event:").rsplit(":", 1)[0]
        tick = starts[event["measureId"]] + _ticks(event["offsetQuarter"])
        boundaries[note_id, tick] = span["id"].startswith(("split:", "splitd:"))
    return boundaries


def _beam_position(event):
    return event["voiceId"], event["measureId"], _ticks(event["offsetQuarter"])


def _beam_breaks(source, doc):
    notation = doc["notation"]
    _, cuts, _ = _beam_map(source, notation)
    return {_beam_position(e) for e in notation["events"] if e["id"] in cuts}


def _restore_beams(candidate, after, breaks):
    # New segments can inherit old IDs. Reapply only the original breaks,
    # choosing one principal head per chord, regardless of its display staff.
    heads = {}
    for event in after["notation"]["events"]:
        if event["kind"] == "note" and "grace" not in event:
            heads.setdefault(_beam_position(event), event["id"])
    if not breaks <= heads.keys():
        raise StaffEditError("BEAM_BREAK_CONFLICT")
    try:
        return stage_notation_beams(candidate, [heads[k] for k in sorted(breaks)]).copy_bytes()
    except SdkError:
        raise StaffEditError("BEAM_BREAK_CONFLICT") from None


def _grace_targets(doc):
    # Compare the musical attachment, not the segment number or its new offset.
    events = doc["notation"]["events"]
    principals = {e["id"]: e for e in events if e["kind"] == "note" and "grace" not in e}
    result = {}
    for event in events:
        if "grace" not in event:
            continue
        grace = dict(event["grace"])
        anchor = principals[grace.pop("anchorEventId")]
        tick = _ticks(anchor["offsetQuarter"])
        if grace["placement"] == "after":
            tick += _ticks(anchor["durationQuarter"])
        owner = anchor["id"].removeprefix("event:").rsplit(":", 1)[0]
        result[event["id"]] = (owner, anchor["measureId"], tick, grace, event["voiceId"],
                               event["staffId"], event["value"], event["writtenPitch"], event.get("soundingPitch"))
    return result


def _edit_tie(source, expected_sha256, note_id, source_tick, action):
    doc, _, _, _ = _review_piano(source, expected_sha256)
    return _stage_tie(doc, source, expected_sha256, note_id, source_tick, action)


def _stage_tie(doc, source, expected_sha256, note_id, source_tick, action, breaks=None):
    if action not in ("split-note", "join-note") or type(source_tick) is not int or not isinstance(note_id, str):
        raise StaffEditError("INVALID_SELECTION")
    notes = {n["id"]: n for track in doc["tracks"] for n in track["clips"][0]["notes"]}
    if note_id not in notes:
        raise StaffEditError("UNKNOWN_NOTE")
    note = notes[note_id]
    if not note["start"] < source_tick < note["start"] + note["duration"]:
        raise StaffEditError("OUTSIDE_NOTE")
    boundaries = _tie_boundaries(doc)
    manual = {key for key, owned in boundaries.items() if owned}
    key = note_id, source_tick
    if action == "split-note":
        if key in manual:
            raise StaffEditError("ALREADY_SPLIT")
        if any(m["startTick"] == source_tick for m in _measure_rows(doc)):
            raise StaffEditError("BARLINE")
        manual.add(key)
    else:
        if key not in manual:
            raise StaffEditError("NO_MANUAL_SPLIT")
        manual.remove(key)
    rows = [(identity, tick - notes[identity]["start"]) for identity, tick in sorted(manual)]
    try:
        candidate = stage_notation_splits(source, rows).copy_bytes()
    except SdkError as error:
        if getattr(error, "pointer", None) == "/notation/spans":
            raise StaffEditError("BEAM_BREAK_CONFLICT") from None
        if error.pointer == "/notation/events":
            raise StaffEditError("COURTESY_ANCHOR_CONFLICT") from None
        raise StaffEditError("UNSUPPORTED_TIE_EDIT") from None
    if breaks is None:
        breaks = _beam_breaks(source, doc)
    candidate = _restore_beams(candidate, json.loads(candidate), breaks)
    after = json.loads(candidate)
    if _grace_targets(after) != _grace_targets(doc):
        raise StaffEditError("GRACE_ANCHOR_CONFLICT")
    result = _tie_boundaries(after)
    if ({k for k, owned in result.items() if owned} != manual or
            after["tracks"] != doc["tracks"] or after["timeline"] != doc["timeline"]):
        raise StaffEditError("UNSUPPORTED_TIE_EDIT")
    return candidate, {"action": action, "noteId": note_id, "sourceTick": source_tick,
                       "tieBefore": key in boundaries, "tieAfter": key in result,
                       "sourceSha256": expected_sha256, "candidateSha256": hashlib.sha256(candidate).hexdigest()}


def inspect_ties(source: bytes, event_id: str) -> dict:
    """Inspect one playback note within the selected written segment's measure."""
    if not isinstance(source, bytes) or len(source) > LIMIT:
        raise StaffEditError("INVALID_SOURCE")
    revision = hashlib.sha256(source).hexdigest()
    doc, _, _, _ = _review_piano(source, revision)
    events = doc["notation"]["events"]
    anchor = next((e for e in events if e["id"] == event_id), None)
    if anchor is None:
        raise StaffEditError("UNKNOWN_EVENT")
    if anchor["kind"] != "note" or "grace" in anchor:
        raise StaffEditError("NOT_PRINCIPAL_NOTE")
    identity = event_id.removeprefix("event:").rsplit(":", 1)[0]
    note = next(n for t in doc["tracks"] for n in t["clips"][0]["notes"] if n["id"] == identity)
    bar = next(m for m in _measure_rows(doc) if m["measureId"] == anchor["measureId"])
    start, end = note["start"], note["start"] + note["duration"]
    origin, stop = bar["startTick"], bar["endTickExclusive"]
    grid = doc["ppq"] // 4
    boundaries = _tie_boundaries(doc)
    # Tuplet segments can have boundaries between ordinary sixteenth positions.
    positions = set(range(origin, stop, grid))
    positions.update(t for n, t in boundaries if n == identity and origin <= t < stop)
    # The SDK writes a segment for every occupied tuplet subdivision.
    # Only flag interior points of this voice's tuplet segments.
    tuplet_interiors = set()
    for event in events:
        if (event["measureId"] == anchor["measureId"] and event["voiceId"] == anchor["voiceId"]
                and "grace" not in event and "timeModification" in event["value"]):
            left = origin + _ticks(event["offsetQuarter"])
            right = left + _ticks(event["durationQuarter"])
            tuplet_interiors.update(t for t in positions if left < t < right)
    members = {identity}
    for group in bar["chordGroups"]:
        if any(m["eventId"] == event_id for m in group["members"]):
            members = {m["noteId"] for m in group["members"]}
            break
    report = {"sourceSha256": revision, "eventId": event_id, "noteId": identity,
              "measureId": bar["measureId"], "measureStartTick": origin, "measureEndTickExclusive": stop,
              "startTick": start, "endTickExclusive": end, "ppq": doc["ppq"], "gridTicks": grid,
              "candidates": [], "excluded": [], "reason": None}
    breaks = _beam_breaks(source, doc)
    for tick in sorted(positions):
        if not start < tick < end:
            continue
        owners = sorted(n for n in members if boundaries.get((n, tick)))
        action = "join-note" if identity in owners else "split-note"
        context = {"manualNoteIds": owners, "tieBefore": (identity, tick) in boundaries}
        try:
            _, preview = _stage_tie(doc, source, revision, identity, tick, action, breaks)
        except StaffEditError as exc:
            if str(exc) not in ("BARLINE", "UNSUPPORTED_TIE_EDIT", "BEAM_BREAK_CONFLICT",
                                 "GRACE_ANCHOR_CONFLICT", "COURTESY_ANCHOR_CONFLICT"):
                raise
            reason = "OFF_TUPLET_GRID" if tick in tuplet_interiors else str(exc)
            report["excluded"].append(dict(context, sourceTick=tick, action=action, reason=reason))
        else:
            report["candidates"].append(dict(preview, **context))
    if not report["candidates"]:
        report["reason"] = "NO_SUPPORTED_EDIT" if report["excluded"] else "NO_INTERIOR_GRID_POINT"
    return report


def edit_tie(source: bytes, expected_sha256: str, note_id: str, source_tick: int, action: str) -> bytes:
    """Add or remove one manual split request without replacing other requests."""
    return _edit_tie(source, expected_sha256, note_id, source_tick, action)[0]


def preview_tie(source: bytes, expected_sha256: str, note_id: str, source_tick: int, action: str) -> dict:
    """Report whether a tie will remain after changing one member's request."""
    return _edit_tie(source, expected_sha256, note_id, source_tick, action)[1]


def edit_beam(source: bytes, expected_sha256: str, event_id: str, action: str) -> bytes:
    """Change one primary beam boundary before a written attack, preserving other cuts."""
    doc, _, _, _ = _review_piano(source, expected_sha256)
    notation = doc["notation"]
    if action not in ("split", "join") or not isinstance(event_id, str):
        raise StaffEditError("INVALID_SELECTION")
    events = {e["id"]: e for e in notation["events"]}
    if event_id not in events:
        raise StaffEditError("UNKNOWN_EVENT")
    boundaries, cuts, _ = _beam_map(source, notation)
    boundary = boundaries.get(event_id)
    if boundary is None:
        raise StaffEditError("NOT_BEAM_BOUNDARY")
    if action == "split":
        if boundary in cuts:
            raise StaffEditError("ALREADY_SPLIT")
        cuts.add(boundary)
    else:
        if boundary not in cuts:
            raise StaffEditError("ALREADY_JOINED")
        cuts.remove(boundary)
    return stage_notation_beams(source, sorted(cuts)).copy_bytes()


def preview_beam(source: bytes, expected_sha256: str, event_id: str, action: str) -> dict:
    """Report musical changes only. Span IDs can shift after an unrelated split."""
    candidate = edit_beam(source, expected_sha256, event_id, action)

    def beams(data):
        result = {}
        for span in json.loads(data)["notation"]["spans"]:
            if span["kind"] != "beam":
                continue
            ids = span["eventIds"]
            level = span["beamLevel"]
            hook = span.get("beamHook")
            result[level, tuple(ids), hook] = {
                "level": level, "eventIds": ids, "hook": hook,
            }
        return result

    before, after = beams(source), beams(candidate)
    return {
        "action": action, "eventId": event_id,
        "sourceSha256": expected_sha256,
        "candidateSha256": hashlib.sha256(candidate).hexdigest(),
        "removed": [row for key, row in before.items() if key not in after],
        "added": [row for key, row in after.items() if key not in before],
    }


def move_staff(source: bytes, expected_sha256: str, note_ids: list[str], target: str,
               *, event_ids: list[str] | None = None) -> bytes:
    """Move complete playback notes selected directly or through written events."""
    doc, hands, home, crossed = _review_piano(source, expected_sha256)
    notation = doc["notation"]
    count = len(notation["measures"])
    if event_ids is None:
        event_ids = []
    if (target not in ("upper", "lower", "home")
            or not isinstance(note_ids, list) or not isinstance(event_ids, list)
            or not 1 <= len(note_ids) + len(event_ids) <= 1024
            or any(not all(isinstance(i, str) for i in ids) or len(set(ids)) != len(ids)
                   for ids in (note_ids, event_ids))):
        raise StaffEditError("INVALID_SELECTION")
    if not set(note_ids) <= home.keys():
        raise StaffEditError("UNKNOWN_NOTE")
    selected = set(note_ids)
    if event_ids:
        # Resolve only in the exact, reviewed score. After-graces can point at
        # the final tied segment. Playback IDs may themselves contain colons.
        events = {e["id"]: e for e in notation["events"]}
        for event_id in event_ids:
            event = events.get(event_id)
            if event is None:
                raise StaffEditError("UNKNOWN_EVENT")
            if event["kind"] != "note":
                raise StaffEditError("NOT_NOTE")
            anchor = event["grace"]["anchorEventId"] if "grace" in event else event_id
            principal = anchor.removeprefix("event:").rsplit(":", 1)[0]
            if principal not in home or anchor not in events:
                raise StaffEditError("UNSUPPORTED_SOURCE")
            selected.add(principal)
    for key in selected:
        if target == "home" or home[key] == ("staff" if target == "upper" else "bass"):
            crossed.discard(key)
        else:
            crossed.add(key)
    return stage_piano_score(count, *hands, sorted(crossed), source).copy_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["inspect-ties", "split-note", "join-note", "upper", "lower", "home", "split", "join", "inspect", "split-rest", "join-rests", "inspect-rest-joins", "inspect-rest-splits"])
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--event-id", action="append", default=[],
                        help="Written note, grace or rest event ID. Repeat for a selection.")
    parser.add_argument("--sha256", help="Reviewed revision, required for edits and previews.")
    parser.add_argument("--preview", action="store_true",
                        help="Report beam, tie or rest changes as JSON without writing a score.")
    parser.add_argument("--at-tick", type=int, help="Absolute Source Tick for split-rest, split-note or join-note.")
    args = parser.parse_args()
    if args.target not in ("inspect", "inspect-ties", "inspect-rest-joins", "inspect-rest-splits") and not args.sha256:
        parser.error("--sha256 is required for edits and previews")
    try:
        source = sys.stdin.buffer.read(LIMIT + 1)
        if args.target in ("split-note", "join-note"):
            if len(args.ids) != 1 or args.event_id or args.at_tick is None:
                raise StaffEditError("INVALID_SELECTION")
            candidate, report = _edit_tie(source, args.sha256, args.ids[0], args.at_tick, args.target)
            if args.preview:
                print(json.dumps(report))
            else:
                sys.stdout.buffer.write(candidate)
            return 0
        if args.target in ("split-rest", "join-rests"):
            if args.ids:
                raise StaffEditError("INVALID_SELECTION")
            if args.target == "join-rests":
                if args.at_tick is not None:
                    raise StaffEditError("INVALID_SELECTION")
                candidate, report = _rest_edit(source, args.sha256, args.event_id)
            else:
                if len(args.event_id) != 1 or args.at_tick is None:
                    raise StaffEditError("INVALID_SELECTION")
                candidate, report = _split_rest(source, args.sha256, args.event_id[0], args.at_tick)
            if args.preview:
                print(json.dumps(report))
            else:
                sys.stdout.buffer.write(candidate)
            return 0
        if args.at_tick is not None:
            raise StaffEditError("INVALID_SELECTION")
        if args.target in ("inspect-ties", "inspect-rest-joins", "inspect-rest-splits"):
            if args.ids or len(args.event_id) != 1 or args.preview or args.sha256 is not None:
                raise StaffEditError("INVALID_SELECTION")
            inspect = {"inspect-ties": inspect_ties, "inspect-rest-splits": inspect_rest_splits,
                       "inspect-rest-joins": inspect_rest_joins}[args.target]
            print(json.dumps(inspect(source, args.event_id[0])))
            return 0
        if args.target == "inspect":
            if args.ids or args.event_id or args.preview or args.sha256 is not None:
                raise StaffEditError("INVALID_SELECTION")
            print(json.dumps(inspect_beams(source)))
            return 0
        if args.target in ("split", "join"):
            if args.ids or len(args.event_id) != 1:
                raise StaffEditError("INVALID_SELECTION")
            if args.preview:
                print(json.dumps(preview_beam(source, args.sha256, args.event_id[0], args.target)))
                return 0
            candidate = edit_beam(source, args.sha256, args.event_id[0], args.target)
        else:
            if args.preview:
                raise StaffEditError("INVALID_SELECTION")
            candidate = move_staff(source, args.sha256, args.ids, args.target, event_ids=args.event_id)
    except (StaffEditError, SdkError) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else str(error)
        print(json.dumps({"error": code}), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(candidate)
    return 0


if __name__ == "__main__":
    sys.exit(main())
