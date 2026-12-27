"""Check every sample of a volume print before and after a tempo change."""
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import struct
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_clip_tree import EXPORT, IMPORT, worker

OPTIONS = dict(resolveClipTiming=True, resolveLaneAutomation=True)


def fixture(unit="linear", mode="hold"):
    model = json.loads(Path(__file__).with_name("arrangement.json").read_bytes())
    wav = BytesIO()
    with wave.open(wav, "wb") as w:
        w.setparams((1, 2, 24000, 0, "NONE", ""))
        w.writeframes(struct.pack("<h", 4000) * 24000)
    raw = wav.getvalue()
    model["assets"]["audio/test.wav"] = b64encode(raw).decode()
    track = model["project"][2][2][2][0]
    track[1]["contentType"] = "audio"
    low, high = ("-12", "0") if unit == "decibel" else (".25", "1")
    track[2][0][2].append(["Volume", dict(id="level", unit=unit, value=high), []])
    outer = model["project"][2][-1][2][0][2][0]
    curve = ["Points", dict(unit=unit, timeUnit="beats"), [
        ["Target", dict(parameter="level"), []],
        *[["RealPoint", dict(time=t, value=v, interpolation=mode), []]
          for t, v in [("0", high), (".25", low), (".5", high)]]]]
    audio = ["Audio", dict(channels="1", sampleRate="24000", duration="1"),
             [["File", dict(path="audio/test.wav"), []]]]
    inside = ["Clip", dict(time="0", duration=".5", contentTimeUnit="seconds"), [audio]]
    outer[2][0][2] = [["Clip", dict(time="3.75", duration=".5"),
                        [["Lanes", {}, [["Clips", {}, [inside]], curve]]]]]
    return json.dumps(model).encode(), dict(clip=0, sourceSha256=sha256(raw).hexdigest())


def verify(data, unit, mode):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
        volume = root.find(".//Volume")
        unity = 0 if volume.get("unit") == "decibel" else 1
        if float(volume.get("value")) != unity or root.find(".//Points/Target[@parameter='level']") is not None:
            raise ValueError("Volume would be applied twice")
        raw = z.read(root.find(".//Audio/File").get("path"))
    with wave.open(BytesIO(raw)) as w:
        if w.getparams()[:4] != (1, 3, 24000, 7000):
            raise ValueError(w.getparams())
        frames = w.readframes(7000)
    maximum = 0
    for i in range(7000):
        # A quarter beat occupies 3000 frames at 120 BPM, then 4000 at 90 BPM.
        amount = i / 3000 if i < 3000 else (7000-i) / 4000
        if mode == "hold":
            amount = int(i >= 3000)
        gain = 10 ** (-12 * amount / 20) if unit == "decibel" else 1 - .75 * amount
        actual = int.from_bytes(frames[3*i:3*i+3], "little", signed=True)
        maximum = max(maximum, abs(actual - round(4000 * 256 * gain)))
    if maximum > 1:
        raise ValueError(maximum)
    return maximum


def check(unit, mode):
    data, edit = fixture(unit, mode)
    _, original = worker.prepare(EXPORT, data)
    if json.loads(worker.prepare(IMPORT, original)[1]) != json.loads(data):
        raise ValueError("Editable volume changed")
    meta, flat = worker.prepare(dict(IMPORT, options=OPTIONS), original)
    if meta["report"]["clipTiming"]["volumeWindows"] != 1:
        raise ValueError("Wrong window count")
    request = dict(EXPORT, options=dict(renderClips=[edit], renderVolumeAutomation=True))
    meta, result = worker.prepare(request, flat)
    if not any(w["code"] == "PRINTED_VOLUME" for w in meta["warnings"]):
        raise ValueError("Missing print warning")
    return verify(result, unit, mode)


if __name__ == "__main__":
    for unit in ("linear", "decibel"):
        for mode in ("hold", "linear"):
            print(unit, mode, "max PCM24 delta", check(unit, mode))
