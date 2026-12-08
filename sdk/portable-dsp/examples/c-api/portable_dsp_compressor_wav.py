# SPDX-License-Identifier: MIT
"""Compress a mono or stereo PCM16 or PCM24 WAV with the standalone Portable DSP library."""

import argparse
from contextlib import contextmanager
from dataclasses import dataclass
from functools import partial
from hashlib import sha256
import json
import operator
from pathlib import Path
import sys
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, inspect_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav,
                       process_pcm16_or_pcm24_wav_with_sidechain, scale_pcm_range)
from portable_dsp_compressor import Compressor, CompressorCurveEvent
from portable_dsp_native import ABI_VERSION, native_size
from portable_dsp_wav_identity import check_measurement_stamp, wav_snapshot


_DB = {"type": "number", "minimum": -120, "maximum": 24}
_RATIO = {"type": "number", "minimum": 1, "maximum": 1000}
_KNEE = {"type": "number", "minimum": 0, "maximum": 48}
_TIME = {"type": "integer", "minimum": 0, "maximum": 16777216}
_CURVE_CONTROLS = {"thresholdDb": _DB, "ratio": _RATIO, "detectorGainDb": _DB}


def _input_identity_schema(*, curve):
    digest = {"type": "string", "pattern": "^[0-9a-f]{64}$"}
    wav = {"type": "object", "additionalProperties": False, "required": ["name", "byteLength", "sha256"],
           "properties": {"name": {"type": "string", "minLength": 1},
                          "byteLength": {"type": "integer", "minimum": 1}, "sha256": digest}}
    properties = {"program": wav, "detector": wav}
    if curve:
        properties["curvePlanSha256"] = digest
    return {"type": "object", "additionalProperties": False, "required": list(properties), "properties": properties}


def normalize_sidechain_curve_frames(plan):
    # JSON Schema accepts integral numbers such as 1.0 for frame indices.
    if not isinstance(plan, dict) or not isinstance(plan.get("events"), list):
        return plan
    events = []
    for event in plan["events"]:
        frame = event.get("frame") if isinstance(event, dict) else None
        events.append(event | {"frame": int(frame)} if type(frame) is float and frame.is_integer() else event)
    return plan | {"events": events}


def _curve_plan_sha256(plan):
    encoded = json.dumps(plan, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return sha256(encoded).hexdigest()


def describe_compressor_wav(*, sidechain=False, curve=False):
    """Describe the file operation without opening a WAV or loading the native library."""
    if curve and not sidechain:
        raise ValueError("A WAV curve requires a separate sidechain detector.")
    descriptor = describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_sidechain_compressor" if sidechain else "portable_dsp_wav_compressor",
        ("Compress PCM16 or packed PCM24 against a separate synchronized detector WAV."
         if sidechain else "Compress PCM16 or packed PCM24 with an internal linked peak detector and write a new WAV."),
        {"abiVersion": ABI_VERSION, "requires": "compressor-sidechain" if sidechain else "internal-detector-compressor"},
        required={
            "thresholdDb": _DB | {"description": "Detector threshold in dBFS."},
            "ratio": _RATIO | {"description": "Compression ratio above the threshold."},
        },
        optional={
            "kneeDb": _KNEE | {"default": 0, "description": "Transition width in dB."},
            "attackFrames": _TIME | {"default": 0, "description": "Attack time in input sample frames."},
            "releaseFrames": _TIME | {"default": 0, "description": "Release time in input sample frames."},
            "makeupDb": _DB | {"default": 0, "description": "Gain added after compression, in dB."},
        },
        output={
            "tailFrames": {"const": 0}, "thresholdDb": _DB, "ratio": _RATIO, "kneeDb": _KNEE,
            "attackFrames": _TIME, "releaseFrames": _TIME, "makeupDb": _DB,
        },
    )
    if sidechain:
        inputs = descriptor["inputSchema"]
        inputs["required"].append("sidechain")
        inputs["properties"]["sidechain"] = inputs["properties"]["source"] | {
            "description": "Mono or stereo detector WAV with the same sample rate and frame count as the program.",
        }
        inputs["properties"]["detectorGainDb"] = _DB | {
            "default": 0, "description": "Gain in dB applied to the external detector before compression.",
        }
        inputs["properties"]["expectedInputIdentities"] = _input_identity_schema(curve=curve) | {
            "description": ("The inputIdentities returned by the check tool for this exact curve plan and WAV pair."
                            if curve else "The program and detector WAV identities from a prior check or report."),
        }
        result = descriptor["outputSchema"]
        result["required"].extend(("detectorChannels", "detectorSampleBits"))
        result["properties"].update({"detectorChannels": {"enum": [1, 2]}, "detectorSampleBits": {"enum": [16, 24]}})
        result["properties"]["detectorGainDb"] = _DB
        if sys.version_info >= (3, 12):
            result["properties"]["detectorContainerBits"] = {"const": 32}
        if curve:
            descriptor["name"] = "portable_dsp_wav_sidechain_curve"
            descriptor["description"] = "Compress against a synchronized detector WAV with frame-addressed threshold, ratio or detector gain changes."
            descriptor["backend"]["requires"] = "compressor-sidechain-curve-planar"
            inputs["required"].append("curvePlan")
            inputs["properties"]["curvePlan"] = {
                "type": "object", "required": ["events"], "additionalProperties": False,
                "properties": {"events": {"type": "array", "minItems": 1,
                    "description": "Order by nondecreasing frame inside the source WAV. Each control may be set once per frame. Omitted controls retain their current value.",
                    "items": {
                    "type": "object", "required": ["frame"], "minProperties": 2, "additionalProperties": False,
                    "properties": {"frame": {"type": "integer", "minimum": 0}, **_CURVE_CONTROLS},
                }}},
            }
            result["required"].append("eventCount")
            result["properties"]["eventCount"] = {"type": "integer", "minimum": 1, "description": "Number of input events before merging a frame."}
    return descriptor


