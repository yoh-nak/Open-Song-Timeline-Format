"""SMF 0/1 event interchange. Never open MIDI ports or execute SysEx."""
from hashlib import sha256
import json
import struct

from ._json import parse_json
from ._note_exchange import LIMIT

NOTES = "midi-notes@1"
MODEL = "midi-events@1"
FILES = ("smf@0", "smf@1")
PAIRS = tuple((s, t) for f in FILES for s, t in ((f, MODEL), (MODEL, f)))
MAX_EVENTS = 65536
MAX_NOTES = (MAX_EVENTS-1)//2


def routes():
    return [dict(source=s, target=t, options=[], profile="midi-events-v1", maxTracks=256,
                 maxEvents=MAX_EVENTS, ppq=[1, 32767], constantTempo=False) for s, t in PAIRS] + [
        dict(source=NOTES, target="smf@1", options=[], profile="midi-notes-v1", maxTracks=1,
             maxNotes=MAX_NOTES, ppq=[1, 32767], maxTick=0x0fffffff, defaultVelocity=92,
             defaultChannel=1, conductor=False)]


def vlq(value):
    result = [value & 127]
    while value > 127:
        value >>= 7
        result.append(128 | (value & 127))
    return bytes(reversed(result))


def size(status):
    return 1 if 0xc0 <= status < 0xe0 else 2


def decode(data, fmt, require):
    require(len(data) >= 14 and data[:8] == b"MThd\x00\x00\x00\x06", "invalid", "HEADER", "/")
    kind, count, ppq = struct.unpack_from(">HHH", data, 8)
    require(kind == fmt, "invalid", "FORMAT", "/format")
    require(0 < ppq < 32768, "unsupported" if ppq else "invalid", "PPQ", "/ppq")
    require(count > 0 and (fmt or count == 1), "invalid", "TRACKS", "/tracks")
    require(count <= 256, "limit", "TRACKS", "/tracks")
    tracks = []
    pos, total = 14, 0
    for i in range(count):
        path = f"/tracks/{i}"
        require(pos+8 <= len(data) and data[pos:pos+4] == b"MTrk", "invalid", "CHUNK", path)
        end = pos + 8 + int.from_bytes(data[pos+4:pos+8], "big")
        pos += 8
        require(end <= len(data), "invalid", "TRUNCATED", path)

        def take(n):
            nonlocal pos
            require(pos+n <= end, "invalid", "TRUNCATED", path)
            pos += n
            return data[pos-n:pos]

        def delta():
            value = 0
            for _ in range(4):
                b = take(1)[0]
                value = (value << 7) | (b & 127)
                if b < 128:
                    return value
            require(False, "invalid", "VLQ", path)

        events = []
        tick = 0
        running = None
        while pos < end:
            path = f"/tracks/{i}/{len(events)}"
            total += 1
            require(total <= MAX_EVENTS, "limit", "EVENTS", path)
            tick += delta()
            b = take(1)[0]
            if b < 128:
                require(running is not None, "invalid", "RUNNING_STATUS", path)
                pos -= 1
                b = running
            running = b if b < 240 else None
            event = dict(tick=tick, status=b)
            if b == 255:
                event["meta"] = take(1)[0]
            require(b < 240 or b in (240, 247, 255), "unsupported", "STATUS", path)
            event["data"] = take(delta() if b >= 240 else size(b)).hex()
            events.append(event)
            if event.get("meta") == 47:
                require(pos == end, "invalid", "AFTER_END", path)
        require(events and events[-1].get("meta") == 47, "invalid", "END_TRACK", path)
        tracks.append(events)
    require(pos == len(data), "invalid", "TRAILING", "/")
    return dict(version=1, format=fmt, ppq=ppq, tracks=tracks)


def encode(model, fmt, require, *, running_status=False):
    def check(ok, path):
        require(ok, "invalid", "MIDI_VALUE", path)

    check(set(model) == {"version", "format", "ppq", "tracks"} and type(model["version"]) is int
          and model["version"] == 1 and type(model["format"]) is int and model["format"] == fmt, "/format")
    tracks, ppq = model["tracks"], model["ppq"]
    check(type(ppq) is int and 1 <= ppq <= 32767, "/ppq")
    check(isinstance(tracks, list) and 1 <= len(tracks) <= 256 and (fmt or len(tracks) == 1), "/tracks")
    raw = bytearray(struct.pack(">4sIHHH", b"MThd", 6, fmt, len(tracks), ppq))
    count = 0
    for i, events in enumerate(tracks):
        check(isinstance(events, list) and events, f"/tracks/{i}")
        count += len(events)
        require(count <= MAX_EVENTS, "limit", "EVENTS", "/tracks")
        last = 0
        chunk = bytearray()
        previous_status = None
        for j, event in enumerate(events):
            path = f"/tracks/{i}/{j}"
            tick, status, text = event["tick"], event["status"], event["data"]
            check(type(tick) is int and 0 <= tick-last < 2**28, path)
            check(type(status) is int and (128 <= status < 240 or status in (240, 247, 255)), path)
            fields = {"tick", "status", "data"}
            if status == 255:
                fields.add("meta")
            check(set(event) == fields and isinstance(text, str) and len(text) % 2 == 0
                  and all(c in "0123456789abcdef" for c in text), path)
            payload = bytes.fromhex(text)
            chunk += vlq(tick-last)
            # Running status is local to one MTrk. Meta and SysEx cancel it.
            if not running_status or status != previous_status:
                chunk.append(status)
            previous_status = status if status < 240 else None
            last = tick
            meta = event.get("meta")
            if status == 255:
                check(type(meta) is int and 0 <= meta <= 127, path)
                check(len(payload) == {0: 2, 32: 1, 33: 1, 47: 0, 81: 3, 84: 5,
                                       88: 4, 89: 2}.get(meta, len(payload)), path)
                check(meta != 81 or any(payload), path)
                check(meta != 88 or payload[0] > 0, path)
                chunk.append(meta)
            check((meta == 47) == (j == len(events)-1), path)
            if status < 240:
                check(len(payload) == size(status) and max(payload) < 128, path)
            else:
                chunk += vlq(len(payload))
            chunk += payload
        raw += b"MTrk" + len(chunk).to_bytes(4, "big") + chunk
    return bytes(raw)


