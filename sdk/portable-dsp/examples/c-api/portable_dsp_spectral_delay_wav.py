# SPDX-License-Identifier: MIT
"""Delay three groups of spectrum bins independently in a new PCM WAV."""

import argparse
from array import array
from contextlib import ExitStack
import json
from pathlib import Path
import subprocess
import tempfile
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks,
                       new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples)


def render(helper, source, destination, *, delays_ms=(0, 150, 300), crossovers=(500, 3000),
           mix=1, trim_db=0, block_frames=DEFAULT_BLOCK_FRAMES):
    """Render low, mid and high delays with a shared time origin across channels."""
    if len(delays_ms) != 3 or any(type(v) not in (int, float) or not 0 <= v <= 3000 for v in delays_ms):
        raise ValueError("Use three delays from 0 to 3000 ms.")
    if len(crossovers) != 2 or any(type(v) is not int for v in crossovers):
        raise ValueError("Use two integer crossover frequencies in Hz.")
    for name, v, lo, hi in (("mix", mix, 0, 1), ("trim_db", trim_db, -36, 0)):
        if type(v) not in (float, int) or not lo <= v <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")
    with ExitStack() as stack:
        stream, width, channels, rate = stack.enter_context(_open_pcm_wav(source, (2, 3, 4)))
        count = stream.getnframes()
        low, high = crossovers
        if not 16000 <= rate <= 96000 or low < rate/1024 or high-low < rate/1024 or high >= rate//2:
            raise ValueError("Use 16–96 kHz and separate the edges by at least one bin below Nyquist.")
        delays = [round(v*rate/1000) for v in delays_ms]
        tail = max(delays) + (1023 if len(set(delays)) > 1 else 0) if count and mix else 0
        create, write = ((new_pcm16_wav, write_pcm16_samples) if width == 2
                         else (new_pcm24_wav, write_pcm24_samples))
        gain = 10**(trim_db/20)
        with create(destination, channels=channels, rate=rate, frames=count+tail) as out:
            wet = []
            if count and mix:
                command = [str(Path(helper).resolve(strict=True)), *map(str, (rate, count, low, high, *delays))]
                # Temporary streams bound RAM independently of the song duration.
                for ch in range(channels):
                    result = stack.enter_context(tempfile.TemporaryFile())
                    with tempfile.TemporaryFile() as raw:
                        stream.rewind()
                        for block in _read_pcm_blocks(stream, count, width, channels, block_frames):
                            block[ch::channels].tofile(raw)
                        raw.seek(0)
                        subprocess.run(command, stdin=raw, stdout=result, check=True)
                    if result.tell() != (count+tail)*4:
                        raise ValueError("Unexpected synthesis length.")
                    result.seek(0)
                    wet.append(result)
            stream.rewind()
            dry = _read_pcm_blocks(stream, count, width, channels, block_frames)
            for start in range(0, count+tail, block_frames):
                frames = min(block_frames, count+tail-start)
                block = next(dry) if start < count else array("f")
                block.extend([0.0]*(frames*channels-len(block)))
                output = [(1-mix)*x for x in block]
                for ch, result in enumerate(wet):
                    data = array("f")
                    data.fromfile(result, frames)
                    for i, x in enumerate(data):
                        output[i*channels+ch] += mix*x
                write(out, [gain*x for x in output], reject_clipping=True)
    return dict(sampleRateHz=rate, channels=channels, sourceFrames=count, outputFrames=count+tail,
                tailFrames=tail, delaysFrames=delays, crossoversHz=list(crossovers), mix=mix, trimDb=trim_db)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("helper", "source", "destination"):
        parser.add_argument(name)
    parser.add_argument("--delays-ms", nargs=3, type=float, default=(0, 150, 300))
    parser.add_argument("--crossovers", nargs=2, type=int, default=(500, 3000))
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--trim-db", type=float, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
