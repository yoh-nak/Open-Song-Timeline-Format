"""Check a fully specified open-position chord in the adopted second part."""
from copy import deepcopy
from io import BytesIO
import json
from pathlib import Path
import runpy
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker
from ostf_sdk._musicxml_parts import _join_scores

single = runpy.run_path(str(Path(__file__).with_name("check_adopted_tab.py")))
choice = single["choice"]
TAB = single["TAB"]


def fixture():
    raw = single["fixture"]()
    picked = choice(raw)
    del picked["tablature"]
    _, xml = worker.prepare(dict(source=worker.CORE, target="musicxml@4.0", options=dict(adoptedPart=picked)), raw)
    root = ET.fromstring(xml)
    bar = root.find("part/measure")
    first = bar.find("note")
    offset = list(bar).index(first)
    bar.remove(first)
    # Capo 2: C4 E4 G4, played on strings 3, 2, 1.
    for i, (step, fret) in enumerate(zip("CEG", (3, 3, 1))):
        note = deepcopy(first)
        if i:
            note.insert(0, ET.Element("chord"))
        pitch = note.find("pitch")
        pitch.remove(pitch.find("alter"))
        pitch.find("step").text = step
        tech = note.find("notations/technical")
        for finger in tech.findall("fingering"):
            tech.remove(finger)
        tech.find("string").text = str(3-i)
        tech.find("fret").text = str(fret)
        bar.insert(offset+i, note)
    _, part = worker.prepare(dict(source="musicxml@4.0", target=worker.CORE), ET.tostring(root))
    first_part = (Path(__file__).resolve().parents[1] / "score-pdf/meadow.ostf").read_bytes()
    return _join_scores([first_part, part])


def check():
    raw = fixture()
    def export(target):
        return worker.prepare(dict(source=worker.CORE, target=target, options=dict(adoptedPart=choice(raw))), raw)
    _, xml = export("musicxml@4.0")
    bar = ET.fromstring(xml).find("part/measure")
    assert bar.findtext("backup/duration") == "1920"
    for staff in (1, 2):
        notes = bar.findall(f"note[staff='{staff}']")
        assert len(notes) == 6 and [n.find("chord") is not None for n in notes] == [False, True, True, False, False, False]
        assert [n.findtext("notations/technical/string") for n in notes[:3]] == ["3", "2", "1"]
    with ZipFile(BytesIO(export("mxl@4.0")[1])) as z:
        assert z.read("score.musicxml") == xml
    if worker.notation.pdf_version() in ("4.4.9", "4.4.10"):
        assert export("score-pdf@1")[0]["report"]["chordCount"] == 1


if __name__ == "__main__":
    check()
