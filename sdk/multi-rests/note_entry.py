"""Optional note-entry host for the public OSTF Python SDK 1.1.27."""
import json

import ostf_sdk as sdk
from edit_rests import RestEdit, _checked, _grouped_ticks, _regroup_changes, stage_rests, stage_reveal
from multi_rests import inspect_rests, quarter, require


def _lines(doc):
    lines = [[sdk.CoreNotePlacement(a["id"], a["start"], a["start"] + a["duration"], a["pitch"])
              for a in t["clips"][0]["notes"]] for t in doc["tracks"]]
    return lines


def _rebuild(n, lines, opened, *, follow_staff=None):
    count = len(n["measures"])
    if len(n["staves"]) == 2:
        defaults = {v["id"]: v["defaultStaffId"] for v in n["voices"]}
        crossed = [e["id"][len("event:"):-2] for e in n["events"]
                   if e["kind"] == "note" and "grace" not in e and e["id"].endswith(":0")
                   and e["staffId"] != defaults[e["voiceId"]]]
        if follow_staff is not None:
            crossed.extend(follow_staff[key] for key in tuple(crossed) if key in follow_staff)
        retained = {note.id for line in lines for note in line}
        crossed = [key for key in crossed if key in retained]
        candidate = sdk.stage_piano_score(count, lines[0], lines[1], crossed, opened)
    else:
        candidate = sdk.stage_notation_melody(count, lines[0], opened, allow_chords=True,
                                              lower_voice=lines[1] if len(lines) == 2 else None)
    after = candidate.copy_bytes()
    sdk.read_notation_multi_measure_rests(after)
    require(inspect_rests(after, origin_tick=0)["saved"] ==
            inspect_rests(opened, origin_tick=0)["saved"], "GROUP_MISMATCH")

    return after


def stage_note_entry(source: bytes, report: dict, *, voice_id: str, note_id: str,
                     pitch: int, start_tick: int, end_tick_exclusive: int) -> RestEdit:
    """Open only the bars touched by one sounding note. No intermediate edits escape."""
    require(sdk.SDK_VERSION == "1.1.27", "UNSUPPORTED_SDK")
    doc, checked = _checked(source, report)
    require(checked["measures"][0]["startTick"] == 0, "UNSUPPORTED_ORIGIN")
    require(type(start_tick) is int and type(end_tick_exclusive) is int and
            0 <= start_tick < end_tick_exclusive <= checked["measures"][-1]["endTickExclusive"],
            "INVALID_TICKS")
    require(type(pitch) is int and 0 <= pitch <= 127, "INVALID_PITCH")
    require(isinstance(note_id, str) and note_id, "INVALID_NOTE_ID")
    sdk.read_notation_multi_measure_rests(source)  # Exact SDK re-entry before any reconstruction.
    touched = [m["measureId"] for m in checked["measures"]
               if m["startTick"] < end_tick_exclusive and m["endTickExclusive"] > start_tick]
    require(any(set(touched) <= set(g["measureIds"]) for g in checked["saved"]), "OUTSIDE_GROUP")
    n = doc["notation"]
    voices = [v["id"] for v in n["voices"]]
    require(voice_id in voices, "UNKNOWN_VOICE")
    track = voices.index(voice_id)
    lines = _lines(doc)
    require(all(a.id != note_id for line in lines for a in line), "DUPLICATE_NOTE_ID")
    lines[track].append(sdk.CoreNotePlacement(note_id, start_tick, end_tick_exclusive, pitch))
    opened = stage_reveal(source, checked, touched).after
    after = _rebuild(n, lines, opened)

    # Compare all non-target data, including other voices, surviving rests and visit ranges.
    before_doc, after_doc = json.loads(opened), json.loads(after)
    notes = after_doc["tracks"][track]["clips"][0]["notes"]
    expected = dict(id=note_id, start=start_tick, duration=end_tick_exclusive-start_tick, pitch=pitch)
    require(notes.count(expected) == 1, "PLAYBACK_MISMATCH")
    notes.remove(expected)
    written = after_doc["notation"]
    new_ids = {e["id"] for e in written["events"] if e["voiceId"] == voice_id
               and e["measureId"] in touched and e["kind"] == "note"}
    require(new_ids, "MISSING_WRITTEN_NOTE")
    written["spans"] = [s for s in written["spans"]
                        if not (s["kind"] == "tie" and s["start"].get("eventId") in new_ids
                                and s["end"].get("eventId") in new_ids)]
    for score in (before_doc, after_doc):
        notation = score["notation"]
        notation["events"] = [e for e in notation["events"]
                              if e["voiceId"] != voice_id or e["measureId"] not in touched]
    require(before_doc == after_doc, "UNRELATED_CHANGE")
    return RestEdit(source, after)


