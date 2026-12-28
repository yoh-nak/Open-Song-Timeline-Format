"""Two independent voices on one adopted treble staff and its TAB companion."""
from pathlib import Path
import runpy
from xml.etree import ElementTree as ET

from ostf_sdk import conversion_worker as worker
from ostf_sdk._musicxml_parts import _join_scores

chords = runpy.run_path(str(Path(__file__).with_name("check_adopted_tab_chords.py")))
TAB = chords["TAB"]


def fixture(*, moving=False, close=False, phrasing=False, tied_chords=False, multiple_words=False, fingering=False):
    raw = chords["fixture"]()
    picked = chords["choice"](raw)
    del picked["tablature"]
    _, xml = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=picked)), raw)
    root = ET.fromstring(xml)
    for bar in root.findall("part/measure"):
        bar.append(ET.fromstring("<backup><duration>1920</duration></backup>"))
        bar.append(ET.fromstring(
            "<note><pitch><step>A</step><octave>3</octave></pitch><duration>1920</duration>"
            "<voice>2</voice><type>whole</type><notations><technical><string>4</string>"
            "<fret>5</fret></technical></notations></note>"))
    first_bar = root.find("part/measure")
    bass = first_bar.find("note[voice='2']")
    if close:
        bass.find("pitch/step").text = "B"
        bass.find("notations/technical/fret").text = "7"
    if moving:
        from copy import deepcopy
        first_bar.remove(bass)
        first_bar.append(ET.fromstring(
            "<note><rest/><duration>240</duration><voice>2</voice><type>eighth</type></note>"))
        for ticks, value in ((240, "eighth"), (480, "quarter"), (960, "half")):
            attack = deepcopy(bass)
            attack.find("duration").text = str(ticks)
            attack.find("type").text = value
            first_bar.append(attack)
    if phrasing:
        # Bass holds over a bar and a system boundary, independent of upper attacks.
        measures = root.findall("part/measure")
        for i, kind in ((1, "start"), (2, "stop"), (3, "start"), (4, "stop"), (7, "start"), (8, "stop")):
            note = measures[i].find("note[voice='2']")
            note.insert(2, ET.Element("tie", type=kind))
            note.find("notations").insert(0, ET.Element("tied", type=kind))
        for voice, text in ((1, "High"), (2, "Low")):
            note = measures[1].find(f"note[voice='{voice}']")
            lyric = ET.SubElement(note, "lyric", number="1")
            ET.SubElement(lyric, "syllabic").text = "single"
            ET.SubElement(lyric, "text").text = text
    if tied_chords:
        from copy import deepcopy
        measures = root.findall("part/measure")
        template = first_bar.findall("note")[:3]
        for boundary in (2, 4, 5):
            for bar, index, kind in ((measures[boundary-1], -1, "start"), (measures[boundary], 0, "stop")):
                replace = bar.findall("note[voice='1']")[index]
                at = list(bar).index(replace)
                bar.remove(replace)
                for i, original in enumerate(template):
                    member = deepcopy(original)
                    duration = member.find("duration")
                    member.insert(list(member).index(duration)+1, ET.Element("tie", type=kind))
                    member.find("notations").insert(0, ET.Element("tied", type=kind))
                    if kind == "start" and (i == 1 or multiple_words):
                        lyric = ET.SubElement(member, "lyric", number="1")
                        ET.SubElement(lyric, "syllabic").text = "single"
                        ET.SubElement(lyric, "text").text = ("Do", "Mi", "Sol")[i] if multiple_words else "Hold"
                    bar.insert(at+i, member)
    if fingering:
        for note in root.findall("part/measure/note"):
            if note.find("pitch") is None:
                continue
            if note.find("tie[@type='start']") is None and note.findtext("voice") == "1":
                continue
            tech = note.find("notations/technical")
            values = {"C": ["1"], "E": ["2", "3"], "G": ["4"], "A": ["p"]}
            for i, finger in enumerate(values[note.findtext("pitch/step")]):
                tech.insert(i, ET.Element("fingering"))
                tech[i].text = finger
    _, part = worker.prepare(dict(source="musicxml@4.0", target=worker.CORE), ET.tostring(root))
    first = (Path(__file__).resolve().parents[1] / "score-pdf/meadow.ostf").read_bytes()
    return _join_scores([first, part])


def choice(raw):
    return dict(chords["choice"](raw), trackIds=["p2:melody", "p2:lower"])


def reserialize(xml):
    """Change XML presentation only, retaining the written data of both staves."""
    root = ET.fromstring(xml)
    ET.indent(root, space="  ")
    for node in root.iter():
        node.attrib = dict(reversed(list(node.attrib.items())))
    text = ET.tostring(root, encoding="utf-8", xml_declaration=False, short_empty_elements=False)
    return b"\xef\xbb\xbf" + text.replace(b"\n", b"\r\n")


def duration_only(xml, factor=1):
    """Omit graphic values and explicit zero capo while keeping playback durations."""
    root = ET.fromstring(xml)
    for node in root.findall(".//divisions") + root.findall(".//duration"):
        node.text = str(int(node.text)*factor)
    for note in root.findall("part/measure/note"):
        for tag in ("type", "dot", "stem"):
            for item in note.findall(tag):
                note.remove(item)
        for lyric in note.findall("lyric"):
            if lyric.get("number") == "1":
                del lyric.attrib["number"]
    for details in root.findall("part/measure/attributes/staff-details"):
        if details.findtext("capo") == "0":
            details.remove(details.find("capo"))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def pitched(xml, channel=16):
    """One instrument shared by the voices, independently of TAB staff count."""
    tree = ET.fromstring(xml)
    part = tree.find("part-list/score-part")
    key = part.get("id")+"-instrument"
    definition = ET.SubElement(part, "score-instrument", id=key)
    ET.SubElement(definition, "instrument-name").text = "弦 & Lead"
    mapping = ET.SubElement(part, "midi-instrument", id=key)
    ET.SubElement(mapping, "midi-channel").text = str(channel)
    return ET.tostring(tree, encoding="utf-8", xml_declaration=True)


def assigned_parts(raw, channels=(3, 16)):
    """Keep unassigned positions. Use identical names to test ID-based routing."""
    _, xml = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0"), raw)
    root = ET.fromstring(xml)
    for part, channel in zip(root.findall("part-list/score-part"), channels, strict=True):
        if channel is None:
            continue
        key = part.get("id")+"-instrument"
        definition = ET.SubElement(part, "score-instrument", id=key)
        ET.SubElement(definition, "instrument-name").text = "弦 & Lead"
        mapping = ET.SubElement(part, "midi-instrument", id=key)
        ET.SubElement(mapping, "midi-channel").text = str(channel)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def check():
    raw = fixture()
    _, xml = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0",
                                 options=dict(adoptedPart=choice(raw))), raw)
    for bar in ET.fromstring(xml).findall("part/measure"):
        assert [b.text for b in bar.findall("backup/duration")] == ["1920"]*3
        for voice in range(1, 5):
            notes = bar.findall(f"note[voice='{voice}']")
            assert sum(int(n.findtext("duration")) for n in notes if n.find("chord") is None) == 1920
            assert all(n.findtext("staff") == ("1" if voice <= 2 else "2") for n in notes)


if __name__ == "__main__":
    check()
