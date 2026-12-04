# SPDX-License-Identifier: MIT
"""Process a PCM16 WAV in blocks using the installed Portable DSP C delay ABI."""

import argparse
from array import array
import json
import operator
import os
from pathlib import Path
import struct
import sys
import tempfile
import wave

from portable_dsp_delay import FixedDelay
from portable_dsp_native import ABI_VERSION


DEFAULT_BLOCK_FRAMES = 4096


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
    block_frames = operator.index(block_frames)
    if delay_frames <= 0 or block_frames <= 0:
        raise ValueError("Delay and block lengths must be positive frame counts.")
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")

    with wave.open(str(source), "rb") as original:
        channels = original.getnchannels()
        if channels not in (1, 2) or original.getsampwidth() != 2 or original.getcomptype() != "NONE":
            raise ValueError("Expected an uncompressed mono or stereo PCM16 WAV.")
        rate = original.getframerate()
        source_frames = original.getnframes()
        tail_frames = delay_frames if include_tail and source_frames else 0
        output_frames = source_frames + tail_frames
        bytes_per_frame = 2 * channels
        if output_frames > (0xFFFFFFFF - 36) // bytes_per_frame:
            raise ValueError("The output exceeds the PCM16 RIFF size limit.")

        with tempfile.TemporaryDirectory(prefix=".portable-dsp-", dir=destination.parent) as stage:
            candidate = Path(stage) / "delay.wav"
            with FixedDelay(library_path, sample_rate_hz=rate, max_block_frames=block_frames,
                            channels=channels, delay_frames=delay_frames) as delay:
                with wave.open(str(candidate), "wb") as output:
                    output.setparams((channels, 2, rate, output_frames, "NONE", "not compressed"))
                    for start in range(0, source_frames, block_frames):
                        frames = min(block_frames, source_frames - start)
                        raw = original.readframes(frames)
                        if len(raw) != frames * bytes_per_frame:
                            raise ValueError("The input WAV ends before its declared frame count.")
                        block = array("f", (value / 32768 for (value,) in struct.iter_unpack("=h", raw)))
                        write_delayed_block(delay, output, block)
                    for start in range(0, tail_frames, block_frames):
                        frames = min(block_frames, tail_frames - start)
                        write_delayed_block(delay, output, array("f", [0]) * (frames * channels))

            # Publish a complete file in the same filesystem without replacing an existing path.
            if os.name == "nt":
                candidate.rename(destination)
            else:
                os.link(candidate, destination)

    return {"sampleRateHz": rate, "channels": channels, "sourceFrames": source_frames,
            "outputFrames": output_frames, "delayFrames": delay_frames, "tailFrames": tail_frames}


def write_delayed_block(delay, output, block):
    delay.process(block)
    # Delay only copies samples or emits zeros, so the PCM16 scaling round trip is exact.
    pcm = struct.pack(f"={len(block)}h", *(round(value * 32768) for value in block))
    output.writeframesraw(pcm)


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
