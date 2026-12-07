# SPDX-License-Identifier: MIT
"""Run the standalone planar filter and limiter on a PCM WAV."""

import argparse
from contextlib import contextmanager
from functools import partial
import json
import operator
import sys
import wave

from pcm16_wav import (
    DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, inspect_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav,
)
from portable_dsp_native import ABI_VERSION, positive_size
from portable_dsp_planar_chain import DEFAULT_LOOKAHEAD_FRAMES, DEFAULT_MAX_HISTORY_BYTES, prepare_planar_chain
from portable_dsp_sample_peak_limiter import max_lookahead_frames
from portable_dsp_sample_peak_limiter_wav import CEILING, LOOKAHEAD, pcm_sample_ceilings


DEFAULT_CEILING_DB = -6


def describe_planar_chain_wav():
    """Describe the file processor and its receipt without loading a library."""
    descriptor = describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_planar_chain",
        "Apply a one-pole low-pass at one quarter of the sample rate, then limit with compensated lookahead.",
        {"abiVersion": ABI_VERSION, "requires": "planar-low-pass-and-lookahead-limiter"},
        required={},
        optional={
            "ceilingDb": CEILING | {"default": DEFAULT_CEILING_DB, "description": "Sample peak ceiling in dBFS."},
            "lookaheadFrames": LOOKAHEAD | {"default": DEFAULT_LOOKAHEAD_FRAMES,
                                             "description": "Positive lookahead in sample frames."},
            "maxHistoryBytes": {"type": "integer", "minimum": 1, "default": DEFAULT_MAX_HISTORY_BYTES,
                                "description": "Native history storage byte budget."},
        },
        output={
            "tailFrames": {"const": 0},
            "ceilingDb": CEILING,
            "outputPeakLinear": {
                "type": "array", "minItems": 1, "maxItems": 2,
                "items": {"type": "number", "minimum": 0, "maximum": 1},
                "description": "Peaks of written PCM samples in file channel order, as fractions of full scale.",
            },
        },
    )
    schema = descriptor["outputSchema"]
    schema["properties"]["latencyFrames"] = LOOKAHEAD | {
        "description": "Compensated startup frames when a non-default lookahead was used.",
    }
    schema["if"] = {"properties": {"channels": {"const": 1}}}
    schema["then"] = {"properties": {"outputPeakLinear": {"maxItems": 1}}}
    schema["else"] = {"properties": {"outputPeakLinear": {"minItems": 2}}}
    return descriptor


def describe_planar_chain_wav_budget():
    """Describe the read-only budget request and report."""
    renderer = describe_planar_chain_wav()
    input_fields = renderer["inputSchema"]["properties"]
    output_fields = renderer["outputSchema"]["properties"]
    result = {key: output_fields[key] for key in ("sampleRateHz", "channels", "sourceFrames")}
    result.update({
        "sampleBits": {"enum": [16, 24]},
        "sourceContainerBits": {"enum": [16, 24, 32]},
        "blockFrames": {"type": "integer", "minimum": 1},
        "maxHistoryBytes": {"type": "integer", "minimum": 1},
        "maxLookaheadFrames": {
            "type": ["integer", "null"], "minimum": 0,
            "description": "Zero when no positive lookahead fits. Null when the library lacks the query.",
        },
    })
    return {
        "name": "portable_dsp_inspect_planar_wav_budget",
        "description": "Validate a mono or stereo PCM WAV and report its planar limiter lookahead limit.",
        "audio": renderer["audio"], "readOnly": True,
        "inputSchema": {
            "type": "object", "required": ["source"], "additionalProperties": False,
            "properties": {key: input_fields[key] for key in ("source", "blockFrames", "maxHistoryBytes")},
        },
        "outputSchema": {
            "type": "object", "required": list(result), "additionalProperties": False, "properties": result,
        },
    }


class _WavChain:
    """Bridge the WAV reader's interleaved blocks to the planar processors."""

    def __init__(self, low_pass, limiter, channels):
        self.low_pass = low_pass
        self.limiter = limiter
        self.channels = channels
        self.latency_frames = limiter.latency_frames

    def process(self, block):
        planes = tuple(block[channel::self.channels] for channel in range(self.channels))
        self.low_pass.process_planar(planes)
        self.limiter.process_planar(planes)
        self._interleave(block, planes)

    def drain(self, block):
        planes = tuple(block[channel::self.channels] for channel in range(self.channels))
        written = self.limiter.drain_planar(planes)
        self._interleave(block, planes)
        return written

    def _interleave(self, block, planes):
        for channel, plane in enumerate(planes):
            block[channel::self.channels] = plane


