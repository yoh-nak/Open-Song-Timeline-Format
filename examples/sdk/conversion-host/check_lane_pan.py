"""Reproduce two shared pan curves across a trim, a loop and a gap."""
from io import BytesIO
import json
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_clip_tree import EXPORT, IMPORT, lanes, worker

OPTIONS = dict(resolveClipTiming=True, resolveLaneAutomation=True, resolveNotes=True)


def fixture(mode):
    model = json.loads(lanes())
    outer = model["project"][2][-1][2][0][2][0]
    pair = outer[2][0][2][0][2][0]
    curve = outer[2].pop()
    pair[2].append(curve)
    values = [("0", ".25"), ("1", ".75")] if mode == "hold" else [
        ("0", ".5"), (".5", ".75"), ("1.5", ".25"), ("2", ".5")]
    curve[2][1:] = [["RealPoint", dict(time=t, value=v, interpolation=mode), []] for t, v in values]
    return json.dumps(model).encode()


def points(data):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
    curve, = root.iter("Points")
    return [(float(p.get("time")), float(p.get("value")), p.get("interpolation"))
            for p in curve.findall("RealPoint")]


def check(mode):
    source = fixture(mode)
    _, raw = worker.prepare(EXPORT, source)
    if json.loads(worker.prepare(IMPORT, raw)[1]) != json.loads(source):
        raise ValueError("Editable curve changed")
    meta, flat = worker.prepare(dict(IMPORT, options=OPTIONS), raw)
    _, printed = worker.prepare(EXPORT, flat)
    expected = ([(0, .5), (2, .75), (3, .25), (4, .75), (5, .5), (6, .25), (7, .75), (8, .5)]
                if mode == "hold" else
                [(0, .5), (2, .5), (2.5, .25), (3, .5), (3.5, .75), (4.5, .25),
                 (5, .5), (6, .5), (6.5, .75), (7.5, .25), (8, .5)])
    if points(printed) != [(t, v, mode) for t, v in expected]:
        raise ValueError(points(printed))
    if meta["report"]["clipTiming"]["panWindows"] != 3:
        raise ValueError("Missing placement")
    return printed


if __name__ == "__main__":
    for mode in ("hold", "linear"):
        print(mode, points(check(mode)))