def stage_note_delete(source: bytes, report: dict, *, voice_id: str, note_id: str,
                      regroup: list[str] | None = None) -> RestEdit:
    """Delete one Core attack and its tied notation, optionally regrouping a written range."""
    return _delete_selection(source, report, voice_id, [note_id], regroup)


def stage_chord_delete(source: bytes, report: dict, *, voice_id: str, note_ids: list[str],
                       regroup: list[str] | None = None) -> RestEdit:
    """Delete two or more selected members of one chord in a single edit."""
    require(isinstance(note_ids, list) and 2 <= len(note_ids) <= 8, "INVALID_SELECTION")
    return _delete_selection(source, report, voice_id, note_ids, regroup)


def _selection_targets(line, note, note_ids):
    require(all(isinstance(key, str) and key for key in note_ids), "INVALID_NOTE_ID")
    selected = set(note_ids)
    require(len(selected) == len(note_ids), "DUPLICATE_SELECTION")
    targets = [a for a in line if a.id in selected]
    require(len(targets) == len(selected), "NOTE_NOT_IN_VOICE")
    start, end = note.start_tick, note.end_tick_exclusive
    require(all((a.start_tick, a.end_tick_exclusive) == (start, end) for a in targets),
            "DIFFERENT_CHORDS")
    return targets


def _delete_selection(source, report, voice_id, note_ids, regroup):
    checked, n, lines, track, note = _selected_note(source, report, voice_id, note_ids[0])
    targets = _selection_targets(lines[track], note, note_ids)
    selected = set(note_ids)
    start, end = note.start_tick, note.end_tick_exclusive
    touched = {m["measureId"] for m in checked["measures"]
               if m["startTick"] < end and m["endTickExclusive"] > start}
    lines[track] = [a for a in lines[track] if a.id not in selected]
    try:
        flat = _rebuild(n, lines, source)
    except sdk.SdkError as exc:
        raise ValueError("DEPENDENT_NOTATION") from exc

    # Only a sole survivor loses chord membership. Keep all other events and marks.
    original = _without_targets(source, track, voice_id, {a.id: a.pitch for a in targets},
                                set(), start, end, deleting=True)
    updated = json.loads(flat)
    old = original["notation"]
    remaining = [a for a in lines[track] if a.start_tick == start]
    if len(remaining) == 1:
        for e in old["events"]:
            if (e["voiceId"] == voice_id and e["kind"] == "note" and "grace" not in e
                    and e["id"].rsplit(":", 1)[0] == "event:" + remaining[0].id):
                e.pop("chordGroup", None)
    if not remaining:
        for score in (original, updated):
            events = score["notation"]["events"]
            score["notation"]["events"] = [e for e in events if not (
                e["kind"] == "rest" and e["voiceId"] == voice_id and e["measureId"] in touched)]
    require(original == updated, "UNRELATED_CHANGE")
    return _finish(source, flat, touched, regroup)


def _finish(source, flat, touched, regroup):
    if regroup is not None:
        review = inspect_rests(flat, origin_tick=0)
        remove, add = _regroup_changes(review, regroup)
        require(touched.issubset(regroup), "OUTSIDE_SELECTION")
        if remove or add:
            flat = stage_rests(flat, review, remove=remove, add=add).after
            sdk.read_notation_multi_measure_rests(flat)
    return RestEdit(source, flat)


def _without_targets(data, track, voice_id, pitches, touched, start, end, *, deleting=False):
    """Exclude selected attacks, their own ordinary ties and automatic rests only."""
    placements = [sdk.CoreNotePlacement(key, start, end, pitch) for key, pitch in pitches.items()]
    return _without_placements(data, track, voice_id, placements, touched, deleting=deleting)


