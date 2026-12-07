# SPDX-License-Identifier: MIT
"""Check the independent C++ synth and its PCM16 WAVE output."""

import math
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import wave


def expected_sample(frame):
    sample = 0.0
    for key, on, off in ((60, 0, 24576), (64, 3072, 15360), (67, 6144, 33792)):
        if not on <= frame < off + 6144:
            continue
        envelope = min(1.0, (frame - on + 1) / 3072) if frame < off else (off + 6144 - frame - 1) / 6144
        frequency = 440 * 2 ** ((key - 69) / 12)
        sample += 0.25 * envelope * math.sin(math.tau * frequency * (frame - on) / 48000)
    return round(sample * 32768)


def check(executable):
    with tempfile.TemporaryDirectory() as folder:
        destination = Path(folder) / "和音.wav"
        command = [executable, "--output", destination]
        subprocess.run(command, check=True, capture_output=True, timeout=30)
        original = destination.read_bytes()
        with wave.open(str(destination), "rb") as wav:
            assert wav.getparams()[:4] == (2, 2, 48000, 49152)
            samples = list(struct.iter_unpack("<hh", wav.readframes(wav.getnframes())))
        assert len(samples) == 49152 and all(left == right for left, right in samples)
        assert any(left for left, _ in samples[6144:15360])
        assert all(left == 0 for left, _ in samples[39936:])
        for frame in (1, 3072, 4097, 6144, 8193, 15360, 20000, 24576, 33793, 39935, 49151):
            assert abs(samples[frame][0] - expected_sample(frame)) <= 1, frame
        duplicate = subprocess.run(command, capture_output=True, timeout=30)
        assert duplicate.returncode == 1 and b"unused name" in duplicate.stderr
        assert destination.read_bytes() == original


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
