# SPDX-License-Identifier: MIT
"""Replay one detector automation fixture through the native C ABI in variable blocks."""

import argparse
from array import array
from fractions import Fraction
from itertools import accumulate, pairwise
import json
from math import isfinite
from pathlib import Path
import platform
import struct
import sys

from check_sidechain_daw_wave import (
    TOLERANCE, automation_scales, compare_frames, fixture, host_artifact_identity, identity, routed_wet,
)
from preflight_editing_profile import sdk as ostf_sdk


PARTITION = [257, 1, 480, 512, 257, 699, 1, 793]
GAIN_DB = {1: 0.0, Fraction(1, 2): -6.020599913279624, Fraction(1, 4): -12.041199826559248}
ENDPOINTS = [(1, Fraction(1, 2)), (Fraction(1, 2), Fraction(1, 2)), (Fraction(1, 2), 1),
             (1, Fraction(1, 4)), (Fraction(1, 4), Fraction(1, 2)), (Fraction(1, 2), 1),
             (1, 1), (1, Fraction(1, 2))]
SEEK_FRAME = 654
SEEK_FILES = ("seek-restored.f32le", "seek-clipped-history.f32le", "seek-cold.f32le")


def detector_fixture(samples):
    points, scaled = [], array("f")
    start = 0
    for count, (first, last) in zip(PARTITION, ENDPOINTS, strict=True):
        end = start + count
        points.append({"frame": start, "gainDb": GAIN_DB[first]})
        if count > 1:
            points.append({"frame": end - 1, "gainDb": GAIN_DB[last]})
        for offset, sample in enumerate(samples[start:end]):
            weight = Fraction(offset, max(1, count - 1))
            scaled.append(sample * float((1 - weight) * first + weight * last))
        start = end
    return scaled, points


def render(library, program, key, processor, rate, partition, *, discard_history=False):
    from portable_dsp_compressor import Compressor

    output = array("f")
    with Compressor(library, sample_rate_hz=rate, max_block_frames=max(partition), channels=2,
                    threshold_db=processor["thresholdDbFs"], ratio=processor["ratio"],
                    attack_frames=processor["attackFrames"], release_frames=processor["releaseFrames"]) as compressor:
        start = 0
        for frames in partition:
            end = start + frames
            if discard_history and start:
                compressor.reset()
            block = program[start * 2:end * 2]
            compressor.process_sidechain(block, key[start:end])
            output.extend(block)
            start = end
    return output


def pcm(samples):
    return struct.pack(f"<{len(samples)}f", *samples)


def prepared_inputs(source):
    if not __debug__:
        raise ValueError("Run without Python optimization to verify the native detector fixture.")
    manifest, files, wet = fixture(source)
    frames, rate = manifest["frames"], manifest["sampleRateHz"]
    if frames != sum(PARTITION) or rate != 48000:
        raise ValueError("Use the 3000-frame, 48 kHz prepared detector fixture.")
    program = array("f", (value for (value,) in struct.iter_unpack("<f", files["program.wav"][-frames * 8:])))
    key = tuple(value for (value,) in struct.iter_unpack("<f", files["detector.wav"][-frames * 4:]))
    keyed, points = detector_fixture(key)
    return manifest, files, wet, program, keyed, points


def seek_automation(points, frames):
    # Split the original processing span at the seek. Its historical gain ramp still uses the old endpoints.
    boundaries = sorted([*accumulate(PARTITION), SEEK_FRAME])
    split = [stop - start for start, stop in pairwise([0, *boundaries])]
    route = {"tapPoint": "postFader", "detectorGainDb": 0, "faderAutomation": {
        "interpolation": "linear-amplitude-per-block", "points": points,
        "blockFrames": {"offline": split, "playback": PARTITION},
    }}
    prefix = tuple(automation_scales(route["faderAutomation"], frames, "playback"))[:SEEK_FRAME]
    return route, split, prefix


def render_seek(library, prepared):
    manifest, files, _, program, _, points = prepared
    frames, rate, settings = manifest["frames"], manifest["sampleRateHz"], manifest["processor"]
    route, split, prefix = seek_automation(points, frames)
    key = struct.iter_unpack("<f", files["detector.wav"][-frames * 4:])
    gains = automation_scales(route["faderAutomation"], frames, "offline")
    clipped = array("f", (sample * gain for (sample,), gain in zip(key, gains, strict=True)))
    restored = clipped[:]
    key_prefix = struct.iter_unpack("<f", files["detector.wav"][-frames * 4:][:SEEK_FRAME * 4])
    restored[:SEEK_FRAME] = array("f", (sample * gain for (sample,), gain in zip(key_prefix, prefix, strict=True)))
    suffix = split[list(accumulate(split)).index(SEEK_FRAME) + 1:]
    offset = SEEK_FRAME * 2
    return dict(zip(SEEK_FILES, (
        pcm(render(library, program, restored, settings, rate, split)[offset:]),
        pcm(render(library, program, clipped, settings, rate, split)[offset:]),
        pcm(render(library, program[offset:], restored[SEEK_FRAME:], settings, rate, suffix)),
    ), strict=True))


