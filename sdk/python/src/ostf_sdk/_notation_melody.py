"""Bounded two-voice score authoring with exact re-entry."""

from collections.abc import Sequence
from itertools import groupby
from math import gcd
import json
import re

from . import ByteSequence, SdkError
from ._core_references import _inspect_notation
from ._json import parse_json
from ._note_staging import CoreNotePlacement

_LIMIT = 1024 * 1024
_BAR = 1920
_VALUES = ((1920, "whole"), (960, "half"), (480, "quarter"), (240, "eighth"), (120, "16th"))
# Duration in Source Ticks -> base value, dot count, onset alignment.
_DOTTED = {1680: ("half", 2, 480), 1440: ("half", 1, 480), 840: ("quarter", 2, 480),
           720: ("quarter", 1, 480), 360: ("eighth", 1, 240)}


def _rational(numerator, denominator=1):
    return {"numerator": numerator, "denominator": denominator}


def _quarters(ticks):
    divisor = gcd(ticks, 480)
    return _rational(ticks // divisor, 480 // divisor)


def _tuplet_grid(count, dual, tuplets):
    grids = {"melody": {}, "lower": {}}
    if tuplets is None:
        return grids
    if (type(count) is not int or not isinstance(tuplets, (list, tuple)) or len(tuplets) > 512):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected tuplet beats.")
    for row in tuplets:
        if not isinstance(row, (list, tuple)) or len(row) != 3:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected track, tick and division.")
        track, tick, actual = row
        if ((track != "melody" and not (dual and track == "lower")) or type(tick) is not int
                or not 0 <= tick < count * _BAR or tick % 480 or type(actual) is not int
                or actual not in (3, 5) or tick in grids[track]):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected one triplet or quintuplet per selected track beat.")
        grids[track][tick] = actual
    return grids


def _spelling(pitch):
    step = "CCDDEFFGGAAB"[pitch % 12]
    sharp = pitch % 12 in (1, 3, 6, 8, 10)
    return {"step": step, "alter": _rational(int(sharp)), "octave": pitch // 12 - 1}


def _write_voice(count, notes, allow_chords, ids, voice_id, dotted, beats, stem=None, cross=None):
    if (type(count) is not int or not 1 <= count <= 64 or not isinstance(notes, Sequence)
            or isinstance(notes, (str, bytes, bytearray)) or len(notes) > 512):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 bars and at most 512 notes.")
    duration = count * _BAR
    grid = 120 if dotted else 240
    starts = sorted(beats)
    index = 0
    member_ids = []

    def aligned(tick):
        actual = beats.get(tick - tick % 480)
        return tick % (480 // actual if actual else grid) == 0

    bass = cross is not None and voice_id == "lower-voice"
    prefix = "" if voice_id == "voice" else voice_id + ":"
    playback = []
    for n in notes:
        if (not isinstance(n, CoreNotePlacement) or not isinstance(n.id, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,95}", n.id) or n.id in ids
                or any(type(x) is not int for x in (n.pitch, n.start_tick, n.end_tick_exclusive))
                or not 0 <= n.pitch <= 127 or not 0 <= n.start_tick < n.end_tick_exclusive <= duration
                or not aligned(n.start_tick) or not aligned(n.end_tick_exclusive)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique IDs and pitched ranges on the selected grid inside the score.")
        ids.add(n.id)
        playback.append({"id": n.id, "start": n.start_tick,
                         "duration": n.end_tick_exclusive - n.start_tick, "pitch": n.pitch})
    playback.sort(key=lambda note: (note["start"], note["pitch"]))
    events, spans = [], []
    cursor = 0

    def fill(end, group=()):
        nonlocal cursor, index, member_ids
        segment = 0
        while cursor < end:
            beat = cursor - cursor % 480
            actual = beats.get(beat)
            boundary = starts[index] if index < len(starts) else duration
            remaining = min(end - cursor, _BAR - cursor % _BAR, boundary - cursor)
            match = _DOTTED.get(remaining) if dotted and group else None
            if actual:
                length, value, dots = 480 // actual, "eighth" if actual == 3 else "16th", 0
            elif match and cursor % match[2] == 0:
                length, value, dots = remaining, match[0], match[1]
            else:
                length, value = next((size, name) for size, name in _VALUES if cursor % size == 0 and size <= remaining)
                dots = 0
            for note in group or (None,):
                identity = f"event:{note['id']}:{segment}" if note else f"{prefix}rest:{cursor}"
                swap = note is not None and cross is not None and note["id"] in cross
                staff_id = "bass" if bass != swap else "staff"
                event = {"id": identity, "kind": "note" if note else "rest", "partId": "part", "staffId": staff_id,
                         "voiceId": voice_id, "measureId": f"bar:{cursor // _BAR}", "offsetQuarter": _quarters(cursor % _BAR),
                         "durationQuarter": _quarters(length), "value": {"type": value, "dots": dots}}
                if actual:
                    member_ids.append(identity)
                    event["value"]["timeModification"] = {"actual": actual, "normal": actual - 1}
                if len(group) > 1:
                    event["chordGroup"] = f"{prefix}chord:{cursor}"
                if note and stem and length < _BAR:
                    event["stem"] = stem
                if note:
                    event["writtenPitch"] = _spelling(note["pitch"])
                elif length == _BAR:
                    event["fullMeasureRest"] = True
                events.append(event)
                if note and segment:
                    previous = f"event:{note['id']}:{segment - 1}"
                    spans.append({"id": "tie:" + identity, "kind": "tie", "tieRole": "both",
                                  "start": {"eventId": previous, "edge": "end"},
                                  "end": {"eventId": identity, "edge": "start"}})
            segment += 1
            cursor += length
            if actual and cursor == beat + 480:
                track = "melody" if voice_id == "voice" else "lower"
                spans.append({"id": f"tuplet:{track}:{beat}", "kind": "tuplet",
                              "start": {"eventId": member_ids[0], "edge": "start"},
                              "end": {"eventId": member_ids[-1], "edge": "end"},
                              "eventIds": member_ids,
                              "tuplet": {"actual": actual, "normal": actual - 1, "actualType": value,
                                         "normalType": value, "bracket": True, "showNumber": "actual"}})
                member_ids = []
                index += 1

    for start, members in groupby(playback, key=lambda n: n["start"]):
        group = list(members)
        length = group[0]["duration"]
        if (start < cursor or len(group) > (8 if allow_chords else 1)
                or any(n["duration"] != length for n in group)
                or len({n["pitch"] for n in group}) != len(group)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonoverlapping groups of distinct pitches with equal releases.")
        fill(start)
        fill(start + length, group)
    fill(duration)
    return playback, events, spans



def _add_beams(events, spans, beams):
    # A dict replays saved primary membership. A set requests automatic grouping with cuts.
    groups = beams if isinstance(beams, dict) else None
    cuts = set() if groups is not None else set(beams)
    run = []

    def emit(group, level, hook=None):
        ids = [e["id"] for chord in group for e in chord]
        span = {"id": f"beam:{level}:{len(spans)}", "kind": "beam",
                "start": {"eventId": ids[0], "edge": "start"}, "end": {"eventId": ids[-1], "edge": "end"},
                "eventIds": ids, "beamLevel": level}
        if hook:
            span["beamHook"] = hook
        spans.append(span)

    def flush():
        if len(run) >= 2:
            emit(run, 1)
            i = 0
            while i < len(run):
                if run[i][0]["value"]["type"] != "16th":
                    i += 1
                    continue
                j = i + 1
                while j < len(run) and run[j][0]["value"]["type"] == "16th":
                    j += 1
                emit(run[i:j], 2, None if j > i + 1 else "backward" if i else "forward")
                i = j
        run.clear()

    last_beat = None
    i = 0
    while i < len(events):
        e = events[i]
        i += 1
        chord = [e]
        while e.get("chordGroup") and i < len(events) and events[i].get("chordGroup") == e["chordGroup"]:
            chord.append(events[i])
            i += 1
        if e["kind"] != "note" or e["value"]["type"] not in ("eighth", "16th"):
            flush()
            continue
        q = e["offsetQuarter"]
        beat = e["voiceId"], e["measureId"], q["numerator"] // q["denominator"]
        if beat != last_beat:
            flush()
        last_beat = beat
        if run:
            if groups is not None:
                group = groups.get(e["id"])
                if not group or group != groups.get(run[-1][0]["id"]):
                    flush()
            else:
                cut = next((n["id"] for n in chord if n["id"] in cuts), None)
                if cut:
                    cuts.remove(cut)
                    flush()
        run.append(chord)
    flush()
    if cuts:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a break inside a beam group.")


def _build(count, notes, allow_chords, lower_voice=None, cross=None, dotted=False, tuplets=None, plan=None, beams=None):
    piano = cross is not None
    dual = lower_voice is not None
    grids = _tuplet_grid(count, dual, tuplets)
    ids = {"melody", "clip", "lower", "lower-clip"} if dual else {"melody", "clip"}
    playback, events, spans = _write_voice(count, notes, allow_chords, ids, "voice", dotted, grids["melody"], "up" if dual and not piano else None, cross)
    duration = count * _BAR
    voices = [{"id": "voice", "partId": "part", "defaultStaffId": "staff"}]
    tracks = [{"id": "melody", "name": "Melody", "trackType": "melodic",
               "clips": [{"id": "clip", "start": 0, "duration": duration, "notes": playback}]}]
    if dual:
        lower, written, ties = _write_voice(count, lower_voice, allow_chords, ids, "lower-voice", dotted, grids["lower"], None if piano else "down", cross)
        voices.append({"id": "lower-voice", "partId": "part", "defaultStaffId": "bass" if piano else "staff"})
        tracks.append({"id": "lower", "name": "Lower", "trackType": "melodic",
                       "clips": [{"id": "lower-clip", "start": 0, "duration": duration, "notes": lower}]})
        events.extend(written)
        spans.extend(ties)
    if cross and not cross.issubset({n.id for n in (*notes, *lower_voice)}):
        raise SdkError("SDK.INVALID_ARGUMENT", "Unknown cross-staff note ID.")
    notation = {
        "profileVersion": "1.0.0", "id": "notation",
        "parts": [{"id": "part", "name": "Piano" if piano else "Melody", "order": 0}],
        "staves": [{"id": "staff", "partId": "part", "number": 1, "kind": "standard",
                    "initialAttributes": {"clef": {"sign": "G", "line": 2},
                                          "meter": {"kind": "measured", "groups": [{"beats": [4], "beatType": 4}]}}}],
        "voices": voices,
        "measures": [{"id": f"bar:{i}", "partId": "part", "order": i, "label": str(i + 1),
                      "durationQuarter": _rational(4)} for i in range(count)],
        "events": events, "spans": spans,
    }
    if piano:
        notation["staves"].append({
            "id": "bass", "partId": "part", "number": 2, "kind": "standard",
            "initialAttributes": {"clef": {"sign": "F", "line": 4},
                                  "meter": {"kind": "measured", "groups": [{"beats": [4], "beatType": 4}]}}})
    score = {
        "format": "OSTF", "version": "6.0.0", "ppq": 480, "song": {"title": "Melody"},
        "timeline": {"sections": [], "tempoChanges": [{"at": 0, "bpm": 120}],
                     "meterChanges": [{"at": 0, "numerator": 4, "denominator": 4}], "duration": duration, "barOrigin": 0},
        "harmony": {"chords": [], "scales": []},
        "tracks": tracks,
        "soundSlots": [], "lyrics": {"documents": [], "phrases": [], "units": [], "alignments": []},
        "resources": [], "notation": notation,
    }
    if plan is not None:
        _apply_spelling(notation, count, [*notes, *(lower_voice or ())], plan)
    if beams is not None:
        _add_beams(events, spans, beams)
    data = json.dumps(score, separators=(",", ":")).encode()
    _inspect_notation(parse_json(data))
    return data



_LETTERS = "CDEFGAB"
_NATURAL = (0, 2, 4, 5, 7, 9, 11)


def _fifth_shift(interval):
    if interval is None:
        return 0
    d, c, o = interval
    if (any(type(v) is not int for v in interval) or abs(d) > 6 or abs(c) > 11 or abs(o) > 2
            or abs(7 * c - 12 * d) > 7):
        raise SdkError("SDK.INVALID_ARGUMENT", "Unsupported written-to-sounding interval.")
    return 7 * c - 12 * d


def _sounding(written, midi, interval):
    steps, _, octaves = interval
    carry, index = divmod(_LETTERS.index(written["step"]) + steps, 7)
    octave = written["octave"] + carry + octaves
    alter = midi - (octave + 1) * 12 - _NATURAL[index]
    if abs(alter) > 2:
        raise SdkError("SDK.INVALID_ARGUMENT", "Unsupported sounding spelling.")
    return {"step": _LETTERS[index], "alter": _rational(alter), "octave": octave}


def _read_spelling(notation):
    key = notation["staves"][0]["initialAttributes"].get("key")
    t = notation["staves"][0]["initialAttributes"].get("transpose")
    if key is None and t is None:
        return None
    interval = (int(t["diatonic"]), int(t["chromatic"]["numerator"]), int(t["octaveChange"])) if t else None
    keys = [(0, int(key["fifths"]))] if key else []
    for change in notation.get("attributeChanges", []):
        keys.append((int(change["measureId"][4:]), int(change["attributes"]["key"]["fifths"])))
    names = [(e["id"][6:-2], e["writtenPitch"]["step"]) for e in notation["events"]
             if e["kind"] == "note" and e["id"].endswith(":0")]
    return keys, names, interval


def _key_alter(step, fifths):
    order = "BEADGCF" if fifths < 0 else "FCGDAEB"
    return (-1 if fifths < 0 else 1) if step in order[:abs(fifths)] else 0


def _apply_spelling(notation, count, notes, plan):
    keys, names, interval = plan

    def invalid():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected ordered keys from bar zero and unique, playable note spellings.")

    if (not isinstance(keys, (list, tuple)) or not isinstance(names, (list, tuple))
            or len(keys) > count or len(names) > len(notes)):
        invalid()
    if not keys and not names and interval is None:
        return
    if not keys and interval is None:
        invalid()
    _fifth_shift(interval)
    displacement = 0
    if interval:
        d, c, o = interval
        displacement = c + 12 * o
        for staff in notation["staves"]:
            staff["initialAttributes"]["transpose"] = {
                "diatonic": d, "chromatic": _rational(c), "octaveChange": o}
    fifths = [0] * count
    last = -1
    for row in keys:
        if not isinstance(row, (tuple, list)) or len(row) != 2:
            invalid()
        measure, value = row
        if (type(measure) is not int or not last < measure < count or (last < 0 and measure != 0)
                or type(value) is not int or abs(value) > 7):
            invalid()
        last = measure
        fifths[measure:] = [value] * (count - measure)
        key = {"kind": "traditional", "fifths": value}
        if not measure:
            for staff in notation["staves"]:
                staff["initialAttributes"]["key"] = key
        else:
            notation.setdefault("attributeChanges", []).append({
                "id": f"key:{measure}", "partId": "part", "measureId": f"bar:{measure}",
                "offsetQuarter": _rational(0), "attributes": {"key": key}})
    selected = {}
    for row in names:
        if (not isinstance(row, (tuple, list)) or len(row) != 2 or not isinstance(row[0], str)
                or not isinstance(row[1], str) or not re.fullmatch("[A-G]", row[1]) or row[0] in selected):
            invalid()
        selected[row[0]] = row[1]
    by_id = {n.id: n for n in notes}
    written, attacks = {}, {}
    for event in notation["events"]:
        if event["kind"] != "note":
            continue
        identity, segment = event["id"][6:].rsplit(":", 1)
        if segment != "0":
            event["writtenPitch"] = written[identity]
            if interval:
                event["soundingPitch"] = _sounding(written[identity], by_id[identity].pitch, interval)
            continue
        note = by_id[identity]
        f = fifths[note.start_tick // _BAR]
        wanted = selected.pop(identity, None)
        best = 4
        for step, semitone in zip(_LETTERS, _NATURAL):
            if wanted and step != wanted:
                continue
            distance = note.pitch - displacement - semitone
            alter = (distance + 2) % 12 - 2
            if abs(alter) > (2 if wanted else 1):
                continue
            rank = (0 if alter == _key_alter(step, f) else 1 if alter == 0
                    else 2 if (alter < 0) == (f < 0) else 3)
            if rank < best:
                best = rank
                event["writtenPitch"] = {"step": step, "alter": _rational(alter),
                                         "octave": (distance - alter) // 12 - 1}
        if best == 4:
            invalid()
        pitch = written[identity] = event["writtenPitch"]
        if interval:
            event["soundingPitch"] = _sounding(pitch, note.pitch, interval)
        position = event["measureId"], event["staffId"], pitch["step"], pitch["octave"]
        attacks.setdefault(position, {}).setdefault(note.start_tick, []).append(event)
    if selected:
        invalid()
    for (measure, _, step, _octave), times in attacks.items():
        active = _key_alter(step, fifths[int(measure[4:])])
        for _, group in sorted(times.items()):
            alterations = {e["writtenPitch"]["alter"]["numerator"] for e in group}
            for event in group:
                alter = event["writtenPitch"]["alter"]["numerator"]
                if len(alterations) > 1 or active != alter:
                    event["accidental"] = {"code": ("flat-flat", "flat", "natural", "sharp", "double-sharp")[alter + 2]}
            active = next(iter(alterations)) if len(alterations) == 1 else None


def _review(source, dual, piano, allow_chords):
    data = ByteSequence.capture(source, _LIMIT).copy_bytes()
    score = parse_json(data)
    try:
        tracks = score["tracks"]
        if not isinstance(tracks, list) or not 1 <= len(tracks) <= (2 if dual else 1):
            raise ValueError
        prior = []
        for track in tracks:
            old = track["clips"][0]["notes"]
            if not isinstance(old, list) or len(old) > 512:
                raise ValueError
            prior.append([CoreNotePlacement(n["id"], int(n["start"]), int(n["start"] + n["duration"]),
                                            int(n["pitch"])) for n in old])
        previous_cross = None
        if piano and len(score["notation"]["staves"]) == 2:
            if len(prior) != 2:
                raise ValueError
            previous_cross = set()
            for event in score["notation"]["events"]:
                default = "staff" if event["voiceId"] == "voice" else "bass"
                if (event["kind"] == "note" and isinstance(event["id"], str)
                        and event["id"].endswith(":0") and event["staffId"] != default):
                    previous_cross.add(event["id"][len("event:"):-2])
        prior_dots = any(e["value"]["dots"] > 0 or (e["value"]["type"] == "16th" and "timeModification" not in e["value"])
                         for e in score["notation"]["events"])
        previous = []
        for span in score["notation"]["spans"]:
            if span["kind"] == "tuplet":
                if not isinstance(span["id"], str):
                    raise ValueError
                _, track_id, tick = span["id"].split(":")
                previous.append((track_id, int(tick), int(span["tuplet"]["actual"])))
        plan = _read_spelling(score["notation"])
        beams = {i: s["id"] for s in score["notation"]["spans"]
                 if s["kind"] == "beam" and s["beamLevel"] == 1 for i in s["eventIds"]}
        if _build(len(score["notation"]["measures"]), prior[0], allow_chords,
                  prior[1] if len(prior) == 2 else None, previous_cross, prior_dots, previous, plan, beams) != data:
            raise ValueError
        return len(score["notation"]["measures"]), prior, previous_cross, prior_dots, previous, plan, beams
    except (AttributeError, KeyError, IndexError, TypeError, ValueError, OverflowError, SdkError):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Only exact melody outputs can be replaced.") from None


def _stage(measure_count, notes, source, allow_chords, lower_voice, cross=None, dotted=None, tuplets=None):
    if dotted is not None and type(dotted) is not bool:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean dotted option.")
    if type(allow_chords) is not bool:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean chord option.")
    plan = None
    beams = None
    if source is not None:
        _, prior, _, prior_dots, previous, saved, beams = _review(source, lower_voice is not None, cross is not None, allow_chords)
        if dotted is None:
            dotted = prior_dots
        if tuplets is None:
            tuplets = previous
        if (saved and type(measure_count) is int and isinstance(notes, Sequence) and len(notes) <= 512
                and (lower_voice is None or (isinstance(lower_voice, Sequence) and len(lower_voice) <= 512))):
            keys, names, interval = saved
            pitches = {n.id: n.pitch for track in prior for n in track}
            keep = {n.id for n in (*notes, *(lower_voice or ())) if isinstance(n, CoreNotePlacement)
                    and isinstance(n.id, str) and pitches.get(n.id) == n.pitch}
            plan = [(m, f) for m, f in keys if m < measure_count], [(i, s) for i, s in names if i in keep], interval
    return ByteSequence.capture(_build(measure_count, notes, allow_chords, lower_voice, cross, dotted, tuplets, plan, beams), _LIMIT)


def stage_notation_melody(measure_count: int, notes: Sequence[CoreNotePlacement],
                          source: bytes | bytearray | None = None, *, allow_chords: bool = False,
                          lower_voice: Sequence[CoreNotePlacement] | None = None, dotted: bool | None = None,
                          tuplets: Sequence[tuple[str, int, int]] | None = None) -> ByteSequence:
    """Create a 4/4 melody or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets."""
    return _stage(measure_count, notes, source, allow_chords, lower_voice, dotted=dotted, tuplets=tuplets)


def stage_piano_score(measure_count: int, right: Sequence[CoreNotePlacement], left: Sequence[CoreNotePlacement],
                      cross_staff_note_ids: Sequence[str], source: bytes | bytearray | None = None, *,
                      dotted: bool | None = None,
                      tuplets: Sequence[tuple[str, int, int]] | None = None) -> ByteSequence:
    """Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets."""
    if (left is None or not isinstance(cross_staff_note_ids, Sequence)
            or isinstance(cross_staff_note_ids, (str, bytes, bytearray)) or len(cross_staff_note_ids) > 1024
            or any(not isinstance(key, str) for key in cross_staff_note_ids)
            or len(set(cross_staff_note_ids)) != len(cross_staff_note_ids)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected both hands and a list of unique cross-staff note IDs.")
    return _stage(measure_count, right, source, True, left, set(cross_staff_note_ids), dotted, tuplets)


def stage_notation_spelling(source: bytes | bytearray, keys: Sequence[tuple[int, int]],
                            names: Sequence[tuple[str, str]]) -> ByteSequence:
    """Replace printed key signatures and pitch spellings without changing any playback note."""
    count, prior, cross, dotted, groups, saved, beams = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, (keys, names, saved[2] if saved else None), beams), _LIMIT)


def stage_notation_transposition(source: bytes | bytearray, diatonic: int, chromatic: int,
                                 octave_change: int = 0) -> ByteSequence:
    """Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged."""
    count, prior, cross, dotted, groups, saved, beams = _review(source, True, True, True)
    interval = diatonic, chromatic, octave_change
    previous = saved[2] if saved else None
    shift = _fifth_shift(previous) - _fifth_shift(interval)
    keys = [(m, f + shift) for m, f in saved[0]] if saved else []
    delta = (previous[0] if previous else 0) - diatonic
    prior_names = saved[1] if saved else [(n.id, _spelling(n.pitch)["step"]) for track in prior for n in track]
    names = [(i, _LETTERS[(_LETTERS.index(step) + delta) % 7]) for i, step in prior_names]
    plan = (keys, names, interval) if any(interval) else (keys, names, None) if keys else None
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams), _LIMIT)


def stage_notation_beams(source: bytes | bytearray, break_before: Sequence[str] = ()) -> ByteSequence:
    """Regroup by quarter beat, optionally breaking before the specified notation events."""
    if (not isinstance(break_before, Sequence) or isinstance(break_before, (str, bytes, bytearray))
            or len(break_before) > 4096 or any(not isinstance(i, str) for i in break_before)
            or len(set(break_before)) != len(break_before)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique notation event IDs.")
    count, prior, cross, dotted, groups, plan, _ = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, set(break_before)), _LIMIT)
