# SPDX-License-Identifier: MIT
"""Filter a PCM16 WAV in blocks using the installed Portable DSP C low-pass."""

import argparse
from functools import partial
import json
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_wav
from portable_dsp_low_pass import OnePoleLowPass


def process_low_pass_wav(library_path, source, destination, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES):
    cutoff_hz = float(cutoff_hz)
    result = process_pcm16_wav(
        source, destination, prepare=partial(OnePoleLowPass, library_path, cutoff_hz=cutoff_hz),
        block_frames=block_frames,
    )
    return result | {"cutoffHz": cutoff_hz}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--cutoff-hz", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    options = parser.parse_args()
    try:
        result = process_low_pass_wav(options.library, options.source, options.destination,
                                      cutoff_hz=options.cutoff_hz, block_frames=options.block_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
