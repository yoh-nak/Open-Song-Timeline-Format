# SPDX-License-Identifier: MIT
"""Shared note projection for the SDK converter and optional singing example."""
from fractions import Fraction
import json

from . import read_core_lyric_window, read_core_note_window, validate_core_vocal_references
from ._json import parse_json

LIMIT = 4 << 20
PPQ = 480


def _score_extent(score, require, limit):
    """Absolute EOT across the entire score, including silent placements."""
    timeline = score["timeline"]
    end = timeline.get("duration", 0)
    require(type(end) is int and 0 <= end <= limit, "invalid", "RANGE", "/timeline/duration")

    def include(rows, path, field="start", origin=0, point=False):
        nonlocal end
        require(isinstance(rows, list), "invalid", "VALUE", path)
        for i, row in enumerate(rows):
            loc = f"{path}/{i}"
            require(isinstance(row, dict), "invalid", "VALUE", loc)
            start = row.get(field)
            length = row.get("duration", 1 if point else None)
            require(type(start) is int and 0 <= origin + start <= limit, "invalid", "RANGE", loc+"/"+field)
            require(type(length) is int and 0 < length <= limit - origin - start,
                    "invalid", "RANGE", loc+"/duration" if "duration" in row or not point else loc+"/"+field)
            end = max(end, origin + start + length)

    include(timeline.get("sections", []), "/timeline/sections")
    for field in ("meterChanges", "tempoChanges", "keyChanges"):
        include(timeline.get(field, []), "/timeline/"+field, "at", point=True)
    for field in ("chords", "scales"):
        include(score.get("harmony", {}).get(field, []), "/harmony/"+field, point=True)
    for i, track in enumerate(score["tracks"]):
        path = f"/tracks/{i}/clips"
        clips = track["clips"]
        include(clips, path)
        for j, clip in enumerate(clips):
            include(clip.get("notes", []), f"{path}/{j}/notes", origin=clip["start"])
            include(clip.get("midiEvents", []), f"{path}/{j}/midiEvents", origin=clip["start"], point=True)
    require(end > 0, "unsupported", "NO_EXTENT", "/timeline")
    return end


def export_timeline(score, opts, require, warn, limit=2**31-1):
    """Keep nominal timing unless absent or the caller requests all event ends."""
    include_ends = opts.get("includeEventEnds", False)
    require(type(include_ends) is bool, "invalid", "OPTION", "/options/includeEventEnds")
    timeline = score["timeline"]
    if not include_ends and "duration" in timeline:
        return timeline, None
    extent = _score_extent(score, require, limit)
    if "duration" not in timeline:
        warn("DERIVED_DURATION", "/timeline/duration")
    elif extent > timeline["duration"]:
        warn("EXTENDED_DURATION", "/timeline/duration")
    return dict(timeline, duration=extent), extent


def ticks(value):
    result = Fraction(value) * PPQ
    if result.denominator != 1 or not 0 <= result <= 10_000_000:
        raise ValueError("position outside the exact 480 PPQ grid")
    return int(result)


def check(song, singing):
    if (not isinstance(song["title"], str) or not 1 <= len(song["tracks"]) <= 8 or not 0 < song["tempo"] <= 1000
            or song["meter"] != [4, 4] or not 0 < song["durationTicks"] <= 10_000_000):
        raise ValueError("expected 1–8 tracks, a single tempo and 4/4")
    for track in song["tracks"]:
        if not track["name"].strip() or not 1 <= len(track["notes"]) <= 2048:
            raise ValueError("expected named tracks with 1–2048 notes")
        end = 0
        for n in track["notes"]:
            if not (0 <= n["pitch"] <= 127 and 0 <= n["start"] < n["end"] <= song["durationTicks"]
                    and 1 <= n["velocity"] <= 127):
                raise ValueError("invalid pitch, gate or velocity")
            if singing and (n["start"] < end or not n["lyric"].strip()):
                raise ValueError("expected nonoverlapping notes with one lyric each")
            end = n["end"]
    return song


