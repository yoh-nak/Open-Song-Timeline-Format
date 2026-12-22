"""Map written lyric lines to explicit Core voices and note alignments."""

from collections import defaultdict
import re
from xml.etree import ElementTree as ET

from . import SdkError

_LANGUAGE = "{http://www.w3.org/XML/1998/namespace}lang"


def _require(ok):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported lyric content or inconsistent note/verse binding.")


def _string(value):
    return (isinstance(value, str) and value.strip()
            and not re.search(r"[\x00-\x1f\ud800-\udfff\ufffe\uffff]", value))


def read_lines(note, note_id, lines):
    for lyric in note.findall("lyric"):
        text = lyric.find("text")
        _require(text is not None and _string(text.text))
        component = dict(kind="text", text=text.text)
        if lyric.find("syllabic") is not None:
            component["syllabic"] = lyric.findtext("syllabic")
        if _LANGUAGE in text.attrib:
            component["language"] = text.get(_LANGUAGE)
        line = dict(id=f"lyric:{len(lines)}", eventId=f"event:{note_id}:0",
                    verse=lyric.get("number", "1"), kind="text", components=[component])
        for field in ("name", "placement"):
            if field in lyric.attrib:
                line[field] = lyric.get(field)
        lines.append(line)


def vocal_data(score, lines):
    # The reviewed melody profile gives every note attack an event:<note>:0 ID.
    attacks = {f"event:{note['id']}:0": (track["id"], note["id"])
               for track in score["tracks"] for clip in track["clips"] for note in clip["notes"]}
    available = {e["id"] for e in score["notation"]["events"] if e["kind"] == "note"}
    grouped = {}
    seen = set()
    for i, line in enumerate(lines):
        _require(set(line) <= {"id", "eventId", "verse", "kind", "components", "name", "placement"}
                 and line["id"] == f"lyric:{i}" and line["kind"] == "text"
                 and isinstance(line["components"], list) and len(line["components"]) == 1)
        event, verse = line["eventId"], line["verse"]
        _require(event in attacks and event in available and _string(verse)
                 and (event, verse) not in seen and ("name" not in line or _string(line["name"]))
                 and ("placement" not in line or line["placement"] in ("above", "below")))
        seen.add((event, verse))
        component = line["components"][0]
        _require(set(component) <= {"kind", "text", "syllabic", "language"}
                 and component["kind"] == "text" and _string(component["text"])
                 and component.get("syllabic", "single") in ("single", "begin", "middle", "end")
                 and ("language" not in component or re.fullmatch(
                     r"[a-zA-Z]{2,8}(?:-[a-zA-Z0-9]{1,8})*", component["language"])))
        track, note = attacks[event]
        grouped.setdefault((track, verse), []).append((note, component["text"]))
    result = dict(documents=[], phrases=[], units=[], alignments=[])
    if grouped:
        result["voices"] = []
    for i, ((track, _), items) in enumerate(grouped.items()):
        doc, phrase, voice = f"doc:{i}", f"phrase:{i}", f"vocal:{i}"
        result["documents"].append(dict(id=doc))
        result["phrases"].append(dict(id=phrase, documentId=doc, text="".join(text for _, text in items)))
        result["voices"].append(dict(id=voice, trackId=track, documentId=doc))
        for j, (note, text) in enumerate(items):
            unit = f"unit:{i}:{j}"
            result["units"].append(dict(id=unit, phraseId=phrase, text=text))
            result["alignments"].append(dict(id=f"align:{i}:{j}", voiceId=voice, unitIds=[unit], noteIds=[note]))
    return result


def _core_lines(score):
    """Project one plain-text voice per track when no written verses exist."""
    lyrics = score["lyrics"]
    units = {u["id"]: u for u in lyrics["units"]}
    tracks = {v["trackId"] for v in lyrics["voices"]}
    _require(len(tracks) == len(lyrics["voices"]))
    by_note = {}
    for link in lyrics["alignments"]:
        _require(len(link["noteIds"]) == len(link["unitIds"]) == 1)
        note = link["noteIds"][0]
        _require(note not in by_note)
        by_note[note] = units[link["unitIds"][0]]["text"]
    lines = []
    for track in score["tracks"]:
        for clip in track["clips"]:
            for note in sorted(clip["notes"], key=lambda n: n["start"]):
                if note["id"] in by_note:
                    lines.append(dict(id=f"lyric:{len(lines)}", eventId=f"event:{note['id']}:0", verse="1",
                                      kind="text", components=[dict(kind="text", text=by_note[note["id"]])]))
    # Permit user IDs while requiring every field and reference to survive.
    canonical = vocal_data(score, lines)
    refs = {"documents": "documentId", "phrases": "phraseId", "voices": "voiceId", "units": "unitIds"}
    _require(lines and lyrics.keys() == canonical.keys())
    mapping = {}
    for key, rows in canonical.items():
        originals = lyrics[key]
        _require(len(originals) == len(rows) == len({r["id"] for r in originals}))
        for row, original in zip(rows, originals):
            _require(_string(original["id"]))
            if key in refs:
                mapping[refs[key], row["id"]] = original["id"]
            row["id"] = original["id"]
    for rows in canonical.values():
        for row in rows:
            for field in ("documentId", "phraseId", "voiceId"):
                if field in row:
                    row[field] = mapping[field, row[field]]
            if "unitIds" in row:
                row["unitIds"] = [mapping["unitIds", row["unitIds"][0]]]
    _require(lyrics == canonical)
    return lines


def detach_lines(score):
    """Check both lyric views before the exact instrumental score review."""
    notation = score["notation"]
    by_event = defaultdict(list)
    lines = []
    if "lyrics" in notation:
        lines = notation.pop("lyrics")
        _require(isinstance(lines, list) and lines and score["lyrics"] == vocal_data(score, lines))
    elif score["lyrics"]["alignments"]:
        lines = _core_lines(score)
    if lines:
        for line in lines:
            by_event[line["eventId"]].append(line)
        score["lyrics"] = dict(documents=[], phrases=[], units=[], alignments=[])
    return by_event


def write_lines(note, lines):
    for line in lines:
        lyric = ET.SubElement(note, "lyric", number=line["verse"])
        for key in ("name", "placement"):
            if key in line:
                lyric.set(key, line[key])
        component = line["components"][0]
        if "syllabic" in component:
            ET.SubElement(lyric, "syllabic").text = component["syllabic"]
        text = ET.SubElement(lyric, "text")
        text.text = component["text"]
        if "language" in component:
            text.set(_LANGUAGE, component["language"])