def assess_seek(prepared, payloads):
    manifest, files, wet, _, _, points = prepared
    frames, rate = manifest["frames"], manifest["sampleRateHz"]
    route, _, prefix = seek_automation(points, frames)
    expected = routed_wet(manifest, files, wet, route, gain_prefix=prefix)[SEEK_FRAME * 8:]
    capture_manifest = {**manifest, "frames": frames - SEEK_FRAME}
    checks = {}
    for name, output in zip(("restoredSeek", "clippedSeekHistory", "coldSeek"), SEEK_FILES, strict=True):
        raw = payloads[output]
        if len(raw) != len(expected):
            raise ValueError(f"The retained seek PCM extent differs: {output}.")
        samples = tuple(value for (value,) in struct.iter_unpack("<f", raw))
        if not all(map(isfinite, samples)):
            raise ValueError(f"The retained seek PCM contains a non-finite sample: {output}.")
        checks[name] = compare_frames(capture_manifest, rate, samples, identity(raw), "float32", expected)
    if not checks["restoredSeek"]["matches"] or any(checks[key]["matches"] for key in ("clippedSeekHistory", "coldSeek")):
        raise ValueError("The retained seek or its negative controls did not produce the required result.")
    return checks


def assess(prepared, payloads, library_id):
    manifest, files, wet, _, keyed, points = prepared
    frames, rate = manifest["frames"], manifest["sampleRateHz"]
    if payloads["detector.f32le"] != pcm(keyed):
        raise ValueError("The retained detector samples differ from the prepared block ramps.")
    observed, single, reset_control = (payloads[name] for name in
                                       ("output.f32le", "single-block.f32le", "reset-control.f32le"))
    if any(len(data) != frames * 8 for data in (observed, single, reset_control)) or observed != single:
        raise ValueError("The stereo output or its single-block continuity check differs.")
    scope = {"tapPoint": "postFader", "detectorGainDb": 0, "faderAutomation": {
        "interpolation": "linear-amplitude-per-block",
        "points": points,
        "blockFrames": {"offline": PARTITION, "playback": PARTITION[::-1]},
    }}
    expected = routed_wet(manifest, files, wet, scope)
    wrong_boundary = routed_wet(manifest, files, wet, scope, mode="playback")
    rendered = tuple(sample for (sample,) in struct.iter_unpack("<f", observed))
    reset = tuple(sample for (sample,) in struct.iter_unpack("<f", reset_control))
    if not all(isfinite(sample) for sample in (*rendered, *reset)):
        raise ValueError("The retained PCM contains a non-finite sample.")
    output_identity = identity(observed)
    checks = {
        "variablePartition": compare_frames(manifest, rate, rendered, output_identity, "float32", expected),
        "wrongBoundaries": compare_frames(manifest, rate, rendered, output_identity, "float32", wrong_boundary),
        "resetAtBoundary": compare_frames(manifest, rate, reset, identity(reset_control), "float32", expected),
    }
    if (not checks["variablePartition"]["matches"] or checks["wrongBoundaries"]["matches"]
            or checks["resetAtBoundary"]["matches"]):
        raise ValueError("The variable partition or its negative controls did not produce the required result.")
    seek = any(name in payloads for name in SEEK_FILES)
    if seek:
        if not all(name in payloads for name in SEEK_FILES):
            raise ValueError("All three retained seek captures are required.")
        checks.update(assess_seek(prepared, payloads))
    return {"format": "OSTF-Sidechain-Automation-Partition-1", "sdkVersion": ostf_sdk.SDK_VERSION,
            "abiVersion": 1, "library": library_id, "sourceArchive": manifest["sourceArchive"],
            "sampleRateHz": rate, "frames": frames, "referenceAbsoluteTolerance": TOLERANCE,
            "route": scope, "files": {name: identity(data) for name, data in payloads.items()},
            "detector": identity(payloads["detector.f32le"]), "sameSamplesInOneNativeBlock": True,
            "checks": checks, "scope": "offline-native-reference", **({"seekFrame": SEEK_FRAME} if seek else {})}


