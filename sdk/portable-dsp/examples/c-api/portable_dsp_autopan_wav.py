# SPDX-License-Identifier: MIT
"""Pan a mono or stereo WAV across a stereo output at a fixed rate or tempo."""

import argparse
import json
import math
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks, new_pcm16_wav,
                       new_pcm24_wav, write_pcm16_samples, write_pcm24_samples)


def _pan(left, right, position):
    if right is None:
        angle = (1 + position) * math.pi / 4
        return left * math.cos(angle), left * math.sin(angle)
    # Move the far channel toward the near speaker. The near channel stays put.
    angle = abs(position) * math.pi / 2
    stay, move = math.cos(angle), math.sin(angle)
    if position > 0:
        return left * stay, right + left * move
    return left + right * move, right * stay


def render(source, destination, *, rate_hz=None, bpm=None, beats=None, depth=1,
           phase_deg=0, trim_db=0, block_frames=DEFAULT_BLOCK_FRAMES):
    """Write a stereo WAV. One cycle takes beats quarter notes at constant BPM."""
    def check(name, value, lo, hi):
        if type(value) not in (float, int) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")

    if bpm is None:
        if beats is not None:
            raise ValueError("Beats requires BPM.")
        rate_hz = .5 if rate_hz is None else rate_hz
    else:
        if rate_hz is not None:
            raise ValueError("Choose either Hz or BPM.")
        beats = 4 if beats is None else beats
        check("bpm", bpm, 20, 400)
        check("beats", beats, .125, 64)
        rate_hz = bpm / (60 * beats)
    check("rate_hz", rate_hz, .005, 60)
    check("depth", depth, 0, 1)
    check("phase_deg", phase_deg, -360, 360)
    check("trim_db", trim_db, -36, 0)
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")

    trim = 10 ** (trim_db / 20)
    with _open_pcm_wav(source, (2, 3, 4)) as (stream, width, channels, rate):
        frames = stream.getnframes()
        create, write = ((new_pcm16_wav, write_pcm16_samples) if width == 2
                         else (new_pcm24_wav, write_pcm24_samples))
        with create(destination, channels=2, rate=rate, frames=frames) as output:
            frame = 0
            for block in _read_pcm_blocks(stream, frames, width, channels, block_frames):
                stereo = []
                for i in range(0, len(block), channels):
                    phase = (frame * rate_hz / rate + phase_deg / 360) % 1
                    position = depth * math.sin(math.tau * phase)
                    left, right = _pan(block[i], block[i+1] if channels == 2 else None, position)
                    stereo.extend((left * trim, right * trim))
                    frame += 1
                write(output, stereo, reject_clipping=True)
    return dict(sampleRateHz=rate, sourceChannels=channels, channels=2, outputFrames=frames,
                sampleBits=min(3, width)*8, rateHz=rate_hz, depth=depth, phaseDeg=phase_deg, trimDb=trim_db)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    speed = parser.add_mutually_exclusive_group()
    speed.add_argument("--rate-hz", type=float)
    speed.add_argument("--bpm", type=float)
    parser.add_argument("--beats", type=float)
    parser.add_argument("--depth", type=float, default=1)
    parser.add_argument("--phase-deg", type=float, default=0)
    parser.add_argument("--trim-db", type=float, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