@contextmanager
def _prepare_wav_chain(library_path, *, sample_rate_hz, max_block_frames, channels, ceiling_db,
                       lookahead_frames, max_history_bytes):
    stream = {"sample_rate_hz": sample_rate_hz, "max_block_frames": max_block_frames, "channels": channels}
    maximum = max_lookahead_frames(library_path, **stream, max_history_bytes=max_history_bytes)
    if maximum is not None and lookahead_frames > maximum:
        raise ValueError(f"The history budget allows at most {maximum} lookahead frames for this WAV.")
    with prepare_planar_chain(
        library_path, **stream, ceiling_db=ceiling_db,
        lookahead_frames=lookahead_frames, max_history_bytes=max_history_bytes,
    ) as (low_pass, limiter):
        yield _WavChain(low_pass, limiter, channels)


def inspect_planar_chain_wav_budget(library_path, source, *, block_frames=DEFAULT_BLOCK_FRAMES,
                                    max_history_bytes=DEFAULT_MAX_HISTORY_BYTES):
    """Validate a source WAV and query the limiter's history budget without rendering."""
    block_frames = positive_size(block_frames)
    max_history_bytes = positive_size(max_history_bytes)
    report = inspect_pcm16_or_pcm24_wav(source)
    maximum = max_lookahead_frames(
        library_path, sample_rate_hz=report["sampleRateHz"], max_block_frames=block_frames,
        channels=report["channels"], max_history_bytes=max_history_bytes,
    )
    return report | {"blockFrames": block_frames, "maxHistoryBytes": max_history_bytes,
                     "maxLookaheadFrames": maximum}


def process_planar_chain_wav(library_path, source, destination, *, block_frames=DEFAULT_BLOCK_FRAMES,
                             ceiling_db=DEFAULT_CEILING_DB, lookahead_frames=DEFAULT_LOOKAHEAD_FRAMES,
                             max_history_bytes=DEFAULT_MAX_HISTORY_BYTES):
    """Write a new latency-compensated WAV at the source sample rate."""
    ceiling_db = float(ceiling_db)
    pcm16, pcm24 = pcm_sample_ceilings(ceiling_db)
    lookahead_frames = operator.index(lookahead_frames)
    if not LOOKAHEAD["minimum"] <= lookahead_frames <= LOOKAHEAD["maximum"]:
        raise ValueError("Lookahead must be between 1 and 16777216 frames.")
    max_history_bytes = positive_size(max_history_bytes)
    prepare = partial(_prepare_wav_chain, library_path, ceiling_db=ceiling_db,
                      lookahead_frames=lookahead_frames, max_history_bytes=max_history_bytes)
    report = process_pcm16_or_pcm24_wav(
        source, destination, prepare=prepare,
        block_frames=block_frames, compensate_latency=True, measure_output_peaks=True,
        sample_limit_pcm16=pcm16, sample_limit_pcm24=pcm24,
    )
    report["ceilingDb"] = ceiling_db
    if lookahead_frames != DEFAULT_LOOKAHEAD_FRAMES:
        report["latencyFrames"] = lookahead_frames
    return report


def main():
    if sys.argv[1:] == ["--describe"]:
        print(json.dumps(describe_planar_chain_wav()))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor alone.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination", nargs="?")
    parser.add_argument("--inspect-budget", action="store_true", help="Report the WAV's lookahead limit without rendering.")
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--ceiling-db", type=float, help="Sample peak ceiling in dBFS (default: -6).")
    parser.add_argument("--lookahead-frames", type=int, help="Lookahead in sample frames (default: 2).")
    parser.add_argument("--max-history-bytes", type=int, default=DEFAULT_MAX_HISTORY_BYTES)
    args = parser.parse_args()
    if args.describe:
        parser.error("--describe must be used on its own")
    render_arguments = (args.destination, args.ceiling_db, args.lookahead_frames)
    if args.inspect_budget and any(value is not None for value in render_arguments):
        parser.error("--inspect-budget accepts no destination, ceiling or requested lookahead")
    if not args.inspect_budget and args.destination is None:
        parser.error("destination is required when rendering")
    settings = {"block_frames": args.block_frames, "max_history_bytes": args.max_history_bytes}
    try:
        if args.inspect_budget:
            report = inspect_planar_chain_wav_budget(args.library, args.source, **settings)
        else:
            if args.ceiling_db is not None:
                settings["ceiling_db"] = args.ceiling_db
            if args.lookahead_frames is not None:
                settings["lookahead_frames"] = args.lookahead_frames
            report = process_planar_chain_wav(args.library, args.source, args.destination, **settings)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