@dataclass(frozen=True)
class _WavCurveEvent:
    frame_offset: int
    threshold_db: float | None
    ratio: float | None
    detector_gain_db: float | None

    def as_json(self):
        fields = {"frame": self.frame_offset, "thresholdDb": self.threshold_db,
                  "ratio": self.ratio, "detectorGainDb": self.detector_gain_db}
        return {name: value for name, value in fields.items() if value is not None}


def _read_curve_events(plan):
    if not isinstance(plan, dict) or set(plan) != {"events"} or not isinstance(plan["events"], list) or not plan["events"]:
        raise ValueError("Expected a sidechain curve plan with a nonempty events array.")
    events = []
    allowed = {"frame", *_CURVE_CONTROLS}
    for point in plan["events"]:
        if not isinstance(point, dict) or "frame" not in point or len(point) < 2 or not point.keys() <= allowed:
            raise ValueError("Each sidechain curve event requires frame and at least one of thresholdDb, ratio or detectorGainDb.")
        if type(point["frame"]) is not int:
            raise ValueError("Sidechain curve frames must be integers.")
        frame = native_size(point["frame"])
        if events and frame < events[-1].frame_offset:
            raise ValueError("Sidechain curve frames must be in nondecreasing order.")
        threshold, ratio = point.get("thresholdDb"), point.get("ratio")
        if "thresholdDb" in point and (type(threshold) not in (int, float) or not -120 <= threshold <= 24):
            raise ValueError("Sidechain curve thresholdDb must be a number between -120 and 24.")
        if "ratio" in point and (type(ratio) not in (int, float) or not 1 <= ratio <= 1000):
            raise ValueError("Sidechain curve ratio must be a number between 1 and 1000.")
        gain_db = _validate_detector_gain_db(point["detectorGainDb"]) if "detectorGainDb" in point else None
        if events and frame == events[-1].frame_offset:
            previous = events.pop()
            if ((threshold is not None and previous.threshold_db is not None)
                    or (ratio is not None and previous.ratio is not None)
                    or (gain_db is not None and previous.detector_gain_db is not None)):
                raise ValueError("A sidechain curve control may only be set once per frame.")
            threshold = previous.threshold_db if threshold is None else threshold
            ratio = previous.ratio if ratio is None else ratio
            gain_db = previous.detector_gain_db if gain_db is None else gain_db
        events.append(_WavCurveEvent(frame, threshold, ratio, gain_db))
    return events


def _validate_detector_gain_db(gain_db):
    if type(gain_db) not in (int, float) or not _DB["minimum"] <= gain_db <= _DB["maximum"]:
        raise ValueError("Detector gain must be a number between -120 and 24 dB.")
    return gain_db


def detector_gain_linear(gain_db):
    return 10 ** (_validate_detector_gain_db(gain_db) / 20)