def _without_placements(data, track, voice_id, placements, touched, *, deleting=False):
    doc = json.loads(data)
    notes = doc["tracks"][track]["clips"][0]["notes"]
    pitches = {a.id: a.pitch for a in placements}
    for a in placements:
        expected = dict(id=a.id, start=a.start_tick, duration=a.end_tick_exclusive-a.start_tick, pitch=a.pitch)
        require(notes.count(expected) == 1, "PLAYBACK_MISMATCH")
        notes.remove(expected)
    n = doc["notation"]
    owners = {"event:" + key: key for key in pitches}
    fragments = {}
    for event in n["events"]:
        if event["voiceId"] == voice_id and event["kind"] == "note" and "grace" not in event:
            owner = owners.get(event["id"].rsplit(":", 1)[0])
            if owner is not None:
                fragments[event["id"]] = owner
    require(set(fragments.values()) == set(pitches), "MISSING_WRITTEN_NOTE")
    n["events"] = [e for e in n["events"] if e["id"] not in fragments and not (
        e["kind"] == "rest" and e["voiceId"] == voice_id and e["measureId"] in touched
        and e["id"].startswith(("rest:", "lower-voice:rest:")))]
    n["spans"] = [s for s in n["spans"] if not (
        s["kind"] == "tie" and (deleting or not s["id"].startswith(("split:", "splitd:")))
        and s["start"].get("eventId") in fragments
        and fragments[s["start"]["eventId"]] == fragments.get(s["end"].get("eventId")))]
    return doc


def stage_note_change(source: bytes, report: dict, *, voice_id: str, note_id: str,
                      pitch: int | None = None, end_tick_exclusive: int | None = None,
                      regroup: list[str] | None = None) -> RestEdit:
    """Repitch or resize one attack in place, including the required display changes."""
    return _change(source, report, voice_id, note_id, pitch, end_tick_exclusive, regroup, False, 0)


def stage_chord_change(source: bytes, report: dict, *, voice_id: str, note_id: str,
                       semitones: int = 0, end_tick_exclusive: int | None = None,
                       regroup: list[str] | None = None) -> RestEdit:
    """Transpose or resize all notes sharing the selected member's voice and onset."""
    return _change(source, report, voice_id, note_id, None, end_tick_exclusive, regroup, True, semitones)


def _selected_voice(source, report, voice_id):
    require(sdk.SDK_VERSION == "1.1.27", "UNSUPPORTED_SDK")
    doc, checked = _checked(source, report)
    rows = checked["measures"]
    require(rows[0]["startTick"] == 0, "UNSUPPORTED_ORIGIN")
    sdk.read_notation_multi_measure_rests(source)
    n = doc["notation"]
    voices = [v["id"] for v in n["voices"]]
    require(voice_id in voices, "UNKNOWN_VOICE")
    return checked, n, _lines(doc), voices.index(voice_id)


def _selected_note(source, report, voice_id, note_id):
    checked, n, lines, track = _selected_voice(source, report, voice_id)
    require(isinstance(note_id, str) and note_id, "INVALID_NOTE_ID")
    line = lines[track]
    note = next((a for a in line if a.id == note_id), None)
    require(note is not None, "NOTE_NOT_IN_VOICE")
    return checked, n, lines, track, note


def stage_chord_add(source: bytes, report: dict, *, voice_id: str, note_id: str,
                    new_note_id: str, pitch: int) -> RestEdit:
    """Add a distinct pitch at the selected attack, inheriting its complete tied duration."""
    _, n, lines, track, anchor = _selected_note(source, report, voice_id, note_id)
    require(isinstance(new_note_id, str) and new_note_id, "INVALID_NOTE_ID")
    require(type(pitch) is int and 0 <= pitch <= 127, "INVALID_PITCH")
    require(all(a.id != new_note_id for line in lines for a in line), "DUPLICATE_NOTE_ID")
    start, end = anchor.start_tick, anchor.end_tick_exclusive
    members = [a for a in lines[track] if a.start_tick == start]
    require(all(a.pitch != pitch for a in members), "DUPLICATE_PITCH")
    require(len(members) < 8, "CHORD_FULL")
    lines[track].append(sdk.CoreNotePlacement(new_note_id, start, end, pitch))
    after = _rebuild(n, lines, source, follow_staff={note_id: new_note_id})

    # Only the new note and its ties may appear. A newly formed chord also
    # adds a chordGroup to each written fragment of the original single note.
    projected = _without_targets(after, track, voice_id, {new_note_id: pitch}, set(), start, end)
    if len(members) == 1:
        for event in projected["notation"]["events"]:
            if (event["voiceId"] == voice_id and event["kind"] == "note" and "grace" not in event
                    and event["id"].rsplit(":", 1)[0] == "event:" + note_id):
                require(event.pop("chordGroup", None), "MISSING_CHORD_GROUP")
    require(projected == json.loads(source), "UNRELATED_CHANGE")
    return RestEdit(source, after)


