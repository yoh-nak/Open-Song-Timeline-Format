"""Experimental wire adapter for a bounded OSTF 6.0.0 source-timeline subset."""
import base64
from bisect import bisect_right
from dataclasses import asdict, replace
from fractions import Fraction
import hashlib
import json
import math

from ._validation import read_core_lyric_window, read_core_phoneme_window

_PROTOCOL = "offline-singing/0.1"
_RATE = 48000


def _require(ok, message):
    if not ok:
        raise ValueError(message)


def _clock(score, *, rate=_RATE):
    """Accumulate rational segment lengths, rounding once on the output clock."""
    ppq = score["ppq"]
    tempos = score["timeline"]["tempoChanges"]
    _require(type(rate) is int and rate > 0 and type(ppq) is int and ppq > 0
             and isinstance(tempos, list) and 0 < len(tempos) <= 256, "clock")
    ticks, elapsed, speeds = [], [], []
    for item in tempos:
        _require(isinstance(item, dict) and set(item) == {"at", "bpm"},
                 "ordered constant tempo segments required")
        t, bpm = item["at"], item["bpm"]
        _require(type(t) is int and
                 (t > ticks[-1] if ticks else t == 0) and type(bpm) in (int, float)
                 and 1 <= bpm <= 1000, "ordered constant tempo segments required")
        elapsed.append(elapsed[-1] + (t - ticks[-1]) * speeds[-1] if ticks else Fraction(0))
        speeds.append(Fraction(60 * rate, ppq) / Fraction(str(bpm)))
        ticks.append(t)

    def frame(t):
        _require(type(t) is int and 0 <= t <= 2**53 - 1, "invalid score tick")
        index = bisect_right(ticks, t) - 1
        return round(elapsed[index] + (t - ticks[index]) * speeds[index])

    return frame


_HOLD_VOWELS = frozenset(("a", "i", "u", "e", "o", "ɯ", "ɑ", "y", "ɛ"))


def _expand_hold(event, links, notes, clip_start, reserved):
    """Project one explicitly selected whole-run IPA vowel into note-local events."""
    _require(event.note_id is None and event.alphabet == "ipa" and event.namespace is None
             and event.symbol in _HOLD_VOWELS,
             "hold requires an unassigned supported IPA vowel: " + event.id)
    matches = [link for link in links if event.unit_id in link.unit_ids]
    _require(len(matches) == 1 and len(matches[0].unit_ids) == 1,
             "hold requires a dedicated lyric alignment: " + event.id)
    link = matches[0]
    by_id = {note["id"]: note for note in notes}
    _require(len(link.note_ids) >= 2 and all(k in by_id for k in link.note_ids),
             "hold requires multiple local notes: " + event.id)
    # A short input can otherwise replicate a long source identifier thousands of times.
    repeated_bytes = len((event.id + event.unit_id).encode("utf-8")) * len(link.note_ids)
    _require(repeated_bytes <= 1048576, "hold identifier expansion exceeds preview limit")
    path = [by_id[k] for k in link.note_ids]
    _require(event.start_tick == path[0]["startTick"] and event.end_tick == path[-1]["endTick"]
             and all(a["endTick"] == b["startTick"] for a, b in zip(path, path[1:])),
             "hold boundaries must match contiguous notes: " + event.id)
    projected = []
    for i, note in enumerate(path):
        identifier = f"{event.id}.hold.{i}"
        _require(identifier not in reserved, "hold event ID collision: " + identifier)
        reserved.add(identifier)
        projected.append(replace(event, id=identifier, note_id=note["id"],
                                 clip_offset_tick=note["startTick"] - clip_start,
                                 start_tick=note["startTick"], end_tick=note["endTick"],
                                 order=event.order if i == 0 else None))
    audit = dict(sourceEventId=event.id, symbol=event.symbol, unitId=event.unit_id,
                 alignmentId=link.id, noteIds=list(link.note_ids), eventIds=[e.id for e in projected],
                 ticks=[event.start_tick] + [e.end_tick for e in projected],
                 frames=[path[0]["startFrame"]] + [note["endFrame"] for note in path])
    return projected, audit


