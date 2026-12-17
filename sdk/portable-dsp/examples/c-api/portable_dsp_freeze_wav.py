# SPDX-License-Identifier: MIT
"""Sustain the spectrum immediately before a selected frame of a PCM WAV."""

import argparse
from array import array
from contextlib import nullcontext
import json
from pathlib import Path
import subprocess
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks,
                       process_pcm16_or_pcm24_wav)


class _Freeze:
    def __init__(self, start, frozen, fade, mix):
        self.start, self.frozen, self.fade, self.mix = start, frozen, fade, mix
        self.frame = 0

    def process(self, block):
        channels = len(self.frozen)
        length = len(self.frozen[0])
        for i in range(0, len(block), channels):
            n = self.frame - self.start
            if 0 <= n < length:
                wet = self.mix * min(1, n/self.fade, (length-1-n)/self.fade)
                for ch in range(channels):
                    block[i+ch] += wet * (self.frozen[ch][n] - block[i+ch])
            self.frame += 1


def render(helper, source, destination, *, start_frame, hold_ms=2000, fade_ms=20, mix=1,
           block_frames=DEFAULT_BLOCK_FRAMES):
    """Crossfade over the original timeline and extend it if the hold outlasts the WAV."""
    for key, value, lo, hi in (("hold_ms", hold_ms, 10, 30000), ("fade_ms", fade_ms, 1, 15000),
                               ("mix", mix, 0, 1)):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"{key} must be between {lo} and {hi}.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")
    with _open_pcm_wav(source, (2, 3, 4)) as (stream, width, channels, rate):
        frames = stream.getnframes()
        if type(start_frame) is not int or not 1280 <= start_frame < frames:
            raise ValueError("Capture needs 1280 preceding frames inside the source.")
        if not 16000 <= rate <= 96000 or 2*fade_ms > hold_ms:
            raise ValueError("Use 16–96 kHz and a fade no longer than half the hold.")
        stream.setpos(start_frame - 1280)
        capture = next(_read_pcm_blocks(stream, 1280, width, channels, 1280))
    length, fade = (round(rate*ms/1000) for ms in (hold_ms, fade_ms))
    if start_frame + fade > frames:
        raise ValueError("Leave the first fade inside the source.")
    frozen = []
    for ch in range(channels):
        data = subprocess.run([str(Path(helper).resolve(strict=True)), str(rate), str(length)],
                              input=capture[ch::channels].tobytes(), stdout=subprocess.PIPE, check=True)
        if len(data.stdout) != length*4:
            raise ValueError("Unexpected freeze synthesis length.")
        frozen.append(array("f", data.stdout))

    def prepare(*, sample_rate_hz, channels, max_block_frames):
        if sample_rate_hz != rate or channels != len(frozen):
            raise ValueError("Source format changed during synthesis.")
        return nullcontext(_Freeze(start_frame, frozen, fade, mix))

    tail = max(0, start_frame + length - frames) if mix else 0
    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     requested_tail_frames=tail, measure_output_peaks=True, reject_clipping=True)
    return info | dict(startFrame=start_frame, holdFrames=length, fadeFrames=fade, mix=mix)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("helper")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--start-frame", type=int, required=True)
    parser.add_argument("--hold-ms", type=float, default=2000)
    parser.add_argument("--fade-ms", type=float, default=20)
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
