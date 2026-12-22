"""MusicXML 4.0 score-partwise export of reviewed SDK melody scores."""

from collections import defaultdict
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import json
import re
from xml.etree import ElementTree as ET

from . import ByteSequence, SdkError
from ._json import parse_json
from ._notation_melody import _LIMIT, _review


def _unsupported():
    return SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a supported single-staff SDK melody score.")


def _score(data):
    # The melody reviewer rebuilds the entire score, including the playback/notation
    # bindings. Allow a custom title and initial BPM independently of its defaults.
    raw = ByteSequence.capture(data, _LIMIT).copy_bytes()
    parse_json(raw)  # Reject duplicate keys and unsafe numbers before json.loads.
    try:
        score = json.loads(raw, parse_float=Decimal)
        title = score["song"]["title"]
        bpm = score["timeline"]["tempoChanges"][0]["bpm"]
        if (not isinstance(title, str) or not title.strip() or len(title) > 256
                or re.search(r"[\x00-\x1f\ud800-\udfff\ufffe\uffff]", title)
                or type(bpm) not in (int, Decimal) or not 0 < bpm <= 1000
                or Decimal(bpm).as_tuple().exponent < -6):
            raise _unsupported()
        score["song"]["title"] = "Melody"
        score["timeline"]["tempoChanges"][0]["bpm"] = 120
        canonical = json.dumps(score, separators=(",", ":")).encode()
        _, _, _, _, _, plan, beams, meters, _, ending, repeats, jump, directions = _review(
            canonical, True, False, True)
    except (KeyError, IndexError, TypeError, ValueError, InvalidOperation, SdkError, RecursionError):
        raise _unsupported() from None
    if plan or beams or repeats or jump or any(directions) or ending != (0, "regular"):
        raise _unsupported()
    return score["notation"], title, format(Decimal(bpm), "f"), {row[0]: row[1:] for row in meters}


def _ticks(q):
    value, remainder = divmod(q["numerator"] * 480, q["denominator"])
    if remainder or value <= 0:
        raise _unsupported()
    return value


def _text(parent, name, value):
    ET.SubElement(parent, name).text = str(value)


def _note(bar, event, voice, chord, ties, tuplets):
    note = ET.SubElement(bar, "note")
    if chord:
        ET.SubElement(note, "chord")
    full = event.get("fullMeasureRest")
    if event["kind"] == "rest":
        ET.SubElement(note, "rest", {"measure": "yes"} if full else {})
    else:
        written = event["writtenPitch"]
        if not 0 <= written["octave"] <= 9 or written["alter"]["denominator"] != 1:
            raise _unsupported()
        pitch = ET.SubElement(note, "pitch")
        _text(pitch, "step", written["step"])
        if written["alter"]["numerator"]:
            _text(pitch, "alter", written["alter"]["numerator"])
        _text(pitch, "octave", written["octave"])
    _text(note, "duration", _ticks(event["durationQuarter"]))
    for kind in ties:
        ET.SubElement(note, "tie", type=kind)
    _text(note, "voice", voice)
    if not full:
        _text(note, "type", event["value"]["type"])
        for _ in range(event["value"]["dots"]):
            ET.SubElement(note, "dot")
    if modification := event["value"].get("timeModification"):
        timing = ET.SubElement(note, "time-modification")
        _text(timing, "actual-notes", modification["actual"])
        _text(timing, "normal-notes", modification["normal"])
    if "stem" in event:
        _text(note, "stem", event["stem"])
    if ties or tuplets:
        notation = ET.SubElement(note, "notations")
        for kind in ties:
            ET.SubElement(notation, "tied", type=kind)
        for kind in tuplets:
            element = ET.SubElement(notation, "tuplet", type=kind, number=str(voice))
            if kind == "start":
                element.set("bracket", "yes")
                element.set("show-number", "actual")


def _export_musicxml(data):
    notation, title, bpm, meters = _score(data)
    root = ET.Element("score-partwise", version="4.0")
    _text(ET.SubElement(root, "work"), "work-title", title)
    parts = ET.SubElement(root, "part-list")
    _text(ET.SubElement(parts, "score-part", id="P1"), "part-name", notation["parts"][0]["name"])
    part = ET.SubElement(root, "part", id="P1")
    events = defaultdict(list)
    for event in notation["events"]:
        events[event["measureId"], event["voiceId"]].append(event)
    starts, stops = set(), set()
    tuplets = defaultdict(list)
    for span in notation["spans"]:
        if span["kind"] == "tuplet":
            for kind in ("start", "end"):
                tuplets[span[kind]["eventId"]].append("start" if kind == "start" else "stop")
            continue
        if span["kind"] != "tie":
            raise _unsupported()
        starts.add(span["start"]["eventId"])
        stops.add(span["end"]["eventId"])
    for i, measure in enumerate(notation["measures"]):
        bar = ET.SubElement(part, "measure", number=measure["label"])
        if measure.get("implicit"):
            bar.set("implicit", "yes")
        if i in meters:
            attributes = ET.SubElement(bar, "attributes")
            if i == 0:
                _text(attributes, "divisions", 480)
            meter = meters[i]
            time = ET.SubElement(attributes, "time")
            _text(time, "beats", "+".join(map(str, meter[2])) if len(meter) == 3 else meter[0])
            _text(time, "beat-type", meter[1])
            if i == 0:
                clef = ET.SubElement(attributes, "clef")
                _text(clef, "sign", "G")
                _text(clef, "line", 2)
                direction = ET.SubElement(bar, "direction")
                mark = ET.SubElement(ET.SubElement(direction, "direction-type"), "metronome")
                _text(mark, "beat-unit", "quarter")
                _text(mark, "per-minute", bpm)
                ET.SubElement(direction, "sound", tempo=str(bpm))
        for number, voice in enumerate(notation["voices"], 1):
            if number > 1:
                _text(ET.SubElement(bar, "backup"), "duration", _ticks(measure["durationQuarter"]))
            previous = None
            for event in events[measure["id"], voice["id"]]:
                group = event.get("chordGroup")
                ties = [kind for kind, ids in (("stop", stops), ("start", starts)) if event["id"] in ids]
                _note(bar, event, number, group is not None and group == previous, ties, tuplets[event["id"]])
                previous = group
    output = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    return output, {"reportVersion": 1, "operation": "export-musicxml", "musicXmlVersion": "4.0",
                    "measures": len(notation["measures"]), "voices": len(notation["voices"]),
                    "sourceSha256": sha256(data).hexdigest(), "outputSha256": sha256(output).hexdigest()}
