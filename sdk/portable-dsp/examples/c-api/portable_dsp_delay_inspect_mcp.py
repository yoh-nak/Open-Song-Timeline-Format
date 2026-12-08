# SPDX-License-Identifier: MIT
"""Render a WAV over local MCP and measure audio over a separate local connection."""

import argparse
import asyncio
from contextlib import AsyncExitStack, asynccontextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from portable_dsp_delay_wav_mcp import audio_name
from portable_dsp_fir_wav import parse_coefficient_array
from portable_dsp_planar_chain import DEFAULT_LOOKAHEAD_FRAMES
from portable_dsp_sine_voice_wav import read_sine_voice_program


async def connect(stack, script, *arguments):
    parameters = StdioServerParameters(command=sys.executable, args=[str(script), *map(str, arguments)])
    streams = await stack.enter_async_context(stdio_client(parameters))
    session = await stack.enter_async_context(ClientSession(*streams))
    await session.initialize()
    return session


async def call(session, name, arguments):
    reply = await session.call_tool(name, arguments)
    result = reply.structuredContent
    if reply.isError or result is None:
        code = result.get("code") if isinstance(result, dict) else None
        raise RuntimeError(f"{name} failed: {code or 'no structured result'}")
    return result


async def peak_frames(session, name, frames):
    result = await call(session, "portable_dsp_wav_inspect", {
        "source": name, "startFrame": 0, "frameCount": frames,
        "framesPerWindow": max(1, frames), "includeWindowPeakFrames": True,
    })
    windows = result["windows"]
    if not windows:
        return [None] * result["channels"]
    window, = windows
    return window["peakFrames"]


@asynccontextmanager
async def open_tools(library, inspect_adapter, wav_tool, directory):
    async with AsyncExitStack() as stack:
        processor = await connect_processor(stack, library, directory)
        inspection = await connect(stack, inspect_adapter, wav_tool, directory)
        yield processor, inspection


async def connect_processor(stack, library, directory):
    adapter = Path(__file__).with_name("portable_dsp_delay_wav_mcp.py")
    return await connect(stack, adapter, library, directory)


async def delay_and_inspect(library, inspect_adapter, wav_tool, directory, *, source, destination, delay_frames):
    async with open_tools(library, inspect_adapter, wav_tool, directory) as (processor, inspection):
        rendered = await call(processor, "portable_dsp_wav_delay", {
            "source": source, "destination": destination, "delayFrames": delay_frames, "includeTail": True,
        })
        audio = rendered["audioResult"]
        source_peaks = await peak_frames(inspection, source, audio["sourceFrames"])
        output_peaks = await peak_frames(inspection, rendered["artifact"]["name"], audio["outputFrames"])
    return rendered | {
        "sourcePeakFrames": source_peaks,
        "outputPeakFrames": output_peaks,
        "peakFrameDelta": [
            after - before if before is not None and after is not None else None
            for before, after in zip(source_peaks, output_peaks, strict=True)
        ],
    }


async def low_pass_and_compare(library, inspect_adapter, wav_tool, directory, *, source, destination,
                               cutoff_hz, frames_per_window):
    async with open_tools(library, inspect_adapter, wav_tool, directory) as (processor, inspection):
        rendered = await call(processor, "portable_dsp_wav_low_pass", {
            "source": source, "destination": destination, "cutoffHz": cutoff_hz,
        })
        comparison = await compare_prefix(inspection, source, rendered["artifact"]["name"],
                                          rendered["audioResult"]["outputFrames"], frames_per_window)
    return rendered | {"comparison": comparison}


