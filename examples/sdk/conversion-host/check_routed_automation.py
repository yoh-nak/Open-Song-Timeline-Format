"""Two same-named tracks share one WAV. Target IDs alone identify their automation."""
from base64 import b64decode, b64encode
from copy import deepcopy
from io import BytesIO
import json
import struct
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_lane_volume import fixture as original, EXPORT, IMPORT, OPTIONS, worker


def fixture(*, duplicate=False, loop=False):
    _, data = worker.prepare(EXPORT, original("decibel", "linear")[0])
    _, flat = worker.prepare(dict(IMPORT, options=OPTIONS), data)
    model = json.loads(flat)
    structure, arrangement = model["project"][2][2:]
    first, = structure[2]
    second = deepcopy(first)
    second[1]["id"] = "b"
    for control in second[2][0][2]:
        control[1]["id"] += "-b"
    structure[2].append(second)
    lanes = arrangement[2][0]
    home, = lanes[2]
    clips, pan, gain = home[2]
    other = deepcopy(clips)
    pan_b = deepcopy(pan)
    pan_b[2][0][1]["parameter"] = "pan-b"
    pan_b[2][1][1]["value"] = ".875"
    pan[2][1][1]["value"] = ".125"
    # Pan A sits at arrangement level, pan B under A, gain A under B.
    home[2] = [clips, pan_b]
    group = ["Lanes", {}, [home, ["Lanes", {"track": "b"}, [other, gain]]]]
    lanes[2] = [pan, group]
    if duplicate:
        home[2].append(deepcopy(pan))
    if loop:
        clips[2][0][1].update(playStart="0.05", loopStart="0.025", loopEnd="0.1")
    raw = bytearray(b64decode(model["assets"]["audio/test.wav"]))
    for i in range(24000):
        struct.pack_into("<h", raw, len(raw)-48000+2*i, 1000+i % 8192)
    model["assets"]["audio/test.wav"] = b64encode(raw).decode()
    return worker.prepare(EXPORT, json.dumps(model).encode())[1]


def routes(fmt, printing):
    opts = dict(profile="production-daw-v1", ppq=960, **OPTIONS)
    if printing:
        opts.update(renderRegions=True, renderVolumeAutomation=True, resolveAudioLoops=True)
    else:
        opts.update(gainAutomation=True)
    return (dict(source=worker.DAW, target=fmt, options=opts),
            dict(source=fmt, target=worker.DAW, options=dict(profile=opts["profile"], gainAutomation=True)))


def verify(source, saved, printing):
    with ZipFile(BytesIO(source)) as old, ZipFile(BytesIO(saved)) as z:
        root = ET.fromstring(z.read("project.xml"))
        tracks = [t for t in root.findall("Structure/Track") if t.get("contentType") == "audio"]
        assert len(tracks) == 2
        for i, track in enumerate(tracks):
            lane, = [l for l in root.findall("Arrangement/Lanes/Lanes") if l.get("track") == track.get("id")]
            curves = {c.find("Target").get("parameter"): c for c in lane.findall("Points")}
            pan = track.find("Channel/Pan").get("id")
            assert float(curves[pan].find("RealPoint").get("value")) == (.125, .875)[i]
            assert len(curves) == (2 if not printing and i == 0 else 1)
            if not printing and i == 0:
                volume = track.find("Channel/Volume").get("id")
                assert [float(p.get("value")) for p in curves[volume].findall("RealPoint")] == [0, 0, -12, 0]
            file = lane.find("Clips/Clip/Audio/File").get("path")
            if i or not printing:
                assert z.read(file) == old.read("audio/test.wav")
                continue
            with wave.open(BytesIO(z.read(file))) as wav:
                assert wav.getparams()[:4] == (1, 3, 24000, 7000)
                pcm = wav.readframes(7000)
            for j in range(7000):
                frame = 1200+j if j < 1200 else 600+(j-1200) % 1800
                fraction = j/3000 if j < 3000 else (7000-j)/4000
                expected = round((1000+frame)*256*10**(-12*fraction/20))
                assert abs(int.from_bytes(pcm[3*j:3*j+3], "little", signed=True)-expected) <= 1, j


def check(fmt, printing):
    inbound, outbound = routes(fmt, printing)
    source = fixture(loop=printing)
    meta, pack = worker.prepare(inbound, source)
    assert meta["report"]["clipTiming"]["routedEnvelopes"] == 3
    _, saved = worker.prepare(outbound, pack)
    verify(source, saved, printing)
    return meta


if __name__ == "__main__":
    for edition in ("ostfp@1.2.0", "ostfp@2.0.0"):
        for printing in (False, True):
            check(edition, printing)
            print(edition, "printed" if printing else "editable", "matched")
