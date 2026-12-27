# SPDX-License-Identifier: MIT
"""Compare Studio's WAV adapter with SDK Python analysis and C++ pitch_pcm."""
import argparse
import math
import statistics
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "c-api"))
from portable_dsp_analysis import analyze_pcm_window


def check(probe, reference, rate, cents, directory):
    first = 137
    width = 4 * ((rate + 79) // 80)
    count = width * 2 + 23
    pcm = [round(12000 * math.sin(math.tau * (215 + 30*i/rate) * i/rate)) for i in range(count)]
    src, dst = directory / "in.wav", directory / f"{rate}.wav"
    with wave.open(str(src), "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", ""))
        w.writeframes(bytes(first*2) + struct.pack(f"<{count}h", *pcm) + bytes(50))
    observed = subprocess.check_output([probe, "--sdk-note", src, str(first), str(count), str(cents), dst])
    hz, windows = observed.split()
    points = []
    offset = 0
    while True:
        result = analyze_pcm_window([x / 32768 for x in pcm[offset:offset+width]],
                                    sample_rate_hz=rate, start_frame=first+offset)
        points.append((first+offset+width//2, result["pitchHz"]))
        if offset + width == count:
            break
        offset = min(offset + width//2, count-width)
    expected = statistics.median(p[1] for p in points)
    if int(windows) != len(points) or abs(float(hz) - expected) > 1e-8:
        raise ValueError((rate, observed, expected))
    end = first + count
    plan = [1, rate, first, count, 2, 1, first, cents, end, cents,
            first, end, len(points), *(x for point in points for x in point), *pcm]
    raw = subprocess.check_output([reference], input=(" ".join(map(str, plan)) + "\n").encode())
    with wave.open(str(dst), "rb") as w:
        if w.getparams()[:4] != (1, 2, rate, count) or w.readframes(count) != raw:
            raise ValueError(f"{rate}: PCM mismatch")
    print(rate, cents, len(points), expected, "Hz, exact PCM")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", required=True, type=Path)
    parser.add_argument("--reference", required=True, type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        for rate, cents in [(16000, 300), (44100, -300), (48000, 600)]:
            check(args.probe.resolve(), args.reference.resolve(), rate, cents, Path(folder))
