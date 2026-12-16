"""Run offline HPSS on PCM16 WAV or a generated short musical example."""
# SPDX-License-Identifier: MIT
import argparse
import array
import ctypes as c
import math
import os
from pathlib import Path
import sys
import wave


def demo():
    rate = 48000
    samples = array.array("h")
    for i in range(4 * rate):
        t = i / rate
        beat = t % 0.5
        tone = sum(math.sin(math.tau * hz * t) for hz in (220, 330, 440))
        hit = math.exp(-beat * 75) * math.sin(math.tau * (170 - 230 * beat) * beat)
        tick = math.exp(-(t % 0.25) * 220) * math.sin(math.tau * 4300 * t)
        samples.append(round(32767 * (0.10 * tone + 0.45 * hit + 0.15 * tick)))
    return samples, 1, rate


def load(path):
    with wave.open(str(path), "rb") as src:
        channels, width, rate, frames = src.getparams()[:4]
        if width != 2 or channels not in (1, 2) or not frames:
            raise ValueError("Expected nonempty mono or stereo PCM16 WAV")
        data = array.array("h", src.readframes(frames))
        if len(data) != frames * channels:
            raise ValueError("Truncated WAV")
        if sys.byteorder != "little":
            data.byteswap()
        return data, channels, rate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("output", type=Path, help="new directory")
    parser.add_argument("wav", nargs="?", type=Path)
    parser.add_argument("--dll-dir", type=Path, help="Windows runtime dependency directory")
    args = parser.parse_args()
    data, channels, rate = load(args.wav) if args.wav else demo()
    pcm = array.array("f", (s / 32768 for s in data))
    buffer = c.c_float * len(data)
    x, h, p = buffer.from_buffer(pcm), buffer(), buffer()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    fn = c.CDLL(str(args.library.resolve())).ostf_hpss_v1
    ptr = c.POINTER(c.c_float)
    fn.argtypes = [ptr, c.c_size_t, c.c_uint, c.c_uint, ptr, ptr]
    fn.restype = c.c_int
    status = fn(x, len(data) // channels, channels, rate, h, p)
    if status:
        raise RuntimeError(f"HPSS failed with status {status}")
    print("peak float reconstruction error", max(abs(a+b-s) for a,b,s in zip(h,p,x)))
    peak = max(max(map(abs, signal)) for signal in (x, h, p))
    scale = 32767 / peak if peak > 32767 / 32768 else 32768
    print("shared PCM16 scale", scale)
    args.output.mkdir(parents=True, exist_ok=False)
    for name, signal in [("mix", x), ("harmonic", h), ("percussive", p)]:
        samples = array.array("h", (round(s * scale) for s in signal))
        if sys.byteorder != "little":
            samples.byteswap()
        with wave.open(str(args.output / (name + ".wav")), "wb") as dst:
            dst.setparams((channels, 2, rate, 0, "NONE", ""))
            dst.writeframes(samples.tobytes())


if __name__ == "__main__":
    main()