def stage_chord_transpose(source: bytes, report: dict, *, voice_id: str, note_ids: list[str],
                          semitones: int) -> RestEdit:
    """Shift selected pitches simultaneously, keeping the chord's timing and other members."""
    require(isinstance(note_ids, list) and 2 <= len(note_ids) <= 8, "INVALID_SELECTION")
    return _change(source, report, voice_id, note_ids[0], None, None, None, True, semitones,
                   selection=note_ids)


def stage_chord_revoice(source: bytes, report: dict, *, voice_id: str,
                        pitches: dict[str, int]) -> RestEdit:
    """Assign absolute MIDI pitches to two or more members of one chord simultaneously."""
    require(isinstance(pitches, dict) and 2 <= len(pitches) <= 8, "INVALID_SELECTION")
    keys = list(pitches)
    return _change(source, report, voice_id, keys[0], None, None, None, True, 0,
                   selection=keys, pitches=pitches)


def _change(source, report, voice_id, note_id, pitch, end_tick_exclusive, regroup, chord, semitones,
            *, selection=None, pitches=None):
    selected = _selected_note(source, report, voice_id, note_id)
    checked, _, lines, track, note = selected
    rows = checked["measures"]
    line = lines[track]
    start, old_end = note.start_tick, note.end_tick_exclusive
    end = old_end if end_tick_exclusive is None else end_tick_exclusive
    if chord:
        require(type(semitones) is int, "INVALID_SEMITONES")
        members = (_selection_targets(line, note, selection) if selection is not None
                   else [a for a in line if a.start_tick == start])
        prior = {a.id: a.pitch for a in members}
        require(len(prior) >= 2, "NOT_A_CHORD")
        updated = (dict(pitches) if pitches is not None else
                   {key: value + semitones for key, value in prior.items()})
    else:
        prior = {note_id: note.pitch}
        updated = {note_id: note.pitch if pitch is None else pitch}
    require(all(type(p) is int and 0 <= p <= 127 for p in updated.values()), "INVALID_PITCH")
    require(len(set(updated.values())) == len(updated), "DUPLICATE_PITCH")
    require(type(end) is int and start < end <= rows[-1]["endTickExclusive"], "INVALID_TICKS")
    require(prior != updated or old_end != end, "UNCHANGED_NOTE")
    for other in line:
        if other.id in prior:
            continue
        if other.start_tick == start:
            require(end == old_end, "CHORD_DURATION")
            require(other.pitch not in updated.values(), "DUPLICATE_PITCH")
        else:
            require(other.end_tick_exclusive <= start or end <= other.start_tick, "NOTE_OVERLAP")
    for m in rows:
        if old_end <= m["startTick"] < end:
            require(not {"REPEAT", "VISIT_EDGE", "NAVIGATION"}.intersection(m["cutBefore"]),
                    "PLAYBACK_BOUNDARY")
    return _rewrite_attack(source, selected, prior, updated, start, end, regroup,
                           check_spans=selection is not None)


def stage_note_move(source: bytes, report: dict, *, voice_id: str, note_id: str, start_tick: int,
                    regroup: list[str] | None = None) -> RestEdit:
    """Move one onset and all its chord members to an absolute written Source Tick."""
    selected = _selected_note(source, report, voice_id, note_id)
    members, end = _destination(selected, start_tick)
    return _rewrite_attack(source, selected, members, members, start_tick, end, regroup)


def stage_note_copy(source: bytes, report: dict, *, voice_id: str, note_id: str,
                    start_tick: int, new_ids: dict[str, str]) -> RestEdit:
    """Duplicate one onset with fresh Core IDs. Keep marks on their original anchors."""
    selected = _selected_note(source, report, voice_id, note_id)
    _, _, _, _, note = selected
    return _place_range(source, selected[:4], note.start_tick, note.end_tick_exclusive, start_tick, new_ids)


