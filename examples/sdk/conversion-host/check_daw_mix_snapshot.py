"""Bind live channel edits to a snapshot, without modifying the score or project."""
from hashlib import sha256
from io import BytesIO
import json
from math import isclose
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_production_daw import worker, note_mix, with_notes, EXPORT
from check_score_daw import fixture


def score():
    source = json.loads(fixture())
    for track in source["tracks"]:
        track["midi"] = dict(mode="singleChannel", channel=1)
        track["clips"] = []
    source["tracks"][1]["clips"].append(dict(
        id="insert", start=0, duration=3840,
        notes=[dict(id="added", start=480, duration=1440, pitch=67, velocity=89)]))
    return json.dumps(source).encode()


def request(data, source=worker.CORE, ids=("t0", "t1")):
    package = source.startswith("ostfp@")
    tracks = {ids[0]: dict(gainDb=-9.5, pan=-.25, mute=True, midiChannel=4),
              ids[1]: dict(gainDb=-3, pan=.75, mute=False, solo=True, midiChannel=7)}
    snapshot = dict(sourceSha256=sha256(data).hexdigest(), tracks=tracks, master=dict(gainDb=-2.5, mute=True))
    opts = dict(profile="production-daw-v1" if package else "score-daw-v1", mixSnapshot=snapshot)
    if package:
        opts["allowNoteOnly"] = True
    return dict(source=source, target=worker.DAW, options=opts)


def with_pan(req):
    tracks = req["options"]["mixSnapshot"]["tracks"]
    first, second = tracks.values()
    first["panAutomation"] = dict(interpolation="step", points=[
        dict(atTick=0, value=-1), dict(atTick=1920, value=0), dict(atTick=3840, value=1)])
    second["panAutomation"] = dict(interpolation="linear", points=[
        dict(atTick=480, value=.5), dict(atTick=1920, value=-.5)])
    return req


def verify_pan(tree):
    lanes = tree.findall("Arrangement/Lanes/Lanes")
    channels = tree.findall("Structure/Track/Channel")
    values = []
    for lane, channel in zip(lanes, channels[:2], strict=True):
        curve, = lane.findall("Points")
        assert curve.find("Target").get("parameter") == channel.find("Pan").get("id")
        values.append([(float(p.get("time")), float(p.get("value")), p.get("interpolation"))
                       for p in curve.findall("RealPoint")])
    assert values == [[(0, 0, "hold"), (2, .5, "hold"), (4, 1, "hold")],
                      [(.5, .75, "linear"), (2, .25, "linear")]]


def root(data):
    with ZipFile(BytesIO(data)) as z:
        return ET.fromstring(z.read("project.xml"))


def verify(data):
    tree = root(data)
    first, second, master = tree.findall("Structure/Track/Channel")
    for strip, gain, mute in [(first, -9.5, "true"), (second, -3, "false"), (master, -2.5, "true")]:
        assert isclose(float(strip.find("Volume").get("value")), 10**(gain/20), abs_tol=1e-12)
        assert strip.find("Mute").get("value") == mute
    assert first.get("solo") == "false" and second.get("solo") == "true"
    assert [float(c.find("Pan").get("value")) for c in (first, second)] == [.375, .875]
    return tree


def cases():
    yield score(), worker.CORE, ("t0", "t1")
    data = note_mix()
    yield data, "ostfp@2.0.0", ("t0", "t1")
    _, original = worker.prepare(with_notes(EXPORT), data)
    _, legacy = worker.prepare(dict(source=worker.DAW, target="ostfp@1.2.0",
        options=dict(ppq=960, profile="production-daw-v1", allowNoteOnly=True)), original)
    yield legacy, "ostfp@1.2.0", ("t1", "t2")


def check():
    for data, source, ids in cases():
        req = request(data, source, ids)
        h, output = worker.prepare(req, data)
        assert h["report"]["mixSnapshotChannels"] == 3
        assert h["report"]["sourceSha256"] == sha256(data).hexdigest()
        tree = verify(output)
        if source == worker.CORE:
            note, = tree.iter("Note")
            assert (note.get("key"), note.get("channel")) == ("67", "6")
        else:
            assert h["report"]["panCurves"] == 2
            saved = dict(req, options=dict(profile="production-daw-v1", allowNoteOnly=True))
            old = root(worker.prepare(saved, data)[1])
            for tag in ("Points", "Note"):
                assert [ET.tostring(e) for e in tree.iter(tag)] == [ET.tostring(e) for e in old.iter(tag)]
        info, changed = worker.prepare(with_pan(req), data)
        assert info["report"]["panCurves"] == 2
        verify_pan(verify(changed))
        print(source, "two tracks, master and live pan matched")


if __name__ == "__main__":
    check()
