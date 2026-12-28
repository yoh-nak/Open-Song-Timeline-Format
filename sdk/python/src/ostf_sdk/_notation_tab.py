"""Checked companion staff for a single adopted treble voice."""
from copy import deepcopy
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
    require(len(score["voices"]) == len(score["staves"]) == 1, "unsupported", "TAB_STAFF", "/notation")
    for i, event in enumerate(score["events"]):
        if event["kind"] == "rest":
            continue
        at = f"/notation/events/{i}"
        require("writtenPitch" in event and "chordGroup" not in event, "unsupported", "TAB_NOTE", at)
        pos = event.get("technical", {})
        string, fret = pos.get("stringNumber"), pos.get("fret")
        require(type(string) is int and 1 <= string <= len(keys) and type(fret) is int and 0 <= fret <= 36,
                "unsupported", "TAB_POSITION", at+"/technical")
        p = event["writtenPitch"]
        natural = (0, 2, 4, 5, 7, 9, 11)["CDEFGAB".index(p["step"])]
        pitch = 12*(p["octave"]+1) + natural + p["alter"]["numerator"]
        require(p["alter"]["denominator"] == 1 and keys[string-1]+capo+fret == pitch,
                "unsupported", "TAB_PITCH", at+"/technical")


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
        require(notes and not any(n.tag in ("backup", "forward", "barline") for n in bar),
                "unsupported", "TAB_MEASURE", "/notation/measures")
        backup = ET.SubElement(bar, "backup")
        ET.SubElement(backup, "duration").text = str(sum(int(n.findtext("duration")) for n in notes))
        for n in notes:
            require(n.findtext("voice") == "1" and n.find("staff") is None and
                    (n.find("rest") is not None or n.find("notations/technical/string") is not None),
                    "unsupported", "TAB_NOTE", "/notation/events")
            index = next((i for i, child in enumerate(n) if child.tag in ("beam", "notations", "lyric", "play")), len(n))
            n.insert(index, ET.Element("staff"))
            n.find("staff").text = "1"
            copy = deepcopy(n)
            copy.find("voice").text = copy.find("staff").text = "2"
            for lyric in copy.findall("lyric"):
                copy.remove(lyric)
            bar.append(copy)
    output = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    require(len(output) <= 1048576, "limit", "SCORE_SIZE", "/")
    # Check the serialized alternate against the primary before returning bytes.
    for bar in ET.fromstring(output).findall("part/measure"):
        primary, alternate = (bar.findall(f"note[staff='{i}']") for i in (1, 2))
        require(len(primary) == len(alternate) and all(
            a.findtext(k) == b.findtext(k) for a, b in zip(primary, alternate)
            for k in ("pitch/step", "pitch/alter", "pitch/octave", "duration",
                      "notations/technical/string", "notations/technical/fret")),
            "failed", "TAB_CHECK", "/")
    return output