def describe_sidechain_check():
    compressor = describe_compressor_wav(sidechain=True)
    inputs = compressor["inputSchema"]["properties"]
    result = {
        "sampleRateHz": {"type": "integer", "minimum": 1},
        "sourceFrames": {"type": "integer", "minimum": 0},
        "inputIdentities": _input_identity_schema(curve=False),
    }
    return {"name": "portable_dsp_wav_check_sidechain", "readOnly": True, "audio": compressor["audio"],
            "description": "Validate and identify synchronized program and detector WAVs without rendering audio.",
            "inputSchema": {"type": "object", "additionalProperties": False, "required": ["source", "sidechain"],
                            "properties": {field: inputs[field] for field in ("source", "sidechain")}},
            "outputSchema": {"type": "object", "additionalProperties": False,
                             "required": list(result), "properties": result}}


def describe_sidechain_curve_check():
    compressor = describe_compressor_wav(sidechain=True, curve=True)
    inputs = compressor["inputSchema"]["properties"]
    fields = ("source", "sidechain", "curvePlan")
    integer = {"type": "integer"}
    result = {
        "sampleRateHz": integer | {"minimum": 1}, "sourceFrames": integer | {"minimum": 1},
        "eventCount": integer | {"minimum": 1}, "changeFrameCount": integer | {"minimum": 1},
        "firstChangeFrame": integer | {"minimum": 0}, "lastChangeFrame": integer | {"minimum": 0},
    }
    return {"name": "portable_dsp_wav_check_sidechain_curve", "readOnly": True, "audio": compressor["audio"],
            "description": "Validate synchronized WAV inputs and a sidechain curve without rendering audio.",
            "inputSchema": {"type": "object", "additionalProperties": False, "required": list(fields),
                            "properties": {field: inputs[field] for field in fields} | {
                                "includeMergedEvents": {"type": "boolean", "default": False},
                                "includeInputIdentities": {"type": "boolean", "default": False},
                            }},
            "outputSchema": {"type": "object", "additionalProperties": False, "required": list(result),
                             "properties": result | {"mergedCurvePlan": inputs["curvePlan"],
                                                     "inputIdentities": _input_identity_schema(curve=True)}}}


def _check_sidechain_wav_inputs(source, sidechain, *, include_input_identities):
    paths = {"program": Path(source), "detector": Path(sidechain)}
    snapshots = {role: wav_snapshot(path) for role, path in paths.items()} if include_input_identities else {}
    program = inspect_pcm16_or_pcm24_wav(source)
    detector = inspect_pcm16_or_pcm24_wav(sidechain)
    rate, frames = program["sampleRateHz"], program["sourceFrames"]
    if (rate, frames) != (detector["sampleRateHz"], detector["sourceFrames"]):
        raise ValueError("The program and sidechain WAVs must have the same sample rate and frame count.")
    result = {"sampleRateHz": rate, "sourceFrames": frames}
    if snapshots:
        for role, (stamp, _) in snapshots.items():
            check_measurement_stamp(paths[role], stamp)
        result["inputIdentities"] = {role: identity for role, (_, identity) in snapshots.items()}
    return result


def check_sidechain_wav(source, *, sidechain):
    """Return synchronized WAV identities without opening a DSP library."""
    return _check_sidechain_wav_inputs(source, sidechain, include_input_identities=True)


def check_sidechain_curve_wav(source, *, sidechain, curve_plan, include_merged_events=False, include_input_identities=False):
    """Check the schedule and both PCM streams without opening a DSP library."""
    events = _read_curve_events(curve_plan)
    result = _check_sidechain_wav_inputs(source, sidechain, include_input_identities=include_input_identities)
    if events[-1].frame_offset >= result["sourceFrames"]:
        raise ValueError("Every sidechain curve event must be inside the input WAV.")
    result.update(eventCount=len(curve_plan["events"]), changeFrameCount=len(events),
                  firstChangeFrame=events[0].frame_offset, lastChangeFrame=events[-1].frame_offset)
    if include_merged_events:
        result["mergedCurvePlan"] = {"events": [event.as_json() for event in events]}
    if include_input_identities:
        result["inputIdentities"]["curvePlanSha256"] = _curve_plan_sha256(curve_plan)
    return result


