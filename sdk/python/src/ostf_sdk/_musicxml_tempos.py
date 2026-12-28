"""Exact step changes measured from the start of a MusicXML bar."""
from decimal import Decimal
from hashlib import sha256
import json
import re
from xml.etree import ElementTree as ET

from . import SdkError
from ._json import parse_json
from ._musicxml_parts import _encode
from ._notation_melody import _LIMIT


def _require(ok):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected ordered, exact quarter tempos within the score.")


def _bounded(raw):
    if len(raw) > _LIMIT:
        raise SdkError("SDK.RESOURCE_LIMIT", "Tempo map exceeds the score size limit.")
    return raw


def _direction(bpm, offset):
    direction = ET.Element("direction")
    mark = ET.SubElement(ET.SubElement(direction, "direction-type"), "metronome")
    ET.SubElement(mark, "beat-unit").text = "quarter"
    ET.SubElement(mark, "per-minute").text = bpm
    if offset:
        ET.SubElement(direction, "offset").text = str(offset)
    ET.SubElement(direction, "sound", tempo=bpm)
    return direction


def detach_steps(root, signature):
    """Only an opening prefix of directions has a known zero cursor."""
    shared = []
    for part in root.findall("part"):
        divisions = None
        steps = []
        for index, bar in enumerate(part.findall("measure")):
            prefix = True
            for child in list(bar):
                if prefix and child.tag == "attributes":
                    _require(not steps or steps[-1][0] != index)
                    value = child.findtext("divisions")
                    if value is not None:
                        divisions = value.strip()
                    continue
                if child.tag != "direction":
                    prefix = False
                    continue
                if not index and child.find("offset") is None:
                    _require(not steps)
                    continue  # The normal reader validates the opening mark.
                _require(prefix and divisions and re.fullmatch(r"[1-9]\d{0,6}", divisions))
                text = child.findtext("offset", "0").strip()
                _require(re.fullmatch(r"0|[1-9]\d{0,9}", text))
                ticks, rem = divmod(int(text) * 480, int(divisions))
                bpm = child.findtext("direction-type/metronome/per-minute", "").strip()
                _require(not rem and re.fullmatch(r"(?:0|[1-9]\d{0,3})(?:\.\d{1,6})?", bpm)
                         and 0 < Decimal(bpm) <= 1000 and len(steps) < 255
                         and signature(child) == signature(_direction(bpm, int(text))))
                steps.append((index, ticks, bpm))
                bar.remove(child)
        if steps:
            _require(not shared or steps == shared)
            shared = steps
    return shared


def _bars(score):
    bars = score["notation"]["measures"]
    start = 0
    for bar in bars:
        if bar["partId"] == bars[0]["partId"]:
            span = bar["durationQuarter"]
            length, rem = divmod(480 * span["numerator"], span["denominator"])
            _require(not rem and length > 0)
            yield start, start + length
            start += length


def restore_steps(raw, steps, report):
    bars = list(_bars(json.loads(raw)))
    previous = 0
    extra = []
    for index, offset, bpm in steps:
        _require(index < len(bars))
        start, end = bars[index]
        at = start + offset
        _require(previous < at < end)
        extra.append(f',{{"at":{at},"bpm":{bpm}}}')
        previous = at
    # Keep the opening decimal token and all other checked bytes unchanged.
    pos = raw.index(b"]", raw.index(b'"tempoChanges":['))
    result = _bounded(raw[:pos] + "".join(extra).encode() + raw[pos:])
    report.update(tempoChangeCount=len(steps) + 1, outputSha256=sha256(result).hexdigest())
    return result


def split_steps(raw):
    parsed = parse_json(raw)
    timeline = parsed.get("timeline") if isinstance(parsed, dict) else None
    rows = timeline.get("tempoChanges") if isinstance(timeline, dict) else None
    harmony = parsed.get("harmony") if isinstance(parsed, dict) else None
    if not isinstance(rows, list) or not rows or not isinstance(harmony, dict):
        return raw, [], ([], [])
    if len(rows) == 1 and not harmony.get("chords") and not timeline.get("sections"):
        return raw, [], ([], [])
    _require(len(rows) <= 256)
    score = json.loads(_bounded(raw), parse_float=Decimal)
    marks = score["harmony"].get("chords"), score["timeline"].get("sections")
    _require(all(isinstance(items, list) for items in marks))
    score["harmony"]["chords"] = []
    score["timeline"]["sections"] = []
    rows = score["timeline"]["tempoChanges"]
    previous = -1
    for row in rows:
        _require(isinstance(row, dict) and set(row) == {"at", "bpm"}
                 and type(row["at"]) is int and row["at"] > previous
                 and type(row["bpm"]) in (int, Decimal) and 0 < row["bpm"] <= 1000
                 and Decimal(row["bpm"]).as_tuple().exponent >= -6)
        previous = row["at"]
    score["timeline"]["tempoChanges"] = rows[:1]
    try:
        return _encode(score), rows if len(rows) > 1 else [], marks
    except (TypeError, ValueError):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Invalid tempo score.") from None


def write_steps(xml, base, rows):
    root = ET.fromstring(xml)
    i = 1
    for bar, (start, end) in zip(root.findall("part/measure"), _bars(json.loads(base))):
        pos = 0
        while pos < len(bar) and bar[pos].tag in ("attributes", "direction"):
            pos += 1
        while i < len(rows) and rows[i]["at"] < end:
            bar.insert(pos, _direction(format(Decimal(rows[i]["bpm"]), "f"), rows[i]["at"] - start))
            pos += 1
            i += 1
    _require(i == len(rows))
    return _bounded(ET.tostring(root, encoding="utf-8", xml_declaration=True))
