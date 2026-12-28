"""Two independent voices on one adopted treble staff and its TAB companion."""
from pathlib import Path
import runpy
from xml.etree import ElementTree as ET

from ostf_sdk import conversion_worker as worker
from ostf_sdk._musicxml_parts import _join_scores

chords = runpy.run_path(str(Path(__file__).with_name("check_adopted_tab_chords.py")))
TAB = chords["TAB"]


def fixture(*, moving=False, close=False):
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
    _, part = worker.prepare(dict(source="musicxml@4.0", target=worker.CORE), ET.tostring(root))
    first = (Path(__file__).resolve().parents[1] / "score-pdf/meadow.ostf").read_bytes()
    return _join_scores([first, part])


def choice(raw):
    return dict(chords["choice"](raw), trackIds=["p2:melody", "p2:lower"])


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