def stage_phrase_copy(source: bytes, report: dict, *, voice_id: str, source_start_tick: int,
                      source_end_tick_exclusive: int, start_tick: int, new_ids: dict[str, str]) -> RestEdit:
    """Copy complete attacks and their relative offsets into a silent span in one voice."""
    selected = _selected_voice(source, report, voice_id)
    return _place_range(source, selected, source_start_tick, source_end_tick_exclusive, start_tick, new_ids)


def stage_phrase_move(source: bytes, report: dict, *, voice_id: str, source_start_tick: int,
                      source_end_tick_exclusive: int, start_tick: int,
                      regroup: list[str] | None = None) -> RestEdit:
    """Shift complete attacks together, preserving IDs and relative offsets in one voice."""
    selected = _selected_voice(source, report, voice_id)
    return _place_range(source, selected, source_start_tick, source_end_tick_exclusive, start_tick,
                        None, moving=True, regroup=regroup)


def _complete_attacks(line, left, right):
    members = {a.id: a for a in line if a.start_tick < right and a.end_tick_exclusive > left}
    require(members, "EMPTY_SELECTION")
    require(all(left <= a.start_tick and a.end_tick_exclusive <= right for a in members.values()),
            "PARTIAL_NOTE")
    return members


def _check_playback_edges(rows, left, right):
    for row in rows:
        if left < row["startTick"] < right:
            require(not {"REPEAT", "VISIT_EDGE", "NAVIGATION"}.intersection(row["cutBefore"]),
                    "PLAYBACK_BOUNDARY")


def _phrase_selection(source, report, voice_id, source_start_tick, source_end_tick_exclusive):
    checked, n, lines, track = _selected_voice(source, report, voice_id)
    rows = checked["measures"]
    left, right = source_start_tick, source_end_tick_exclusive
    require(type(left) is int and type(right) is int
            and 0 <= left < right <= rows[-1]["endTickExclusive"], "INVALID_TICKS")
    members = _complete_attacks(lines[track], left, right)
    _check_playback_edges(rows, left, right)
    return checked, n, lines, track, members


def inspect_playhead(source: bytes, report: dict, *, voice_id: str, plan_id: str,
                     performance_tick: int, max_checks: int) -> list[dict]:
    """Locate sounding written fragments at one performance tick, without editing the score."""
    require(type(performance_tick) is int and 0 <= performance_tick < 2**53 - 1,
            "INVALID_PERFORMANCE_TICKS")
    checked, notation, lines, track = _selected_voice(source, report, voice_id)
    doc_track = json.loads(source)["tracks"][track]
    visits = sdk.read_core_visit_note_window(source, plan_id, performance_tick, performance_tick + 1,
                                             len(source), max_checks)
    attacks = {a.id: a for a in lines[track]}
    bars = {m["measureId"]: m for m in checked["measures"]}
    fragments = {}
    for event in notation["events"]:
        if event["voiceId"] == voice_id and event["kind"] == "note" and "grace" not in event:
            fragments.setdefault(event["id"].rsplit(":", 1)[0], []).append(event)
    result = []
    for hit in visits:
        note = hit.note
        if (note.track_id, note.clip_id) != (doc_track["id"], doc_track["clips"][0]["id"]):
            continue
        attack = attacks.get(note.id)
        require(attack is not None and (note.start_tick, note.end_tick, note.pitch) ==
                (attack.start_tick, attack.end_tick_exclusive, attack.pitch), "PLAYBACK_MISMATCH")
        tick = note.start_tick + performance_tick - hit.performance_start_tick
        matches = []
        for event in fragments.get("event:" + note.id, []):
            bar = bars[event["measureId"]]
            start = bar["startTick"] + quarter(event["offsetQuarter"]) * checked["ppq"]
            end = start + quarter(event["durationQuarter"]) * checked["ppq"]
            if start <= tick < end:
                matches.append(event)
        require(len(matches) == 1, "AMBIGUOUS_WRITTEN_NOTE" if matches else "MISSING_WRITTEN_NOTE")
        event = matches[0]
        result.append(dict(visitId=hit.visit_id, performanceTick=performance_tick, sourceTick=tick,
                           voiceId=voice_id, staffId=event["staffId"], measureId=event["measureId"],
                           noteId=note.id, eventId=event["id"], pitch=note.pitch))
    return result


