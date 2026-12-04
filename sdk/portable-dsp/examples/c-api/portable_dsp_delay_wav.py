# SPDX-License-Identifier: MIT
"""Process a PCM16 WAV in blocks using the installed Portable DSP C delay ABI."""

import argparse
from functools import partial
import json
import operator
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_wav
from portable_dsp_delay import FixedDelay
from portable_dsp_native import ABI_VERSION


def describe_delay_wav():
    """Return the file operation's descriptor without loading a native library."""
    positive = {"type": "integer", "minimum": 1}
    frame_count = {"type": "integer", "minimum": 0}
    output = {
        "sampleRateHz": positive,
        "channels": {"enum": [1, 2]},
        "sourceFrames": frame_count,
        "outputFrames": frame_count,
        "delayFrames": positive,
        "tailFrames": frame_count,
    }
    return {
        "descriptorVersion": 1,
        "name": "portable_dsp_wav_delay",
        "description": "Delay PCM16 samples and write a new WAV. Optionally keep the tail.",
        "backend": {"abiVersion": ABI_VERSION, "requires": "fixed-delay"},
        "audio": {"mediaType": "audio/wav", "sampleFormat": "pcm16", "channels": [1, 2]},
        "inputSchema": {
            "type": "object",
            "required": ["source", "destination", "delayFrames"],
            "additionalProperties": False,
            "properties": {
                "source": {"type": "string", "minLength": 1, "description": "Input PCM16 WAV path."},
                "destination": {"type": "string", "minLength": 1, "description": "Unused output WAV path."},
                "delayFrames": positive | {"description": "Fixed delay in whole audio frames."},
                "blockFrames": positive | {
                    "default": DEFAULT_BLOCK_FRAMES, "description": "Maximum processing block in whole audio frames.",
                },
                "includeTail": {"type": "boolean", "default": False, "description": "Append the delay tail for nonempty input."},
            },
        },
        "outputSchema": {
            "type": "object", "required": list(output), "additionalProperties": False, "properties": output,
        },
    }


def process_delay_wav(library_path, source, destination, *, delay_frames,
                      block_frames=DEFAULT_BLOCK_FRAMES, include_tail=False):
    """Write a new mono or stereo WAV and return its frame accounting."""
    delay_frames = operator.index(delay_frames)
    if delay_frames <= 0:
        raise ValueError("Delay length must be a positive frame count.")
    result = process_pcm16_wav(
        source, destination, prepare=partial(FixedDelay, library_path, delay_frames=delay_frames),
        block_frames=block_frames, requested_tail_frames=delay_frames if include_tail else 0,
    )
    return result | {"delayFrames": delay_frames}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--delay-frames", type=int, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--include-tail", action="store_true")
    if argv == ["--describe"]:
        print(json.dumps(describe_delay_wav()))
        return
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process_delay_wav(options.library, options.source, options.destination,
                                   delay_frames=options.delay_frames, block_frames=options.block_frames,
                                   include_tail=options.include_tail)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
