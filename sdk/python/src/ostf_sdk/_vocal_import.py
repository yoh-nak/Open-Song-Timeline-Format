"""Checked import of the voices-v1 interchange subset, without external codecs."""
from hashlib import sha256
import json
from math import gcd, lcm
from xml.etree import ElementTree as ET

from . import ByteSequence
from ._json import parse_json
from ._validation import _inspect_edition_core
from ._vocal_arrangement import BLICK, LANE_LIMITS, LIMIT, NS, TARGETS, decode, project

CORE = "ostf@6.0.0"


def routes():
    return [dict(source=fmt, target=CORE, profile="voices-import-v1", options=[], maxLanes=LANE_LIMITS[fmt],
                 maxNotes=8192, constantTempo=False, meter="bar-boundary", codec="builtin")
            for fmt in TARGETS]


def checked_source(src, data, require):
    # Support only forms for which the existing writer has a matching projection.
    if src == "svp@113":
        raw = data.removesuffix(b"\0")
        parse_json(raw)
        obj = json.loads(raw)
        require(obj["version"] == 113, "invalid", "VERSION", "/version")
        require(not obj.get("library"), "unsupported", "LIBRARY", "/library")
        for i, t in enumerate(obj["tracks"]):
            ref = t["mainRef"]
            require(not t.get("groups") and not ref.get("isInstrumental") and
                    not ref.get("blickOffset") and not ref.get("pitchOffset"),
                    "unsupported", "GROUP", f"/tracks/{i}")
            require(ref["groupID"] == t["mainGroup"]["uuid"], "invalid", "GROUP_LINK", f"/tracks/{i}")
        return "Imported vocals"
    if src == "ustx@0.6":
        obj = {}
        for line in data.split(b"\n"):
            if not line.strip():
                continue
            key, sep, raw = line.partition(b":")
            require(sep and raw.strip() and not key.startswith(b" "), "unsupported", "USTX_FLOW", "/")
            key = key.decode("utf-8")
            require(key not in obj, "invalid", "DUPLICATE_KEY", "/"+key[:60])
            parse_json(raw)
            obj[key] = json.loads(raw)
        require(obj["ustx_version"] == "0.6" and obj["resolution"] == 480, "unsupported", "VERSION", "/")
        require(("time_signatures" in obj) != ("time_signature" in obj), "invalid", "METER", "/")
        require(not obj.get("wave_parts"), "unsupported", "AUDIO", "/wave_parts")
        require(len(obj["tracks"]) == len(obj["voice_parts"]) and all(
            type(p["track_no"]) is int and p["track_no"] == i and type(p["position"]) is int
            and p["position"] >= 0 for i, p in enumerate(obj["voice_parts"])),
            "unsupported", "PART_LAYOUT", "/voice_parts")
        for i, part in enumerate(obj["voice_parts"]):
            require(all(type(n["position"]) is int and n["position"] >= 0
                        and type(n["duration"]) is int and n["position"]+n["duration"] <= part["duration"]
                        for n in part["notes"]), "invalid", "PART_BOUNDS", f"/voice_parts/{i}")
        return obj["name"]
    require(b"<!DOCTYPE" not in data and b"<!ENTITY" not in data and b"\0" not in data,
            "invalid", "XML", "/")
    root = ET.fromstring(data.decode("utf-8-sig"))
    require(root.tag == "{"+NS+"}vsq4", "invalid", "VERSION", "/")
    for el in root.iter():
        require(el.tag.startswith("{"+NS+"}"), "unsupported", "NAMESPACE", "/")
        el.tag = el.tag.split("}", 1)[1]
    require(len(root.findall("masterTrack")) == 1, "invalid", "MASTER", "/masterTrack")
    master = root.find("masterTrack")
    require(master.findtext("resolution") == "480" and master.findtext("preMeasure") == "1",
            "unsupported", "CLOCK", "/masterTrack")
    require(not root.findall(".//wavPart") and not root.findall(".//cc"),
            "unsupported", "EXPRESSION_OR_AUDIO", "/")
    meters = master.findall("timeSig")
    require(meters and meters[0].findtext("m") == "0" and all(int(m.findtext("m")) > 1 for m in meters[1:]),
            "unsupported", "PREMEASURE", "/masterTrack/timeSig")
    num, den = int(meters[0].findtext("nu")), int(meters[0].findtext("de"))
    require(num > 0 and den > 0, "invalid", "METER", "/masterTrack/timeSig")
    lead = 1920*num//den
    for i, event in enumerate(master.findall("tempo")):
        pos = int(event.findtext("t"))
        require(pos == 0 if not i else pos > lead, "unsupported", "PREMEASURE", f"/masterTrack/tempo/{i}")
    for i, track in enumerate(root.findall("vsTrack")):
        parts = track.findall("vsPart")
        require(len(parts) == 1 and int(parts[0].findtext("t")) >= lead, "unsupported", "PART_LAYOUT", f"/vsTrack/{i}")
        end = int(parts[0].findtext("playTime"))
        for j, n in enumerate(parts[0].findall("note")):
            start = int(n.findtext("t"))
            require(start >= 0 and start+int(n.findtext("dur")) <= end,
                    "invalid", "PART_BOUNDS", f"/vsTrack/{i}/vsPart/note/{j}")
    return master.findtext("seqName") or "Imported vocals"


