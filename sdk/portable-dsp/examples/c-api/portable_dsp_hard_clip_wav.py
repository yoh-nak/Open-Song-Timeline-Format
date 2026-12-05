# SPDX-License-Identifier: MIT
"""Apply standalone Portable DSP hard clipping to a PCM16 WAV."""

import argparse
from array import array
from contextlib import nullcontext
from functools import partial
import json
import sys
from types import SimpleNamespace
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_wav, process_pcm16_wav
from portable_dsp_hard_clip import HardClip
from portable_dsp_native import ABI_VERSION


def describe_hard_clip_wav():
    controls = {
        "drive": {"type": "number", "minimum": 0, "maximum": 64},
        "ceiling": {"type": "number", "exclusiveMinimum": 0, "maximum": 16},
        "mix": {"type": "number", "minimum": 0, "maximum": 1},
    }
    return describe_pcm16_wav(
        "portable_dsp_wav_hard_clip", "Hard-clip the driven wet signal in a PCM16 WAV and blend it with the dry input.",
        {"abiVersion": ABI_VERSION, "requires": "hard-clip"},
        required={}, optional={name: shape | {"default": 1} for name, shape in controls.items()}, output=controls,
    )


def process_hard_clip_wav(library_path, source, destination, *, drive=1, ceiling=1, mix=1,
                          block_frames=DEFAULT_BLOCK_FRAMES):
    if any(type(value) not in (int, float) for value in (drive, ceiling, mix)) or not (
        0 <= drive <= 64 and 0 < ceiling <= 16 and 0 <= mix <= 1
    ):
        raise ValueError("Expected drive in [0, 64], ceiling in (0, 16) and mix in [0, 1].")
    settings = {"drive": drive, "ceiling": ceiling, "mix": mix}
    clip = HardClip(library_path)
    apply = partial(clip.apply, **settings)
    apply(array("f"))

    def prepare(**_stream):
        return nullcontext(SimpleNamespace(process=apply))

    result = process_pcm16_wav(source, destination, prepare=prepare, block_frames=block_frames)
    return result | settings


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--drive", type=float, default=1)
    parser.add_argument("--ceiling", type=float, default=1)
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    if argv == ["--describe"]:
        print(json.dumps(describe_hard_clip_wav()))
        return
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process_hard_clip_wav(options.library, options.source, options.destination, drive=options.drive,
                                       ceiling=options.ceiling, mix=options.mix, block_frames=options.block_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
