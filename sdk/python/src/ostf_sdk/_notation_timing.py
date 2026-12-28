"""Reconcile edited gates with checked MusicXML import notation."""
import json
import re

from . import SdkError
from ._musicxml_lyrics import detach_lines
from ._musicxml_parts import _join_scores, _split_scores
from ._notation_melody import CoreNotePlacement, _stage


def _ticks(value, require, path):
    n, d = value["numerator"], value["denominator"]
    require(type(n) is int and type(d) is int and d > 0 and n >= 0 and n * 480 % d == 0,
            "unsupported", "TIMING_GRID", path)
    return n * 480 // d


def restore_note_set(score, require):
    """Recover deleted attacks only from notation, never by nearest pitch or time."""
    from ._notation_melody import _LETTERS, _NATURAL, _spelling

    tracks = {t["id"]: t for t in score["tracks"]}
    events = score["notation"]["events"]
    linked = {n for row in score["lyrics"]["alignments"] for n in row["noteIds"]}
    owners = {}
    for i, event in enumerate(events):
        if event["kind"] != "note":
            continue
        path = f"/notation/events/{i}"
        match = re.fullmatch(r"(p[1-8]:)?event:(.+):([0-9]+)", event["id"])
        require(match, "unsupported", "TIMING_BINDING", path)
        prefix = match[1] or ""
        voice = event["voiceId"]
        track = prefix + ("melody" if voice == prefix + "voice" else "lower")
        key = prefix + match[2]
        require(track in tracks and owners.setdefault(key, (track, event, path))[0] == track,
                "unsupported", "TIMING_BINDING", path)

    inserted, removed = {}, {}
    seen = set()
    for i, track in enumerate(score["tracks"]):
        path = f"/tracks/{i}/clips"
        require(len(track["clips"]) == 1, "unsupported", "NOTE_LAYOUT", path)
        clip = track["clips"][0]
        require(len(clip["notes"]) <= 512, "limit", "NOTE_COUNT", path)
        prior = []
        for j, note in enumerate(clip["notes"]):
            key = note["id"]
            where = f"{path}/0/notes/{j}"
            require(isinstance(key, str) and key, "invalid", "NOTE_ID", where)
            require(key not in seen, "invalid", "DUPLICATE_ID", where)
            seen.add(key)
            if key in owners:
                require(owners[key][0] == track["id"], "unsupported", "NOTE_LAYOUT", where)
                prior.append(note)
            else:
                require(key not in linked, "unsupported", "NOTE_LYRIC", where)
                require(set(note) == {"id", "pitch", "start", "duration"} and
                        all(type(note[k]) is int for k in ("start", "duration", "pitch")) and
                        0 <= note["pitch"] <= 127 and 0 <= note["start"] < note["start"] + note["duration"] <= clip["duration"],
                        "unsupported", "NOTE_LAYOUT", where)
                inserted.setdefault(track["id"], []).append((note, where))
        clip["notes"] = prior
    for key, (track, event, path) in owners.items():
        if key in seen:
            continue
        require(key not in linked, "unsupported", "NOTE_LYRIC", path)
        written = event["writtenPitch"]
        pitch = ((written["octave"] + 1) * 12 + _NATURAL[_LETTERS.index(written["step"])]
                 + written["alter"]["numerator"])
        require(0 <= pitch <= 127 and written == _spelling(pitch), "unsupported", "PITCH_CONTEXT", path)
        removed[key] = path
        # restore_written_times fills these from the reviewed chain of ties.
        tracks[track]["clips"][0]["notes"].append(dict(id=key, start=0, duration=1, pitch=pitch))
    require(seen, "unsupported", "EMPTY_SCORE", "/tracks")
    return inserted, removed


def _stage_members(original, lanes, cross):
    from ._notation_melody import _review, _build, _meter_map

    count, _, _, _, tuplets, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(
        original, True, True, True)
    bars, _ = _meter_map(count, meters, pickup, ending)
    # Keep authored rest groups outside the edited notes.
    rests = []
    for row in directions[7]:
        track, bar, offset, length = row
        start = bars[bar].start + offset
        if not any(n.start_tick < start + length and n.end_tick_exclusive > start
                   for n in lanes[0 if track == "melody" else 1]):
            rests.append(row)
    directions = (*directions[:7], rests, *directions[8:])
    return _build(count, lanes[0], True, lanes[1] if len(lanes) == 2 else None, cross, True, tuplets,
                  plan, beams, meters, pickup, ending, repeats, jump, directions)


