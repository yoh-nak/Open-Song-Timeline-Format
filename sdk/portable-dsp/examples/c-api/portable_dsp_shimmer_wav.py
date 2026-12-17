# SPDX-License-Identifier: MIT
"""Render a forward or reversed stereo hall with an optional octave-up send at 48 kHz."""

import argparse
from array import array
import json
from pathlib import Path
import subprocess
import tempfile
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks,
                       new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples)


def _reverse_pairs(data):
    """Reverse interleaved stereo frames without exchanging left and right."""
    data.reverse()
    data[::2], data[1::2] = data[1::2], data[::2]
    return data


def render(helper, source, destination, *, shimmer=65, decay_cs=350, pre_ms=25, mix=.45,
           trim_db=0, reverse=False, keep_length=False, block_frames=DEFAULT_BLOCK_FRAMES):
    """Reverse the wet path only. leadFrames reports the dry offset in reverse mode."""
    if type(reverse) is not bool or type(keep_length) is not bool or (keep_length and not reverse):
        raise ValueError("Use boolean flags. Keep length requires reverse mode.")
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
        active = bool(count and mix)
        extension = (decay_cs*480 + pre_ms*48 + 4830) if active and not keep_length else 0
        lead, tail = (extension, 0) if reverse else (0, extension)
        total = count + extension
        create, write = ((new_pcm16_wav, write_pcm16_samples) if width == 2
                         else (new_pcm24_wav, write_pcm24_samples))
        gain = 10**(trim_db/20)

        def silence(frames):
            for start in range(0, frames, block_frames):
                yield array("f", [0]) * (2*min(frames-start, block_frames))

        def stereo(backwards=False):
            for start in range(0, count, block_frames):
                length = min(block_frames, count-start)
                if backwards:
                    stream.setpos(count-start-length)
                data = next(_read_pcm_blocks(stream, length, width, channels, block_frames))
                if channels == 1:
                    data = array("f", (x for v in data for x in (v, v)))
                yield _reverse_pairs(data) if backwards else data

        with create(destination, channels=2, rate=rate, frames=total) as out, tempfile.TemporaryFile() as wet:
            if active:
                with tempfile.TemporaryFile() as raw:
                    for data in stereo(reverse):
                        data.tofile(raw)
                    for data in silence(extension):
                        data.tofile(raw)
                    raw.seek(0)
                    subprocess.run([str(Path(helper).resolve(strict=True)), str(shimmer), str(decay_cs), str(pre_ms)],
                                   stdin=raw, stdout=wet, check=True)
                if wet.tell() != total*8:
                    raise ValueError("Unexpected hall output length.")
                wet.seek(0)
                stream.rewind()

            def timeline():
                yield from silence(lead)
                yield from stereo()
                yield from silence(tail)

            remaining = total
            for dry in timeline():
                if active:
                    data = array("f")
                    if reverse:
                        remaining -= len(dry)//2
                        wet.seek(remaining*8)
                    data.fromfile(wet, len(dry))
                    if reverse:
                        _reverse_pairs(data)
                    output = [gain*((1-mix)*a + mix*b) for a, b in zip(dry, data, strict=True)]
                else:
                    output = [gain*x for x in dry]
                write(out, output, reject_clipping=True)
    info = dict(sampleRateHz=rate, channels=2, sourceFrames=count, outputFrames=total,
                tailFrames=tail, shimmerPercent=shimmer, decayCs=decay_cs, preMs=pre_ms, mix=mix)
    if reverse:
        info.update(reverse=True, leadFrames=lead, keepLength=keep_length)
    return info


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("helper", "source", "destination"):
        parser.add_argument(name)
    for name, default in (("shimmer", 65), ("decay-cs", 350), ("pre-ms", 25),
                          ("block-frames", DEFAULT_BLOCK_FRAMES)):
        parser.add_argument("--" + name, type=int, default=default)
    parser.add_argument("--reverse", action="store_true")
    parser.add_argument("--keep-length", action="store_true")
    parser.add_argument("--mix", type=float, default=.45)
    parser.add_argument("--trim-db", type=float, default=0)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
