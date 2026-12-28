"""Checked companion staff for one or two adopted treble voices."""
from copy import deepcopy
from fractions import Fraction
from xml.etree import ElementTree as ET


def validate(score, tab, require):
    path = "/options/adoptedPart/tablature"
    require(isinstance(tab, dict) and set(tab) == {"openStrings", "capoFret"},
            "invalid", "TAB_SETTINGS", path)
    keys, capo = tab["openStrings"], tab["capoFret"]
    require(type(capo) is int and 0 <= capo <= 12, "invalid", "TAB_CAPO", path+"/capoFret")
    require(isinstance(keys, list) and 4 <= len(keys) <= 12 and
            all(type(k) is int and 12 <= k <= 119 and k+capo <= 127 for k in keys),
            "invalid", "TAB_TUNING", path+"/openStrings")
    require(1 <= len(score["voices"]) <= 2 and len(score["staves"]) == 1, "unsupported", "TAB_STAFF", "/notation")
    occupied = {}
    for i, event in enumerate(score["events"]):
        if event["kind"] == "rest":
            continue
        at = f"/notation/events/{i}"
        require("writtenPitch" in event, "unsupported", "TAB_NOTE", at)
        pos = event.get("technical", {})
        string, fret = pos.get("stringNumber"), pos.get("fret")
        require(type(string) is int and 1 <= string <= len(keys) and type(fret) is int and 0 <= fret <= 36,
                "unsupported", "TAB_POSITION", at+"/technical")
        offset, duration = event["offsetQuarter"], event["durationQuarter"]
        start = Fraction(offset["numerator"], offset["denominator"])
        length = Fraction(duration["numerator"], duration["denominator"])
        occupied.setdefault((event["measureId"], string), []).append((start, start+length, i))
        p = event["writtenPitch"]
        natural = (0, 2, 4, 5, 7, 9, 11)["CDEFGAB".index(p["step"])]
        pitch = 12*(p["octave"]+1) + natural + p["alter"]["numerator"]
        require(p["alter"]["denominator"] == 1 and keys[string-1]+capo+fret == pitch,
                "unsupported", "TAB_PITCH", at+"/technical")

    # Sort by written time, independent of the serialization order of the two voices.
    for intervals in occupied.values():
        end = 0
        for start, stop, index in sorted(intervals):
            require(start >= end, "unsupported", "TAB_STRING_BUSY",
                    f"/notation/events/{index}/technical/stringNumber")
            end = stop