def inspect_phrase_visits(source: bytes, report: dict, *, voice_id: str, source_start_tick: int,
                          source_end_tick_exclusive: int, plan_id: str, performance_start_tick: int,
                          performance_end_tick_exclusive: int, max_checks: int) -> list[sdk.CoreVisitNote]:
    """Read the selected voice's complete attacks overlapping a performance window."""
    _, _, _, track, members = _phrase_selection(
        source, report, voice_id, source_start_tick, source_end_tick_exclusive)
    require(type(performance_start_tick) is int and type(performance_end_tick_exclusive) is int
            and 0 <= performance_start_tick < performance_end_tick_exclusive, "INVALID_PERFORMANCE_TICKS")
    doc_track = json.loads(source)["tracks"][track]
    track_id, clip_id = doc_track["id"], doc_track["clips"][0]["id"]
    visits = sdk.read_core_visit_note_window(source, plan_id, performance_start_tick,
                                             performance_end_tick_exclusive, len(source), max_checks)
    result = []
    for visit in visits:
        note = visit.note
        if (note.track_id, note.clip_id) != (track_id, clip_id) or note.id not in members:
            continue
        attack = members[note.id]
        require((note.start_tick, note.end_tick, note.pitch) ==
                (attack.start_tick, attack.end_tick_exclusive, attack.pitch), "PLAYBACK_MISMATCH")
        result.append(visit)
    return result


def stage_phrase_transpose(source: bytes, report: dict, *, voice_id: str, source_start_tick: int,
                           source_end_tick_exclusive: int, semitones: int) -> RestEdit:
    """Transpose complete attacks in one voice, retaining written timing and ties."""
    _, n, lines, track, members = _phrase_selection(
        source, report, voice_id, source_start_tick, source_end_tick_exclusive)
    require(type(semitones) is int, "INVALID_SEMITONES")
    require(semitones != 0, "UNCHANGED_NOTE")
    pitches = {key: a.pitch + semitones for key, a in members.items()}
    require(all(0 <= pitch <= 127 for pitch in pitches.values()), "INVALID_PITCH")
    lines[track] = [sdk.CoreNotePlacement(a.id, a.start_tick, a.end_tick_exclusive, pitches[a.id])
                    if a.id in members else a for a in lines[track]]
    after = _rebuild(n, lines, source)

    # Compare the whole score, including every tied fragment, except selected pitch values.
    def without_pitches(data, expected):
        doc = json.loads(data)
        notes = doc["tracks"][track]["clips"][0]["notes"]
        actual = {a["id"]: a.pop("pitch") for a in notes if a["id"] in expected}
        require(actual == expected, "PLAYBACK_MISMATCH")
        owners = {"event:" + key for key in expected}
        found = set()
        for event in doc["notation"]["events"]:
            if event["voiceId"] != voice_id or event["kind"] != "note" or "grace" in event:
                continue
            owner = event["id"].rsplit(":", 1)[0]
            if owner in owners:
                require("writtenPitch" in event, "MISSING_WRITTEN_NOTE")
                del event["writtenPitch"]
                found.add(owner)
        require(found == owners, "MISSING_WRITTEN_NOTE")
        return doc

    require(without_pitches(source, {k: a.pitch for k, a in members.items()}) ==
            without_pitches(after, pitches), "UNRELATED_CHANGE")
    return RestEdit(source, after)


def stage_phrase_delete(source: bytes, report: dict, *, voice_id: str, source_start_tick: int,
                        source_end_tick_exclusive: int, regroup: list[str] | None = None) -> RestEdit:
    """Erase whole attacks in a written range without closing the gap in time."""
    checked, n, lines, track, members = _phrase_selection(
        source, report, voice_id, source_start_tick, source_end_tick_exclusive)
    rows = checked["measures"]
    targets = list(members.values())
    touched = {m["measureId"] for m in rows if any(
        a.start_tick < m["endTickExclusive"] and a.end_tick_exclusive > m["startTick"] for a in targets)}
    lines[track] = [a for a in lines[track] if a.id not in members]
    try:
        flat = _rebuild(n, lines, source)
    except sdk.SdkError as exc:
        raise ValueError("DEPENDENT_NOTATION") from exc
    require(_without_placements(source, track, voice_id, targets, touched, deleting=True) ==
            _without_placements(flat, track, voice_id, [], touched), "UNRELATED_CHANGE")
    return _finish(source, flat, touched, regroup)


