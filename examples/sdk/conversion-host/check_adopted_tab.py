"""Exercise a second, adopted, fretted part through all three print routes."""
from io import BytesIO
import json
import runpy
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker

demo = runpy.run_path(str(Path(__file__).with_name("check_adopted_part.py")))
TAB = dict(openStrings=[64, 59, 55, 50, 45, 40], capoFret=2)


def fixture():
    score = json.loads(demo["fixture"]()[0])
    # Hand-authored positions, relative to the capo.
    positions = {60: (3, 3), 62: (2, 1), 64: (2, 3), 65: (2, 4), 66: (1, 0),
                 67: (1, 1), 69: (1, 3), 71: (1, 5), 72: (1, 6), 74: (1, 8), 76: (1, 10)}
    for event in score["notation"]["events"]:
        if not event["id"].startswith("p2:") or "writtenPitch" not in event:
            continue
        p = event["writtenPitch"]
        key = 12*(1+p["octave"])+"C D EF G A B".index(p["step"])+p["alter"]["numerator"]
        string, fret = positions[key]
        event.setdefault("technical", {}).update(stringNumber=string, fret=fret)
    return json.dumps(score, separators=(",", ":")).encode()


def choice(raw):
    return dict(demo["choice"](raw), tablature=TAB)


def check():
    raw = fixture()
    def export(target):
        return worker.prepare(dict(source=worker.CORE, target=target, options=dict(adoptedPart=choice(raw))), raw)[1]
    xml = export("musicxml@4.0")
    with ZipFile(BytesIO(export("mxl@4.0"))) as z:
        assert z.read("score.musicxml") == xml
    tree = ET.fromstring(xml)
    details = tree.find(".//staff-details")
    assert details.findtext("capo") == "2"
    assert [s.findtext("tuning-step")+s.findtext("tuning-octave")
            for s in details.findall("staff-tuning")] == "E2 A2 D3 G3 B3 E4".split()
    assert len(tree.findall(".//backup")) == 16
    assert tree.findtext(".//note[staff='2']/notations/technical/fret") == "0"
    if worker.notation.pdf_version() in ("4.4.9", "4.4.10"):
        return export("score-pdf@1")


if __name__ == "__main__":
    check()
