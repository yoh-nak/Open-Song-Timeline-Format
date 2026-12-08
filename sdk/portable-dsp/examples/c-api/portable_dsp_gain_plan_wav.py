# SPDX-License-Identifier: MIT
"""Apply a frame-addressed gain plan to a PCM16 or PCM24 WAV."""

from argparse import ArgumentParser
from contextlib import contextmanager
import json
from pathlib import Path
import sys
import wave

from pcm16_wav import (
    DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, inspect_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav,
)
from portable_dsp_gain_smoother import GainEvent, GainSmoother
from portable_dsp_native import ABI_VERSION, native_size


MAX_FLOAT32 = float.fromhex("0x1.fffffep+127")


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
    return describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_gain_plan", "Apply frame-addressed gain steps and ramps to a WAV.",
        {"abiVersion": ABI_VERSION, "requires": "gain-ramp"},
        required={"gainPlan": plan}, optional={},
        output={"initialGain": gain, "eventCount": frames, "tailFrames": {"const": 0}},
    )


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


def process_gain_plan_wav(library_path, source, destination, *, plan, block_frames=DEFAULT_BLOCK_FRAMES):
    """Apply gain steps and ramps without interpreting the plan's project metadata."""
    prepare = prepare_gain_plan_stream(library_path, plan)
    result = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames)
    return result | {"initialGain": float(plan["initialGain"]), "eventCount": len(plan["events"])}


def main():
    if sys.argv[1:] == ["--describe"]:
        print(json.dumps(describe_gain_plan_wav(), allow_nan=False))
        return
    inspect_only = sys.argv[1:2] == ["--check"]
    parser = ArgumentParser(description=__doc__, epilog="Run with --describe alone to print the JSON schema.")
    if not inspect_only:
        parser.add_argument("library", type=Path)
    parser.add_argument("source", type=Path)
    if not inspect_only:
        parser.add_argument("destination", type=Path)
        parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--gain-plan", type=Path, required=True, help="JSON gain plan in zero-based source frames.")
    parser.add_argument("--check", action="store_true", help="Use before SOURCE.wav to check the plan without rendering.")
    args = parser.parse_args(sys.argv[1:])
    if args.check != inspect_only:
        parser.error("--check must precede SOURCE.wav")
    try:
        plan = json.loads(args.gain_plan.read_text(encoding="utf-8"))
        if inspect_only:
            result = check_gain_plan_wav(args.source, plan=plan)
        else:
            result = process_gain_plan_wav(args.library, args.source, args.destination, plan=plan, block_frames=args.block_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