async def compare_prefix(inspection, before, after, frame_count, frames_per_window, *, listing=None):
    if frames_per_window < 1:
        raise ValueError("Comparison window size must be positive.")
    name = "portable_dsp_wav_compare_peaks"
    if listing is None:
        listing = await inspection.list_tools()
    for tool in listing.tools:
        if tool.name == name:
            max_windows = (tool.outputSchema or {}).get("properties", {}).get("windows", {}).get("maxItems")
            break
    else:
        raise RuntimeError(f"{name} is unavailable on the WAV inspector.")
    if type(max_windows) is not int or max_windows < 1:
        raise RuntimeError("The WAV inspector did not advertise a positive comparison window limit.")

    frames_per_batch = max_windows * frames_per_window
    windows = []
    metadata = None
    for start in range(0, max(1, frame_count), frames_per_batch):
        count = min(frame_count - start, frames_per_batch)
        result = await call(inspection, name, {
            "before": before, "after": after, "startFrame": start, "frameCount": count,
            "framesPerWindow": frames_per_window, "includeWindowRms": True,
        })
        batch = result.pop("windows")
        if (result.pop("startFrame"), result.pop("frames")) != (start, count):
            raise RuntimeError("The WAV inspector returned a different comparison range.")
        expected_windows = (count + frames_per_window - 1) // frames_per_window
        if result["framesPerWindow"] != frames_per_window or len(batch) != expected_windows:
            raise RuntimeError("The WAV inspector returned an incomplete comparison window list.")
        for index, window in enumerate(batch):
            offset = index * frames_per_window
            if (window["startFrame"], window["frames"]) != (start + offset, min(count - offset, frames_per_window)):
                raise RuntimeError("The WAV inspector returned an unexpected comparison window.")
        if metadata is None:
            metadata = result
        elif result != metadata:
            raise RuntimeError("The WAV inspector returned inconsistent comparison metadata.")
        windows.extend(batch)
    return metadata | {"startFrame": 0, "frames": frame_count, "windows": windows}


async def fir_and_compare(library, inspect_adapter, wav_tool, directory, *, source, destination,
                          coefficients, frames_per_window):
    async with open_tools(library, inspect_adapter, wav_tool, directory) as (processor, inspection):
        rendered = await call(processor, "portable_dsp_wav_fir", {
            "source": source, "destination": destination, "coefficients": coefficients, "includeTail": True,
        })
        audio = rendered["audioResult"]
        output_name = rendered["artifact"]["name"]
        comparison = await compare_prefix(inspection, source, output_name, audio["sourceFrames"], frames_per_window)
        tail = None
        if audio["tailFrames"]:
            tail = await call(inspection, "portable_dsp_wav_inspect", {
                "source": output_name, "startFrame": audio["sourceFrames"], "frameCount": audio["tailFrames"],
                "framesPerWindow": frames_per_window, "includeWindowRms": True,
            })
    return rendered | {"comparison": comparison, "tailInspection": tail}


async def _process_and_compare(library, inspect_adapter, wav_tool, directory, *, source, destination,
                               tool, settings, frames_per_window):
    async with open_tools(library, inspect_adapter, wav_tool, directory) as (processor, inspection):
        rendered = await call(processor, tool, {
            "source": source, "destination": destination, **settings,
        })
        return await _compare_rendered(inspection, source, rendered, frames_per_window)


async def _compare_rendered(inspection, source, rendered, frames_per_window):
    frames = rendered["audioResult"]["sourceFrames"]
    comparison = await compare_prefix(inspection, source, rendered["artifact"]["name"], frames, frames_per_window)
    return rendered | {"comparison": comparison}


async def _summarize_rendered(inspection, source, rendered):
    audio = rendered["audioResult"]
    frames = audio["sourceFrames"]
    destination = rendered["artifact"]["name"]
    name = "portable_dsp_wav_compare_summary"
    listing = await inspection.list_tools()
    if any(tool.name == name for tool in listing.tools):
        report = await call(inspection, name, {
            "before": source, "after": destination, "startFrame": 0, "frameCount": frames,
        })
        if (report.get("operation"), report.get("resultVersion")) != ("comparePeaksSummary", 1):
            raise RuntimeError("The WAV inspector returned an incompatible comparison summary.")
        summary = {key: value for key, value in report.items() if key not in {"operation", "resultVersion"}}
    else:
        report = await compare_prefix(inspection, source, destination, frames, max(1, frames), listing=listing)
        summary = {key: value for key, value in report.items()
                   if key not in {"operation", "resultVersion", "framesPerWindow", "windows"}}
        level_fields = ("beforePeakLinear", "afterPeakLinear", "peakDeltaLinear",
                        "beforeRmsLinear", "afterRmsLinear", "rmsDeltaLinear")
        windows = report["windows"]
        levels = ({field: windows[0][field] for field in level_fields} if windows else
                  {field: [0] * audio["channels"] for field in level_fields})
        summary.update(levels)
    return rendered | {"comparisonSummary": summary}


