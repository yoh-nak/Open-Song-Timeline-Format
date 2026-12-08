# SPDX-License-Identifier: MIT
"""Apply a frame-addressed gain plan to a PCM16 or PCM24 WAV."""

from argparse import ArgumentParser
from contextlib import contextmanager
from hashlib import sha256
import json
import operator
from pathlib import Path
import sys
import wave

from pcm16_wav import (
    DEFAULT_BLOCK_FRAMES, _open_pcm_wav, describe_pcm16_or_pcm24_wav, inspect_pcm16_or_pcm24_wav,
    process_pcm16_or_pcm24_wav, resolve_pcm_frame_range,
)
from portable_dsp_gain_smoother import GainEvent, GainSmoother
from portable_dsp_native import ABI_VERSION, native_size
from portable_dsp_pcm_preview import describe_pcm_plan_preview, measure_pcm_plan
from portable_dsp_wav_identity import check_measurement_stamp, wav_snapshot


MAX_FLOAT32 = float.fromhex("0x1.fffffep+127")


def _gain_input_identity_schema():
    digest = {"type": "string", "pattern": "^[0-9a-f]{64}$"}
    frames = {"type": "integer", "minimum": 0}
    wav = {"type": "object", "additionalProperties": False, "required": ["name", "byteLength", "sha256"],
           "properties": {"name": {"type": "string", "minLength": 1},
                          "byteLength": {"type": "integer", "minimum": 1}, "sha256": digest}}
    fields = {"source": wav, "gainPlanSha256": digest, "startFrame": frames, "frameCount": frames}
    return {"type": "object", "additionalProperties": False, "required": list(fields), "properties": fields}


def _gain_input_identities(identity, plan, start, count):
    encoded = json.dumps(plan, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return {"source": identity, "gainPlanSha256": sha256(encoded).hexdigest(), "startFrame": start, "frameCount": count}


def describe_gain_plan_wav():
    gain = {"type": "number", "minimum": -MAX_FLOAT32, "maximum": MAX_FLOAT32}
    frames = {"type": "integer", "minimum": 0}
    event = {
        "type": "object", "additionalProperties": False, "required": ["frame", "linearGain", "rampFrames"],
        "properties": {"frame": frames, "linearGain": gain, "rampFrames": frames},
    }
    plan = {
        "type": "object", "required": ["initialGain", "events"],
        "description": "Linear gains and ordered zero-based source frame events. Optional dimensions must match the WAV.",
        "properties": {
            "initialGain": gain, "events": {"type": "array", "items": event}, "frames": frames,
            "sampleRateHz": {"type": "integer", "minimum": 1}, "channels": {"type": "integer", "enum": [1, 2]},
        },
    }
    descriptor = describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_gain_plan", "Apply frame-addressed gain steps and ramps to a WAV.",
        {"abiVersion": ABI_VERSION, "requires": "gain-ramp"},
        required={"gainPlan": plan}, optional={
            "rejectClipping": {"type": "boolean", "default": False,
                               "description": "Reject output that would be clipped to the signed PCM range."},
            "expectedInputIdentities": _gain_input_identity_schema() | {
                "description": "The preview identities for this WAV, gain plan and frame range.",
            },
            "startFrame": frames | {"description": "First source frame to write. Defaults to frame zero."},
            "frameCount": frames | {"description": "Frames to write. Defaults to the remaining source frames."},
        },
        output={"initialGain": gain, "eventCount": frames, "tailFrames": {"const": 0}},
    )
    descriptor["outputSchema"]["properties"].update(startFrame=frames, frameCount=frames)
    descriptor["outputSchema"]["dependentRequired"] = {"startFrame": ["frameCount"], "frameCount": ["startFrame"]}
    return descriptor


def describe_gain_plan_check():
    renderer = describe_gain_plan_wav()
    inputs = renderer["inputSchema"]["properties"]
    output = renderer["outputSchema"]["properties"]
    result = {field: output[field] for field in ("sampleRateHz", "channels", "sourceFrames", "initialGain", "eventCount")}
    result.update(sampleBits={"enum": [16, 24]}, sourceContainerBits={"enum": [16, 24, 32]},
                  lastEventEndFrameExclusive={"type": "integer", "minimum": 0})
    return {"name": "portable_dsp_wav_check_gain_plan", "readOnly": True, "audio": renderer["audio"],
            "description": "Validate WAV samples and a gain schedule without writing audio.",
            "inputSchema": {"type": "object", "additionalProperties": False, "required": ["source", "gainPlan"],
                            "properties": {field: inputs[field] for field in ("source", "gainPlan")}},
            "outputSchema": {"type": "object", "additionalProperties": False,
                             "required": list(result), "properties": result}}


