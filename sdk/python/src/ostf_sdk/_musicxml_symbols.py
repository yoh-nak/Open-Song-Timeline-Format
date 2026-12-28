"""Global harmony and rehearsal labels in the checked score-partwise subset."""
from hashlib import sha256
import json
import re
from xml.etree import ElementTree as ET

from . import SdkError
from ._midi_chords import symbol
from ._notation_melody import _LETTERS, _NATURAL
from ._musicxml_tempos import _bars, _bounded

_KINDS = {
    "": "major", "m": "minor", "7": "dominant", "maj7": "major-seventh",
    "m7": "minor-seventh", "dim": "diminished", "dim7": "diminished-seventh",
    "m7b5": "half-diminished", "aug": "augmented", "sus4": "suspended-fourth",
    "sus2": "suspended-second", "6": "major-sixth", "m6": "minor-sixth",
    "9": "dominant-ninth", "maj9": "major-ninth", "m9": "minor-ninth",
}
_SUFFIX = {value: key for key, value in _KINDS.items()}


def _require(ok, *_):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported harmony, rehearsal label or interval.")


def _name(value):
    _require(isinstance(value, str) and 0 < len(value) <= 128 and value == value.strip()
             and value.isprintable())
    return value


def _direction(name):
    node = ET.Element("direction")
    ET.SubElement(ET.SubElement(node, "direction-type"), "rehearsal").text = _name(name)
    return node


def _harmony(label, offset, show=True):
    def pitch(parent, key, name):
        node = ET.SubElement(parent, key)
        ET.SubElement(node, key + "-step").text = name[0]
        if len(name) > 1:
            ET.SubElement(node, key + "-alter").text = str(name.count("#") - name.count("b"))

    match = re.fullmatch(r"([A-G](?:##?|bb?)?)([^/]*)(?:/([A-G](?:##?|bb?)?))?", label)
    _require(match and match[2] in _KINDS)
    root, suffix, bass = match.groups()
    node = ET.Element("harmony")
    pitch(node, "root", root)
    kind = ET.SubElement(node, "kind")
    kind.text = _KINDS[suffix]
    if suffix and show:
        kind.set("text", suffix)
    if bass:
        pitch(node, "bass", bass)
    if offset:
        ET.SubElement(node, "offset").text = str(offset)
    return node


def _read_chord(node, divisions, signature):
    def pitch(key):
        step = node.findtext(key + "/" + key + "-step", "")
        alter = node.findtext(key + "/" + key + "-alter", "0")
        _require(step in tuple("ABCDEFG") and alter in ("-2", "-1", "0", "1", "2"))
        return step + ("#" if int(alter) > 0 else "b") * abs(int(alter))

    kind = node.find("kind")
    _require(kind is not None and kind.text in _SUFFIX)
    label = pitch("root") + _SUFFIX[kind.text]
    if node.find("bass") is not None:
        label += "/" + pitch("bass")
    value = node.findtext("offset", "0")
    _require(re.fullmatch(r"0|[1-9][0-9]{0,9}", value)
             and divisions and re.fullmatch(r"[1-9][0-9]{0,6}", divisions))
    ticks, rem = divmod(int(value) * 480, int(divisions))
    _require(not rem and signature(node) == signature(_harmony(label, int(value), "text" in kind.attrib)))
    return ticks, label


def _shift_label(label, interval, sign):
    """Transpose spelled root and slash bass independently without changing quality."""
    if not interval or not any(interval[:2]):
        return label
    parts = symbol(label, "", _require)

    def shift(pitch):
        step = _LETTERS.index(pitch["step"])
        octaves, dest = divmod(step + sign * interval[0], 7)
        alter = (_NATURAL[step] + pitch["alter"] + sign * interval[1]
                 - 12 * octaves - _NATURAL[dest])
        _require(-2 <= alter <= 2)
        return _LETTERS[dest] + ("#" if alter > 0 else "b") * abs(alter)

    suffix = label.split("/")[0][1 + abs(parts["root"]["alter"]):]
    return shift(parts["root"]) + suffix + ("/" + shift(parts["bass"]) if "bass" in parts else "")