class _SidechainCurveStream:
    supports_sidechain = True

    def __init__(self, compressor, channels, events, threshold_db, ratio, detector_gain):
        self.compressor = compressor
        self.channels = channels
        self.events = events
        self.threshold_db = threshold_db
        self.ratio = ratio
        self.detector_gain = detector_gain
        self.position = 0
        self.next_event = 0

    def process_sidechain(self, samples, detector, *, detector_channels):
        end = self.position + len(samples) // self.channels
        next_event = self.next_event
        threshold_db, ratio = self.threshold_db, self.ratio
        detector_gain = self.detector_gain
        detector_start = 0
        changes = []
        while next_event < len(self.events) and self.events[next_event].frame_offset < end:
            event = self.events[next_event]
            offset = event.frame_offset - self.position
            if event.threshold_db is not None or event.ratio is not None:
                if event.threshold_db is not None:
                    threshold_db = event.threshold_db
                if event.ratio is not None:
                    ratio = event.ratio
                changes.append(CompressorCurveEvent(offset, threshold_db, ratio))
            if event.detector_gain_db is not None:
                detector_end = offset * detector_channels
                scale_pcm_range(detector, detector_gain, detector_start, detector_end)
                detector_start = detector_end
                detector_gain = detector_gain_linear(event.detector_gain_db)
            next_event += 1
        scale_pcm_range(detector, detector_gain, detector_start, len(detector))
        if changes:
            program_planes = tuple(samples[channel::self.channels] for channel in range(self.channels))
            detector_planes = tuple(detector[channel::detector_channels] for channel in range(detector_channels))
            self.compressor.process_sidechain_planar(program_planes, detector_planes, events=changes)
            for channel, plane in enumerate(program_planes):
                samples[channel::self.channels] = plane
        else:
            self.compressor.process_sidechain(samples, detector, detector_channels=detector_channels)
        self.position = end
        self.next_event = next_event
        self.threshold_db, self.ratio = threshold_db, ratio
        self.detector_gain = detector_gain


def _match_expected_inputs(source, sidechain, curve_plan, expected):
    required = {"program", "detector"}
    if curve_plan is not None:
        required.add("curvePlanSha256")
    if not isinstance(expected, dict) or expected.keys() != required:
        raise ValueError(f"Expected exactly these input identity fields: {', '.join(sorted(required))}.")
    if curve_plan is not None and expected["curvePlanSha256"] != _curve_plan_sha256(curve_plan):
        raise ValueError("The sidechain curve does not match the expected SHA-256.")
    stamps = {}
    for role, path in (("program", Path(source)), ("detector", Path(sidechain))):
        stamp, identity = wav_snapshot(path)
        if expected[role] != identity:
            raise ValueError(f"The {role} WAV does not match the expected input identity.")
        stamps[path] = stamp

    def check_before_publish(_output):
        for path, stamp in stamps.items():
            check_measurement_stamp(path, stamp)

    return check_before_publish


