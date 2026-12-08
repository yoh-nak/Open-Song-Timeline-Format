# SPDX-License-Identifier: MIT
"""Render a reviewed Core excerpt through the local Portable DSP MCP voice pool."""

from argparse import ArgumentParser
import asyncio
from bisect import bisect_right
from contextlib import AsyncExitStack
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


HERE = Path(__file__).resolve().parent
ADAPTER = HERE.parents[1] / "sdk" / "portable-dsp" / "examples" / "c-api" / "portable_dsp_delay_wav_mcp.py"
WAV_PREVIEW = ADAPTER.parent.parent / "standalone" / "wav_preview.py"
WAV_LOCAL_TOOL = WAV_PREVIEW.with_name("wav_gain_local_tool.py")
LOW_PASS = ADAPTER.with_name("portable_dsp_low_pass_wav.py")
GAIN_PLAN = HERE / "plan-portable-gain.py"
PROJECT_BYTES = 16 * 1024 * 1024
POOL_TOOL = "portable_dsp_wav_sine_voice_pool"
CUTOFF_PLAN_TOOL = "portable_dsp_wav_low_pass_plan"
CUTOFF_PREVIEW_TOOL = "portable_dsp_wav_preview_low_pass_plan"
GAIN_PLAN_TOOL = "portable_dsp_wav_gain_plan"
GAIN_PREVIEW_TOOL = "portable_dsp_wav_preview_gain_plan"
WAV_METADATA = "io.github.yoh-nak/portable-dsp-audio"
PCM_ENCODINGS = {16: "pcm-s16le", 24: "pcm-s24le"}
ROUTING_OPTIONS = ("lead-track", "bass-track", "drum-track", "kick-slot", "snare-slot", "hat-slot")


def prepare(score, program_path, *, start_bar, display_bar, bars, drum_cues, note_velocity, parts, routing,
            include_score_clock, source_ticks=None):
    command = [sys.executable, str(HERE / "preview-generated-phrase.py"), str(score), str(program_path)]
    if bars is not None:
        command.extend(("--bars", str(bars)))
    if source_ticks is not None:
        command.extend(("--source-ticks", *map(str, source_ticks)))
    elif display_bar is not None:
        command.extend(("--display-bar", str(display_bar)))
    elif start_bar is not None:
        command.extend(("--start-bar", str(start_bar)))
    if drum_cues:
        command.append("--drum-cues")
    for part in parts or ():
        command.extend(("--part", part))
    if note_velocity:
        command.append("--note-velocity")
    if include_score_clock:
        command.append("--include-score-clock")
    for option, value in routing.items():
        if value is not None:
            command.extend((f"--{option}", value))
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", timeout=30)
    if result.returncode:
        raise ValueError(result.stderr.strip() or "The Core excerpt could not be prepared.")
    return json.loads(program_path.read_bytes()), json.loads(result.stdout)


def select_wav_output(voice_pool, program, sample_bits):
    selection = voice_pool.inputSchema.get("properties", {}).get("sampleBits", {})
    if sample_bits not in selection.get("enum", (16,)):
        raise RuntimeError(f"The local voice pool did not advertise PCM{sample_bits} output.")
    encoding = PCM_ENCODINGS[sample_bits]
    metadata = (voice_pool.meta or {}).get(WAV_METADATA, {})
    advertised = metadata.get("output", {}) if isinstance(metadata, dict) else None
    if not isinstance(advertised, dict):
        raise RuntimeError("The local voice pool announced invalid WAV output metadata.")
    encodings = advertised.get("encodingBySampleBits", {str(sample_bits): encoding})
    if (advertised.get("waveFormatTag", 1) != 1 or not isinstance(encodings, dict)
            or encodings.get(str(sample_bits)) != encoding):
        raise RuntimeError(f"The local voice pool announced an incompatible PCM{sample_bits} WAV format.")
    return {
        "container": "riff-wave", "encoding": encoding, "waveFormatTag": 1,
        "sampleBits": sample_bits, "sampleRateHz": program["sampleRateHz"], "channels": program["channels"],
    }


