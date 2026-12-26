"""Synthetic stereo checks for an installed DAWproject clip renderer."""
from argparse import ArgumentParser
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker

RATE = 24000


def fixture():
    buf = BytesIO()
    with wave.open(buf, "wb") as wav:
        wav.setparams((2, 2, RATE, 0, "NONE", ""))
        wav.writeframes(b"".join(struct.pack("<h", round(8000*math.sin(i*math.tau*f/RATE)))
                                 for i in range(RATE) for f in (440, 660)))
    raw = buf.getvalue()
    model = json.loads(Path(__file__).with_name("arrangement.json").read_bytes())
    model["assets"]["audio/test.wav"] = b64encode(raw).decode()
    model["project"][2][2][2][0][1]["contentType"] = "audio"
    clip = model["project"][2][-1][2][0][2][0][2][0][2][0]
    clip[1] = dict(time="0", duration="3", contentTimeUnit="seconds", playStart="0")
    clip[2] = [["Audio", dict(channels="2", sampleRate=str(RATE), duration="1"),
                [["File", dict(path="audio/test.wav"), []]]]]
    return model, clip, dict(clip=0, sourceSha256=sha256(raw).hexdigest())


def pcm(archive):
    with ZipFile(BytesIO(archive)) as z:
        root = ET.fromstring(z.read("project.xml"))
        wav = z.read(root.find(".//Audio/File").attrib["path"])
    with wave.open(BytesIO(wav)) as w:
        if w.getparams()[:3] != (2, 3, RATE):
            raise ValueError("Expected stereo PCM24")
        return w.readframes(w.getnframes())


def measure(data, channel, low, high):
    values = [int.from_bytes(data[6*i+channel*3:6*i+channel*3+3], "little", signed=True)
              for i in range(low, high)]
    return sum(a <= 0 < b for a, b in zip(values, values[1:])) * RATE / (high-low)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, required=True, help="new output directory")
    parser.add_argument("--client", type=Path)
    parser.add_argument("--native", action="store_true")
    args = parser.parse_args()
    args.write.mkdir()
    model, clip, common = fixture()
    cases = [("rate", dict(warp=dict(cycleBeats=3)), (440/1.5, 660/1.5))]
    if args.native:
        cases += [("shift", dict(pitchRanges=[dict(start=0, end=1, semitones=12)]), (880, 1320)),
                  ("warp", dict(warp=dict(cycleBeats=3, markers=[[.5, .25]], preservePitch=True)), (440, 660))]
    for name, changes, expected in cases:
        edit = dict(common, **changes)
        clip[1]["duration"] = "2" if name == "shift" else "3"
        source = json.dumps(model).encode()
        route = dict(source="arrangement@1", target=worker.DAW, options=dict(renderClips=[edit]))
        meta, archive = worker.prepare(route, source)
        samples = pcm(archive)
        count = 24000 if name == "shift" else 36000
        if len(samples) != 6*count or meta["report"]["renderedClips"][0]["clippedSamples"]:
            raise ValueError("Unexpected length or clipping")
        hz = [measure(samples, i, 4800, count-4800) for i in (0, 1)]
        if any(abs(a-b) > 5 for a, b in zip(hz, expected)):
            raise ValueError((name, hz))
        print(name, count, [round(f, 2) for f in hz], sha256(samples).hexdigest())
        input_file = args.write / (name+".json")
        input_file.write_bytes(source)
        (args.write / (name+".dawproject")).write_bytes(archive)
        if args.client:
            subprocess.run([sys.executable, "-m", "ostf_sdk.conversion_demo", args.client,
                            input_file, "arrangement@1", worker.DAW, "--render-clip",
                            json.dumps(edit, separators=(",", ":")), "--accept-loss"], check=True)


if __name__ == "__main__":
    main()