def _requests(source):
    return _project_score(source)[0]


def _voice_frame_count(request, first):
    """Keep both the last note gate and any phoneme extending beyond it."""
    return max(item["endFrame"] for key in ("notes", "phonemes") for item in request[key]) - first


def _project_score(source, holds=(), start_frame=None, voice_ends=False):
    pending = set()
    for voice_id, event_id in holds:
        _require(isinstance(voice_id, str) and voice_id and isinstance(event_id, str) and event_id
                 and (voice_id, event_id) not in pending, "invalid or duplicate hold selection")
        pending.add((voice_id, event_id))
    expansions = {}
    _require(len(source) <= 1048576, "score too large")
    score = json.loads(source)
    _require(score["format"] == "OSTF" and score["version"] == "6.0.0", "expected Core 6.0.0")
    frame = _clock(score)
    end = score["timeline"]["duration"]
    lyrics = score["lyrics"]
    units = {u["id"]: u for u in lyrics["units"]}
    tracks = {t["id"]: t for t in score["tracks"]}
    requests = []
    bounds = []
    _require(1 <= len(lyrics["voices"]) <= 8, "expected 1–8 lyric voices")
    for voice in lyrics["voices"]:
        vid, tid = voice["id"], voice["trackId"]
        clips = tracks[tid]["clips"]
        _require(len(clips) == 1, "one clip per vocal track required")
        clip = clips[0]
        start = clip["start"]
        performances = [p for p in clip["vocalPerformances"] if p["voiceId"] == vid]
        _require(len(performances) == 1, "one performance per voice required")
        perf = performances[0]
        _require(not any(perf.get(k) for k in ("techniques", "breathEvents", "expressionCurves")),
                 "unsupported vocal controls")
        window = read_core_lyric_window(source, tid, 0, end, 1048576, 200000)
        events = read_core_phoneme_window(source, vid, clip["id"], 0, end, 1048576, 200000)
        links = [a for a in window.alignments if a.voice_id == vid]
        ids = {n for a in links for n in a.note_ids}
        _require(ids and ids == set(perf.get("noteIds", ids)), "unresolved note ownership")
        notes = []
        for n in sorted(window.notes, key=lambda n: n.start_tick):
            if n.id not in ids:
                continue
            _require(n.clip_id == clip["id"] and type(n.pitch) is int and 0 <= n.pitch <= 127
                     and n.probability == 1 and n.end_tick <= end, "unsupported note")
            a, b = frame(n.start_tick), frame(n.end_tick)
            _require(a < b and (not notes or notes[-1]["endFrame"] <= a), "overlapping or empty gate")
            notes.append(dict(id=n.id, midi=n.pitch, startTick=n.start_tick, endTick=n.end_tick,
                              startFrame=a, endFrame=b))
            bounds.extend((a, b))
        _require(len(notes) == len(ids), "missing note")
        curves = perf.get("pitchCurves", [])
        for curve in curves:
            _require(curve["targetNoteId"] in ids and curve["unit"] == "cents" and
                     curve["interpolation"] in ("step", "linear") and curve["points"], "invalid pitch curve")
            last = -1
            samples = []
            for point in curve["points"]:
                t = start + point["at"]
                _require(type(point["at"]) is int and last < t <= end and
                         type(point["value"]) in (int, float) and math.isfinite(point["value"])
                         and abs(point["value"]) <= 2400, "curve point outside preview limits")
                if last >= 0 and curve["interpolation"] == "linear":
                    for tempo in score["timeline"]["tempoChanges"]:
                        split = tempo["at"]
                        if last < split < t:
                            v = samples[-1]["value"]
                            value = v + (point["value"] - v) * (split - last) / (t - last)
                            samples.append(dict(at=split-start, frame=frame(split), value=value, derived=True))
                            last = split
                samples.append(dict(**point, frame=frame(t)))
                last = t
            _require(all(a["frame"] < b["frame"] for a, b in zip(samples, samples[1:])),
                     "pitch points collapse at output rate")
            curve["points"] = samples
        phones = []
        _require(events and len(events) == len(perf["phonemeEvents"]), "explicit timing required")
        if pending:
            reserved = {e.id for e in events}
            expanded = []
            for event in events:
                key = (vid, event.id)
                if key not in pending:
                    expanded.append(event)
                    continue
                pending.remove(key)
                parts, audit = _expand_hold(event, links, notes, start, reserved)
                expanded.extend(parts)
                expansions.setdefault(vid, []).append(audit)
            events = expanded
        for e in events:
            candidates = {n for link in links if e.unit_id in link.unit_ids for n in link.note_ids}
            if e.note_id is not None:
                candidates &= {e.note_id}
            _require(len(candidates) == 1, "ambiguous phoneme-to-note link: " + e.id)
            a, b = frame(e.start_tick), frame(e.end_tick)
            _require(e.end_tick <= end and a < b and (not phones or phones[-1]["endFrame"] <= a),
                     "overlapping or empty phoneme")
            phones.append(dict(**asdict(e), resolvedNoteId=next(iter(candidates)), startFrame=a, endFrame=b))
            bounds.extend((a, b))
        _require({p["resolvedNoteId"] for p in phones} == ids, "untimed note")
        requests.append(dict(protocol=_PROTOCOL, sourceSha256=hashlib.sha256(source).hexdigest(),
                             ppq=score["ppq"], tempos=score["timeline"]["tempoChanges"],
                             voice=voice, clipId=clip["id"], clipStartTick=start, performanceId=perf["id"],
                             notes=notes, alignments=[asdict(a) for a in links],
                             units=[units[k] for k in sorted({u for a in links for u in a.unit_ids})],
                             phonemes=phones, pitchCurves=curves))
    earliest = min(bounds)
    first = earliest if start_frame is None else start_frame
    _require(type(first) is int and 0 <= first <= earliest,
             f"start frame must be an integer from 0 to {earliest} to preserve all notes and phonemes")
    count = max(bounds) - first
    _require(first + count <= 2**53 - 1 and count <= 30 * _RATE, "30 second preview limit")
    for request in requests:
        length = _voice_frame_count(request, first) if voice_ends else count
        request["pcm"] = dict(startFrame=first, frameCount=length, rateHz=_RATE, channels=1, format="s16le")
        request["requestId"] = hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest()
    _require(not pending, f"unknown hold selection: {sorted(pending)}")
    return requests, expansions