async def compress_and_compare(library, inspect_adapter, wav_tool, directory, *, source, destination,
                               settings, frames_per_window, sidechain=None, curve_plan=None):
    if curve_plan is not None and sidechain is None:
        raise ValueError("A compressor curve requires a detector WAV.")
    if sidechain is None:
        return await _process_and_compare(
            library, inspect_adapter, wav_tool, directory, source=source, destination=destination,
            tool="portable_dsp_wav_compressor", settings=settings, frames_per_window=frames_per_window,
        )

    names = {"program": source, "detector": sidechain, "output": destination}
    if not all(audio_name(name) for name in names.values()):
        raise ValueError("Expected WAV file names in the configured audio directory.")
    paths = {role: Path(directory) / name for role, name in names.items()}
    request = {"source": source, "destination": destination, **settings, "sidechain": sidechain}
    tool = "portable_dsp_wav_sidechain_compressor"
    sidechain_info = {"detector": sidechain}
    if curve_plan is not None:
        tool = "portable_dsp_wav_sidechain_curve"
        request["curvePlan"] = curve_plan
        sidechain_info["curvePlan"] = curve_plan

    async with open_tools(library, inspect_adapter, wav_tool, directory) as (processor, inspection):
        snapshots = {role: await asyncio.to_thread(_wav_snapshot, paths[role]) for role in ("program", "detector")}
        rendered = await call(processor, tool, request)
        if rendered["artifact"]["name"] != destination:
            raise RuntimeError("The sidechain processor reported a different output WAV.")
        for role, (stamp, _) in snapshots.items():
            _check_measurement_stamp(paths[role], stamp)
        snapshots["output"] = await asyncio.to_thread(_wav_snapshot, paths["output"])
        result = await _compare_rendered(inspection, source, rendered, frames_per_window)
        for role, snapshot in snapshots.items():
            if await asyncio.to_thread(_wav_snapshot, paths[role]) != snapshot:
                raise RuntimeError(f"The WAV changed during the sidechain measurement: {paths[role].name}")
    return result | {"sidechain": sidechain_info, "fileIdentities": {
        role: identity for role, (_, identity) in snapshots.items()
    }}


def _source_stamp(path):
    try:
        info = path.stat(follow_symlinks=False)
    except FileNotFoundError:
        return None
    return _regular_file_stamp(info)


def _regular_file_stamp(info):
    if not stat.S_ISREG(info.st_mode):
        return None
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def _check_measurement_stamp(path, expected):
    if _source_stamp(path) != expected:
        raise RuntimeError(f"The WAV changed during the sidechain measurement: {path.name}")


def _wav_snapshot(path):
    stamp = _source_stamp(path)
    if stamp is None:
        raise ValueError(f"Expected a regular WAV in the configured audio directory: {path.name}")
    digest = sha256()
    with path.open("rb") as wav:
        # Some Windows runtimes report different device IDs for stat and fstat.
        opened = _regular_file_stamp(os.fstat(wav.fileno()))
        if opened is None or opened[2] != stamp[2]:
            raise RuntimeError(f"The WAV changed before hashing: {path.name}")
        for chunk in iter(lambda: wav.read(1024 * 1024), b""):
            digest.update(chunk)
        if _regular_file_stamp(os.fstat(wav.fileno())) != opened:
            raise RuntimeError(f"The WAV changed while hashing: {path.name}")
    _check_measurement_stamp(path, stamp)
    return stamp, {"name": path.name, "byteLength": stamp[2], "sha256": digest.hexdigest()}


def _check_source_stamp(path, expected):
    if _source_stamp(path) != expected:
        raise RuntimeError("The source WAV changed during the planar comparison.")


