"""MusicXML 4.0 score-partwise export of reviewed SDK melody scores."""

from collections import defaultdict
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import json
import re
from xml.etree import ElementTree as ET

from . import ByteSequence, SdkError, _musicxml_drums as drums
from ._json import parse_json
from ._musicxml_lyrics import detach_lines, write_lines
from ._musicxml_keys import detach_keys, staff_interval, report_intervals
from ._musicxml_parts import _check, _split_scores
from ._notation_melody import _LIMIT, _meter_map, _review


def _unsupported():
    return SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a supported SDK melody or piano score.")


def _score(data, *, allow_percussion=False):
    """Keep the existing print projection closed to unrendered key signatures."""
    notation, lyrics, title, keys, bpm, meters = _xml_score(data)
    if keys or ("instruments" in notation and not (allow_percussion and notation.get("_midiKeys"))) or staff_interval(notation):
        raise _unsupported()
    return notation, lyrics, title, bpm, meters


def _technical(event):
    value = event.pop("technical")
    if (event["kind"] != "note" or not isinstance(value, dict) or not value
            or set(value) - {"fingerings", "stringNumber", "fret"}):
        raise _unsupported()
    if "fingerings" in value:
        fingers = value["fingerings"]
        if (not isinstance(fingers, list) or not 1 <= len(fingers) <= 16
                or any(not isinstance(s, str) or not s.strip() or len(s) > 64
                       or re.search(r"[\x00-\x1f\ud800-\udfff\ufffe\uffff]", s) for s in fingers)):
            raise _unsupported()
    if "stringNumber" in value or "fret" in value:
        if (type(value.get("stringNumber")) is not int or not 1 <= value["stringNumber"] <= 64
                or type(value.get("fret")) is not int or not 0 <= value["fret"] <= 255):
            raise _unsupported()
    return value


def _xml_score(data):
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
        notation = score["notation"]
        piano = len(notation["staves"]) == 2
        name = notation["parts"][0]["name"]
        if (not isinstance(name, str) or not name.strip() or len(name) > 256
                or re.search(r"[\x00-\x1f\ud800-\udfff\ufffe\uffff]", name)):
            raise _unsupported()
        notation["parts"][0]["name"] = "Piano" if piano else "Melody"
        lyrics = detach_lines(score)
        keys = detach_keys(score)
        # Review the timing and pitch model independently of written playing indications.
        technical = [(e, _technical(e)) for e in notation["events"] if "technical" in e]
        reviewed, kit = drums.review_copy(score) if "instruments" in notation else (score, None)
        canonical = json.dumps(reviewed, separators=(",", ":")).encode()
        _, _, _, _, _, plan, _, meters, _, ending, repeats, jump, directions = _review(
            canonical, True, True, True, percussion=bool(kit))
        if kit:
            if technical:
                raise _unsupported()
            notation["_midiKeys"] = kit
        for event, value in technical:
            event["technical"] = value
        notation["parts"][0]["name"] = name
    except (KeyError, IndexError, TypeError, ValueError, ZeroDivisionError, InvalidOperation, SdkError, RecursionError):
        raise _unsupported() from None
    # Reviewed written rest groups (slot 7) are fully encoded by the rest events.
    if directions[6]:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "MusicXML cannot retain manual tie split ownership. No output written.")
    if keys:
        if not plan or plan[0] != [(i, v[0]) for i, v in keys.items()]:
            raise _unsupported()
    elif plan and (plan[0] or not plan[2]):
        raise _unsupported()
    if repeats or jump or any(directions[:6] + directions[8:]) or ending != (0, "regular"):
        raise _unsupported()
    return score["notation"], lyrics, title, keys, format(Decimal(bpm), "f"), {row[0]: row[1:] for row in meters}


def _ticks(q):
    value, remainder = divmod(q["numerator"] * 480, q["denominator"])
    if remainder or value <= 0:
        raise _unsupported()
    return value


def _text(parent, name, value):
    ET.SubElement(parent, name).text = str(value)


