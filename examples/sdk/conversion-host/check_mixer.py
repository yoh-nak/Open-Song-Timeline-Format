"""Build trusted mixer/loop fixtures and check independently resaved archives."""
from argparse import ArgumentParser
from base64 import b64encode
from io import BytesIO
import json
from math import isclose
from pathlib import Path
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker


def loop_model():
    model = json.loads(Path(__file__).with_name("arrangement.json").read_bytes())
    buf = BytesIO()
    with wave.open(buf, "wb") as wav:
        wav.setparams((1, 2, 24000, 0, "NONE", ""))
        wav.writeframes(bytes(480))
    model["assets"]["audio/test.wav"] = b64encode(buf.getvalue()).decode()
    model["project"][2][2][2][0][1]["contentType"] = "audio"
    clip = model["project"][2][-1][2][0][2][0][2][0][2][0]
    clip[1] = dict(time="3.99", duration=".0235", contentTimeUnit="seconds",
                   playStart=".002", loopStart=".001", loopEnd=".006")
    clip[2] = [["Audio", dict(channels="1", sampleRate="24000", duration=".01"),
                [["File", dict(path="audio/test.wav"), []]]]]
    return json.dumps(model).encode()


def archive(model):
    return worker.prepare(dict(source="arrangement@1", target=worker.DAW), model)[1]


def inspect(data):
    with ZipFile(BytesIO(data)) as z:
        return ET.fromstring(z.read("project.xml"))


def check(ok, name):
    if not ok:
        raise ValueError(name)


def check_mixer(root):
    track, master = root.findall("Structure/Track/Channel")
    check(master.get("role") == "master" and master.get("id") and
          track.get("destination") == master.get("id"), "routing")
    check(track.get("solo") == "true", "solo")
    for channel, db in ((track, -6), (master, -3)):
        check(channel.find("Mute").get("value") == "true", "mute")
        level = channel.find("Volume")
        value = float(level.attrib["value"])
        check(level.get("unit") in ("linear", "decibel"), "unit")
        gain = 10 ** (value / 20) if level.get("unit") == "decibel" else value
        check(isclose(gain, 10 ** (db / 20), abs_tol=1e-6), "gain")
    pan = track.find("Pan")
    check(pan.get("unit") == "normalized" and float(pan.attrib["value"]) == .25, "pan")
    curve, = root.findall(".//Points")
    check(curve.find("Target").get("parameter") == pan.attrib["id"], "target")
    points = curve.findall("RealPoint")
    check(len(points) == 2, "point count")
    for p, t, v in zip(points, (0, 3), (.25, .8)):
        check(float(p.attrib["time"]) == t and p.get("interpolation") == "linear"
              and isclose(float(p.attrib["value"]), v, abs_tol=1e-6), "pan point")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="new directory")
    parser.add_argument("--saved", nargs=2, type=Path, metavar=("MIXER", "LOOP"))
    args = parser.parse_args()
    mixer = archive(Path(__file__).with_name("mixer.json").read_bytes())
    loop = archive(loop_model())
    check_mixer(inspect(mixer))
    meta, _ = worker.prepare(dict(source=worker.DAW, target="arrangement@1",
                                  options=dict(normalizeAudio=True, resolveAudioLoops=True)), loop)
    windows = meta["report"]["audioWindows"]
    check([(w["startBeat"], w["startFrame"], w["frameCount"]) for w in windows] ==
          [(3.99, 48, 96), (3.998, 24, 120), (4.006, 24, 120)], "loop windows")
    print("SDK mixer and loop windows matched")
    if args.write:
        args.write.mkdir()
        for name, data in (("mixer", mixer), ("loop", loop)):
            with (args.write / (name + ".dawproject")).open("xb") as f:
                f.write(data)
    if args.saved:
        check_mixer(inspect(args.saved[0].read_bytes()))
        clips = inspect(args.saved[1].read_bytes()).findall(".//Clip")
        check(len(clips) == len(windows), "expected materialized audio")
        for clip, w, end in zip(clips, windows, (3.998, 4.006, 4.0135)):
            check(clip.find("Audio").get("sampleRate") == "24000", "sample rate")
            check(float(clip.attrib["playStart"]) * 24000 == w["startFrame"], "offset")
            pos = float(clip.attrib["time"])
            check(round(pos * 960) == round(w["startBeat"] * 960), "start")
            check(round((pos + float(clip.attrib["duration"])) * 960) == round(end * 960), "end")
        print("External mixer and three audio intervals matched at 960 PPQ")


if __name__ == "__main__":
    main()
