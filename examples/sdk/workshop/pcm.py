"""Mono 16-bit PCM for the listening exercises."""
import struct
import wave
from pathlib import Path


RATE = 12000


def frequency(pitch):
    return 440 * 2 ** ((pitch - 69) / 12)


def write_wav(path: Path, samples):
    pcm = [round(value) for value in samples]
    if any(abs(value) > 32767 for value in pcm):
        raise ValueError("Preview exceeds the PCM headroom")
    with wave.open(str(path), "wb") as output:
        output.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        output.writeframes(struct.pack(f"<{len(pcm)}h", *pcm))


def taper(frame, length, edge):
    return max(0, min(1, frame / edge, (length - 1 - frame) / edge))