def convert(src, data, require, *, replay_limit=LIMIT):
    title = checked_source(src, data, require)
    tempos, meters, lanes = decode(src, data)
    require(tempos and meters and tempos[0][0] == meters[0][0] == 0, "invalid", "CLOCK", "/")
    require(1 <= len(lanes) <= LANE_LIMITS[src] and sum(len(notes) for _, notes in lanes) <= 8192,
            "limit", "LANES_OR_NOTES", "/tracks")
    scale = BLICK if src == "svp@113" else 480
    ppq = 480
    for value in [t for t, _ in tempos] + [p for _, notes in lanes for n in notes for p in n[:2]]:
        require(type(value) is int and 0 <= value <= 2**53-1, "invalid", "TICK", "/")
        ppq = lcm(ppq, scale//gcd(scale, value))
        require(ppq <= 960000, "unsupported", "OFF_GRID", "/")

    def ticks(value):
        return value * ppq // scale

    changes = []
    at = 0
    for i, (bar, n, d) in enumerate(meters):
        require(type(bar) is int and type(n) is int and type(d) is int and 1 <= n <= 32 and
                d in (1, 2, 4, 8, 16, 32), "invalid", "METER", f"/meter/{i}")
        if i:
            prev, num, den = meters[i-1]
            require(bar > prev, "invalid", "METER_ORDER", f"/meter/{i}")
            at += (bar-prev)*num*4*ppq//den
        changes.append(dict(at=at, numerator=n, denominator=d))
    timeline = dict(sections=[], meterChanges=changes,
                    tempoChanges=[dict(at=ticks(t), bpm=bpm) for t, bpm in tempos])
    duration = max(at, ticks(tempos[-1][0])) + 1
    lyrics = dict(documents=[], phrases=[], units=[], alignments=[], voices=[])
    tracks = []
    for i, (name, events) in enumerate(lanes):
        require(events, "unsupported", "EMPTY_VOICE", f"/tracks/{i}")
        tid, doc, voice, phrase = f"t{i}", f"d{i}", f"v{i}", f"p{i}"
        lyrics["documents"].append(dict(id=doc))
        lyrics["voices"].append(dict(id=voice, trackId=tid, documentId=doc))
        notes, words = [], []
        last = 0
        for j, event in enumerate(events):
            start, length, pitch, text = event[:4]
            path = f"/tracks/{i}/notes/{j}"
            require(start >= last and length > 0, "unsupported", "GATE", path)
            require(isinstance(text, str) and text.strip() and text.strip() == text, "unsupported", "LYRIC", path)
            last = start + length
            nid, uid = f"n{i}.{j}", f"u{i}.{j}"
            note = dict(id=nid, start=ticks(start), duration=ticks(length), pitch=pitch)
            if src == "vsqx@4":
                note["velocity"] = event[4]
            notes.append(note)
            words.append(text)
            lyrics["units"].append(dict(id=uid, phraseId=phrase, text=text))
            lyrics["alignments"].append(dict(id=f"a{i}.{j}", voiceId=voice, noteIds=[nid], unitIds=[uid]))
        lyrics["phrases"].append(dict(id=phrase, documentId=doc, text="".join(words)))
        duration = max(duration, ticks(last))
        tracks.append(dict(id=tid, name=name, trackType="melodic",
                           clips=[dict(id=f"c{i}", start=0, duration=ticks(last), notes=notes)]))
    timeline["duration"] = duration
    score = dict(format="OSTF", version="6.0.0", ppq=ppq, tracks=tracks, timeline=timeline,
                 lyrics=lyrics, song=dict(title=title), soundSlots=[], resources=[], harmony=dict(chords=[], scales=[]))
    output = json.dumps(score, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()
    require(len(output) <= LIMIT, "limit", "OUTPUT", "/")
    _inspect_edition_core(ByteSequence.capture(output, LIMIT))
    _, replay = project(output, CORE, src, None, {}, require, output_limit=replay_limit)
    require(decode(src, replay) == (tempos, meters, lanes), "failed", "ROUND_TRIP", "/")
    report = dict(profile="voices-import-v1", maxLanes=LANE_LIMITS[src], projectionChecked=True, sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), tracks=len(tracks), notes=len(lyrics["units"]),
                  ppq=ppq, notPreserved=["singer", "phonemes", "tuning", "mixer", "IDs", "part boundaries",
                                         "trailing silence", "lyric phrase grouping"])
    if src == "svp@113":
        report["notPreserved"].append("title")
    return dict(source=src, target=CORE, options={}, trackIds=None, report=report,
                warnings=[dict(code="VOCAL_NOTES_ONLY", path="/")]), output