def run(source, library, output=None):
    examples = Path(__file__).resolve().parents[3] / "sdk/portable-dsp/examples/c-api"
    sys.path.insert(0, str(examples))
    prepared = prepared_inputs(source)
    manifest, _, _, program, keyed, _ = prepared
    frames, rate, settings = manifest["frames"], manifest["sampleRateHz"], manifest["processor"]
    library_id = host_artifact_identity(library)
    payloads = {
        "detector.f32le": pcm(keyed),
        "output.f32le": pcm(render(library, program, keyed, settings, rate, PARTITION)),
        "single-block.f32le": pcm(render(library, program, keyed, settings, rate, [frames])),
        "reset-control.f32le": pcm(render(library, program, keyed, settings, rate, PARTITION, discard_history=True)),
        **render_seek(library, prepared),
    }
    if library_id != host_artifact_identity(library):
        raise ValueError("The native library changed during verification.")
    report = {**assess(prepared, payloads, library_id),
              "environment": {"system": platform.system(), "architecture": platform.machine()}}
    if output is not None:
        library_data = library.read_bytes()
        if identity(library_data) != library_id:
            raise ValueError("The library changed before retaining the evidence.")
        output.mkdir()
        for name, data in {**payloads, "library.bin": library_data}.items():
            (output / name).write_bytes(data)
        (output / "report.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return report


def verify_capture(source, directory):
    """Recheck the submitted PCM and native binary identity without loading that binary."""
    prepared = prepared_inputs(source)
    payloads = {}
    for name, channels in (("detector.f32le", 1), ("output.f32le", 2), ("single-block.f32le", 2), ("reset-control.f32le", 2)):
        with (directory / name).open("rb") as stream:
            payloads[name] = stream.read(prepared[0]["frames"] * channels * 4 + 1)
    with (directory / "report.json").open("rb") as stream:
        report_bytes = stream.read(32769)
    if len(report_bytes) > 32768:
        raise ValueError("The capture report exceeds its evidence limit.")
    record = json.loads(report_bytes)
    if not isinstance(record, dict):
        raise ValueError("The capture report must be an object.")
    if "seekFrame" in record or any((directory / name).exists() for name in SEEK_FILES):
        for name in SEEK_FILES:
            with (directory / name).open("rb") as stream:
                payloads[name] = stream.read((prepared[0]["frames"] - SEEK_FRAME) * 8 + 1)
    environment, checks = record.get("environment"), record.get("checks")
    if not isinstance(environment, dict) or any(not isinstance(environment.get(key), str)
                                                 or not environment[key].strip() for key in ("system", "architecture")):
        raise ValueError("The capture report must identify the observed operating system and architecture.")
    recalculated = assess(prepared, payloads, host_artifact_identity(directory / "library.bin"))
    if ({key: value for key, value in record.items() if key not in ("checks", "environment")}
            != {key: value for key, value in recalculated.items() if key != "checks"}
            or not isinstance(checks, dict) or checks.keys() != recalculated["checks"].keys()):
        raise ValueError("The retained capture report differs from its fixture, PCM files or native library.")
    for name, actual in recalculated["checks"].items():
        recorded = checks[name]
        if not isinstance(recorded, dict):
            raise ValueError("Invalid retained PCM comparison.")
        peak = recorded.get("maxAbsoluteError")
        expected_peak = actual["maxAbsoluteError"]
        if (type(peak) not in (int, float) or not max(0, expected_peak - TOLERANCE) <= peak <= expected_peak + TOLERANCE
                or any(recorded.get(field) != actual[field] for field in
                       ("matches", "output", "frames", "sampleRateHz", "encoding", "absoluteTolerance"))):
            raise ValueError("The retained capture comparison differs from the checked PCM.")
        first = recorded.get("firstDifference")
        expected = actual["firstDifference"]
        if expected is None:
            if first is not None:
                raise ValueError("The retained comparison reports an unexpected difference.")
        elif (not isinstance(first, dict) or any(first.get(key) != expected[key] for key in ("frame", "channel"))
              or type(first.get("absoluteError")) not in (int, float)
              or not expected["absoluteError"] - TOLERANCE <= first["absoluteError"] <= expected["absoluteError"] + TOLERANCE):
            raise ValueError("The retained capture records a different mismatch location or sample error.")
    return {**recalculated, "environment": environment}, payloads["output.f32le"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Verified native detector replay directory")
    parser.add_argument("library", type=Path, nargs="?", help="Trusted local Portable DSP C ABI library")
    parser.add_argument("--output", type=Path, help="Retain reference PCM and exact native library bytes")
    parser.add_argument("--verify", type=Path, help="Verify a retained capture without executing its library")
    args = parser.parse_args()
    try:
        if args.verify is not None:
            if args.library is not None or args.output is not None:
                parser.error("--verify only requires the source fixture and capture directory.")
            report, _ = verify_capture(args.source, args.verify)
        else:
            if args.library is None:
                parser.error("Native execution requires a trusted local library.")
            report = run(args.source, args.library, args.output)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (AssertionError, OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