def from_core(data, singing, *, track_ids=None, missing_velocity=100):
    parse_json(data)
    score = json.loads(data)
    timeline = score["timeline"]
    duration = timeline["duration"]
    ppq = score["ppq"]
    if (score["format"] != "OSTF" or score["version"] != "6.0.0" or type(ppq) is not int or ppq <= 0
            or len(timeline["tempoChanges"]) != 1 or len(timeline["meterChanges"]) != 1
            or timeline["tempoChanges"][0]["at"] != 0 or timeline["meterChanges"][0]["at"] != 0
            or timeline.get("barOrigin", 0) != 0 or len(score["tracks"]) > 8):
        raise ValueError("expected Core 6.0.0 with constant tempo and meter, no pickup")
    meter = timeline["meterChanges"][0]
    if singing:
        validate_core_vocal_references(data, LIMIT)
    tracks = []
    for track in score["tracks"]:
        if track_ids is not None and track["id"] not in track_ids:
            continue
        if track["trackType"] != "melodic":
            raise ValueError("only melodic tracks")
        lyrics = {}
        if singing:
            window = read_core_lyric_window(data, track["id"], 0, duration, LIMIT, 2_000_000)
            notes = window.notes
            for link in window.alignments:
                if len(link.note_ids) != 1 or len(link.unit_ids) != 1 or link.note_ids[0] in lyrics:
                    raise ValueError("expected one unambiguous lyric per note")
                lyrics[link.note_ids[0]] = window.unit_text[link.unit_ids[0]]
        else:
            notes = read_core_note_window(data, 0, duration, LIMIT, 2_000_000, track["id"])
        if (len(notes) != sum(len(c["notes"]) for c in track["clips"])
                or any(n.probability != 1 or n.pitch is None for n in notes)):
            raise ValueError("disabled, probabilistic or unpitched notes")
        rows = [dict(start=ticks(Fraction(n.start_tick, ppq)), end=ticks(Fraction(n.end_tick, ppq)),
                     pitch=n.pitch, velocity=missing_velocity if n.velocity is None else n.velocity,
                     lyric=lyrics.get(n.id, "")) for n in sorted(notes, key=lambda n: n.start_tick)]
        tracks.append(dict(name=track["name"], notes=rows))
    return check(dict(title=score["song"]["title"], ppq=PPQ, durationTicks=ticks(Fraction(duration, ppq)),
                      tempo=timeline["tempoChanges"][0]["bpm"], meter=[meter["numerator"], meter["denominator"]],
                      tracks=tracks, midiChannel=0), singing)


def to_core(song, singing):
    check(song, singing)
    lyrics = dict(documents=[], phrases=[], voices=[], units=[], alignments=[])
    tracks = []
    duration = song["durationTicks"]
    for i, track in enumerate(song["tracks"]):
        key, doc, phrase, voice = f"t{i}", f"d{i}", f"p{i}", f"v{i}"
        notes = []
        if singing:
            lyrics["documents"].append(dict(id=doc))
            lyrics["voices"].append(dict(id=voice, trackId=key, documentId=doc))
            lyrics["phrases"].append(dict(id=phrase, documentId=doc, text="".join(n["lyric"] for n in track["notes"])))
        for j, n in enumerate(track["notes"]):
            note, unit = f"n{i}.{j}", f"u{i}.{j}"
            row = dict(id=note, start=n["start"], duration=n["end"]-n["start"], pitch=n["pitch"])
            if singing:
                lyrics["units"].append(dict(id=unit, phraseId=phrase, text=n["lyric"]))
                lyrics["alignments"].append(dict(id=f"a{i}.{j}", voiceId=voice, noteIds=[note], unitIds=[unit]))
            else:
                row["velocity"] = n["velocity"]
            notes.append(row)
        clip = dict(id=f"c{i}", start=0, duration=duration, notes=notes)
        tracks.append(dict(id=key, name=track["name"], trackType="melodic", clips=[clip]))
    score = dict(format="OSTF", version="6.0.0", ppq=PPQ, song=dict(title=song["title"]),
                 timeline=dict(duration=duration, sections=[], tempoChanges=[dict(at=0, bpm=song["tempo"])],
                               meterChanges=[dict(at=0, numerator=4, denominator=4)]),
                 tracks=tracks, lyrics=lyrics, harmony=dict(chords=[], scales=[]), resources=[], soundSlots=[])
    data = json.dumps(score, ensure_ascii=False, separators=(",", ":")).encode()
    from_core(data, singing)
    return data