def check_render_receipt(result, destination, program, output):
    artifact = result.get("artifact")
    if (not isinstance(artifact, dict) or artifact.get("name") != destination.name
            or artifact.get("mediaType") != "audio/wav"):
        raise RuntimeError("Portable DSP returned a receipt for an unexpected WAV artifact.")
    audio = result.get("audioResult")
    if not isinstance(audio, dict):
        raise RuntimeError("Portable DSP returned no audio format in the WAV receipt.")
    for field, expected in (("outputFrames", program["frames"]), ("sampleRateHz", output["sampleRateHz"]),
                            ("channels", output["channels"]), ("sampleBits", output["sampleBits"])):
        observed = audio.get(field, 16) if field == "sampleBits" else audio.get(field)
        if type(observed) is not int or observed != expected:
            raise RuntimeError(f"Portable DSP WAV receipt did not match the requested {field}.")


def check_rendered_wav(destination, program, output):
    frames = program["frames"]
    width = output["sampleBits"] // 8
    channels = output["channels"]
    try:
        with wave.open(str(destination), "rb") as wav:
            if wav.getparams()[:4] != (channels, width, output["sampleRateHz"], frames):
                raise RuntimeError("Portable DSP WAV header did not match the requested output format.")
            if frames:
                wav.setpos(frames - 1)
                if len(wav.readframes(1)) != channels * width:
                    raise RuntimeError("Portable DSP WAV ended before the final PCM frame was complete.")
    except (OSError, EOFError, wave.Error) as error:
        raise RuntimeError(f"Portable DSP WAV could not be read: {destination.name}.") from error


async def render_auditions(library, auditions, *, block_frames, max_voices, max_storage_bytes, sample_bits,
                           describe_output=False, low_pass_plan=None, gain_plan=None, effect_window_frames=None):
    directory = auditions[0][0].parent
    if any(destination.parent != directory for destination, _ in auditions):
        raise ValueError("Audition WAVs must share a local audio directory.")
    if low_pass_plan is not None and gain_plan is not None:
        raise ValueError("Choose one effect for the audition.")
    if effect_window_frames is not None and effect_window_frames < 1:
        raise ValueError("The effect measurement window must contain at least one frame.")
    effect = None
    if low_pass_plan is not None:
        effect = ("low-pass", "low-pass cutoff plans", CUTOFF_PLAN_TOOL, CUTOFF_PREVIEW_TOOL,
                  "lowPassPreview", cutoff_arguments(low_pass_plan))
    elif gain_plan is not None:
        effect = ("gain", "gain plans", GAIN_PLAN_TOOL, GAIN_PREVIEW_TOOL, "savedGainPreview", {"gainPlan": gain_plan})
    server = StdioServerParameters(command=sys.executable, args=[str(ADAPTER), str(library), str(directory)])
    results = []
    async with AsyncExitStack() as stack:
        streams = await stack.enter_async_context(stdio_client(server))
        session = await stack.enter_async_context(ClientSession(*streams))
        await session.initialize()
        tools = await session.list_tools()
        voice_pool = next((tool for tool in tools.tools if tool.name == POOL_TOOL), None)
        if voice_pool is None:
            raise RuntimeError("The local adapter did not advertise the Portable DSP sine voice pool.")
        if effect is not None:
            label, capability, render_name, preview_name, result_key, effect_args = effect
            by_name = {tool.name: tool for tool in tools.tools}
            if render_name not in by_name:
                raise RuntimeError(f"The installed Portable DSP library does not support {capability}.")
            preview_tool = by_name.get(preview_name)
            render_fields = by_name[render_name].inputSchema.get("properties", {})
            preview_fields = {} if preview_tool is None else preview_tool.inputSchema.get("properties", {})
            if "expectedInputIdentities" not in render_fields or "includeInputIdentities" not in preview_fields:
                raise RuntimeError(f"The local DSP adapter does not advertise checked {label} previews.")
            if effect_window_frames is not None:
                if "framesPerWindow" not in preview_fields:
                    raise RuntimeError(f"The local DSP adapter does not advertise {label} preview windows.")
                limit = (preview_tool.outputSchema or {}).get("properties", {}).get("windows", {}).get("maxItems")
                if type(limit) is int and any(
                    (program["frames"] + effect_window_frames - 1) // effect_window_frames > limit
                    for _, program in auditions
                ):
                    raise ValueError(f"The effect preview exceeds {limit} windows. Choose more frames per window.")
                effect_args["framesPerWindow"] = effect_window_frames
        supports_sample_bits = "sampleBits" in voice_pool.inputSchema.get("properties", {})
        for destination, program in auditions:
            output = select_wav_output(voice_pool, program, sample_bits)
            if describe_output:
                results.append({"outputAudio": output})
                continue
            arguments = {
                "program": program, "destination": destination.name, "blockFrames": block_frames,
                "maxVoices": max_voices, "maxStorageBytes": max_storage_bytes,
            }
            if supports_sample_bits:
                arguments["sampleBits"] = sample_bits
            reply = await session.call_tool(POOL_TOOL, arguments)
            result = reply.structuredContent
            if reply.isError or not isinstance(result, dict):
                code = result.get("code") if isinstance(result, dict) else None
                raise RuntimeError(f"Portable DSP rendering failed: {code or 'no structured result'}")
            check_render_receipt(result, destination, program, output)
            check_rendered_wav(destination, program, output)
            if effect is not None:
                preview_args = effect_args | {
                    "source": destination.name, "blockFrames": block_frames, "includeInputIdentities": True,
                }
                response = await session.call_tool(preview_name, preview_args)
                preview = response.structuredContent
                if response.isError or not isinstance(preview, dict):
                    code = preview.get("code") if isinstance(preview, dict) else None
                    raise RuntimeError(f"Portable DSP {label} preview failed: {code or 'no structured result'}")
                dimensions = {"sourceFrames": program["frames"], "channels": output["channels"],
                              "sampleBits": sample_bits, "sampleRateHz": output["sampleRateHz"]}
                if any(type(preview.get(key)) is not int or preview[key] != value for key, value in dimensions.items()):
                    raise RuntimeError(f"Portable DSP {label} preview did not match the audition WAV format.")
                identities = preview.get("inputIdentities")
                if (not isinstance(identities, dict) or identities.get("startFrame") != 0
                        or identities.get("frameCount") != program["frames"]):
                    raise RuntimeError(f"Portable DSP {label} preview did not provide the requested input identities.")
                result[result_key] = preview
            results.append(result)
    return results


