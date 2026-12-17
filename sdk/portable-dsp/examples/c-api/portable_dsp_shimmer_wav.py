# SPDX-License-Identifier: MIT
"""Blend octave-up audio into a stereo hall send at 48 kHz."""

import argparse
from array import array
import json
from pathlib import Path
import subprocess
import tempfile
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks,
                       new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples)


def render(helper, source, destination, *, shimmer=65, decay_cs=350, pre_ms=25, mix=.45,
           trim_db=0, block_frames=DEFAULT_BLOCK_FRAMES):
    """Return output statistics. Decay is in centiseconds, shimmer is a percent."""
    for name, value, lo, hi in (("shimmer", shimmer, 0, 100), ("decay_cs", decay_cs, 20, 600),
                                ("pre_ms", pre_ms, 0, 200), ("block_frames", block_frames, 1, 65536)):
        if type(value) is not int or not lo <= value <= hi:
            raise ValueError(f"{name} must be an integer between {lo} and {hi}.")
    for name, value, lo, hi in (("mix", mix, 0, 1), ("trim_db", trim_db, -36, 0)):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    with _open_pcm_wav(source, (2, 3, 4)) as (stream, width, channels, rate):
        if rate != 48000:
            raise ValueError("The standalone hall requires 48 kHz input.")
        count = stream.getnframes()
        tail = (decay_cs*480 + pre_ms*48 + 4830) if count and mix else 0
        create, write = ((new_pcm16_wav, write_pcm16_samples) if width == 2
                         else (new_pcm24_wav, write_pcm24_samples))
        gain = 10**(trim_db/20)

        def stereo():
            for data in _read_pcm_blocks(stream, count, width, channels, block_frames):
                yield data if channels == 2 else array("f", (x for v in data for x in (v, v)))
            for start in range(0, tail, block_frames):
                yield array("f", [0]) * (2*min(tail-start, block_frames))

        with create(destination, channels=2, rate=rate, frames=count+tail) as out, tempfile.TemporaryFile() as wet:
            if tail:
                with tempfile.TemporaryFile() as raw:
                    for data in stereo():
                        data.tofile(raw)
                    raw.seek(0)
                    subprocess.run([str(Path(helper).resolve(strict=True)), str(shimmer), str(decay_cs), str(pre_ms)],
                                   stdin=raw, stdout=wet, check=True)
                if wet.tell() != (count+tail)*8:
                    raise ValueError("Unexpected hall output length.")
                wet.seek(0)
                stream.rewind()
            for dry in stereo():
                if tail:
                    data = array("f")
                    data.fromfile(wet, len(dry))
                    output = [gain*((1-mix)*a + mix*b) for a, b in zip(dry, data, strict=True)]
                else:
                    output = [gain*x for x in dry]
                write(out, output, reject_clipping=True)
    return dict(sampleRateHz=rate, channels=2, sourceFrames=count, outputFrames=count+tail,
                tailFrames=tail, shimmerPercent=shimmer, decayCs=decay_cs, preMs=pre_ms, mix=mix)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("helper", "source", "destination"):
        parser.add_argument(name)
    for name, default in (("shimmer", 65), ("decay-cs", 350), ("pre-ms", 25),
                          ("block-frames", DEFAULT_BLOCK_FRAMES)):
        parser.add_argument("--" + name, type=int, default=default)
    parser.add_argument("--mix", type=float, default=.45)
    parser.add_argument("--trim-db", type=float, default=0)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
