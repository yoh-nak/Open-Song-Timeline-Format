# SPDX-License-Identifier: MIT
"""Run the standalone planar filter and limiter on a PCM WAV."""

import argparse
from contextlib import ExitStack, contextmanager
from functools import partial
from hashlib import sha256
import json
import operator
from pathlib import Path
import sys
import wave

from pcm16_wav import (
    DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, inspect_pcm16_or_pcm24_wav, preview_aligned_pcm_wav,
    process_pcm16_or_pcm24_wav,
)
from portable_dsp_biquad import Biquad, design_high_shelf, design_low_shelf
from portable_dsp_native import ABI_VERSION, positive_size
from portable_dsp_planar_chain import DEFAULT_LOOKAHEAD_FRAMES, DEFAULT_MAX_HISTORY_BYTES, prepare_planar_chain
from portable_dsp_sample_peak_limiter import max_lookahead_frames
from portable_dsp_sample_peak_limiter_wav import CEILING, LOOKAHEAD, pcm_sample_ceilings
from portable_dsp_wav_identity import check_measurement_stamp, read_measurement_json, wav_snapshot


DEFAULT_CEILING_DB = -6


def _shelf_schema(direction):
    return {
        "type": "object", "properties": {
            "centerHz": {"type": "number", "exclusiveMinimum": 0,
                         "description": "Shelf midpoint in Hz, below the source WAV's Nyquist frequency."},
            "gainDb": {"type": "number", "description": f"Signed {direction}-frequency gain in dB."},
        },
        "required": ["centerHz", "gainDb"], "additionalProperties": False,
        "description": f"Optional {direction} shelf before the lookahead limiter.",
    }


def _input_identity_schema():
    digest = {"type": "string", "pattern": "^[0-9a-f]{64}$"}
    source = {"type": "object", "additionalProperties": False, "required": ["name", "byteLength", "sha256"],
              "properties": {"name": {"type": "string", "minLength": 1},
                             "byteLength": {"type": "integer", "minimum": 1}, "sha256": digest}}
    return {"type": "object", "additionalProperties": False, "required": ["source", "planarChainSettingsSha256"],
            "properties": {"source": source, "planarChainSettingsSha256": digest}}


def describe_planar_chain_wav(*, low_shelf=True, high_shelf=True):
    """Describe the file processor and its receipt without loading a library."""
    shelves = {
        field: _shelf_schema(direction)
        for field, direction, supported in (("lowShelf", "low", low_shelf), ("highShelf", "high", high_shelf))
        if supported
    }
    description = "Apply a one-pole low-pass at one quarter of the sample rate"
    if shelves:
        description += ", followed by the requested shelves in low-to-high order"
    descriptor = describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_planar_chain",
        description + ", then limit with compensated lookahead.",
        {"abiVersion": ABI_VERSION, "requires": "planar-low-pass-and-lookahead-limiter"},
        required={},
        optional={
            "ceilingDb": CEILING | {"default": DEFAULT_CEILING_DB, "description": "Sample peak ceiling in dBFS."},
            "lookaheadFrames": LOOKAHEAD | {"default": DEFAULT_LOOKAHEAD_FRAMES,
                                             "description": "Positive lookahead in sample frames."},
            "maxHistoryBytes": {"type": "integer", "minimum": 1, "default": DEFAULT_MAX_HISTORY_BYTES,
                                "description": "Native history storage byte budget."},
            "expectedInputIdentities": _input_identity_schema() | {
                "description": "Refuse export unless the WAV and processing settings match the preview."
            },
            **shelves,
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
    schema["properties"].update(shelves)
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


def describe_planar_chain_wav_preview(*, low_shelf=True, high_shelf=True):
    """Describe the read-only preview of the chain's quantized output."""
    renderer = describe_planar_chain_wav(low_shelf=low_shelf, high_shelf=high_shelf)
    inputs = renderer["inputSchema"]
    fields = inputs["properties"]
    preview_fields = {key: value for key, value in fields.items() if key not in ("destination", "expectedInputIdentities")}
    preview_fields["includeInputIdentities"] = {"type": "boolean", "default": False}
    renderer["outputSchema"]["properties"]["inputIdentities"] = _input_identity_schema()
    return {
        "name": "portable_dsp_wav_preview_planar_chain",
        "description": "Measure the latency-compensated PCM output of the planar chain without writing a WAV.",
        "audio": renderer["audio"], "readOnly": True,
        "inputSchema": inputs | {"required": ["source"], "properties": preview_fields},
        "outputSchema": renderer["outputSchema"],
    }


class _WavChain:
    """Bridge the WAV reader's interleaved blocks to the planar processors."""

    def __init__(self, filters, limiter, channels):
        self.filters = filters
        self.limiter = limiter
        self.channels = channels
        self.latency_frames = limiter.latency_frames

    def process(self, block):
        planes = tuple(block[channel::self.channels] for channel in range(self.channels))
        for effect in self.filters:
            effect.process_planar(planes)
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
                       lookahead_frames, max_history_bytes, shelves):
    stream = {"sample_rate_hz": sample_rate_hz, "max_block_frames": max_block_frames, "channels": channels}
    maximum = max_lookahead_frames(library_path, **stream, max_history_bytes=max_history_bytes)
    if maximum is not None and lookahead_frames > maximum:
        raise ValueError(f"The history budget allows at most {maximum} lookahead frames for this WAV.")
    with ExitStack() as stack:
        low_pass, limiter = stack.enter_context(prepare_planar_chain(
            library_path, **stream, ceiling_db=ceiling_db,
            lookahead_frames=lookahead_frames, max_history_bytes=max_history_bytes,
        ))
        filters = [low_pass]
        for design, settings in shelves:
            coefficients = design(library_path, sample_rate_hz=sample_rate_hz,
                                  center_hz=settings["centerHz"], gain_db=settings["gainDb"])
            shelf = stack.enter_context(Biquad(library_path, **stream, coefficients=coefficients))
            if not shelf.supports_planar:
                raise RuntimeError("Shelf processing requires a library with planar biquad support.")
            filters.append(shelf)
        yield _WavChain(filters, limiter, channels)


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
                             max_history_bytes=DEFAULT_MAX_HISTORY_BYTES, low_shelf=None, high_shelf=None,
                             expected_input_identities=None):
    """Write a new latency-compensated WAV at the source sample rate."""
    render = partial(process_pcm16_or_pcm24_wav, destination=destination,
                     compensate_latency=True, measure_output_peaks=True)
    return _run_planar_chain(library_path, source, render, block_frames=block_frames, ceiling_db=ceiling_db,
                             lookahead_frames=lookahead_frames, max_history_bytes=max_history_bytes,
                             low_shelf=low_shelf, high_shelf=high_shelf,
                             expected_input_identities=expected_input_identities)