def run_inspector(inspector, *arguments):
    completed = subprocess.run([inspector, "--json-errors", *arguments],
                               capture_output=True, timeout=30)
    if completed.returncode:
        raise RuntimeError("Portable DSP could not inspect the audition WAV.")
    result = json.loads(completed.stdout)
    if not isinstance(result, dict) or (result.get("operation"), result.get("resultVersion")) != ("inspect", 1):
        raise RuntimeError("Portable DSP returned an incompatible WAV inspection.")
    return result


def window_measurement_args(inspector, frames, window_frames):
    descriptor = run_inspector(inspector, "--describe-inspection")
    parameters = descriptor.get("parameters", {})
    limit = descriptor.get("maxWindows")
    window_size = parameters.get("framesPerWindow") if isinstance(parameters, dict) else None
    maximum = window_size.get("maximum") if isinstance(window_size, dict) else None
    if (descriptor.get("descriptorVersion") != 1 or type(limit) is not int or limit < 1
            or type(maximum) is not int or maximum < 1
            or not {"includeWindowRms", "includeWindowPeakFrames"} <= parameters.keys()):
        raise RuntimeError("Portable DSP did not advertise window RMS and peak frames.")
    if not 1 <= window_frames <= maximum:
        raise ValueError(f"--measure-window-frames must be between 1 and {maximum}.")
    if (frames + window_frames - 1) // window_frames > limit:
        raise ValueError(f"The audition exceeds {limit} measurement windows. Choose more frames per window.")
    return ("--frames-per-window", str(window_frames), "--include-window-rms", "--include-window-peak-frames")


def inspect_render(inspector, wav_path, audio_result, window_args):
    inspection = run_inspector(inspector, "--inspect", wav_path, *window_args)
    for key, expected in (
        ("sampleRateHz", audio_result["sampleRateHz"]), ("channels", audio_result["channels"]),
        ("frames", audio_result["outputFrames"]), ("sampleBits", audio_result.get("sampleBits", 16)),
    ):
        observed = inspection.get(key, 16) if key == "sampleBits" else inspection.get(key)
        if expected != observed:
            raise RuntimeError(f"Portable DSP WAV inspection did not match the rendered {key}.")
    return {"audioResult": audio_result, "inspection": inspection,
            "durationSeconds": inspection["frames"] / inspection["sampleRateHz"]}


