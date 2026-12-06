# SPDX-License-Identifier: MIT
"""Shared integer PCM file processing for standalone saturation effects."""

import argparse
from array import array
from contextlib import nullcontext
from functools import partial
import json
import sys
from types import SimpleNamespace
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav
from portable_dsp_native import ABI_VERSION


def describe_saturation_wav(name, description, native_feature):
    controls = {
        "drive": {"type": "number", "minimum": 0, "maximum": 64},
        "ceiling": {"type": "number", "exclusiveMinimum": 0, "maximum": 16},
        "mix": {"type": "number", "minimum": 0, "maximum": 1},
    }
    return describe_pcm16_or_pcm24_wav(
        name, description, {"abiVersion": ABI_VERSION, "requires": native_feature},
        required={}, optional={name: shape | {"default": 1} for name, shape in controls.items()}, output=controls,
    )


def process_saturation_wav(effect, library_path, source, destination, *, drive, ceiling, mix, block_frames):
    if any(type(value) not in (int, float) for value in (drive, ceiling, mix)) or not (
        0 <= drive <= 64 and 0 < ceiling <= 16 and 0 <= mix <= 1
    ):
        raise ValueError("Expected drive in [0, 64], ceiling in (0, 16) and mix in [0, 1].")
    settings = {"drive": drive, "ceiling": ceiling, "mix": mix}
    processor = effect(library_path)
    apply = partial(processor.apply, **settings)
    apply(array("f"))

    def prepare(**_stream):
        return nullcontext(SimpleNamespace(process=apply))

    result = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames)
    return result | settings


def run_saturation_cli(description, describe, process, argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--drive", type=float, default=1)
    parser.add_argument("--ceiling", type=float, default=1)
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    if argv == ["--describe"]:
        print(json.dumps(describe()))
        return
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process(options.library, options.source, options.destination, drive=options.drive,
                         ceiling=options.ceiling, mix=options.mix, block_frames=options.block_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))