def _accept(request, reply):
    for key in ("protocol", "requestId", "pcm"):
        _require(reply[key] == request[key], "response mismatch: " + key)
    _require(reply["voiceId"] == request["voice"]["id"], "wrong voice")
    pcm = base64.b64decode(reply["audio"], validate=True)
    _require(len(pcm) == 2 * request["pcm"]["frameCount"], "wrong PCM length")
    events = {e["id"]: e for e in request["phonemes"]}
    inventory = reply["supportedIPA"]
    _require(isinstance(inventory, list) and all(isinstance(s, str) and s for s in inventory),
             "missing IPA inventory")
    expected = {k for k, e in events.items() if e["alphabet"] != "ipa" or e["symbol"] not in inventory}
    origin = request["pcm"]["startFrame"]
    cursor = 0
    for event in request["phonemes"]:
        offset = 2 * (event["startFrame"] - origin)
        _require(not any(pcm[cursor:offset]), "unexpected PCM in gap")
        cursor = 2 * (event["endFrame"] - origin)
    _require(not any(pcm[cursor:]), "unexpected PCM after final event")
    unsupported = []
    for diagnostic in reply["diagnostics"]:
        event = events.get(diagnostic["eventId"])
        _require(event and diagnostic["code"] == "unsupported-phoneme" and
                 diagnostic["action"] == "silence" and diagnostic["symbol"] == event["symbol"]
                 and diagnostic["alphabet"] == event["alphabet"], "unbound diagnostic")
        unsupported.append(event["id"])
        start = request["pcm"]["startFrame"]
        _require(not any(pcm[2*(event["startFrame"]-start):2*(event["endFrame"]-start)]),
                 "unsupported event was not muted")
    _require(len(unsupported) == len(set(unsupported)), "duplicate diagnostic")
    _require(set(unsupported) == expected, "incorrect unsupported phoneme coverage")
    return pcm
