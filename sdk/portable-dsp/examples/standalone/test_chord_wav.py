# SPDX-License-Identifier: MIT
"""Check the independent C++ synth and its PCM16 and packed PCM24 output."""

import math
from pathlib import Path
import subprocess
import sys
import tempfile
import wave


def expected_sample(frame, bits):
    sample = 0.0
    for key, on, off in ((60, 0, 24576), (64, 3072, 15360), (67, 6144, 33792)):
        if not on <= frame < off + 6144:
            continue
        envelope = min(1.0, (frame - on + 1) / 3072) if frame < off else (off + 6144 - frame - 1) / 6144
        frequency = 440 * 2 ** ((key - 69) / 12)
        sample += 0.25 * envelope * math.sin(math.tau * frequency * (frame - on) / 48000)
    return round(sample * (1 << (bits - 1)))


def check_output(command, destination, bits):
    subprocess.run(command, check=True, capture_output=True, timeout=30)
    original = destination.read_bytes()
    width = bits // 8
    with wave.open(str(destination), "rb") as wav:
        assert wav.getparams()[:4] == (2, width, 48000, 49152)
        pcm = wav.readframes(wav.getnframes())
    channels = [int.from_bytes(pcm[index:index + width], "little", signed=True)
                for index in range(0, len(pcm), width)]
    left, right = channels[::2], channels[1::2]
    assert len(left) == 49152 and left == right
    assert any(left[6144:15360])
    assert not any(left[39936:])
    for frame in (1, 3072, 4097, 6144, 8193, 15360, 20000, 24576, 33793, 39935, 49151):
        assert abs(left[frame] - expected_sample(frame, bits)) <= 1, (bits, frame)
    duplicate = subprocess.run(command, capture_output=True, timeout=30)
    assert duplicate.returncode == 1 and b"unused name" in duplicate.stderr
    assert destination.read_bytes() == original
    return left


def check(executable):
    with tempfile.TemporaryDirectory() as folder:
        default = Path(folder) / "和音16.wav"
        depth24 = Path(folder) / "和音24.wav"
        pcm16 = check_output([executable, "--output", default], default, 16)
        pcm24 = check_output([executable, "--output", depth24, "--sample-bits", "24"], depth24, 24)
        assert all(abs(high - 256 * low) <= 129 for low, high in zip(pcm16, pcm24, strict=True))
        assert pcm16[1] == 0 and pcm24[1] != 0
        explicit16 = Path(folder) / "explicit16.wav"
        subprocess.run([executable, "--output", explicit16, "--sample-bits", "16"],
                       check=True, capture_output=True, timeout=30)
        assert default.read_bytes() == explicit16.read_bytes()
        unsupported = Path(folder) / "unsupported.wav"
        result = subprocess.run([executable, "--output", unsupported, "--sample-bits", "32"],
                                capture_output=True, timeout=30)
        assert result.returncode == 1 and not unsupported.exists()


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
