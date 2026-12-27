"""Compare a synthetic PCM test ramp across a tempo change and independent resave."""
from argparse import ArgumentParser
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import struct
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from ostf_sdk import conversion_worker as worker
from check_mixer import loop_model


def fixture():
    model = json.loads(loop_model())
    buf = BytesIO()
    with wave.open(buf, "wb") as wav:
        wav.setparams((1, 2, 24000, 0, "NONE", ""))
        wav.writeframes(struct.pack("<240h", *(i * 100 - 12000 for i in range(240))))
    model["assets"]["audio/test.wav"] = b64encode(buf.getvalue()).decode()
    clip = model["project"][2][-1][2][0][2][0][2][0][2][0]
    clip[1].update(time="3.75", duration=".625", fadeInTime=".5", fadeOutTime=".125")
    edit = dict(clip=0, sourceSha256=sha256(buf.getvalue()).hexdigest(), gainDb=-6)
    return json.dumps(model).encode(), edit


def check(data):
    with ZipFile(BytesIO(data)) as z:
        root = ET.fromstring(z.read("project.xml"))
        clip, = root.findall(".//Clip")
        if any(k in clip.attrib for k in ("loopStart", "loopEnd")) or any(
                float(clip.get(k, "0")) for k in ("fadeInTime", "fadeOutTime", "playStart")):
            raise ValueError("Repeated edits")
        raw = z.read(clip.find("Audio/File").attrib["path"])
    with wave.open(BytesIO(raw)) as wav:
        if wav.getparams()[:4] != (1, 3, 24000, 9000):
            raise ValueError("Unexpected rendered WAV format")
        frames = wav.readframes(9000)
    for i in range(9000):
        # First 96 samples from frame 48, then 120-sample loops from frame 24.
        original = 48 + i if i < 96 else 24 + (i - 96) % 120
        elapsed = i / 12000 if i < 3000 else .25 + (i - 3000) / 16000
        env = min(1, elapsed / .5) * min(1, (.625 - elapsed) / .125)
        expected = round((original * 100 - 12000) * 256 * 10 ** (-6 / 20) * env)
        sample = int.from_bytes(frames[3*i:3*i+3], "little", signed=True)
        if abs(sample - expected) > 1:
            raise ValueError(f"PCM mismatch at frame {i}")
    print("9000 PCM24 samples matched within one LSB", sha256(raw).hexdigest())
    return raw


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path)
    parser.add_argument("--saved", type=Path)
    args = parser.parse_args()
    model, edit = fixture()
    route = dict(source="arrangement@1", target=worker.DAW, options=dict(renderClips=[edit]))
    meta, archive = worker.prepare(route, model)
    raw = check(archive)
    if args.write:
        args.write.mkdir()
        (args.write / "source.json").write_bytes(model)
        (args.write / "edit.json").write_text(json.dumps(edit, separators=(",", ":")), encoding="utf8")
        (args.write / "rendered.dawproject").write_bytes(archive)
    if args.saved and check(args.saved.read_bytes()) != raw:
        raise ValueError("Embedded WAV bytes changed on resave")