def compare_render_summary(inspector, before, after, baseline, compared):
    request = {"method": "compare_summary", "arguments": {"before": before.name, "after": after.name}}
    completed = subprocess.run([sys.executable, str(WAV_LOCAL_TOOL), str(inspector), str(before.parent)],
                               input=json.dumps(request).encode(), capture_output=True, timeout=60)
    reply = json.loads(completed.stdout)
    summary = reply.get("result") if isinstance(reply, dict) else None
    if completed.returncode or not isinstance(summary, dict):
        error = reply.get("error", {}) if isinstance(reply, dict) else {}
        raise RuntimeError(f"Portable DSP could not summarize the two audition WAVs: {error.get('code', 'invalid_result')}.")
    if (summary.get("operation"), summary.get("resultVersion"), summary.get("startFrame")) != ("comparePeaksSummary", 1, 0):
        raise RuntimeError("Portable DSP returned an incompatible audition summary.")
    for side, receipt in (("before", baseline), ("after", compared)):
        if (summary.get("frames"), summary.get("sampleRateHz"), summary.get("channels"),
                summary.get(f"{side}SampleBits", 16)) != (
            receipt["outputFrames"], receipt["sampleRateHz"], receipt["channels"], receipt.get("sampleBits", 16),
        ):
            raise RuntimeError(f"Portable DSP summary did not match the {side} render.")
    return summary


def peak_score_positions(inspection, score_clock):
    boundaries = score_clock["boundaries"]
    frames = [Fraction(int(row["frameNumerator"]), int(row["frameDenominator"])) for row in boundaries]

    def locate(sample_frame):
        if sample_frame is None:
            return None
        if type(sample_frame) is not int or not 0 <= sample_frame < inspection["frames"]:
            raise ValueError("Portable DSP returned a peak outside the audition.")
        index = bisect_right(frames, sample_frame) - 1
        first_tick = boundaries[index]["sourceTick"]
        next_tick = boundaries[index + 1]["sourceTick"]
        source_tick = first_tick + (sample_frame - frames[index]) * (next_tick - first_tick) / (
            frames[index + 1] - frames[index]
        )
        return {"sampleFrame": sample_frame, "sourceTickNumerator": str(source_tick.numerator),
                "sourceTickDenominator": str(source_tick.denominator)}

    return [{"startFrame": window["startFrame"], "peaks": [locate(frame) for frame in window["peakFrames"]]}
            for window in inspection["windows"]]


def run_measurement_preview(report_path, output, *arguments):
    completed = subprocess.run([sys.executable, WAV_PREVIEW, report_path, output, *arguments],
                               capture_output=True, text=True, encoding="utf-8", timeout=30)
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or "Portable DSP could not present the audition measurement.")


def prepare_cutoff_plan(plan_path, clock, render_frames):
    plan = json.loads(plan_path.read_bytes())
    if (not isinstance(plan, dict) or set(plan) != {"cutoffHz", "changes"} or
            not isinstance(plan["changes"], list) or not plan["changes"]):
        raise ValueError("Expected cutoffHz and a nonempty changes array in the low-pass plan.")

    def cutoff(value):
        if type(value) not in (int, float) or not 0 < value < clock["sampleRateHz"] / 2 or not math.isfinite(value):
            raise ValueError("Each cutoff must be in hertz between zero and Nyquist.")
        return value

    initial = cutoff(plan["cutoffHz"])
    bounds = clock["boundaries"]
    ticks = [row["sourceTick"] for row in bounds]
    frames = [Fraction(int(row["frameNumerator"]), int(row["frameDenominator"])) for row in bounds]
    changes = []
    last_tick = ticks[0] - 1
    for change in plan["changes"]:
        if (not isinstance(change, dict) or set(change) != {"sourceTick", "cutoffHz"} or
                type(change["sourceTick"]) is not int):
            raise ValueError("Each change requires an integer sourceTick and cutoffHz.")
        tick = change["sourceTick"]
        if not ticks[0] <= tick < ticks[-1] or tick <= last_tick:
            raise ValueError("Cutoff changes must have strictly increasing Source Ticks inside the excerpt.")
        index = bisect_right(ticks, tick) - 1
        frame = round(frames[index] + (tick - ticks[index]) *
                      (frames[index + 1] - frames[index]) / (ticks[index + 1] - ticks[index]))
        if frame >= render_frames:
            raise ValueError(f"Cutoff at Source Tick {tick} rounds to frame {frame} at the exclusive WAV end.")
        if changes and frame == changes[-1]["frame"]:
            raise ValueError(f"Cutoffs at Source Ticks {last_tick} and {tick} round to the same WAV frame {frame}.")
        changes.append({"sourceTick": tick, "frame": frame, "cutoffHz": cutoff(change["cutoffHz"])})
        last_tick = tick
    return {"cutoffHz": initial, "changes": changes}