def describe_gain_plan_preview():
    descriptor = describe_pcm_plan_preview(
        describe_gain_plan_wav(), name="portable_dsp_wav_preview_gain_plan", plan_fields=("gainPlan",),
        description="Process a gain plan and measure its quantized PCM without creating a WAV.",
    )
    descriptor["inputSchema"]["properties"]["includeInputIdentities"] = {"type": "boolean", "default": False}
    descriptor["outputSchema"]["properties"]["inputIdentities"] = _gain_input_identity_schema()
    return descriptor


def _gain(value):
    if type(value) not in (int, float) or not -MAX_FLOAT32 <= value <= MAX_FLOAT32:
        raise ValueError("Expected a finite Float32 gain.")
    return float(value)


def _frame_count(value):
    if type(value) is not int:
        raise ValueError("Expected an integer frame count.")
    return native_size(value)


def _parse_plan(plan):
    if not isinstance(plan, dict) or "initialGain" not in plan or not isinstance(plan.get("events"), list):
        raise ValueError("Expected a gain plan with initialGain and an events array.")
    initial = _gain(plan["initialGain"])
    events = []
    for point in plan["events"]:
        if not isinstance(point, dict) or set(point) != {"frame", "linearGain", "rampFrames"}:
            raise ValueError("Each gain event requires frame, linearGain and rampFrames.")
        frame = _frame_count(point["frame"])
        if events and frame <= events[-1].frame_offset:
            raise ValueError("Gain event frames must be strictly increasing.")
        events.append(GainEvent(frame, _gain(point["linearGain"]), _frame_count(point["rampFrames"])))
    return initial, events


def _check_stream_dimensions(plan, sample_rate_hz, channels):
    for field, actual in (("sampleRateHz", sample_rate_hz), ("channels", channels)):
        declared = plan.get(field, actual)
        if type(declared) is not int or declared < 1:
            raise ValueError(f"Expected a positive integer {field}.")
        if declared != actual:
            raise ValueError("The gain plan sample rate or channel count does not match the input WAV.")


def _check_frame_bounds(expected_frames, source_frames, events):
    if expected_frames is not None and expected_frames != source_frames:
        raise ValueError("The gain plan frame count does not match the input WAV.")
    last_end = events[-1].frame_offset + max(1, events[-1].ramp_frames) if events else 0
    if last_end > source_frames:
        raise ValueError("The final gain event and its ramp must finish inside the input WAV.")
    return last_end


def check_gain_plan_wav(source, *, plan):
    """Check the gain schedule against the WAV without opening the DSP library."""
    initial, events = _parse_plan(plan)
    expected_frames = _frame_count(plan["frames"]) if "frames" in plan else None
    audio = inspect_pcm16_or_pcm24_wav(source)
    _check_stream_dimensions(plan, audio["sampleRateHz"], audio["channels"])
    last_end = _check_frame_bounds(expected_frames, audio["sourceFrames"], events)
    return audio | {"initialGain": initial, "eventCount": len(events), "lastEventEndFrameExclusive": last_end}


class _GainPlanStream:
    def __init__(self, processor, channels, events):
        self.processor = processor
        self.channels = channels
        self.events = events
        self.position = 0
        self.next_event = 0

    def process(self, samples):
        end = self.position + len(samples) // self.channels
        block_events = []
        while self.next_event < len(self.events):
            event = self.events[self.next_event]
            if event.frame_offset >= end:
                break
            block_events.append(GainEvent(event.frame_offset - self.position, event.linear_gain, event.ramp_frames))
            self.next_event += 1
        self.processor.process(samples, block_events)
        self.position = end


def prepare_gain_plan_stream(library_path, plan, *, initialize_only=False):
    """Prepare a frame-addressed processor shared by the example WAV writers."""
    initial, events = _parse_plan(plan)
    expected_frames = _frame_count(plan["frames"]) if "frames" in plan else None

    @contextmanager
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        _check_stream_dimensions(plan, sample_rate_hz, channels)
        if initialize_only and expected_frames is not None:
            _check_frame_bounds(None, expected_frames, events)
        with GainSmoother(library_path, max_block_frames=max_block_frames, channels=channels,
                          max_events=min(len(events), max_block_frames), initial_gain=initial) as processor:
            stream = _GainPlanStream(processor, channels, events)
            yield stream
            if not initialize_only:
                _check_frame_bounds(expected_frames, stream.position, events)

    return prepare