def stage_phrase_stretch(source: bytes, report: dict, *, voice_id: str, source_start_tick: int,
                         source_end_tick_exclusive: int, target_end_tick_exclusive: int,
                         regroup: list[str] | None = None) -> RestEdit:
    """Scale all attack boundaries about the selection start without rounding Source Ticks."""
    selected = _selected_voice(source, report, voice_id)
    require(type(target_end_tick_exclusive) is int, "INVALID_TICKS")
    return _place_range(source, selected, source_start_tick, source_end_tick_exclusive,
                        source_start_tick, None, moving=True, regroup=regroup,
                        target_end=target_end_tick_exclusive)


def stage_phrase_quantize(source: bytes, report: dict, *, voice_id: str, source_start_tick: int,
                          source_end_tick_exclusive: int, grid_ticks: int,
                          strength_percent: int = 100, swing_percent: int = 50) -> RestEdit:
    """Move complete onsets toward a zero-anchored straight or swing grid."""
    require(type(grid_ticks) is int and grid_ticks > 0, "INVALID_GRID")
    require(type(strength_percent) is int and 0 <= strength_percent <= 100, "INVALID_STRENGTH")
    require(type(swing_percent) is int and 50 <= swing_percent <= 75, "INVALID_SWING")
    pair_ticks = 2 * grid_ticks
    offbeat = (pair_ticks * swing_percent + 50) // 100
    require(offbeat < pair_ticks, "INVALID_SWING")
    checked, n, lines, track, members = _phrase_selection(
        source, report, voice_id, source_start_tick, source_end_tick_exclusive)
    prior, placed = [], []
    attacks = set()
    updated = []
    for note in lines[track]:
        start, end = note.start_tick, note.end_tick_exclusive
        position = start
        if note.id in members:
            pair_start = start - start % pair_ticks
            grid_points = (pair_start, pair_start + offbeat, pair_start + pair_ticks)
            target = min(grid_points, key=lambda tick: (abs(start - tick), -tick))
            blended = start * (100 - strength_percent) + target * strength_percent
            position = (blended + 50) // 100
            require(source_start_tick <= position and position + end - start <= source_end_tick_exclusive,
                    "OUTSIDE_SELECTION")
        destination = sdk.CoreNotePlacement(note.id, position, position + end - start, note.pitch)
        # Members of the same original chord share a tuple; different attacks may never merge.
        attacks.add((position, start, destination.end_tick_exclusive))
        updated.append(destination)
        if position != start:
            prior.append(note)
            placed.append(destination)
    require(bool(placed), "UNCHANGED_NOTE")
    previous_end = 0
    for start, _, end in sorted(attacks):
        require(previous_end <= start, "NOTE_OVERLAP")
        previous_end = end

    touched = {m["measureId"] for m in checked["measures"] if any(
        a.start_tick < m["endTickExclusive"] and a.end_tick_exclusive > m["startTick"]
        for a in prior + placed)}
    expose = [key for key in _grouped_ticks(checked, source_start_tick, source_end_tick_exclusive)
              if key in touched]
    opened = stage_reveal(source, checked, expose).after if expose else source
    lines[track] = updated
    after = _rebuild(n, lines, opened)
    require(_without_placements(opened, track, voice_id, prior, touched) ==
            _without_placements(after, track, voice_id, placed, touched), "UNRELATED_CHANGE")
    return RestEdit(source, after)