def _beam_marks(notation):
    # A chord shares one stem. Emit beam marks on its first written member.
    events = {e["id"]: e for e in notation["events"]}
    marks = defaultdict(list)
    for span in notation["spans"]:
        if span["kind"] != "beam":
            continue
        heads = []
        previous = None
        for key in span["eventIds"]:
            chord = events[key].get("chordGroup")
            if chord is None or chord != previous:
                heads.append(key)
            previous = chord
        for index, key in enumerate(heads):
            if "beamHook" in span:
                value = span["beamHook"] + " hook"
            else:
                value = "begin" if index == 0 else "end" if index == len(heads) - 1 else "continue"
            marks[key].append((span["beamLevel"], value))
    return marks


def _note(bar, event, voice, chord, ties, tuplets, piano, beams):
    note = ET.SubElement(bar, "note")
    if chord:
        ET.SubElement(note, "chord")
    full = event.get("fullMeasureRest")
    if event["kind"] == "rest":
        ET.SubElement(note, "rest", {"measure": "yes"} if full else {})
    elif event["kind"] == "unpitched":
        tone = ET.SubElement(note, "unpitched")
        _text(tone, "display-step", event["unpitched"]["displayStep"])
        _text(tone, "display-octave", event["unpitched"]["displayOctave"])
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
    if event["kind"] == "unpitched":
        ET.SubElement(note, "instrument", id=event["unpitched"]["instrumentId"])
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
    if "notehead" in event:
        _text(note, "notehead", event["notehead"])
    if piano:
        _text(note, "staff", 2 if event["staffId"] == "bass" else 1)
    for level, value in beams:
        ET.SubElement(note, "beam", number=str(level)).text = value
    if ties or tuplets or "technical" in event:
        notation = ET.SubElement(note, "notations")
        for kind in ties:
            ET.SubElement(notation, "tied", type=kind)
        for kind in tuplets:
            element = ET.SubElement(notation, "tuplet", type=kind, number=str(voice))
            if kind == "start":
                element.set("bracket", "yes")
                element.set("show-number", "actual")
        if "technical" in event:
            value = event["technical"]
            tech = ET.SubElement(notation, "technical")
            for finger in value.get("fingerings", []):
                _text(tech, "fingering", finger)
            if "stringNumber" in value:
                _text(tech, "string", value["stringNumber"])
                _text(tech, "fret", value["fret"])


def _spell_pickup(bar, ticks, meter):
    """Give a silent pickup explicit beat lengths instead of a nominal full-bar rest."""
    bars, _ = _meter_map(1, [(0, *meter)], ticks, (0, "regular"))
    values = {240: "eighth", 480: "quarter", 720: "quarter"}
    items = []
    for item in bar:
        rest = item.find("rest")
        # Only normalize the exact earlier SDK spelling. Never remove unknown XML.
        if (item.tag != "note" or rest is None or rest.attrib != {"measure": "yes"}
                or len(rest) or (rest.text or "").strip() or item.findtext("duration") != str(ticks)
                or [e.tag for e in item] not in (["rest", "duration", "voice"], ["rest", "duration", "voice", "staff"])
                or item.attrib or any(e.attrib or len(e) for e in item[1:])):
            items.append(item)
            continue
        start = 0
        for stop in bars[0].ends:
            length = stop - start
            note = ET.Element("note")
            ET.SubElement(note, "rest", measure="no")
            _text(note, "duration", length)
            _text(note, "voice", item.findtext("voice"))
            _text(note, "type", values[length])
            if length == 720:
                ET.SubElement(note, "dot")
            if item.find("staff") is not None:
                _text(note, "staff", item.findtext("staff"))
            items.append(note)
            start = stop
    bar[:] = items