def detach_symbols(root, signature, intervals, chord_reference):
    shared = [[], []]
    for part, interval in zip(root.findall("part"), intervals):
        divisions = None
        chords, sections = [], []
        for index, bar in enumerate(part.findall("measure")):
            prefix = True
            seen = False
            for child in list(bar):
                if child.tag == "attributes":
                    _require(not seen)
                    divisions = child.findtext("divisions", divisions)
                elif child.tag == "sound":
                    # The opening playback mark does not advance the note cursor.
                    # The ordinary score reader still validates its content.
                    continue
                elif child.tag == "harmony":
                    _require(prefix and len(chords) < 4096)
                    ticks, label = _read_chord(child, divisions, signature)
                    if chord_reference == "written":
                        label = _shift_label(label, interval, 1)
                    chords.append((index, ticks, label))
                    seen = True
                    bar.remove(child)
                elif child.tag == "direction":
                    mark = child.find("direction-type/rehearsal")
                    if mark is not None:
                        _require(prefix and len(sections) < 4096
                                 and signature(child) == signature(_direction(mark.text)))
                        sections.append((index, 0, mark.text))
                        seen = True
                        bar.remove(child)
                else:
                    prefix = False
        for i, items in enumerate((chords, sections)):
            if items:
                _require(not shared[i] or shared[i] == items)
                shared[i] = items
    return shared


def restore_symbols(raw, marks, report):
    bars = list(_bars(json.loads(raw)))
    for key, prefix, items in zip(("chords", "sections"), ("chord", "section"), marks):
        if not items:
            continue
        rows = []
        for index, offset, text in items:
            _require(index < len(bars))
            start, end = bars[index]
            at = start + offset
            _require(at < end and (not rows or rows[-1]["start"] < at))
            if rows:
                rows[-1]["duration"] = at - rows[-1]["start"]
            fields = symbol(text, "", _require) if key == "chords" else dict(name=text)
            rows.append(dict(id=f"{prefix}-{len(rows)+1}", start=at, duration=bars[-1][1]-at, **fields))
        target = f'"{key}":[]'.encode()
        _require(raw.count(target) == 1)
        raw = raw.replace(target, target[:-2] + json.dumps(rows, separators=(",", ":")).encode())
        report[prefix + "Count"] = len(rows)
    report["outputSha256"] = sha256(raw).hexdigest()
    return _bounded(raw)


def write_symbols(xml, base, marks, report, chord_reference):
    root = ET.fromstring(xml)
    bars = list(_bars(json.loads(base)))
    measures = root.find("part").findall("measure")
    # Shared symbols are published in part one, which may be at concert pitch.
    first = next((row for row in report.get("transpositions", []) if row["part"] == 1), None)
    interval = (first["diatonic"], first["chromatic"]) if first and chord_reference == "written" else None
    for key, rows in zip(("chord", "section"), marks):
        if not rows:
            continue
        _require(len(rows) <= 4096)
        pos = 0
        for index, (start, end) in enumerate(bars):
            bar = measures[index]
            insertion = 0
            while insertion < len(bar) and bar[insertion].tag in ("attributes", "direction", "harmony"):
                insertion += 1
            while pos < len(rows):
                item = rows[pos]
                _require(isinstance(item, dict) and type(item.get("start")) is int
                         and type(item.get("duration")) is int)
                if item["start"] >= end:
                    break
                offset = item["start"] - start
                _require(offset >= 0)
                if key == "chord":
                    _require(isinstance(item.get("label"), str))
                    node = _harmony(_shift_label(item["label"], interval, -1), offset)
                else:
                    _require(offset == 0)
                    node = _direction(item.get("name"))
                bar.insert(insertion, node)
                insertion += 1
                pos += 1
        _require(pos == len(rows))
        report[key + "Count"] = pos
    return _bounded(ET.tostring(root, encoding="utf-8", xml_declaration=True))
