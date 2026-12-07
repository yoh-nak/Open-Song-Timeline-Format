# SPDX-License-Identifier: MIT
"""Check the C++ chord WAV and optionally compare it with the C ABI renderer."""

import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import wave


NOTES = ((60, 0, 24576), (64, 3072, 15360), (67, 6144, 33792))
RATE, FRAMES = 48000, 49152
ATTACK, RELEASE = 3072, 6144


def frequency(key):
    return 440 * 2 ** ((key - 69) / 12)


def expected_sample(frame, bits):
    sample = 0.0
    for key, on, off in NOTES:
        if not on <= frame < off + RELEASE:
            continue
        envelope = min(1.0, (frame - on + 1) / ATTACK) if frame < off else (off + RELEASE - frame - 1) / RELEASE
        sample += 0.25 * envelope * math.sin(math.tau * frequency(key) * (frame - on) / RATE)
    return round(sample * (1 << (bits - 1)))


def read_stereo_samples(destination, bits):
    width = bits // 8
    with wave.open(str(destination), "rb") as wav:
        assert wav.getparams()[:4] == (2, width, RATE, FRAMES)
        pcm = wav.readframes(wav.getnframes())
    assert len(pcm) == FRAMES * 2 * width
    channels = [int.from_bytes(pcm[index:index + width], "little", signed=True)
                for index in range(0, len(pcm), width)]
    left, right = channels[::2], channels[1::2]
    assert left == right
    return left


def check_output(command, destination, bits):
    subprocess.run(command, check=True, capture_output=True, timeout=30)
    original = destination.read_bytes()
    left = read_stereo_samples(destination, bits)
    assert any(left[6144:15360])
    assert not any(left[39936:])
    for frame in (1, 3072, 4097, 6144, 8193, 15360, 20000, 24576, 33793, 39935, 49151):
        assert abs(left[frame] - expected_sample(frame, bits)) <= 1, (bits, frame)
    duplicate = subprocess.run(command, capture_output=True, timeout=30)
    assert duplicate.returncode == 1 and b"unused name" in duplicate.stderr
    assert destination.read_bytes() == original
    return left


def compare_c_abi(renderer, library, folder, pcm16, pcm24):
    events = []
    for note_id, (key, on, off) in enumerate(NOTES, start=1):
        events.append({"frame": on, "kind": "note-on", "noteId": note_id,
                       "frequencyHz": frequency(key), "linearGain": 0.25})
        events.append({"frame": off, "kind": "note-off", "noteId": note_id})
    program = folder / "chord.json"
    program.write_text(json.dumps({
        "programVersion": 1, "sampleRateHz": RATE, "channels": 2, "frames": FRAMES,
        "attackFrames": ATTACK, "releaseFrames": RELEASE,
        "events": sorted(events, key=lambda event: event["frame"]),
    }), encoding="utf-8")
    for bits, reference in ((16, pcm16), (24, pcm24)):
        destination = folder / f"c-abi-{bits}.wav"
        subprocess.run([sys.executable, "-B", renderer, library, program, destination,
                        "--voice-pool", "3", "4096", "--block-frames", "257", "--sample-bits", str(bits)],
                       check=True, timeout=30)
        actual = read_stereo_samples(destination, bits)
        for frame, (cpp, c_abi) in enumerate(zip(reference, actual, strict=True)):
            # Allow a one-code rounding difference between independently built consumers.
            assert abs(cpp - c_abi) <= 1, (bits, frame, cpp, c_abi)
        print(f"PCM{bits}: {FRAMES} stereo frames agree within one code")


def check(executable, c_abi):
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
        if c_abi:
            compare_c_abi(*c_abi, Path(folder), pcm16, pcm24)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("--c-abi", nargs=2, metavar=("RENDERER", "LIBRARY"), type=Path)
    args = parser.parse_args()
    check(args.executable.resolve(strict=True),
          [path.resolve(strict=True) for path in args.c_abi] if args.c_abi else None)
