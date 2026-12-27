"""Lossy lead-sheet text for a selected lyric document."""
from collections import defaultdict
from hashlib import sha256
import json
from fractions import Fraction

from ._json import parse_json
from ._vocal_arrangement import SOURCES

TARGET = "chordpro@1"


def routes():
    return [dict(source=s, target=TARGET, options=["documentId"], profile="lead-sheet-v1") for s in SOURCES]


def convert(src, data, opts, require):
    parse_json(data)
    score = json.loads(data)
    require(score["format"] == "OSTF" and score["version"] == src.split("@")[1], "invalid", "BINDING", "/version")
    require(isinstance(opts, dict) and set(opts) <= {"documentId"}, "unsupported", "OPTION", "/options")
    song, timeline, lyrics = score["song"], score["timeline"], score["lyrics"]
    warnings = {}

    def warn(code, path):
        warnings.setdefault(code, dict(code=code, path=path))

    def clean(value, path):
        require(isinstance(value, str) and len(value) <= 65536, "invalid", "TEXT", path)
        text = "".join(" " if c in "{}[]\\\u2028\u2029" or ord(c) < 32 else c for c in value).strip()
        if text.startswith("#"):
            text = " " + text
        if text != value:
            warn("SANITIZED_TEXT", path)
        return text

    def tick(t, path):
        require(type(t) is int and 0 <= t <= 2**53-1, "invalid", "TICK", path)
        return t

    ppq = tick(score["ppq"], "/ppq")
    require(ppq, "invalid", "PPQ", "/ppq")
    meters = {}
    for m in timeline["meterChanges"]:
        at = tick(m["at"], "/timeline/meterChanges")
        n, d = m["numerator"], m["denominator"]
        require(type(n) is int and type(d) is int and 0 < n <= 255 and 0 < d <= 1024
                and not d & (d-1) and at not in meters, "invalid", "METER", "/timeline/meterChanges")
        meters[at] = (n, d)
    require(0 in meters, "unsupported", "METER_ORIGIN", "/timeline")
    if len(meters) > 1 or len(timeline["tempoChanges"]) > 1:
        warn("INITIAL_CLOCK_ONLY", "/timeline")
    title = clean(song["title"], "/song/title")
    header = [f"{{title: {title}}}"]
    key = song.get("key", {}).get("label")
    if key:
        key = clean(key, "/song/key").removesuffix(" major")
        if key.endswith(" minor"):
            key = key[:-6] + "m"
        header.append(f"{{key: {key}}}")
    header.append("{time: %d/%d}" % meters[0])
    if timeline["tempoChanges"]:
        tempo = timeline["tempoChanges"][0]
        bpm = tempo["bpm"]
        require(tempo["at"] == 0 and type(bpm) in (int, float) and 0 < bpm <= 1000, "invalid", "BPM", "/timeline")
        header.append(f"{{tempo: {bpm}}}")

    docs = {d["id"] for d in lyrics["documents"]}
    doc = opts.get("documentId", song.get("primaryLyricDocumentId"))
    if doc is None and len(docs) == 1:
        doc = next(iter(docs))
    require(not docs or doc in docs, "unsupported", "SELECT_DOCUMENT", "/options/documentId")
    require("documentId" not in opts or doc in docs, "invalid", "DOCUMENT", "/options/documentId")
    if len(docs) > 1:
        warn("EXCLUDED_DOCUMENTS", "/lyrics/documents")
    lines, comments = defaultdict(list), defaultdict(list)
    chords = score["harmony"]["chords"]
    for i, chord in enumerate(chords):
        path = f"/harmony/chords/{i}"
        label = clean(chord.get("label", ""), path)
        require(label, "unsupported", "CHORD_LABEL", path)
        lines[tick(chord["start"], path)].append(f"[{label}]")
    starts = {}
    for track in score["tracks"]:
        for clip in track["clips"]:
            if clip.get("enabled", True):
                for note in clip["notes"]:
                    if note.get("enabled", True):
                        starts[note["id"]] = clip["start"] + note["start"]
    phrases = {u["id"]: u["phraseId"] for u in lyrics["units"]}
    aligned = {}
    for link in lyrics["alignments"]:
        first = min((starts[k] for k in link["noteIds"] if k in starts), default=None)
        if first is not None:
            for unit in link["unitIds"]:
                pid = phrases[unit]
                aligned[pid] = min(first, aligned.get(pid, first))
    tail, count = [], 0
    for i, phrase in enumerate(lyrics["phrases"]):
        if phrase["documentId"] != doc:
            continue
        path = f"/lyrics/phrases/{i}"
        word = clean(phrase["text"], path)
        if not word:
            continue
        count += 1
        at = phrase.get("start", aligned.get(phrase["id"]))
        if at is None:
            warn("UNALIGNED_TEXT", path)
            tail.append(word)
        else:
            lines[tick(at, path)].append(word+" ")
    require(count or chords, "unsupported", "EMPTY_LEAD_SHEET", "/")
    for section in timeline["sections"]:
        at = tick(section["start"], "/timeline/sections")
        comments[at].append(clean(section["name"], "/timeline/sections"))

    chunks = ["\n".join(header)+"\n"]
    origin = timeline.get("barOrigin", 0)
    require(type(origin) is int, "invalid", "BAR_ORIGIN", "/timeline/barOrigin")
    last = None
    for at in sorted(set(lines) | set(comments) | set(meters)):
        if at in meters:
            num, den = meters[at]
            bar = Fraction(4*ppq*num, den)
            if at:
                origin = at
        if at not in lines and at not in comments:
            continue
        current = (origin, (at-origin)//bar)
        if current != last or comments[at]:
            chunks.append("\n")
        chunks.extend(f"{{comment: {text}}}\n" for text in comments[at])
        chunks.extend(lines[at])
        last = current
    output = ("".join(chunks)+"\n"+"".join(t+"\n" for t in tail)).encode()
    require(output.count(b"[") == output.count(b"]") == len(chords), "failed", "CHORD_COUNT", "/")
    report = dict(profile="lead-sheet-v1", sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), structureChecked=True, chords=len(chords),
                  phrases=count, documentId=doc, notPreserved=["note timing", "voicing", "audio", "pronunciation"])
    return dict(source=src, target=TARGET, trackIds=None, options=opts, warnings=list(warnings.values()),
                report=report), output