def preview_planar_chain_wav(library_path, source, *, block_frames=DEFAULT_BLOCK_FRAMES,
                             ceiling_db=DEFAULT_CEILING_DB, lookahead_frames=DEFAULT_LOOKAHEAD_FRAMES,
                             max_history_bytes=DEFAULT_MAX_HISTORY_BYTES, low_shelf=None, high_shelf=None,
                             include_input_identities=False):
    """Return the same peak and latency report as the writer, without writing audio."""
    return _run_planar_chain(library_path, source, preview_aligned_pcm_wav,
                             block_frames=block_frames, ceiling_db=ceiling_db, lookahead_frames=lookahead_frames,
                             max_history_bytes=max_history_bytes, low_shelf=low_shelf, high_shelf=high_shelf,
                             include_input_identities=include_input_identities)


def _run_planar_chain(library_path, source, run, *, block_frames=DEFAULT_BLOCK_FRAMES,
                      ceiling_db=DEFAULT_CEILING_DB, lookahead_frames=DEFAULT_LOOKAHEAD_FRAMES,
                      max_history_bytes=DEFAULT_MAX_HISTORY_BYTES, low_shelf=None, high_shelf=None,
                      include_input_identities=False, expected_input_identities=None):
    ceiling_db = float(ceiling_db)
    pcm16, pcm24 = pcm_sample_ceilings(ceiling_db)
    lookahead_frames = operator.index(lookahead_frames)
    if not LOOKAHEAD["minimum"] <= lookahead_frames <= LOOKAHEAD["maximum"]:
        raise ValueError("Lookahead must be between 1 and 16777216 frames.")
    max_history_bytes = positive_size(max_history_bytes)
    shelf_settings = {}
    shelves = []
    for field, settings, design in (
        ("lowShelf", low_shelf, design_low_shelf), ("highShelf", high_shelf, design_high_shelf),
    ):
        if settings is None:
            continue
        if not isinstance(settings, dict) or settings.keys() != {"centerHz", "gainDb"} or any(
            type(value) not in (int, float) for value in settings.values()
        ):
            raise ValueError(f"{field} requires numeric centerHz and gainDb fields.")
        values = {key: float(value) for key, value in settings.items()}
        shelves.append((design, values))
        shelf_settings[field] = values
    prepare = partial(_prepare_wav_chain, library_path, ceiling_db=ceiling_db,
                      lookahead_frames=lookahead_frames, max_history_bytes=max_history_bytes, shelves=shelves)
    if include_input_identities or expected_input_identities is not None:
        source = Path(source)
        stamp, identity = wav_snapshot(source)
        settings = {"version": 1, "ceilingDb": ceiling_db or 0.0, "lookaheadFrames": lookahead_frames,
                    "maxHistoryBytes": max_history_bytes}
        settings.update({field: {key: value or 0.0 for key, value in values.items()}
                         for field, values in shelf_settings.items()})
        encoded = json.dumps(settings, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
        identities = {"source": identity, "planarChainSettingsSha256": sha256(encoded).hexdigest()}
        if expected_input_identities is not None:
            if expected_input_identities != identities:
                raise ValueError("The WAV or planar chain settings do not match the preview input identities.")

            def verify_source(_output):
                check_measurement_stamp(source, stamp, operation="planar chain render")

            run = partial(run, inspect_staged=verify_source)
    report = run(source, prepare=prepare, block_frames=block_frames, sample_limit_pcm16=pcm16, sample_limit_pcm24=pcm24)
    if include_input_identities:
        check_measurement_stamp(source, stamp, operation="planar chain preview")
        report["inputIdentities"] = identities
    report["ceilingDb"] = ceiling_db
    report.update(shelf_settings)
    if lookahead_frames != DEFAULT_LOOKAHEAD_FRAMES:
        report["latencyFrames"] = lookahead_frames
    return report


def main():
    if sys.argv[1:] == ["--describe"]:
        print(json.dumps(describe_planar_chain_wav()))
        return
    if sys.argv[1:] == ["--describe-preview"]:
        print(json.dumps(describe_planar_chain_wav_preview()))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor alone.")
    parser.add_argument("--describe-preview", action="store_true", help="Print the read-only JSON descriptor alone.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination", nargs="?")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--inspect-budget", action="store_true", help="Report the WAV's lookahead limit without rendering.")
    mode.add_argument("--preview", action="store_true", help="Measure the chain's quantized output without writing a WAV.")
    parser.add_argument("--include-input-identities", action="store_true", help="Bind a preview to its WAV and settings.")
    parser.add_argument("--expected-input-identities", type=Path, help="Verify a saved preview or its inputIdentities object.")
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--ceiling-db", type=float, help="Sample peak ceiling in dBFS (default: -6).")
    parser.add_argument("--lookahead-frames", type=int, help="Lookahead in sample frames (default: 2).")
    parser.add_argument("--max-history-bytes", type=int, default=DEFAULT_MAX_HISTORY_BYTES)
    for direction in ("low", "high"):
        parser.add_argument(f"--{direction}-shelf", nargs=2, type=float, metavar=("HZ", "DB"),
                            help=f"Apply a {direction} shelf with the given midpoint and gain before limiting.")
    args = parser.parse_args()
    if args.describe:
        parser.error("--describe must be used on its own")
    if args.describe_preview:
        parser.error("--describe-preview must be used on its own")
    render_arguments = (args.destination, args.ceiling_db, args.lookahead_frames, args.low_shelf, args.high_shelf)
    if args.inspect_budget and any(value is not None for value in render_arguments):
        parser.error("--inspect-budget accepts no destination or render settings")
    if args.preview and args.destination is not None:
        parser.error("--preview takes no destination")
    if args.include_input_identities and not args.preview:
        parser.error("--include-input-identities requires --preview")
    if args.expected_input_identities and (args.preview or args.inspect_budget):
        parser.error("--expected-input-identities requires rendering")
    if not (args.inspect_budget or args.preview) and args.destination is None:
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
            for field in ("low_shelf", "high_shelf"):
                values = getattr(args, field)
                if values is not None:
                    settings[field] = dict(zip(("centerHz", "gainDb"), values))
            if args.preview:
                report = preview_planar_chain_wav(args.library, args.source,
                                                  include_input_identities=args.include_input_identities, **settings)
            else:
                if args.expected_input_identities:
                    expected = read_measurement_json(args.expected_input_identities)
                    if isinstance(expected, dict):
                        expected = expected.get("inputIdentities", expected)
                    if not isinstance(expected, dict):
                        raise ValueError("Expected a preview inputIdentities object.")
                    settings["expected_input_identities"] = expected
                report = process_planar_chain_wav(args.library, args.source, args.destination, **settings)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