def _place_range(source, selected, left, right, start_tick, new_ids, *, moving=False, regroup=None,
                 target_end=None):
    checked, n, lines, track = selected
    voice_id = n["voices"][track]["id"]
    rows = checked["measures"]
    limit = rows[-1]["endTickExclusive"]
    require(all(type(t) is int for t in (left, right, start_tick))
            and 0 <= left < right <= limit, "INVALID_TICKS")
    end = start_tick + (right - left) if target_end is None else target_end
    require(type(end) is int and 0 <= start_tick < end <= limit, "INVALID_TICKS")
    members = _complete_attacks(lines[track], left, right)
    require(not moving or (start_tick, end) != (left, right), "UNCHANGED_NOTE")
    require(all(a.end_tick_exclusive <= start_tick or end <= a.start_tick
                for a in lines[track] if not moving or a.id not in members),
            "NOTE_OVERLAP")
    _check_playback_edges(rows, min(left, start_tick), max(right, end))
    if moving:
        prior = list(members.values())
        lines[track] = [a for a in lines[track] if a.id not in members]
    else:
        prior = []
        require(isinstance(new_ids, dict) and new_ids.keys() == members.keys(), "INCOMPLETE_ID_MAP")
        require(all(isinstance(key, str) and key for key in new_ids.values()), "INVALID_NOTE_ID")
        fresh = set(new_ids.values())
        require(len(fresh) == len(members) and not any(a.id in fresh for line in lines for a in line),
                "DUPLICATE_NOTE_ID")

    def mapped(tick):
        delta, remainder = divmod((tick - left) * (end - start_tick), right - left)
        require(not remainder, "FRACTIONAL_TICK")
        return start_tick + delta

    copies = [sdk.CoreNotePlacement(a.id if moving else new_ids[a.id], mapped(a.start_tick),
                                    mapped(a.end_tick_exclusive), a.pitch) for a in members.values()]
    touched = {m["measureId"] for m in rows if any(
        a.start_tick < m["endTickExclusive"] and a.end_tick_exclusive > m["startTick"] for a in prior + copies)}
    expose = [key for key in _grouped_ticks(checked, start_tick, end) if key in touched]
    opened = stage_reveal(source, checked, expose).after if expose else source
    lines[track].extend(copies)
    after = _rebuild(n, lines, opened, follow_staff=new_ids)
    require(_without_placements(opened, track, voice_id, prior, touched) ==
            _without_placements(after, track, voice_id, copies, touched), "UNRELATED_CHANGE")
    return _finish(source, after, touched, regroup)


def _destination(selected, start_tick):
    checked, _, lines, track, note = selected
    rows = checked["measures"]
    old_start, old_end = note.start_tick, note.end_tick_exclusive
    require(type(start_tick) is int and start_tick >= 0, "INVALID_TICKS")
    end = start_tick + (old_end - old_start)
    require(end <= rows[-1]["endTickExclusive"], "INVALID_TICKS")
    require(start_tick != old_start, "UNCHANGED_NOTE")
    members = {}
    for other in lines[track]:
        if other.start_tick == old_start:
            members[other.id] = other.pitch
        else:
            require(other.end_tick_exclusive <= start_tick or end <= other.start_tick, "NOTE_OVERLAP")
    # A jump over a repeat can change the number of visits even if both endpoints are rests.
    for row in rows:
        if min(old_start, start_tick) < row["startTick"] < max(old_end, end):
            require(not {"REPEAT", "VISIT_EDGE", "NAVIGATION"}.intersection(row["cutBefore"]),
                    "PLAYBACK_BOUNDARY")
    return members, end


def _rewrite_attack(source, selected, prior, updated, start, end, regroup, *, check_spans=False):
    checked, n, lines, track, note = selected
    voice_id = n["voices"][track]["id"]
    old_start, old_end = note.start_tick, note.end_tick_exclusive
    rows = checked["measures"]
    line = lines[track]
    touched = {m["measureId"] for m in rows
               if (m["startTick"] < old_end and m["endTickExclusive"] > old_start)
               or (m["startTick"] < end and m["endTickExclusive"] > start)}
    expose = _grouped_ticks(checked, start, end)
    opened = stage_reveal(source, checked, expose).after if expose else source
    for index, member in enumerate(line):
        if member.id in updated:
            line[index] = sdk.CoreNotePlacement(member.id, start, end, updated[member.id])
    after = _rebuild(n, lines, opened)
    if check_spans:
        # Crossing pitches can reorder ties. Compare complete spans by stable ID.
        def spans(notation):
            return sorted(notation["spans"], key=lambda span: span["id"])

        require(spans(n) == spans(json.loads(after)["notation"]), "UNRELATED_CHANGE")
    require(_without_targets(opened, track, voice_id, prior, touched, old_start, old_end) ==
            _without_targets(after, track, voice_id, updated, touched, start, end), "UNRELATED_CHANGE")
    return _finish(source, after, touched, regroup)
