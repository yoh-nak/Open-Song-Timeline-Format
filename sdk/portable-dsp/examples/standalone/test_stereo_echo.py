# SPDX-License-Identifier: MIT
"""Compare the exported stereo echoes with an independent PCM recurrence."""

from array import array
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
    for mode in ("stereo", "ping-pong"):
        wet = audio[mode]
        # With a 50/50 mix and 0.5 feedback, eliminate the internal
        # delay state using the earlier output on the source channel.
        # y[t] = dry[t]/2 + dry[t-D]/4 + y[t-D]/2.
        worst = 0
        for i, sample in enumerate(wet):
            ch = i % 2
            previous = i - 2 * (18000 if mode == "stereo" and ch == 1 else 12000)
            if mode == "ping-pong":
                previous ^= 1
            expected = dry[i] / 2
            if previous >= 0:
                expected += dry[previous] / 4 + wet[previous] / 2
            worst = max(worst, abs(sample - expected))
        print(mode, "maximum PCM16 residual", worst)
        # Each rounded PCM sample contributes at most half a code.
        if worst > 1.125:
            raise ValueError("Echo timing, routing or level mismatch")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        check(sys.argv[1], Path(folder))