def paired_xml(xml, tab, require):
    # Work only on the SDK writer's already re-read projection.
    root = ET.fromstring(xml)
    attrs = root.find("part/measure/attributes")
    clef = attrs.find("clef")
    require(clef is not None and clef.findtext("sign") == "G" and clef.findtext("line") == "2"
            and len(root.findall(".//clef")) == 1 and root.find(".//transpose") is None,
            "unsupported", "TAB_STAFF", "/notation/staves")
    keys = tab["openStrings"]
    attrs.insert(list(attrs).index(clef), ET.Element("staves"))
    attrs.find("staves").text = "2"
    clef.set("number", "1")
    second = ET.SubElement(attrs, "clef", number="2")
    ET.SubElement(second, "sign").text = "TAB"
    ET.SubElement(second, "line").text = str(len(keys)-1)
    details = ET.SubElement(attrs, "staff-details", number="2")
    ET.SubElement(details, "staff-type").text = "alternate"
    ET.SubElement(details, "staff-lines").text = str(len(keys))
    for line, key in enumerate(reversed(keys), 1):
        tuning = ET.SubElement(details, "staff-tuning", line=str(line))
        ET.SubElement(tuning, "tuning-step").text = "CCDDEFFGGAAB"[key % 12]
        if key % 12 in (1, 3, 6, 8, 10):
            ET.SubElement(tuning, "tuning-alter").text = "1"
        ET.SubElement(tuning, "tuning-octave").text = str(key//12-1)
    ET.SubElement(details, "capo").text = str(tab["capoFret"])
    for bar in root.findall("part/measure"):
        notes = bar.findall("note")
        voices = len(bar.findall("backup")) + 1
        require(notes and voices <= 2 and not any(n.tag in ("forward", "barline") for n in bar),
                "unsupported", "TAB_MEASURE", "/notation/measures")
        ticks = sum(int(n.findtext("duration")) for n in notes
                    if n.findtext("voice") == "1" and n.find("chord") is None)
        backup = ET.SubElement(bar, "backup")
        ET.SubElement(backup, "duration").text = str(ticks)
        previous = 1
        for n in notes:
            voice = int(n.findtext("voice"))
            require(previous <= voice <= voices and n.find("staff") is None and
                    (n.find("rest") is not None or n.find("notations/technical/string") is not None),
                    "unsupported", "TAB_NOTE", "/notation/events")
            if voice != previous:
                bar.append(deepcopy(backup))
                previous = voice
            index = next((i for i, child in enumerate(n) if child.tag in ("beam", "notations", "lyric", "play")), len(n))
            n.insert(index, ET.Element("staff"))
            n.find("staff").text = "1"
            copy = deepcopy(n)
            copy.find("voice").text = str(voice + voices)
            copy.find("staff").text = "2"
            for lyric in copy.findall("lyric"):
                copy.remove(lyric)
            bar.append(copy)
    output = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    require(len(output) <= 1048576, "limit", "SCORE_SIZE", "/")
    # Check the serialized alternate against the primary before returning bytes.
    for bar in ET.fromstring(output).findall("part/measure"):
        primary, alternate = (bar.findall(f"note[staff='{i}']") for i in (1, 2))
        voices = (len(bar.findall("backup"))+1)//2
        require(len(primary) == len(alternate) and all(
            int(b.findtext("voice")) == int(a.findtext("voice")) + voices and
            (a.find("chord") is None) == (b.find("chord") is None) and a.findtext(k) == b.findtext(k) for a, b in zip(primary, alternate)
            for k in ("pitch/step", "pitch/alter", "pitch/octave", "duration",
                      "notations/technical/string", "notations/technical/fret")),
            "failed", "TAB_CHECK", "/")
    return output


def check_reconstruction(xml, rebuilt, require, original, defaults):
    """Compare both staves after completing only absent written defaults."""
    if xml == rebuilt:
        return False
    from ._musicxml_import import _complete_stems
    # The ordinary reader discards comments and processing instructions.
    # Do not classify discarded extensions as indentation.
    raw = xml.removeprefix(b"\xef\xbb\xbf")
    if raw.startswith(b"<?xml") and raw[5:6] in (b" ", b"\n", b"\r", b"\t"):
        raw = raw.partition(b"?>")[2]
    require(b"<!--" not in raw and b"<?" not in raw,
            "unsupported", "TAB_MISMATCH", "/score-partwise")
    expected = ET.fromstring(rebuilt)
    # The primary reader already checked its 480 PPQ projection. Independently
    # check all alternate durations and rewinds on the same fixed grid.
    part = original.find("part")
    units = part.findall("measure/attributes/divisions")
    if len(units) == 1 and units[0].text != "480":
        scale = units[0].text
        require(scale and scale.isascii() and scale.isdigit() and len(scale) <= 9
                and 0 < int(scale) <= 1000000 and part.find(".//offset") is None,
                "unsupported", "TAB_DIVISIONS", "/score-partwise/part")
        for node in part.findall("measure/note/duration") + part.findall("measure/backup/duration"):
            value = node.text
            require(value and value.isascii() and value.isdigit() and len(value) <= 9,
                    "invalid", "TAB_DURATION", "/score-partwise/part")
            ticks, remainder = divmod(int(value)*480, int(scale))
            require(not remainder, "unsupported", "TAB_DIVISIONS", "/score-partwise/part")
            node.text = str(ticks)
        defaults["pairedSourceDivisions"] = int(scale)
        units[0].text = "480"
    stems = _complete_stems(original.find("part"), expected.find("part"))
    if stems:
        defaults["pairedDefaultStems"] = stems
    for lyric in original.findall("part/measure/note/lyric"):
        if "number" not in lyric.attrib:
            lyric.set("number", "1")
            defaults["defaultVerseCount"] = defaults.get("defaultVerseCount", 0)+1
    if defaults.get("implicitZeroCapo"):
        details = original.find("part/measure/attributes/staff-details")
        ET.SubElement(details, "capo").text = "0"
    pending = [(original, expected)]
    while pending:
        a, b = pending.pop()
        # Only XML whitespace between children can be ignored. In particular
        # preserve every character of lyrics, names and numeric leaf values.
        require(a.tag == b.tag and a.attrib == b.attrib and len(a) == len(b)
                and not (a.tail or "").strip(" \t\r\n")
                and (not (a.text or "").strip(" \t\r\n") if len(b) else a.text == b.text),
                "unsupported", "TAB_MISMATCH", "/score-partwise/part")
        pending.extend(zip(a, b))
    return True


def primary(root, require, defaults):
    """Extract a candidate only. Caller must re-export and compare both staves."""
    def check(ok):
        require(ok, "unsupported", "TAB_MISMATCH", "/score-partwise/part")

    attrs = root.find("part/measure/attributes")
    check(len(root.findall("part")) == 1 and attrs is not None)
    details = attrs.find("staff-details")
    check(details is not None and len(attrs.findall("clef")) == 2 and attrs.findtext("staves") == "2")
    tuning = details.findall("staff-tuning")
    check(4 <= len(tuning) <= 12)
    keys = []
    for line in reversed(tuning):
        name = line.findtext("tuning-step")
        octave = line.findtext("tuning-octave")
        check(name in tuple("CDEFGAB") and octave in tuple("012345678"))
        keys.append(12*(int(octave)+1) + "C D EF G A B".index(name) +
                    int(line.findtext("tuning-alter") == "1"))
    if details.find("capo") is None:
        defaults["implicitZeroCapo"] = True
    capo = details.findtext("capo", "0")
    check(capo in {str(i) for i in range(13)})
    tab = dict(openStrings=keys, capoFret=int(capo))
    attrs.remove(details)
    attrs.remove(attrs.findall("clef")[1])
    attrs.find("clef").attrib.pop("number", None)
    attrs.remove(attrs.find("staves"))
    for bar in root.findall("part/measure"):
        backups = bar.findall("backup")
        check(len(backups) in (1, 3))
        backup = backups[len(backups)//2]
        del bar[list(bar).index(backup):]
        for note in bar.findall("note"):
            staff = note.find("staff")
            check(staff is not None and staff.text == "1")
            note.remove(staff)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True), tab
