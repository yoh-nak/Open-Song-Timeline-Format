# SPDX-License-Identifier: MIT
"""Compare the exported stereo echoes with an independent PCM recurrence."""

from array import array
from fractions import Fraction
from pathlib import Path
import subprocess
import sys
import tempfile
import wave


def read(path):
    with wave.open(str(path), "rb") as stream:
        if stream.getparams()[:4] != (2, 2, 48000, 288000):
            raise ValueError(stream.getparams())
        pcm = array("h", stream.readframes(288000))
        if sys.byteorder != "little":
            pcm.byteswap()
        if len(pcm) != 576000 or max(pcm) < 1000 or max(map(abs, pcm)) >= 32767:
            raise ValueError("Unexpected PCM size or peak")
        return pcm


def check(executable, directory):
    audio = {}
    for mode in ("dry", "stereo", "ping-pong"):
        path = directory / (mode + ".wav")
        subprocess.run([executable, mode, path], check=True)
        audio[mode] = read(path)
    dry = audio["dry"]
    verify(dry, audio["stereo"], "stereo", (12000, 18000))
    verify(dry, audio["ping-pong"], "ping-pong", (12000, 12000))

    cases = [
        ("stereo", "120", "1/8", "1/8."),
        ("ping-pong", "120", "1/8"),
        ("stereo", "123.456", "1/4t", "1/16."),
        ("stereo", "97.5", "1/4.", "1/16t"),
        ("ping-pong", "120", "1/8t"),
        ("ping-pong", "120", "1/8."),
        ("stereo", "20", "1/4"),
        ("stereo", "400", "1/16"),
        ("stereo", "256", "1/16"),  # 2812.5 frames rounds up
    ]
    for index, (mode, bpm, *notes) in enumerate(cases):
        path = directory / f"sync-{index}.wav"
        subprocess.run([executable, mode, path, bpm, *notes], check=True)
        wet = read(path)
        intervals = [frames(bpm, note) for note in notes]
        verify(dry, wet, mode, (intervals[0], intervals[-1]))
        if index < 2 and path.read_bytes() != (directory / (mode + ".wav")).read_bytes():
            raise ValueError("Equivalent note values changed the default export")

    invalid = [("stereo", bpm, "1/8") for bpm in
               ("", "19.999", "400.001", "120.", "120.0001", "NaN", "1e2", "-120", "9" * 30)]
    invalid += [("dry", "120", "1/8"), ("ping-pong", "120", "1/8", "1/4"),
                ("stereo", "120", "1/8", "1/8.t"), ("stereo", "120", "1/0")]
    path = directory / "invalid.wav"
    for mode, *args in invalid:
        result = subprocess.run([executable, mode, path, *args], capture_output=True)
        if result.returncode != 2 or path.exists():
            raise ValueError((mode, args, result))


def frames(bpm, note):
    modifier = {".": Fraction(3, 2), "t": Fraction(2, 3)}.get(note[-1], 1)
    beats = 4 * Fraction(note.rstrip(".t")) * modifier
    return int(48000 * 60 * beats / Fraction(bpm) + Fraction(1, 2))


def verify(dry, wet, mode, intervals):
    # With a 50/50 mix and 0.5 feedback, eliminate the internal
    # delay state using the earlier output on the source channel.
    # y[t] = dry[t]/2 + dry[t-D]/4 + y[t-D]/2.
    worst = 0
    for i, sample in enumerate(wet):
        ch = i % 2
        previous = i - 2 * (intervals[1 - ch if mode == "ping-pong" else ch])
        if mode == "ping-pong":
            previous ^= 1
        expected = dry[i] / 2
        if previous >= 0:
            expected += dry[previous] / 4 + wet[previous] / 2
        worst = max(worst, abs(sample - expected))
    print(mode, intervals, "maximum PCM16 residual", worst)
    # Each rounded PCM sample contributes at most half a code.
    if worst > 1.125:
        raise ValueError("Echo timing, routing or level mismatch")



if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        check(sys.argv[1], Path(folder))
