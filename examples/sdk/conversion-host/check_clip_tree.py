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


def faded_audio():
    from check_clip_warp import fixture
    model, clip, _ = fixture()
    inner = ["Clip", dict(time="0", duration="3", contentTimeUnit="seconds",
                          playStart=".25", loopStart=".25", loopEnd=".75", fadeInTime=".5", fadeOutTime=".125"), clip[2]]
    clip[1] = dict(time="3", duration="2.5", playStart=".5", fadeTimeUnit="seconds",
                   fadeInTime=".125", fadeOutTime=".125")
    clip[2] = [["Clips", dict(timeUnit="beats"), [inner]]]
    return json.dumps(model).encode()


def audio_edges(data):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
    return [tuple(float(c.get(k, "0")) for k in ("time", "duration", "playStart", "fadeInTime", "fadeOutTime"))
            for c in root.iter("Clip") if c.find("Audio") is not None]


def shared_seconds():
    model = json.loads(faded_audio())
    group = model["project"][2][-1][2][0][2][0][2][0]
    clip = group[2][0]
    clip[1] = dict(time="1", duration="2", contentTimeUnit="beats")
    timeline = clip[2][0]
    timeline[1] = dict(timeUnit="seconds", id="local")
    timeline[2][0][1] = dict(time=".25", duration=".5", contentTimeUnit="seconds",
                             fadeInTime=".125", fadeOutTime=".125")
    group[2].append(["Clip", dict(time="4", duration="2", reference="local", contentTimeUnit="beats"), []])
    return json.dumps(model).encode()


def check_fades():
    source = faded_audio()
    _, original = worker.prepare(EXPORT, source)
    _, editable = worker.prepare(IMPORT, original)
    if json.loads(editable) != json.loads(source):
        raise ValueError("Changed fade units or source loop")
    opts = dict(normalizeAudio=True, resolveClipTiming=True)
    meta, flat = worker.prepare(dict(IMPORT, options=opts), original)
    _, result = worker.prepare(EXPORT, flat)
    edges = audio_edges(result)
    if edges != [(3, .5, .5, .25, 0), (3.5, .875, .25, 0, 0),
                 (4.375, .75, .25, 0, 0), (5.125, .375, .25, 0, .1875)]:
        raise ValueError(edges)
    windows = meta["report"]["audioWindows"]
    if [(w["startFrame"], w["frameCount"]) for w in windows] != [
            (12000, 6000), (6000, 12000), (6000, 12000), (6000, 6000)]:
        raise ValueError(windows)
    _, original = worker.prepare(EXPORT, shared_seconds())
    _, flat = worker.prepare(dict(IMPORT, options=opts), original)
    edges = audio_edges(worker.prepare(EXPORT, flat)[1])
    if edges != [(1.5, 1, 0, .25, .25), (4.375, .75, 0, .1875, .1875)]:
        raise ValueError(edges)


def lanes():
    from copy import deepcopy
    model = json.loads(nested())
    structure = model["project"][2][2][2]
    structure.append(["Track", dict(id="b", name="Response", contentType="notes"),
                      [["Channel", dict(role="regular"), []]]])
    group = model["project"][2][-1][2][0][2][0][2][0]
    first, repeat = group[2]
    part = first[2][0]
    part[1].pop("id")
    response = deepcopy(part)
    response[2][0][2][0][2][0][1]["key"] = "67"
    first[2] = [["Lanes", dict(id="pair"), [part, ["Lanes", dict(track="b"), [response]]]]]
    repeat[1]["reference"] = "pair"
    return json.dumps(model).encode()


def direct():
    model = json.loads(lanes())
    a = model["project"][2][-1][2][0][2][0]
    pair = a[2][0][2][0][2][0]
    notes = pair[2][1][2][0][2][0][2][0]
    notes[1]["track"] = "b"
    notes[2][0][1]["time"] = ".5"
    pair[2][1] = notes
    a[2].append(["Notes", {}, [["Note", dict(time="9", duration=".5", key="72", channel="1"), []]]])
    return json.dumps(model).encode()


def by_track(data):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
    names = {t.get("id"): t.get("name") for t in root.iter("Track")}
    result = {}
    for lane in root.iter("Lanes"):
        for c in lane.findall("Clips/Clip"):
            for n in c.findall("Notes/Note"):
                key = names[lane.get("track")]
                result.setdefault(key, []).append((int(n.get("key")), float(c.get("time")) +
                                                    float(n.get("time")), float(n.get("duration"))))
    return result


def check_lanes():
    source = lanes()
    _, original = worker.prepare(EXPORT, source)
    if json.loads(worker.prepare(IMPORT, original)[1]) != json.loads(source):
        raise ValueError("Changed editable lane routing")
    opts = dict(resolveClipTiming=True, resolveNotes=True)
    meta, flat = worker.prepare(dict(IMPORT, options=opts), original)
    if not any(w["code"] == "ROUTED_LANES" for w in meta["warnings"]):
        raise ValueError("Missing lane warning")
    tracks = by_track(worker.prepare(EXPORT, flat)[1])
    if tracks != {name: [(key, 2, 1), (key, 3.5, 1.5), (key, 6.5, 1.5)]
                  for name, key in [("Test", 60), ("Response", 67)]}:
        raise ValueError(tracks)
    _, original = worker.prepare(EXPORT, direct())
    _, flat = worker.prepare(dict(IMPORT, options=opts), original)
    tracks["Test"].append((72, 9, .5))
    if by_track(worker.prepare(EXPORT, flat)[1]) != tracks:
        raise ValueError("Lost a direct note or track override")


def check():
    check_lanes()
    check_fades()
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
    print("Nested gates, lane routing, audio fades and partial warped loop passed")