def restore_written_times(score, require, removed=()):
    """Recover the original gates for review before applying the playback edits."""
    notation = score["notation"]
    starts, ends, gates = {}, {}, {}
    for i, bar in enumerate(notation["measures"]):
        part = bar["partId"]
        starts[bar["id"]] = ends.get(part, 0)
        ends[part] = starts[bar["id"]] + _ticks(bar["durationQuarter"], require, f"/notation/measures/{i}")
    for i, event in enumerate(notation["events"]):
        if event["kind"] != "note":
            continue
        path = f"/notation/events/{i}"
        match = re.fullmatch(r"(p[1-8]:)?event:(.+):([0-9]+)", event["id"])
        require(match and event["measureId"] in starts, "unsupported", "TIMING_BINDING", path)
        key = (match[1] or "") + match[2]
        at = starts[event["measureId"]] + _ticks(event["offsetQuarter"], require, path)
        end = at + _ticks(event["durationQuarter"], require, path)
        first, last = gates.get(key, (at, at))
        require(at == last and end > at, "unsupported", "TIMING_TIE", path)
        gates[key] = first, end

    changes = {}
    for i, track in enumerate(score["tracks"]):
        for j, clip in enumerate(track["clips"]):
            for k, note in enumerate(clip["notes"]):
                path = f"/tracks/{i}/clips/{j}/notes/{k}"
                require(note["id"] in gates, "unsupported", "TIMING_BINDING", path)
                at, length = note["start"], note["duration"]
                require(type(at) is int and type(length) is int and 0 <= at < at + length <= clip["duration"],
                        "invalid", "TIMING_RANGE", path)
                first, last = gates.pop(note["id"])
                if note["id"] in removed:
                    note.update(start=first, duration=last-first)
                elif (first, last) != (at, at + length):
                    changes[note["id"]] = (at, at + length, path)
                    note.update(start=first, duration=last-first)
            if removed:
                clip["notes"].sort(key=lambda n: (n["start"], n["pitch"]))
    require(not gates, "unsupported", "TIMING_BINDING", "/notation/events")
    return changes


def rebuild(current, changes, require, inserted=None, removed=None):
    inserted, removed = inserted or {}, removed or {}
    parts = _split_scores(current)
    result = []
    applied = 0
    for i, raw in enumerate(parts):
        part = json.loads(raw)
        prefix = f"p{i+1}:" if len(parts) > 1 else ""
        lanes = []
        first_change = None
        count = 0
        membership = False
        for track in part["tracks"]:
            lane = []
            for note in track["clips"][0]["notes"]:
                key = prefix + note["id"]
                at, end = note["start"], note["start"] + note["duration"]
                if key in removed:
                    membership = True
                    first_change = first_change or removed[key]
                    continue
                if key in changes:
                    at, end, path = changes[key]
                    first_change = first_change or path
                    count += 1
                lane.append(CoreNotePlacement(note["id"], at, end, note["pitch"]))
            for note, path in inserted.get(prefix + track["id"], []):
                membership = True
                first_change = first_change or path
                lane.append(CoreNotePlacement(note["id"], note["start"], note["start"] + note["duration"],
                                              note["pitch"]))
            lanes.append(lane)
        if not count and not membership:
            result.append(raw)
            continue
        applied += count
        # Use the same instrumental defaults as _musicxml_export._score for exact re-entry.
        written = part["notation"]
        piano = len(written["staves"]) == 2
        title = part["song"]["title"]
        tempo = part["timeline"]["tempoChanges"][0]["bpm"]
        name = written["parts"][0]["name"]
        lyrics = part["lyrics"]
        lines = written.get("lyrics")
        detach_lines(part)
        part["song"]["title"] = "Melody"
        part["timeline"]["tempoChanges"][0]["bpm"] = 120
        written["parts"][0]["name"] = "Piano" if piano else "Melody"
        original = json.dumps(part, separators=(",", ":")).encode()
        cross = {e["id"][6:-2] for e in written["events"] if e["kind"] == "note"
                 and e["id"].endswith(":0") and e["staffId"] !=
                 ("staff" if e["voiceId"] == "voice" else "bass")} if piano else None
        try:
            if membership:
                staged = _stage_members(original, lanes, cross)
            else:
                staged = _stage(len(written["measures"]), lanes[0], original, True,
                                lanes[1] if len(lanes) == 2 else None, cross, dotted=True).copy_bytes()
        except SdkError as exc:
            if exc.diagnostic.code != "SDK.INVALID_ARGUMENT":
                raise
            require(False, "unsupported", "TIMING_LAYOUT", first_change)
        updated = json.loads(staged)
        updated["song"]["title"] = title
        updated["timeline"]["tempoChanges"][0]["bpm"] = tempo
        updated["notation"]["parts"][0]["name"] = name
        updated["lyrics"] = lyrics
        if lines:
            updated["notation"]["lyrics"] = lines
        result.append(json.dumps(updated, separators=(",", ":")).encode())
    require(applied == len(changes), "unsupported", "TIMING_BINDING", "/tracks")
    return _join_scores(result) if len(result) > 1 else result[0]