def _export_part(data):
    notation, lyrics, title, keys, bpm, meters = _xml_score(data)
    piano = len(notation["staves"]) == 2
    root = ET.Element("score-partwise", version="4.0")
    _text(ET.SubElement(root, "work"), "work-title", title)
    parts = ET.SubElement(root, "part-list")
    _text(ET.SubElement(parts, "score-part", id="P1"), "part-name", notation["parts"][0]["name"])
    if "_midiKeys" in notation:
        drums.write(parts[0], notation, notation.pop("_midiKeys"))
    part = ET.SubElement(root, "part", id="P1")
    events = defaultdict(list)
    for event in notation["events"]:
        events[event["measureId"], event["voiceId"]].append(event)
    starts, stops = set(), set()
    beams = _beam_marks(notation)
    tuplets = defaultdict(list)
    for span in notation["spans"]:
        if span["kind"] == "tuplet":
            for kind in ("start", "end"):
                tuplets[span[kind]["eventId"]].append("start" if kind == "start" else "stop")
            continue
        if span["kind"] == "beam":
            continue
        if span["kind"] != "tie":
            raise _unsupported()
        starts.add(span["start"]["eventId"])
        stops.add(span["end"]["eventId"])
    for i, measure in enumerate(notation["measures"]):
        bar = ET.SubElement(part, "measure", number=measure["label"])
        if measure.get("implicit"):
            bar.set("implicit", "yes")
        if i in meters or i in keys:
            attributes = ET.SubElement(bar, "attributes")
            if i == 0:
                _text(attributes, "divisions", 480)
            if i in keys:
                fifths, mode = keys[i]
                key = ET.SubElement(attributes, "key")
                _text(key, "fifths", fifths)
                _text(key, "mode", mode)
        if i in meters:
            meter = meters[i]
            time = ET.SubElement(attributes, "time")
            _text(time, "beats", "+".join(map(str, meter[2])) if len(meter) == 3 else meter[0])
            _text(time, "beat-type", meter[1])
            if i == 0:
                if piano:
                    _text(attributes, "staves", 2)
                for staff in notation["staves"]:
                    clef = ET.SubElement(attributes, "clef")
                    if piano:
                        clef.set("number", str(staff["number"]))
                    value = staff["initialAttributes"]["clef"]
                    _text(clef, "sign", value["sign"])
                    _text(clef, "line", value["line"])
                interval = staff_interval(notation)
                if interval:
                    trans = ET.SubElement(attributes, "transpose")
                    _text(trans, "diatonic", interval[0])
                    _text(trans, "chromatic", interval[1])
                    if interval[2]:
                        _text(trans, "octave-change", interval[2])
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
                _note(bar, event, number, group is not None and group == previous, ties, tuplets[event["id"]], piano, beams[event["id"]])
                previous = group
                write_lines(bar[-1], lyrics.get(event["id"], ()))
        if measure.get("implicit"):
            _spell_pickup(bar, _ticks(measure["durationQuarter"]), meters[0])
    output = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    if len(output) > _LIMIT:
        raise SdkError("SDK.RESOURCE_LIMIT", "MusicXML exceeds 1 MiB.")
    return output, {"reportVersion": 1, "operation": "export-musicxml", "musicXmlVersion": "4.0",
                    "measures": len(notation["measures"]), "voices": len(notation["voices"]),
                    **({"percussionInstruments": len(notation["instruments"])} if "instruments" in notation else {}),
                    **({"keySignatureCount": len(keys)} if keys else {}),
                    "sourceSha256": sha256(data).hexdigest(), "outputSha256": sha256(output).hexdigest()}


def _export_musicxml(data):
    parts = _split_scores(data)
    output, report = _export_part(parts[0])
    if len(parts) == 1:
        report_intervals(report, [staff_interval(json.loads(parts[0])["notation"])])
        return output, report
    root = ET.fromstring(output)
    definitions = root.find("part-list")
    for index, source in enumerate(parts[1:], 2):
        other, info = _export_part(source)
        _check(info["measures"] == report["measures"])
        tree = ET.fromstring(other)
        definition = tree.find("part-list/score-part")
        part = tree.find("part")
        definition.set("id", f"P{index}")
        part.set("id", f"P{index}")
        # The shared tempo is emitted once, on the first part.
        opening = part.find("measure")
        opening.remove(opening.find("direction"))
        definitions.append(definition)
        root.append(part)
        report["voices"] += info["voices"]
        if "percussionInstruments" in info:
            report["percussionInstruments"] = report.get("percussionInstruments", 0) + info["percussionInstruments"]
    output = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    if len(output) > _LIMIT:
        raise SdkError("SDK.RESOURCE_LIMIT", "Combined MusicXML exceeds 1 MiB.")
    report_intervals(report, [staff_interval(json.loads(raw)["notation"]) for raw in parts])
    report.update(parts=len(parts), sourceSha256=sha256(data).hexdigest(), outputSha256=sha256(output).hexdigest())
    return output, report