def _note_track(data, require, budget):
    """Encode one unsaved PPQ performance. Keep stable note-off priority on retrigger."""
    parse_json(data)
    doc = json.loads(data)
    require(isinstance(doc, dict) and set(doc) == {"version", "ppq", "notes"}
            and type(doc["version"]) is int and doc["version"] == 1, "invalid", "NOTE_MODEL", "/")
    ppq, notes = doc["ppq"], doc["notes"]
    require(type(ppq) is int and 1 <= ppq <= 32767, "invalid", "PPQ", "/ppq")
    require(isinstance(notes, list) and notes, "invalid", "NOTES", "/notes")
    require(len(notes) <= MAX_NOTES, "limit", "NOTES", "/notes")
    events, warnings, active = [], [], {}
    defaults = 0
    for i, note in enumerate(notes):
        path = f"/notes/{i}"
        require(isinstance(note, dict) and {"startTick", "endTick", "pitch"} <= set(note)
                and set(note) <= {"startTick", "endTick", "pitch", "velocity", "channel", "releaseVelocity"},
                "invalid", "NOTE", path)
        start, stop = note["startTick"], note["endTick"]
        require(type(start) is int and type(stop) is int and 0 <= start < stop <= 0x0fffffff,
                "invalid", "NOTE_TIME", path)
        for key, low, high in (("pitch", 0, 127), ("velocity", 1, 127), ("channel", 1, 16),
                               ("releaseVelocity", 0, 127)):
            if key in note:
                require(type(note[key]) is int and low <= note[key] <= high, "invalid", "RANGE", path+"/"+key)
        channel, pitch = note.get("channel", 1)-1, note["pitch"]
        if "velocity" not in note:
            if not defaults:
                warnings.append(dict(code="DEFAULT_VELOCITY", path=path+"/velocity"))
            defaults += 1
        events.append((start, 1, i, channel, pitch, note.get("velocity", 92)))
        events.append((stop, 0, i, channel, pitch, note.get("releaseVelocity", 0)))
    stream = []
    for tick, on, i, channel, pitch, velocity in sorted(events):
        key = channel, pitch
        if on:
            require(key not in active, "unsupported", "NOTE_OVERLAP", f"/notes/{i}")
            active[key] = i
        else:
            del active[key]
        stream.append(dict(tick=tick, status=(144 if on else 128)+channel, data=bytes([pitch, velocity]).hex()))
    end = stream[-1]["tick"]
    stream.append(dict(tick=end, status=255, meta=47, data=""))
    model = dict(version=1, format=1, ppq=ppq, tracks=[stream])
    output = encode(model, 1, require)
    require(len(output) <= budget, "limit", "OUTPUT", "/")
    require(decode(output, 1, require) == model, "failed", "READBACK", "/tracks")
    report = dict(profile="midi-notes-v1", projectionChecked=True, sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), tracks=1, notes=len(notes), events=len(stream),
                  ppq=ppq, endTick=end, defaultedVelocities=defaults, conductorOmitted=True, notPreserved=[])
    return dict(source=NOTES, target="smf@1", trackIds=None, options={}, warnings=warnings, report=report), output


def convert(src, dst, data, require, budget=LIMIT):
    if src == NOTES and dst == "smf@1":
        return _note_track(data, require, budget)
    fmt = FILES.index(src if src != MODEL else dst)
    if src == MODEL:
        parse_json(data)
        model = json.loads(data)
    else:
        model = decode(data, fmt, require)
    raw = encode(model, fmt, require)
    require(decode(raw, fmt, require) == model, "failed", "READBACK", "/tracks")
    output = raw if dst != MODEL else json.dumps(model, separators=(",", ":")).encode()
    require(len(output) <= budget, "limit", "OUTPUT", "/")
    warnings = [dict(code="NORMALIZED_ENCODING", path="/tracks")]
    for i, track in enumerate(model["tracks"]):
        for j, event in enumerate(track):
            if event["status"] in (240, 247):
                warnings.append(dict(code="OPAQUE_SYSEX", path=f"/tracks/{i}/{j}"))
                break
        if len(warnings) > 1:
            break
    report = dict(profile="midi-events-v1", projectionChecked=True, sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), tracks=len(model["tracks"]), ppq=model["ppq"],
                  events=sum(map(len, model["tracks"])), notPreserved=["running status", "VLQ encoding"])
    return dict(source=src, target=dst, trackIds=None, options={}, warnings=warnings, report=report), output
