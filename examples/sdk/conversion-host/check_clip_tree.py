"""Check editable and flattened DAWproject clips with independent timing expectations."""
from io import BytesIO
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_daw_timing import example, decoded
from ostf_sdk import conversion_worker as worker

EXPORT = dict(source="arrangement@1", target=worker.DAW)
IMPORT = dict(source=worker.DAW, target="arrangement@1")


def nested():
    model = json.loads(Path(__file__).with_name("arrangement.json").read_bytes())
    group = model["project"][2][-1][2][0][2][0][2][0]
    clip = group[2][0]
    inner = ["Clip", dict(time=".5", duration="1.5"), clip[2]]
    inner[2][0][2][0][1].update(time="0", duration="1.5")
    clip[1].update(duration="3", playStart="1")
    clip[2] = [["Clips", dict(id="sub", timeUnit="beats"), [inner]]]
    group[2].append(["Clip", dict(time="6", duration="2", reference="sub"), []])
    return json.dumps(model).encode()


def loop():
    data, edits = example()
    model = json.loads(data)
    group = model["project"][2][-1][2][0][2][0][2][0]
    del group[2][1:]
    group[2][0][1] = dict(time="0", duration="3.5", playStart=".5", loopStart=".5",
                          loopEnd="2.5", contentTimeUnit="beats")
    return json.dumps(model).encode(), edits


def gates(data):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
    return [(float(c.get("time")) + float(n.get("time")), float(n.get("duration")))
            for c in root.iter("Clip") for n in c.iter("Note")]


def check():
    audio, edits = loop()
    for source, options, render in [(nested(), dict(resolveNotes=True), {}),
                                     (audio, dict(normalizeAudio=True), dict(renderClips=edits))]:
        _, original = worker.prepare(EXPORT, source)
        _, editable = worker.prepare(IMPORT, original)
        if json.loads(editable) != json.loads(source):
            raise ValueError("Changed editable timeline")
        meta, flat = worker.prepare(dict(IMPORT, options=dict(options, resolveClipTiming=True)), original)
        if not any(w["code"] == "FLATTENED_CLIPS" for w in meta["warnings"]):
            raise ValueError("Missing flattening warning")
        _, result = worker.prepare(dict(EXPORT, options=render), flat)
        if render:
            measured = [(t, d, len(x)//6) for t, d, x in decoded(result)]
            if measured != [(0, 2, 24000), (2, 1.5, 18000)]:
                raise ValueError(measured)
        elif gates(result) != [(2, 1), (3.5, 1.5), (6.5, 1.5)]:
            raise ValueError(gates(result))


if __name__ == "__main__":
    check()
    print("Nested gates and partial warped loop passed")