async def planar_chain_and_compare(library, inspect_adapter, wav_tool, directory, *, source, destination,
                                   ceiling_db, frames_per_window, summary_only=False,
                                   lookahead_frames=None, max_history_bytes=None):
    settings = {"ceilingDb": ceiling_db}
    if lookahead_frames is not None:
        settings["lookaheadFrames"] = lookahead_frames
    if max_history_bytes is not None:
        settings["maxHistoryBytes"] = max_history_bytes
    if not audio_name(source):
        raise ValueError("Expected a WAV file name in the configured audio directory.")
    source_path = Path(directory) / source
    source_stamp = _source_stamp(source_path)
    if source_stamp is None:
        raise ValueError("Expected an existing regular source WAV in the configured audio directory.")
    async with AsyncExitStack() as stack:
        processor = await connect_processor(stack, library, directory)
        if lookahead_frames is not None or max_history_bytes is not None:
            request = {"source": source}
            if max_history_bytes is not None:
                request["maxHistoryBytes"] = max_history_bytes
            budget = await call(processor, "portable_dsp_inspect_planar_wav_budget", request)
            maximum = budget["maxLookaheadFrames"]
            requested = DEFAULT_LOOKAHEAD_FRAMES if lookahead_frames is None else lookahead_frames
            if maximum is not None and requested > maximum:
                raise RuntimeError(f"The history budget allows at most {maximum} lookahead frames for this WAV.")
        inspection = await connect(stack, inspect_adapter, wav_tool, directory)
        _check_source_stamp(source_path, source_stamp)
        rendered = await call(processor, "portable_dsp_wav_planar_chain", {
            "source": source, "destination": destination, **settings,
        })
        _check_source_stamp(source_path, source_stamp)
        if summary_only:
            result = await _summarize_rendered(inspection, source, rendered)
        else:
            result = await _compare_rendered(inspection, source, rendered, frames_per_window)
        _check_source_stamp(source_path, source_stamp)
    audio = result["audioResult"]
    if lookahead_frames is not None and audio.get("latencyFrames", DEFAULT_LOOKAHEAD_FRAMES) != lookahead_frames:
        raise RuntimeError("The planar chain reported a different lookahead from the requested value.")
    comparison = result["comparisonSummary" if summary_only else "comparison"]
    if (comparison["startFrame"], comparison["frames"], comparison["channels"], comparison["sampleRateHz"]) != (
        0, audio["outputFrames"], audio["channels"], audio["sampleRateHz"],
    ):
        raise RuntimeError("The WAV inspector and planar chain report different output dimensions.")
    measured_peaks = comparison["afterPeakLinear"] if summary_only else [
        max((window["afterPeakLinear"][channel] for window in comparison["windows"]), default=0)
        for channel in range(audio["channels"])
    ]
    if measured_peaks != audio["outputPeakLinear"]:
        raise RuntimeError("The WAV inspector and planar chain report different output peaks.")
    return result | {"inspectionPeakLinear": measured_peaks}


