"""Bounded two-voice score authoring with exact re-entry."""

from collections.abc import Sequence
from itertools import groupby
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
    if ticks % 240:
        return _rational(ticks // 120, 4)
    return _rational(ticks // 240, 2) if ticks % 480 else _rational(ticks // 480)


def _spelling(pitch):
    step = "CCDDEFFGGAAB"[pitch % 12]
    sharp = pitch % 12 in (1, 3, 6, 8, 10)
    return {"step": step, "alter": _rational(int(sharp)), "octave": pitch // 12 - 1}


def _write_voice(count, notes, allow_chords, ids, voice_id, dotted, stem=None, cross=None):
    if (type(count) is not int or not 1 <= count <= 64 or not isinstance(notes, Sequence)
            or isinstance(notes, (str, bytes, bytearray)) or len(notes) > 512):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 bars and at most 512 notes.")
    duration = count * _BAR
    grid = 120 if dotted else 240
    bass = cross is not None and voice_id == "lower-voice"
    prefix = "" if voice_id == "voice" else voice_id + ":"
    playback = []
    for n in notes:
        if (not isinstance(n, CoreNotePlacement) or not isinstance(n.id, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,95}", n.id) or n.id in ids
                or any(type(x) is not int for x in (n.pitch, n.start_tick, n.end_tick_exclusive))
                or not 0 <= n.pitch <= 127 or not 0 <= n.start_tick < n.end_tick_exclusive <= duration
                or n.start_tick % grid or n.end_tick_exclusive % grid):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique IDs and pitched ranges on the selected grid inside the score.")
        ids.add(n.id)
        playback.append({"id": n.id, "start": n.start_tick,
                         "duration": n.end_tick_exclusive - n.start_tick, "pitch": n.pitch})
    playback.sort(key=lambda note: (note["start"], note["pitch"]))
    events, spans = [], []
    cursor = 0

    def fill(end, group=()):
        nonlocal cursor
        segment = 0
        while cursor < end:
            remaining = min(end - cursor, _BAR - cursor % _BAR)
            match = _DOTTED.get(remaining) if dotted and group else None
            if match and cursor % match[2] == 0:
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


def _build(count, notes, allow_chords, lower_voice=None, cross=None, dotted=False):
    piano = cross is not None
    dual = lower_voice is not None
    ids = {"melody", "clip", "lower", "lower-clip"} if dual else {"melody", "clip"}
    playback, events, spans = _write_voice(count, notes, allow_chords, ids, "voice", dotted, "up" if dual and not piano else None, cross)
    duration = count * _BAR
    voices = [{"id": "voice", "partId": "part", "defaultStaffId": "staff"}]
    tracks = [{"id": "melody", "name": "Melody", "trackType": "melodic",
               "clips": [{"id": "clip", "start": 0, "duration": duration, "notes": playback}]}]
    if dual:
        lower, written, ties = _write_voice(count, lower_voice, allow_chords, ids, "lower-voice", dotted, None if piano else "down", cross)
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
    data = json.dumps(score, separators=(",", ":")).encode()
    _inspect_notation(parse_json(data))
    return data


def _stage(measure_count, notes, source, allow_chords, lower_voice, cross=None, dotted=None):
    if dotted is not None and type(dotted) is not bool:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean dotted option.")
    if type(allow_chords) is not bool:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean chord option.")
    if source is not None:
        data = ByteSequence.capture(source, _LIMIT).copy_bytes()
        score = parse_json(data)
        try:
            tracks = score["tracks"]
            if not isinstance(tracks, list) or not 1 <= len(tracks) <= (1 if lower_voice is None else 2):
                raise ValueError
            prior = []
            for track in tracks:
                old = track["clips"][0]["notes"]
                if not isinstance(old, list) or len(old) > 512:
                    raise ValueError
                prior.append([CoreNotePlacement(n["id"], int(n["start"]), int(n["start"] + n["duration"]),
                                                int(n["pitch"])) for n in old])
            previous_cross = None
            if cross is not None and len(score["notation"]["staves"]) == 2:
                if len(prior) != 2:
                    raise ValueError
                previous_cross = set()
                for event in score["notation"]["events"]:
                    default = "staff" if event["voiceId"] == "voice" else "bass"
                    if (event["kind"] == "note" and isinstance(event["id"], str)
                            and event["id"].endswith(":0") and event["staffId"] != default):
                        previous_cross.add(event["id"][len("event:"):-2])
            prior_dots = any(e["value"]["dots"] > 0 or e["value"]["type"] == "16th"
                             for e in score["notation"]["events"])
            if dotted is None:
                dotted = prior_dots
            if _build(len(score["notation"]["measures"]), prior[0], allow_chords,
                      prior[1] if len(prior) == 2 else None, previous_cross, prior_dots) != data:
                raise ValueError
        except (KeyError, IndexError, TypeError, ValueError, OverflowError, SdkError):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Only exact melody outputs can be replaced.") from None
    return ByteSequence.capture(_build(measure_count, notes, allow_chords, lower_voice, cross, dotted), _LIMIT)


def stage_notation_melody(measure_count: int, notes: Sequence[CoreNotePlacement],
                          source: bytes | bytearray | None = None, *, allow_chords: bool = False,
                          lower_voice: Sequence[CoreNotePlacement] | None = None, dotted: bool | None = None) -> ByteSequence:
    """Create a 4/4 melody or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords and a separate lower voice on the same staff."""
    return _stage(measure_count, notes, source, allow_chords, lower_voice, dotted=dotted)


def stage_piano_score(measure_count: int, right: Sequence[CoreNotePlacement], left: Sequence[CoreNotePlacement],
                      cross_staff_note_ids: Sequence[str], source: bytes | bytearray | None = None, *,
                      dotted: bool | None = None) -> ByteSequence:
    """Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Enable dotted spelling for a sixteenth grid."""
    if (left is None or not isinstance(cross_staff_note_ids, Sequence)
            or isinstance(cross_staff_note_ids, (str, bytes, bytearray)) or len(cross_staff_note_ids) > 1024
            or any(not isinstance(key, str) for key in cross_staff_note_ids)
            or len(set(cross_staff_note_ids)) != len(cross_staff_note_ids)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected both hands and a list of unique cross-staff note IDs.")
    return _stage(measure_count, right, source, True, left, set(cross_staff_note_ids), dotted)
