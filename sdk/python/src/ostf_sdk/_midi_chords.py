"""Explicit exchange of MIDI marker labels anchored to note attacks."""
import re


_INTERVALS = {
    "": (0, 4, 7), "maj": (0, 4, 7), "m": (0, 3, 7), "min": (0, 3, 7),
    "5": (0, 7), "dim": (0, 3, 6), "aug": (0, 4, 8), "sus2": (0, 2, 7),
    "sus4": (0, 5, 7), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9),
    "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10),
    "m7b5": (0, 3, 6, 10), "dim7": (0, 3, 6, 9), "9": (0, 4, 7, 10, 14),
    "maj9": (0, 4, 7, 11, 14), "m9": (0, 3, 7, 10, 14), "add9": (0, 4, 7, 14),
    "11": (0, 4, 7, 10, 14, 17), "13": (0, 4, 7, 10, 14, 21), "7(b9)": (0, 4, 7, 10, 13),
}


def symbol(label, path, require):
    def spelling(name):
        return dict(step=name[0].upper(), alter=name[1:].count("#") - name[1:].count("b"))

    require(isinstance(label, str) and 1 <= len(label) <= 32, "invalid", "CHORD_LABEL", path)
    match = re.fullmatch(r"([A-Ga-g](?:##?|bb?)?)([^/]*)(?:/([A-Ga-g](?:##?|bb?)?))?", label)
    require(match and match[2] in _INTERVALS, "unsupported", "CHORD_LABEL", path)
    result = dict(label=label, root=spelling(match[1]), intervals=list(_INTERVALS[match[2]]))
    if match[3]:
        result["bass"] = spelling(match[3])
    return result


def marker_track(model, name, require):
    path = "/options/chordMarkerTrack"
    require(isinstance(name, str) and name.strip() and len(name.encode()) <= 4096,
            "invalid", "CHORD_TRACK", path)
    matches = []
    for i, events in enumerate(model["tracks"]):
        names = [e for e in events if e.get("meta") == 3]
        if any(bytes.fromhex(e["data"]) == name.encode() for e in names):
            require(len(names) == 1 and names[0]["tick"] == 0, "unsupported", "CHORD_TRACK", path)
            matches.append(i)
    require(len(matches) == 1, "unsupported", "CHORD_TRACK", path)
    return matches[0]


def insert(model, name, chords, require):
    index = marker_track(model, name, require)
    events = model["tracks"][index]
    require(chords, "unsupported", "NO_CHORDS", "/harmony/chords")
    require(len(chords) <= 4096, "limit", "CHORD_LIMIT", "/harmony/chords")
    markers = {}
    for i, chord in enumerate(chords):
        path = f"/harmony/chords/{i}"
        fields = symbol(chord.get("label"), path, require)
        require(all(chord.get(k) == fields.get(k) for k in ("root", "bass", "intervals")),
                "unsupported", "CHORD_SPELLING", path)
        tick = chord["start"]
        require(type(tick) is int and tick not in markers, "unsupported", "CHORD_TICK", path)
        markers[tick] = dict(tick=tick, status=255, meta=6, data=fields["label"].encode().hex())
    result = []
    for event in events:
        if event["status"] >> 4 == 9 and event["tick"] in markers:
            result.append(markers.pop(event["tick"]))
        result.append(event)
    require(not markers, "unsupported", "CHORD_ATTACK", "/harmony/chords")
    model["tracks"][index] = result


def recover(events, notes, require, index):
    attacks = {}
    for note in notes:
        attacks.setdefault(note["start"], []).append(note)
    result = []
    seen = set()
    for j, event in enumerate(events):
        tick = event["tick"]
        if event["status"] >> 4 == 9 and bytes.fromhex(event["data"])[1]:
            seen.add(tick)
        if event.get("meta") != 6:
            continue
        path = f"/tracks/{index}/{j}"
        require(len(result) < 4096, "limit", "CHORD_LIMIT", path)
        require(tick not in seen and tick in attacks, "unsupported", "CHORD_ATTACK", path)
        seen.add(tick)
        lengths = {n["duration"] for n in attacks[tick]}
        require(len(lengths) == 1, "unsupported", "CHORD_DURATION", path)
        try:
            label = bytes.fromhex(event["data"]).decode("utf8")
        except UnicodeDecodeError:
            require(False, "invalid", "CHORD_LABEL", path)
        fields = symbol(label, path, require)
        result.append(dict(id=f"chord-{len(result)+1}", start=tick, duration=lengths.pop(), **fields))
    require(result, "unsupported", "NO_CHORDS", f"/tracks/{index}")
    return result