async def synthesize_and_inspect(library, inspect_adapter, wav_tool, directory, *, program, destination,
                                 frames_per_window, sample_bits=16):
    async with open_tools(library, inspect_adapter, wav_tool, directory) as (processor, inspection):
        rendered = await call(processor, "portable_dsp_wav_sine_voice", {
            "program": program, "destination": destination, "sampleBits": sample_bits,
        })
        audio = rendered["audioResult"]
        measured = await call(inspection, "portable_dsp_wav_inspect", {
            "source": rendered["artifact"]["name"], "startFrame": 0, "frameCount": audio["outputFrames"],
            "framesPerWindow": frames_per_window, "includeWindowPeakFrames": True, "includeWindowRms": True,
        })
    return rendered | {"inspection": measured}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("inspect_adapter", type=Path, help="Path to wav_gain_mcp.py")
    parser.add_argument("wav_tool", type=Path, help="Path to the standalone WAV executable")
    parser.add_argument("audio_directory", type=Path)
    parser.add_argument("source", help="Audio basename, or a local JSON file for --sine-program")
    parser.add_argument("destination")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--delay-frames", type=int)
    mode.add_argument("--cutoff-hz", type=float)
    mode.add_argument("--high-pass-hz", type=float, help="Apply a first-order high-pass before measuring.")
    mode.add_argument("--coefficients-json", type=parse_coefficient_array)
    mode.add_argument("--threshold-db", type=float, help="Enable compression with this threshold in dBFS")
    mode.add_argument("--planar-chain-ceiling-db", type=float, help="Apply low-pass and lookahead limiting at this ceiling.")
    mode.add_argument("--hard-clip", type=float, nargs=3, metavar=("DRIVE", "CEILING", "MIX"),
                      help="Apply hard clipping before measuring changes in peak and RMS.")
    mode.add_argument("--tanh-saturation", type=float, nargs=3, metavar=("DRIVE", "CEILING", "MIX"),
                      help="Apply tanh saturation before measuring changes in peak and RMS.")
    mode.add_argument("--sine-program", action="store_true", help="Render a JSON note program before measuring")
    parser.add_argument("--sample-bits", type=int, choices=(16, 24), help="Output PCM width for --sine-program.")
    parser.add_argument("--ratio", type=float)
    parser.add_argument("--knee-db", type=float)
    parser.add_argument("--attack-frames", type=int)
    parser.add_argument("--release-frames", type=int)
    parser.add_argument("--makeup-db", type=float)
    parser.add_argument("--sidechain", help="Detector WAV file name in the audio directory.")
    parser.add_argument("--curve-plan", type=Path, help="Local JSON plan of frame-addressed sidechain changes.")
    parser.add_argument("--frames-per-window", type=int, default=4096, help="Window size for peak and RMS comparison")
    parser.add_argument("--summary-only", action="store_true", help="Report whole-file peaks and RMS for the planar chain.")
    parser.add_argument("--lookahead-frames", type=int, help="Positive lookahead for the planar chain.")
    parser.add_argument("--max-history-bytes", type=int, help="Native history budget for the planar chain.")
    options = parser.parse_args()
    backend = (options.library, options.inspect_adapter, options.wav_tool, options.audio_directory)
    files = {"source": options.source, "destination": options.destination}
    compressor_settings = {
        "ratio": options.ratio, "kneeDb": options.knee_db, "attackFrames": options.attack_frames,
        "releaseFrames": options.release_frames, "makeupDb": options.makeup_db,
    }
    compressor_settings = {name: value for name, value in compressor_settings.items() if value is not None}
    if options.threshold_db is None and (
        compressor_settings or options.sidechain is not None or options.curve_plan is not None
    ):
        parser.error("Use compressor settings with --threshold-db.")
    if options.curve_plan is not None and options.sidechain is None:
        parser.error("Use --curve-plan with --sidechain.")
    if options.sample_bits is not None and not options.sine_program:
        parser.error("Use --sample-bits with --sine-program.")
    if options.summary_only and options.planar_chain_ceiling_db is None:
        parser.error("Use --summary-only with --planar-chain-ceiling-db.")
    if options.planar_chain_ceiling_db is None and (
        options.lookahead_frames is not None or options.max_history_bytes is not None
    ):
        parser.error("Use --lookahead-frames and --max-history-bytes with --planar-chain-ceiling-db.")
    if options.delay_frames is not None:
        operation = delay_and_inspect(*backend, **files, delay_frames=options.delay_frames)
    else:
        if options.frames_per_window <= 0:
            parser.error("--frames-per-window must be positive")
        if options.sine_program:
            try:
                program = read_sine_voice_program(options.source)
            except (OSError, ValueError) as error:
                parser.error(str(error))
            operation = synthesize_and_inspect(
                *backend, program=program, destination=options.destination, frames_per_window=options.frames_per_window,
                sample_bits=options.sample_bits if options.sample_bits is not None else 16,
            )
        elif options.threshold_db is not None:
            if options.ratio is None:
                parser.error("Compression requires --ratio.")
            curve_plan = None
            if options.curve_plan is not None:
                try:
                    curve_plan = json.loads(options.curve_plan.read_text(encoding="utf-8"))
                    if not isinstance(curve_plan, dict):
                        raise ValueError("The curve plan must be a JSON object.")
                except (OSError, ValueError) as error:
                    parser.error(str(error))
            operation = compress_and_compare(
                *backend, **files, settings=compressor_settings | {"thresholdDb": options.threshold_db},
                frames_per_window=options.frames_per_window, sidechain=options.sidechain, curve_plan=curve_plan,
            )
        elif options.planar_chain_ceiling_db is not None:
            operation = planar_chain_and_compare(
                *backend, **files, ceiling_db=options.planar_chain_ceiling_db, frames_per_window=options.frames_per_window,
                summary_only=options.summary_only, lookahead_frames=options.lookahead_frames,
                max_history_bytes=options.max_history_bytes,
            )
        elif options.coefficients_json is not None:
            operation = fir_and_compare(*backend, **files, coefficients=options.coefficients_json,
                                        frames_per_window=options.frames_per_window)
        elif options.hard_clip is not None or options.tanh_saturation is not None:
            drive, ceiling, mix = options.hard_clip or options.tanh_saturation
            operation_name = "portable_dsp_wav_hard_clip" if options.hard_clip is not None else "portable_dsp_wav_tanh_saturation"
            operation = _process_and_compare(
                *backend, **files, tool=operation_name,
                settings={"drive": drive, "ceiling": ceiling, "mix": mix},
                frames_per_window=options.frames_per_window,
            )
        elif options.high_pass_hz is not None:
            operation = _process_and_compare(
                *backend, **files, tool="portable_dsp_wav_high_pass", settings={"cutoffHz": options.high_pass_hz},
                frames_per_window=options.frames_per_window,
            )
        else:
            operation = low_pass_and_compare(*backend, **files, cutoff_hz=options.cutoff_hz,
                                             frames_per_window=options.frames_per_window)
    print(json.dumps(asyncio.run(operation)))


if __name__ == "__main__":
    main()