def process_compressor_wav(library_path, source, destination, *, threshold_db, ratio,
                           knee_db=0, attack_frames=0, release_frames=0, makeup_db=0,
                           block_frames=DEFAULT_BLOCK_FRAMES, sidechain=None, curve_plan=None, detector_gain_db=None,
                           expected_input_identities=None):
    """Process a WAV in blocks, retaining its initial sample rate and frame count."""
    threshold_db, ratio, knee_db, makeup_db = map(float, (threshold_db, ratio, knee_db, makeup_db))
    attack_frames, release_frames = operator.index(attack_frames), operator.index(release_frames)
    prepare = partial(Compressor, library_path, threshold_db=threshold_db, ratio=ratio,
                      knee_db=knee_db, attack_frames=attack_frames, release_frames=release_frames, makeup_db=makeup_db)
    fields = {}
    detector_gain = 1
    if expected_input_identities is not None and sidechain is None:
        raise ValueError("Expected input identities require a sidechain WAV.")
    if detector_gain_db is not None:
        if sidechain is None:
            raise ValueError("Detector gain requires a separate sidechain detector.")
        detector_gain = detector_gain_linear(detector_gain_db)
        if detector_gain_db != 0:
            fields["detectorGainDb"] = detector_gain_db
    events = None
    if curve_plan is not None:
        if sidechain is None:
            raise ValueError("A WAV curve requires a separate sidechain detector.")
        events = _read_curve_events(curve_plan)
    inspect_staged = (_match_expected_inputs(source, sidechain, curve_plan, expected_input_identities)
                      if expected_input_identities is not None else None)
    if events is not None:

        @contextmanager
        def prepare_curve(*, sample_rate_hz, max_block_frames, channels):
            with prepare(sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames, channels=channels,
                         max_events=min(len(events), max_block_frames)) as compressor:
                yield _SidechainCurveStream(compressor, channels, events, threshold_db, ratio, detector_gain)

        result = process_pcm16_or_pcm24_wav_with_sidechain(
            source, sidechain, destination, prepare=prepare_curve, block_frames=block_frames,
            last_event_frame=events[-1].frame_offset, inspect_staged=inspect_staged,
        )
        fields["eventCount"] = len(curve_plan["events"])
    elif sidechain is None:
        result = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames)
    else:
        result = process_pcm16_or_pcm24_wav_with_sidechain(
            source, sidechain, destination, prepare=prepare, block_frames=block_frames, detector_gain=detector_gain,
            inspect_staged=inspect_staged,
        )
    return result | fields | {
        "thresholdDb": threshold_db, "ratio": ratio, "kneeDb": knee_db,
        "attackFrames": attack_frames, "releaseFrames": release_frames, "makeupDb": makeup_db,
    }


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--describe"]:
        print(json.dumps(describe_compressor_wav()))
        return
    if argv == ["--describe-sidechain"]:
        print(json.dumps(describe_compressor_wav(sidechain=True)))
        return
    if argv == ["--describe-sidechain-curve"]:
        print(json.dumps(describe_compressor_wav(sidechain=True, curve=True)))
        return
    if argv and argv[0] in ("--check-sidechain", "--check-sidechain-curve"):
        curve_check = argv[0] == "--check-sidechain-curve"
        checker = argparse.ArgumentParser(prog=f"{Path(sys.argv[0]).name} {argv[0]}",
                                          description="Validate synchronized WAV inputs without rendering audio.")
        checker.add_argument("source", type=Path)
        checker.add_argument("sidechain", type=Path)
        if curve_check:
            checker.add_argument("curve_plan", type=Path)
            checker.add_argument("--include-merged-events", action="store_true", help="Return the merged curve JSON.")
            checker.add_argument("--include-input-identities", action="store_true", help="Return SHA-256 identities for both WAVs and the curve.")
        options = checker.parse_args(argv[1:])
        try:
            if curve_check:
                plan = json.loads(options.curve_plan.read_text(encoding="utf-8"))
                result = check_sidechain_curve_wav(options.source, sidechain=options.sidechain, curve_plan=plan,
                                                   include_merged_events=options.include_merged_events,
                                                   include_input_identities=options.include_input_identities)
            else:
                result = check_sidechain_wav(options.source, sidechain=options.sidechain)
            print(json.dumps(result))
        except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
            checker.exit(1, f"{error}\n")
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor alone.")
    parser.add_argument("--describe-sidechain", action="store_true", help="Print only the sidechain JSON descriptor.")
    parser.add_argument("--describe-sidechain-curve", action="store_true", help="Print the sidechain curve JSON descriptor.")
    parser.add_argument("--check-sidechain", action="store_true", help="Use with PROGRAM.wav DETECTOR.wav to check and identify both files.")
    parser.add_argument("--check-sidechain-curve", action="store_true", help="Use on its own with PROGRAM.wav DETECTOR.wav PLAN.json.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--threshold-db", type=float, required=True)
    parser.add_argument("--ratio", type=float, required=True)
    parser.add_argument("--knee-db", type=float, default=0)
    parser.add_argument("--attack-frames", type=int, default=0)
    parser.add_argument("--release-frames", type=int, default=0)
    parser.add_argument("--makeup-db", type=float, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--sidechain", help="Detector WAV aligned with the input WAV")
    parser.add_argument("--detector-gain-db", type=float, help="Gain applied to the external detector before compression")
    parser.add_argument("--curve-plan", type=Path, help="JSON sidechain changes at absolute input sample frames")
    parser.add_argument("--expected-input-identities", type=Path, help="JSON expected identities for sidechain WAVs and optional curve")
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    if options.describe_sidechain:
        parser.error("--describe-sidechain must be used on its own")
    if options.describe_sidechain_curve:
        parser.error("--describe-sidechain-curve must be used on its own")
    if options.check_sidechain:
        parser.error("--check-sidechain must precede PROGRAM.wav DETECTOR.wav")
    if options.check_sidechain_curve:
        parser.error("--check-sidechain-curve must precede PROGRAM.wav DETECTOR.wav PLAN.json")
    try:
        curve_plan = json.loads(options.curve_plan.read_text(encoding="utf-8")) if options.curve_plan else None
        if options.curve_plan and curve_plan is None:
            raise ValueError("Expected a sidechain curve plan with a nonempty events array.")
        expected = (json.loads(options.expected_input_identities.read_text(encoding="utf-8"))
                    if options.expected_input_identities else None)
        if options.expected_input_identities and expected is None:
            raise ValueError("Expected a sidechain input identity object.")
        result = process_compressor_wav(
            options.library, options.source, options.destination, threshold_db=options.threshold_db,
            ratio=options.ratio, knee_db=options.knee_db, attack_frames=options.attack_frames,
            release_frames=options.release_frames, makeup_db=options.makeup_db, block_frames=options.block_frames,
            sidechain=options.sidechain, curve_plan=curve_plan, detector_gain_db=options.detector_gain_db,
            expected_input_identities=expected,
        )
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
