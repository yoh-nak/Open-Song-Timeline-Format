# SPDX-License-Identifier: MIT
"""Check the installed-library consumer with independent WAV I/O."""

import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import wave


def chunk(tag, payload):
    return tag + struct.pack("<I", len(payload)) + payload + bytes(len(payload) % 2)


def check_gain(tool, root):
    source = root / "入力.wav"
    output = root / "出力.wav"
    samples = (8192, -4096, 1, -1) * 2050
    with wave.open(str(source), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    original = source.read_bytes()
    # Include an odd-sized unknown chunk to exercise chunk offsets and padding.
    body = original[8:12] + chunk(b"JUNK", b"x") + original[12:]
    original = chunk(b"RIFF", body)
    source.write_bytes(original)
    result = subprocess.run([tool, source, output, "0.5"], check=True, capture_output=True)
    assert json.loads(result.stdout) == {
        "operation": "gain", "resultVersion": 1, "linearGain": 0.5,
        "sampleRateHz": 48000, "channels": 2, "frames": 4100, "clippedSamples": 0,
    }
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 4100)
        assert stream.readframes(4100) == struct.pack("<hhhh", 4096, -2048, 1, -1) * 2050
    assert source.read_bytes() == original
    unchanged = output.read_bytes()
    for occupied in (source, output):
        assert subprocess.run([tool, source, occupied, "1"], capture_output=True).returncode == 1
    assert source.read_bytes() == original and output.read_bytes() == unchanged

    rejected = root / "rejected.wav"
    for gain in ("-1", "nan", "1junk", "1e99999"):
        assert subprocess.run([tool, source, rejected, gain], capture_output=True).returncode == 1
        assert not rejected.exists()
    source.write_bytes(original[:-1])
    assert subprocess.run([tool, source, rejected, "1"], capture_output=True).returncode == 1
    assert not rejected.exists()


def check_clipping(tool, root):
    source = root / "mono.wav"
    output = root / "clipped.wav"
    with wave.open(str(source), "wb") as stream:
        stream.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<hhh", 20000, -20000, 0))
    result = subprocess.run([tool, source, output, "2"], check=True, capture_output=True)
    assert json.loads(result.stdout)["clippedSamples"] == 2
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 44100, 3)
        assert stream.readframes(3) == struct.pack("<hhh", 32767, -32768, 0)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        check_gain(sys.argv[1], Path(directory))
        check_clipping(sys.argv[1], Path(directory))
