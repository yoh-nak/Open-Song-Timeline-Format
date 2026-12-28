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


def restore_written_times(score, require):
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
                if (first, last) != (at, at + length):
                    changes[note["id"]] = (at, at + length, path)
                    note.update(start=first, duration=last-first)
    require(not gates, "unsupported", "TIMING_BINDING", "/notation/events")
    return changes


def rebuild(current, changes, require):
    parts = _split_scores(current)
    result = []
    applied = 0
    for i, raw in enumerate(parts):
        part = json.loads(raw)
        prefix = f"p{i+1}:" if len(parts) > 1 else ""
        lanes = []
        first_change = None
        count = 0
        for track in part["tracks"]:
            lane = []
            for note in track["clips"][0]["notes"]:
                key = prefix + note["id"]
                at, end = note["start"], note["start"] + note["duration"]
                if key in changes:
                    at, end, path = changes[key]
                    first_change = first_change or path
                    count += 1
                lane.append(CoreNotePlacement(note["id"], at, end, note["pitch"]))
            lanes.append(lane)
        if not count:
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
            staged = _stage(len(written["measures"]), lanes[0], original, True,
                            lanes[1] if len(lanes) == 2 else None, cross, dotted=True)
        except SdkError as exc:
            if exc.diagnostic.code != "SDK.INVALID_ARGUMENT":
                raise
            require(False, "unsupported", "TIMING_LAYOUT", first_change)
        updated = json.loads(staged.copy_bytes())
        updated["song"]["title"] = title
        updated["timeline"]["tempoChanges"][0]["bpm"] = tempo
        updated["notation"]["parts"][0]["name"] = name
        updated["lyrics"] = lyrics
        if lines:
            updated["notation"]["lyrics"] = lines
        result.append(json.dumps(updated, separators=(",", ":")).encode())
    require(applied == len(changes), "unsupported", "TIMING_BINDING", "/tracks")
    return _join_scores(result) if len(result) > 1 else result[0]