def cutoff_arguments(plan):
    return {"cutoffHz": plan["cutoffHz"],
            "changes": [{"frame": row["frame"], "cutoffHz": row["cutoffHz"]} for row in plan["changes"]]}


def apply_low_pass(library, source, destination, plan, identities, block_frames):
    changes = source.with_name("cutoff-plan.json")
    changes.write_text(json.dumps(cutoff_arguments(plan)["changes"]), encoding="utf-8")
    expected = source.with_name("cutoff-preview-identities.json")
    expected.write_text(json.dumps(identities), encoding="utf-8")
    completed = subprocess.run([sys.executable, "-X", "utf8", LOW_PASS, library, source, destination,
                                "--cutoff-plan", changes, "--expected-input-identities", expected,
                                "--cutoff-hz", str(plan["cutoffHz"]), "--block-frames", str(block_frames)],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    if completed.returncode:
        raise RuntimeError((completed.stderr or "").strip() or "Portable DSP could not render the cutoff plan.")


def prepare_saved_gain(project, lane, program, excerpt):
    from portable_dsp_gain_plan_wav import process_gain_plan_wav

    track_id, = excerpt["tracks"]
    bounds = excerpt["scoreClock"]["boundaries"]
    completed = subprocess.run([sys.executable, "-X", "utf8", GAIN_PLAN, project, lane, "--track-id", track_id,
                                "--source-ticks", str(bounds[0]["sourceTick"]), str(bounds[-1]["sourceTick"])],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    if completed.returncode:
        raise RuntimeError((completed.stderr or "").strip() or "Could not prepare the saved gain lane.")
    plan = json.loads(completed.stdout)
    if any(plan[field] != program[field] for field in ("sampleRateHz", "channels", "frames")):
        raise ValueError("The saved gain plan must match the audition clock, frame count and channels.")
    return plan, process_gain_plan_wav


def plot_marker_args(clock, path, flag):
    if clock is None:
        return ()
    markers_by_tick = {
        boundary["sourceTick"]: {"frame": boundary["sampleFrame"], "label": f"Tick {boundary['sourceTick']:,}"}
        for boundary in clock["boundaries"]
    }
    for change in clock.get("meterChanges", []):
        tick = change["sourceTick"]
        markers_by_tick[tick] = {
            "frame": change["sampleFrame"], "label": f"Tick {tick:,} ({change['numerator']}/{change['denominator']})",
        }
    markers = [markers_by_tick[tick] for tick in sorted(markers_by_tick)]
    path.write_text(json.dumps(markers), encoding="utf-8")
    return flag, path


def present_measurements(inspection, directory, *, comparison=None, plot=None, score_clock=None,
                         compared_score_clock=None, cutoff_plan=None, gain_plan=None):
    report_path = directory / "inspection.json"
    report_path.write_text(json.dumps(inspection), encoding="utf-8")
    comparison_args = ()
    result = {}
    if comparison is not None:
        compared_path = directory / "compared-inspection.json"
        compared_path.write_text(json.dumps(comparison), encoding="utf-8")
        comparison_args = ("--compare", compared_path)
        differences = directory / "differences.json"
        run_measurement_preview(report_path, differences, *comparison_args, "--format", "json",
                                "--include-rms", "--include-window-rms", "--include-window-peak-frames")
        result["comparison"] = json.loads(differences.read_bytes())
    if plot is not None:
        markers = plot_marker_args(score_clock, directory / "markers.json", "--markers")
        compared_markers = plot_marker_args(compared_score_clock, directory / "compared-markers.json", "--compare-markers")
        if cutoff_plan is not None:
            changes = cutoff_plan["changes"]
            cutoff_markers = [{"frame": row["frame"], "label": f'{row["cutoffHz"]:g} Hz'} for row in changes]
            if changes[0]["frame"] != 0:
                cutoff_markers.insert(0, {"frame": 0, "label": f'{cutoff_plan["cutoffHz"]:g} Hz'})
            path = directory / "cutoff-markers.json"
            path.write_text(json.dumps(cutoff_markers), encoding="utf-8")
            compared_markers = ("--compare-markers", path)
        if gain_plan is not None:
            from preview_gain_plan import gain_markers

            path = directory / "gain-markers.json"
            path.write_text(json.dumps(gain_markers(gain_plan, gain_plan["frames"])), encoding="utf-8")
            compared_markers = ("--compare-markers", path)
        run_measurement_preview(report_path, plot, *comparison_args, "--plot-rms", *markers, *compared_markers)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Installed Portable DSP C shared library")
    parser.add_argument("score", type=Path, help="Reviewed Core or OSTFP containing the reviewed Core Score")
    parser.add_argument("destination", type=Path, nargs="?", help="New WAV in an existing audio directory")
    start = parser.add_mutually_exclusive_group()
    start.add_argument("--start-bar", type=int, help="One-based bar counted from Source Tick zero (default: 1).")
    start.add_argument("--display-bar", type=int, help="Displayed number based on the score's timeline.barOrigin.")
    start.add_argument("--source-ticks", type=int, nargs=2, metavar=("START", "END"), help="Half-open Source Tick interval.")
    parser.add_argument("--bars", type=int, help="Number of bars (default: 2).")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--drum-cues", action="store_true", help="Add pitched drum cues to lead and bass.")
    selection.add_argument("--part", action="append", choices=("lead", "bass", "drums"),
                           help="Audition only this part. Repeat to include others.")
    parser.add_argument("--note-velocity", action="store_true", help="Scale each audition gain by its saved note velocity.")
    parser.add_argument("--include-score-clock", action="store_true",
                        help="Report the Source Tick and exact audio-frame boundaries of the excerpt.")
    for option in ROUTING_OPTIONS:
        parser.add_argument(f"--{option}", help=f"Override the audition {option} ID.")
    parser.add_argument("--block-frames", type=int, default=4096)
    parser.add_argument("--voice-pool", type=int, nargs=2, metavar=("VOICES", "BYTES"), default=(4, 65536))
    parser.add_argument("--sample-bits", type=int, choices=PCM_ENCODINGS, default=16,
                        help="Output PCM bit depth (default: 16).")
    output_mode = parser.add_mutually_exclusive_group()
    output_mode.add_argument("--describe-output", action="store_true",
                             help="Report the prepared excerpt and WAV format without rendering.")
    output_mode.add_argument("--measure-with", type=Path, metavar="WAV_TOOL",
                             help="Measure a temporary audition with portable_dsp_wav_gain without saving a WAV.")
    output_mode.add_argument("--preview-effect", action="store_true",
                             help="Measure a gain or cutoff plan over local MCP without saving a WAV.")
    parser.add_argument("--measure-window-frames", type=int, metavar="N",
                        help="Measure N-frame windows with --measure-with or --preview-effect.")
    parser.add_argument("--measurement-svg", type=Path, metavar="SVG",
                        help="Write peak bars and RMS lines to a new SVG with --measure-window-frames.")
    parser.add_argument("--compare-score", type=Path, metavar="SCORE",
                        help="Measure the same excerpt in a second Core or OSTFP and compare the results.")
    parser.add_argument("--low-pass-plan", type=Path, metavar="JSON",
                        help="Apply a low-pass plan with changes addressed by Source Tick when saving or measuring.")
    parser.add_argument("--saved-gain-lane", metavar="LANE_ID",
                        help="Apply a saved OSTFP gain lane when exporting or measuring one selected track.")
    parser.add_argument("--compare-summary-only", action="store_true",
                        help="Compare range-level peak and RMS without windows or an SVG.")
    options = parser.parse_args()
    if options.source_ticks is not None and options.bars is not None:
        parser.error("--source-ticks and --bars are mutually exclusive")
    apply_effect = options.low_pass_plan is not None or options.saved_gain_lane is not None
    if options.preview_effect:
        if not apply_effect:
            parser.error("--preview-effect requires --low-pass-plan or --saved-gain-lane")
        if options.destination is not None:
            parser.error("--preview-effect takes no destination")
    if options.measure_window_frames is not None:
        if options.measure_with is None and not options.preview_effect:
            parser.error("--measure-window-frames requires --measure-with or --preview-effect")
        if options.measure_window_frames < 1:
            parser.error("--measure-window-frames must be positive")
    if options.measurement_svg is not None and (options.measure_window_frames is None or options.measure_with is None):
        parser.error("--measurement-svg requires --measure-window-frames and --measure-with")
    if options.compare_summary_only and (options.compare_score is None or options.measure_with is None):
        parser.error("--compare-summary-only requires --compare-score and --measure-with")
    if options.compare_summary_only and options.measure_window_frames is not None:
        parser.error("--compare-summary-only and --measure-window-frames are mutually exclusive")
    if options.compare_score is not None and options.measure_window_frames is None and not options.compare_summary_only:
        parser.error("--compare-score requires --measure-window-frames or --compare-summary-only")
    if options.low_pass_plan is not None:
        if options.compare_score is not None:
            parser.error("--low-pass-plan excludes --compare-score")
        if options.measure_with is not None and options.measure_window_frames is None:
            parser.error("measuring --low-pass-plan requires --measure-window-frames")
    if options.saved_gain_lane is not None:
        if options.part is None or len(options.part) != 1:
            parser.error("--saved-gain-lane requires exactly one selected --part")
        if options.compare_score is not None or options.low_pass_plan is not None:
            parser.error("--saved-gain-lane excludes --compare-score and --low-pass-plan")
        if options.measure_with is not None and options.measure_window_frames is None:
            parser.error("measuring --saved-gain-lane requires --measure-window-frames")
    if options.destination is None and options.measure_with is None and not options.preview_effect:
        parser.error("supply a destination unless using --measure-with or --preview-effect")
    excerpt_defaults = {} if options.source_ticks is not None else {
        "startBar": 1 if options.start_bar is None else options.start_bar,
        "barCount": 2 if options.bars is None else options.bars,
    }
    try:
        library = options.library.resolve(strict=True)
        inspector = options.measure_with.resolve(strict=True) if options.measure_with is not None else None
        with TemporaryDirectory(prefix="ostf-phrase-excerpt-") as folder:
            directory = Path(folder)
            output_path = None if inspector is not None or options.preview_effect else (
                options.destination.parent.resolve(strict=True) / options.destination.name
            )
            destination = directory / "audition.wav" if inspector is not None or apply_effect else output_path
            if (output_path is not None and apply_effect and
                    not options.describe_output and os.path.lexists(output_path)):
                raise FileExistsError(f"Destination already exists: {output_path}")
            source = options.score
            if options.saved_gain_lane is not None:
                sys.path.insert(0, str(ADAPTER.parent))
                source = directory / "saved-project.ostfp"
                with options.score.open("rb") as project:
                    archive = project.read(PROJECT_BYTES + 1)
                if len(archive) > PROJECT_BYTES:
                    raise ValueError("The saved gain audition project exceeds the 16 MiB limit.")
                source.write_bytes(archive)
            selection_options = {
                "start_bar": options.start_bar, "display_bar": options.display_bar, "bars": options.bars,
                "source_ticks": options.source_ticks,
                "drum_cues": options.drum_cues, "note_velocity": options.note_velocity, "parts": options.part,
                "include_score_clock": options.include_score_clock or apply_effect,
                "routing": {option: getattr(options, option.replace("-", "_")) for option in ROUTING_OPTIONS},
            }
            program, excerpt = prepare(source, directory / "excerpt.json", **selection_options)
            cutoff_plan = None if options.low_pass_plan is None else prepare_cutoff_plan(
                options.low_pass_plan, excerpt["scoreClock"], program["frames"])
            gain_plan = None
            if options.saved_gain_lane is not None:
                gain_plan, render_gain = prepare_saved_gain(source, options.saved_gain_lane, program, excerpt)
            compared_program = None
            if options.compare_score is not None:
                compared_program, compared_excerpt = prepare(options.compare_score, directory / "compared.json",
                                                             **selection_options)
                if any(program[field] != compared_program[field] for field in ("sampleRateHz", "channels", "frames")):
                    raise ValueError("Phrase comparison requires matching sample rates, channel counts and frame counts.")
            window_args = ()
            if inspector is not None and options.measure_window_frames is not None:
                window_args = window_measurement_args(inspector, program["frames"], options.measure_window_frames)
            voices, storage = options.voice_pool
            render_options = {"block_frames": options.block_frames, "max_voices": voices, "max_storage_bytes": storage,
                              "sample_bits": options.sample_bits, "describe_output": options.describe_output,
                              "low_pass_plan": cutoff_plan, "gain_plan": gain_plan,
                              "effect_window_frames": options.measure_window_frames if options.preview_effect else None}
            auditions = [(destination, program)]
            compared_wav = directory / "compared.wav"
            if compared_program is not None:
                auditions.append((compared_wav, compared_program))
            result, *compared_results = asyncio.run(render_auditions(library, auditions, **render_options))
            cutoff_preview = result.get("lowPassPreview")
            gain_preview = result.get("savedGainPreview")
            if inspector is not None and not options.compare_summary_only:
                result = inspect_render(inspector, destination, result["audioResult"], window_args)
                if options.include_score_clock and window_args:
                    result["peakScorePositions"] = peak_score_positions(result["inspection"], excerpt["scoreClock"])
            compared_inspection = None
            compared_score_clock = None
            if cutoff_plan is not None:
                result["lowPassPlan"] = cutoff_plan
            if gain_plan is not None:
                result["savedGainPlan"] = gain_plan
            if options.preview_effect:
                result.pop("artifact")
                result["previewOnly"] = True
            elif apply_effect and not options.describe_output:
                filtered = compared_wav if inspector is not None else output_path
                if cutoff_plan is not None:
                    apply_low_pass(library, destination, filtered, cutoff_plan,
                                   cutoff_preview["inputIdentities"], options.block_frames)
                    result["lowPassPreview"] = cutoff_preview
                else:
                    render_gain(library, destination, filtered, plan=gain_plan, block_frames=options.block_frames,
                                expected_input_identities=gain_preview["inputIdentities"])
                    result["savedGainPreview"] = gain_preview
                if inspector is None:
                    result["artifact"] = {"name": output_path.name, "mediaType": "audio/wav"}
                else:
                    compared_inspection = inspect_render(inspector, filtered, result["audioResult"],
                                                         window_args)["inspection"]
                    if options.include_score_clock:
                        result["comparedPeakScorePositions"] = peak_score_positions(compared_inspection,
                                                                                    excerpt["scoreClock"])
            if compared_program is not None:
                compared_result, = compared_results
                if options.compare_summary_only:
                    baseline = result["audioResult"]
                    compared = compared_result["audioResult"]
                    summary = compare_render_summary(inspector, destination, compared_wav, baseline, compared)
                    result = {"audioResult": baseline, "comparedAudioResult": compared, "comparisonSummary": summary,
                              "durationSeconds": summary["frames"] / summary["sampleRateHz"]}
                else:
                    compared_measurement = inspect_render(inspector, compared_wav, compared_result["audioResult"], window_args)
                    compared_inspection = compared_measurement["inspection"]
                    compared_score_clock = compared_excerpt.get("scoreClock")
                    if compared_score_clock is not None:
                        result["comparedPeakScorePositions"] = peak_score_positions(compared_inspection, compared_score_clock)
                result["comparedExcerpt"] = excerpt_defaults | compared_excerpt
            if options.measurement_svg is not None or compared_inspection is not None:
                result.update(present_measurements(result["inspection"], directory, comparison=compared_inspection,
                                                   plot=options.measurement_svg, score_clock=excerpt.get("scoreClock"),
                                                   compared_score_clock=compared_score_clock, cutoff_plan=cutoff_plan,
                                                   gain_plan=gain_plan))
    except (OSError, RuntimeError, ValueError, MemoryError, EOFError, wave.Error, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result | {"excerpt": excerpt_defaults | excerpt},
                     ensure_ascii=True))


if __name__ == "__main__":
    main()