def process_gain_plan_wav(library_path, source, destination, *, plan, block_frames=DEFAULT_BLOCK_FRAMES,
                          reject_clipping=False, start_frame=None, frame_count=None, expected_input_identities=None):
    """Apply gain steps and ramps without interpreting the plan's project metadata."""
    prepare = prepare_gain_plan_stream(library_path, plan)
    inspect_staged = None
    if expected_input_identities is not None:
        source = Path(source)
        stamp, identity = wav_snapshot(source)
        with _open_pcm_wav(source, (2, 3, 4)) as (wav, _, _, _):
            first, count = resolve_pcm_frame_range(wav.getnframes(), start_frame, frame_count)
        if expected_input_identities != _gain_input_identities(identity, plan, first, count):
            raise ValueError("The WAV, gain plan or frame range does not match the preview input identities.")

        def inspect_staged(_output):
            check_measurement_stamp(source, stamp, operation="gain render")

    result = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                       reject_clipping=reject_clipping, start_frame=start_frame, frame_count=frame_count,
                                       inspect_staged=inspect_staged)
    return result | {"initialGain": float(plan["initialGain"]), "eventCount": len(plan["events"])}


def preview_gain_plan_wav(library_path, source, *, plan, block_frames=DEFAULT_BLOCK_FRAMES,
                          frames_per_window=None, include_clipping=False, start_frame=None, frame_count=None,
                          include_input_identities=False):
    """Measure the source and the PCM the gain-plan writer would produce."""
    block_frames = operator.index(block_frames)
    if block_frames <= 0:
        raise ValueError("Block length must be a positive frame count.")
    if frames_per_window is not None:
        frames_per_window = _frame_count(frames_per_window)
        if frames_per_window == 0:
            raise ValueError("Window length must be a positive frame count.")
    prepare = prepare_gain_plan_stream(library_path, plan)
    source = Path(source)
    snapshot = wav_snapshot(source) if include_input_identities else None
    result = measure_pcm_plan(
        source, prepare=prepare, block_frames=block_frames, frames_per_window=frames_per_window,
        include_clipping=include_clipping, start_frame=start_frame, frame_count=frame_count,
    )
    if snapshot is not None:
        stamp, identity = snapshot
        check_measurement_stamp(source, stamp, operation="gain preview")
        result["inputIdentities"] = _gain_input_identities(
            identity, plan, result.get("startFrame", 0), result.get("frameCount", result["sourceFrames"]),
        )
    return result


def main():
    if sys.argv[1:] == ["--describe"]:
        print(json.dumps(describe_gain_plan_wav(), allow_nan=False))
        return
    inspect_only = sys.argv[1:2] == ["--check"]
    preview_only = sys.argv[1:2] == ["--preview"]
    parser = ArgumentParser(description=__doc__, epilog="Run with --describe alone to print the JSON schema.")
    if not inspect_only:
        parser.add_argument("library", type=Path)
    parser.add_argument("source", type=Path)
    if not inspect_only and not preview_only:
        parser.add_argument("destination", type=Path)
        parser.add_argument("--reject-clipping", action="store_true", help="Reject output that would clip.")
        parser.add_argument("--expected-input-identities", type=Path, help="JSON inputIdentities from preview.")
    if not inspect_only:
        parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
        parser.add_argument("--start-frame", type=int, help="First source frame to measure or write.")
        parser.add_argument("--frame-count", type=int, help="Number of source frames to measure or write.")
    if preview_only:
        parser.add_argument("--frames-per-window", type=int, help="Measure optional fixed source-frame windows.")
        parser.add_argument("--include-clipping", action="store_true", help="Count samples clamped to PCM bounds.")
        parser.add_argument("--include-input-identities", action="store_true", help="Return identities of the WAV, plan and range.")
    parser.add_argument("--gain-plan", type=Path, required=True, help="JSON gain plan in zero-based source frames.")
    parser.add_argument("--check", action="store_true", help="Use before SOURCE.wav to check the plan without rendering.")
    parser.add_argument("--preview", action="store_true", help="Use before LIBRARY SOURCE.wav to measure without writing WAVs.")
    args = parser.parse_args(sys.argv[1:])
    if args.check != inspect_only:
        parser.error("--check must precede SOURCE.wav")
    if args.preview != preview_only:
        parser.error("--preview must precede LIBRARY SOURCE.wav")
    try:
        plan = json.loads(args.gain_plan.read_text(encoding="utf-8"))
        if inspect_only:
            result = check_gain_plan_wav(args.source, plan=plan)
        elif preview_only:
            result = preview_gain_plan_wav(args.library, args.source, plan=plan, block_frames=args.block_frames,
                                           frames_per_window=args.frames_per_window, include_clipping=args.include_clipping,
                                           start_frame=args.start_frame, frame_count=args.frame_count,
                                           include_input_identities=args.include_input_identities)
        else:
            identity_path = args.expected_input_identities
            expected = json.loads(identity_path.read_text(encoding="utf-8")) if identity_path else None
            if identity_path and not isinstance(expected, dict):
                raise ValueError("Expected an inputIdentities JSON object.")
            result = process_gain_plan_wav(args.library, args.source, args.destination, plan=plan,
                                           block_frames=args.block_frames, reject_clipping=args.reject_clipping,
                                           start_frame=args.start_frame, frame_count=args.frame_count,
                                           expected_input_identities=expected)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
