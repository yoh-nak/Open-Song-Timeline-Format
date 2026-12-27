"""Generate and compare trusted DAWproject source timing and PCM24 prints."""
from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check_clip_warp import fixture
from ostf_sdk import conversion_worker as worker


def example(stretch=False):
    model, clip, edit = fixture()
    audio, = clip[2]
    audio[1]["algorithm"] = "stretch" if stretch else "repitch"
    points = [["Warp", dict(time=t, contentTime=s), []]
              for t, s in [("0", "0"), ("1.5", ".25"), ("3", "1")]]
    clip[1] = dict(time="1", playStart=".5", playStop="2.5", contentTimeUnit="beats")
    clip[2] = [["Warps", dict(id="map", contentTimeUnit="seconds", timeUnit="beats"), [audio, *points]]]
    group = model["project"][2][-1][2][0][2][0][2][0]
    group[2].append(["Clip", dict(time="4", duration="3", reference="map", contentTimeUnit="beats"), []])
    return json.dumps(model).encode(), [dict(edit, clip=i) for i in range(2)]


def decoded(data):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
        result = []
        for clip in root.iter("Clip"):
            with wave.open(BytesIO(z.read(clip.find("Audio/File").attrib["path"]))) as w:
                if w.getparams()[:3] != (2, 3, 24000):
                    raise ValueError("Expected PCM24 stereo")
                result.append((float(clip.attrib["time"]), float(clip.attrib["duration"]), w.readframes(w.getnframes())))
        return result


def compare(left, right):
    a, b = decoded(left), decoded(right)
    if len(a) != 2 or len(b) != 2:
        raise ValueError("Expected two prints")
    for (start, size, x), (other, duration, y) in zip(a, b):
        if (start, size, len(x)) != (other, duration, len(y)):
            raise ValueError("Changed interval or sample count")
        def sample(buf, i):
            return int.from_bytes(buf[i:i+3], "little", signed=True)
        maximum = max(abs(sample(x, i)-sample(y, i)) for i in range(0, len(x), 3))
        print("beat", start, "frames", len(x)//6, "max PCM24 delta", maximum)
        if maximum > 2:
            raise ValueError("PCM24 difference above two units")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, required=True)
    parser.add_argument("--client", type=Path)
    parser.add_argument("--native", action="store_true")
    parser.add_argument("--saved", type=Path)
    args = parser.parse_args()
    args.write.mkdir()
    data, edits = example(args.native)
    export = dict(source="arrangement@1", target=worker.DAW)
    back = dict(source=worker.DAW, target="arrangement@1")
    _, original = worker.prepare(export, data)
    path = args.write / "source.dawproject"
    path.write_bytes(original)
    _, preserved = worker.prepare(back, original)
    if json.loads(preserved) != json.loads(data):
        raise ValueError("Source map changed")
    opts = dict(resolveClipTiming=True, normalizeAudio=True)
    meta, resolved = worker.prepare(dict(back, options=opts), original)
    windows = meta["report"]["audioWindows"]
    if [(w["startBeat"], w["startFrame"], w["frameCount"]) for w in windows] != [(1, 2000, 16000), (4, 0, 24000)]:
        raise ValueError("Incorrect source trim")
    if any(w["warp"]["markers"] != [[.5, .25]] for w in windows):
        raise ValueError("Incorrect marker")
    _, printed = worker.prepare(dict(export, options=dict(renderClips=edits)), resolved)
    (args.write / "printed.dawproject").write_bytes(printed)
    if [(t, beats, len(pcm)//6) for t, beats, pcm in decoded(printed)] != [(1, 2, 24000), (4, 3, 48000)]:
        raise ValueError("Incorrect rendered length")
    print("Editable map, two source trims and two rendered lengths matched")
    if args.client:
        subprocess.run([sys.executable, "-m", "ostf_sdk.conversion_demo", args.client, path, worker.DAW,
                        "arrangement@1", "--normalize-audio", "--resolve-clip-timing", "--accept-loss"], check=True)
    if args.saved:
        compare(printed, args.saved.read_bytes())


if __name__ == "__main__":
    main()
