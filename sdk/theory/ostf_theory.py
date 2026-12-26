"""Read-only pitch analysis. The Core SDK is needed only for project input."""
import hashlib
import json
import re

VERSION = "ostf.theory/1"
_NAMES = "C Db D Eb E F Gb G Ab A Bb B".split()
_CHORDS = {
    "": (0, 4, 7), "m": (0, 3, 7), "dim": (0, 3, 6), "aug": (0, 4, 8),
    "sus2": (0, 2, 7), "sus4": (0, 5, 7), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9),
    "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10),
    "dim7": (0, 3, 6, 9), "m7b5": (0, 3, 6, 10), "mMaj7": (0, 3, 7, 11),
    "7sus4": (0, 5, 7, 10), "add9": (0, 2, 4, 7), "9": (0, 2, 4, 7, 10),
    "m9": (0, 2, 3, 7, 10), "maj9": (0, 2, 4, 7, 11),
}
_SCALES = {
    "major": (0, 2, 4, 5, 7, 9, 11), "natural minor": (0, 2, 3, 5, 7, 8, 10),
    "dorian": (0, 2, 3, 5, 7, 9, 10), "phrygian": (0, 1, 3, 5, 7, 8, 10),
    "lydian": (0, 2, 4, 6, 7, 9, 11), "mixolydian": (0, 2, 4, 5, 7, 9, 10),
    "locrian": (0, 1, 3, 5, 6, 8, 10), "harmonic minor": (0, 2, 3, 5, 7, 8, 11),
    "melodic minor": (0, 2, 3, 5, 7, 9, 11),
    "major pentatonic": (0, 2, 4, 7, 9), "minor pentatonic": (0, 3, 5, 7, 10),
}
_MAX = 2**53 - 1


def _integer(value, low, high, field):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{field} must be an integer in {low}..{high}")
    return value


def _rank(weights, bass, limit, scales, preferred=None):
    observed = {pc for pc, weight in enumerate(weights) if weight}
    if len(observed) < (1 if scales else 3):
        return []
    total = sum(weights)
    rows = []
    for root in range(12):
        for kind, intervals in (_SCALES if scales else _CHORDS).items():
            tones = [(root + i) % 12 for i in intervals]
            if not scales and not observed.issuperset(tones):
                continue
            covered = sum(weights[i] for i in tones)
            if not scales and covered * 2 <= total:
                continue
            label = _NAMES[root] + (" " if scales else "") + kind
            if not scales and bass in tones and bass != root:
                label += "/" + _NAMES[bass]
            # Break coverage ties by bass or local root, tonic support and vocabulary order.
            priority = (-covered, (preferred if scales else bass) != root, -weights[root], root)
            rows.append((priority, dict(label=label, root=root, tones=tones,
                                       outside=sorted(observed.difference(tones)), coverage=covered / total)))
    rows.sort(key=lambda item: item[0])
    return [row for _, row in rows[:limit]]


def _report(weights, bass, limit):
    chords = _rank(weights, bass, limit, False)
    root = chords[0]["root"] if chords and not chords[0]["outside"] else None
    return dict(weights=weights, bass=bass, chords=chords,
                scales=_rank(weights, bass, limit, True, root))


def _pc(name):
    return ("C D EF G A B".index(name[0]) + {"": 0, "#": 1, "b": -1}[name[1:]]) % 12


def _chart(data, start, end):
    from ostf_sdk import read_draft_scale_context
    for chord in read_draft_scale_context(data, len(data), start, end).chords:
        label = chord.get("label")
        if not isinstance(label, str):
            raise ValueError("chart requires chord labels")
        match = re.fullmatch(r"([A-G][#b]?)([^/]*)(?:/([A-G][#b]?))?", label)
        if not match or match[2] not in _CHORDS:
            raise ValueError(f"unsupported chart label at {chord['id']}")
        root = _pc(match[1])
        bass = _pc(match[3]) if match[3] else root
        tones = {(root + i) % 12 for i in _CHORDS[match[2]]} | {bass}
        for pc in sorted(tones):
            yield int(chord["start"]), int(chord["start"] + chord["duration"]), pc if pc == bass else pc + 12


