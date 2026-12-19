# SPDX-License-Identifier: MIT
"""Render four attacks using the installed SDK consumer. Requires a new output directory."""
from array import array
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import wave


def phrase():
    for hz in (220, 329.63, 293.66, 440):
        for i in range(60000):
            t = i / 48000
            phase = math.tau * hz * t
            yield min(1, i/45)*math.exp(-11*t)*(.4*math.sin(phase) + .15*math.sin(3*phase))


def write(path, channels, samples):
    data = b"".join(round(x * 8388608).to_bytes(3, "little", signed=True) for x in samples)
    with path.open("xb") as f, wave.open(f, "wb") as wav:
        wav.setparams((channels, 3, 48000, 0, "NONE", ""))
        wav.writeframes(data)


if __name__ == "__main__":
    exe, output = map(Path, sys.argv[1:])
    output.mkdir()
    dry = array("f", (round(x * 8388608) / 8388608 for x in phrase()))
    write(output / "dry.wav", 1, dry)
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "dry.f32").write_bytes(dry.tobytes())
        subprocess.run([str(exe.resolve()), "listen"], cwd=tmp, check=True)
        for name in ("hall", "reverse", "room", "plate", "reverse-room", "reverse-plate"):
            wet = array("f")
            wet.frombytes((Path(tmp) / (name + ".f32")).read_bytes())
            if len(wet) != 2 * (len(dry) + 78030):
                raise ValueError("Unexpected stereo frame count")
            write(output / (name + ".wav"), 2, wet)