def _notes(data, score, start, end, track):
    from ostf_sdk import read_core_note_window
    notes = read_core_note_window(data, start, end, len(data), 2_000_000, track)
    excluded = {n["id"] for t in score["tracks"] for c in t.get("clips", [])
                for n in c.get("notes", [])
                if t.get("trackType") == "drum" or n.get("pitchRole") == "fixedTrigger"}
    for n in notes:
        if n.pitch is not None and n.id not in excluded:
            yield n.start_tick, n.end_tick, n.pitch


def _project(request, source, limit):
    if type(source) is not bytes:
        raise ValueError("host must supply project bytes")
    from ostf_sdk import open_project, OstfpLimits
    project = open_project(source, OstfpLimits(64 << 20, 4096, 128 << 20))
    core = getattr(project, "score", project)
    if core.version != "6.0.0":
        raise ValueError("expected Core 6.0.0")
    data = core.original.copy_bytes()
    score = json.loads(data)
    start = _integer(request.get("startTick", 0), 0, _MAX, "startTick")
    end = request.get("endTick", score["timeline"].get("duration"))
    if "endTick" not in request and type(end) is float and end.is_integer():
        end = int(end)
    if end is None and "endTick" not in request:
        raise ValueError("supply endTick for a Score without timeline.duration")
    end = _integer(end, start + 1, _MAX, "endTick")
    step = _integer(request.get("windowTicks", core.ppq), 1, _MAX, "windowTicks")
    count = (end - start + step - 1) // step
    if count * limit > 32768:
        raise ValueError("reduce window count or candidate limit")
    if count > 4096:
        raise ValueError("over 4096 windows, narrow the range or increase windowTicks")
    mode = request.get("evidence", "notes")
    if "trackId" in request and (type(request["trackId"]) is not str or not request["trackId"]):
        raise ValueError("expected a track ID")
    if mode == "notes":
        events = _notes(data, score, start, end, request.get("trackId"))
    elif mode == "chart" and "trackId" not in request:
        events = _chart(data, start, end)
    else:
        raise ValueError("expected notes or global chart")
    bins = [[0] * 12 for _ in range(count)]
    bass = [128] * count
    budget = 2_000_000
    for onset, release, pitch in events:
        left, right = max(start, onset), min(end, release)
        if left >= right:
            continue
        for i in range((left - start) // step, (right - start - 1) // step + 1):
            budget -= 1
            if budget < 0:
                raise ValueError("too many note-window intersections")
            at = start + i * step
            bins[i][pitch % 12] += min(right, at + step) - max(left, at)
            bass[i] = min(bass[i], pitch)
    totals = [sum(column) for column in zip(*bins)]
    if sum(totals) > _MAX:
        raise ValueError("tick weights exceed JSON safe integer range")
    windows = []
    for i, weights in enumerate(bins):
        at = start + i * step
        windows.append(dict(startTick=at, endTick=min(at + step, end),
                            **_report(weights, bass[i] % 12 if bass[i] < 128 else None, limit)))
    return dict(sha256=hashlib.sha256(source).hexdigest(), ppq=core.ppq, evidence=mode,
                trackId=request.get("trackId"), windows=windows, weights=totals,
                scales=_rank(totals, None, limit, True))


def analyze(request: dict, *, project: bytes | None = None) -> dict:
    """Dispatch a versioned JSON request. Results are candidates on the source clock."""
    fields = {"capabilities": set(), "midi": {"values", "limit"}, "classes": {"values", "limit"},
              "project": {"startTick", "endTick", "windowTicks", "trackId", "evidence", "limit"}}
    if type(request) is not dict or request.get("version") != VERSION:
        raise ValueError("expected " + VERSION)
    op = request.get("op")
    if type(op) is not str or op not in fields or request.keys() - fields[op] - {"op", "version"}:
        raise ValueError("unknown operation or field")
    result = dict(version=VERSION, op=op)
    limit = _integer(request.get("limit", 5), 1, 132, "limit")
    if op == "capabilities":
        return dict(result, operations=list(fields), projectBound=project is not None,
                    chordTypes=list(_CHORDS), scaleTypes=list(_SCALES))
    if op == "project":
        return dict(result, **_project(request, project, limit))
    values = request.get("values")
    if type(values) is not list or not 1 <= len(values) <= 128:
        raise ValueError("expected 1..128 values")
    weights = [0] * 12
    for value in values:
        weights[_integer(value, 0, 127 if op == "midi" else 11, "pitch") % 12] = 1
    return dict(result, **_report(weights, min(values) % 12 if op == "midi" else None, limit))
