# SPDX-License-Identifier: MIT
"""Verify gain automation saved and rendered by an offline native host."""

import argparse
from importlib import import_module
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
import struct
import wave

from ostf_sdk import SDK_VERSION
from ostfp_handoff_preview import LIMITS, PCM_FRAME_LIMIT, PRESET_LIMIT, digest, mono_pcm16
from preset_map_inputs import read_bounded


RECEIVER = import_module("receive-retained-effect")
SERIALIZED_FRAME_TOLERANCE = 0.001


def render_pcm24(payload, end):
    with wave.open(BytesIO(payload)) as wav:
        if wav.getparams()[:4] != (2, 3, 48000, end + 128):
            raise ValueError("Expected complete stereo PCM24.")
        return wav.readframes(end + 128)


def verify_blocks(read, start, end, program, points, reopened):
    expected = [sample / 32768 * gain for (sample,), (_, gain, _) in
                zip(struct.iter_unpack("<h", program), points, strict=True)]
    previous = None
    observed_sizes = set()
    observations = []
    for role in ("primary", "peer"):
        report = json.loads(read(f"blocks/{role}/trace.json", LIMITS.max_expanded_bytes))
        timing = report["callbackTiming"]
        timeline = report["playingTimeline"]
        pcm = report["callbackPcm"]
        blocks = timing["blocks"]
        if (report["sampleRate"] != 48000 or report["omitted"] or timing["omitted"] or timeline["omitted"]
                or not blocks or len(blocks) != len(timeline["blocks"])
                or any(type(frames) is not int or frames <= 0 or status != 1 for frames, _, status in blocks)):
            raise ValueError(f"{role}: expected complete successful render callbacks at 48 kHz.")
        frame = 0
        for (observed, seconds), (size, _, _) in zip(timeline["blocks"], blocks, strict=True):
            # CLAP seconds use a fixed-point clock with a scale of 2**31.
            if observed != frame or type(seconds) is not int or abs(seconds * 48000 - frame * (1 << 31)) > 48000:
                raise ValueError(f"{role}: callback timeline is not contiguous from project frame zero.")
            frame += size
        sizes = frozenset(size for size, _, _ in blocks)
        if sizes in observed_sizes:
            raise ValueError("Expected two distinct observed callback size sets.")
        observed_sizes.add(sizes)
        channels = read(f"blocks/{role}/callback.f32le", LIMITS.max_expanded_bytes)
        if (pcm.get("encoding") != "float32-interleaved" or pcm.get("byteOrder") != "little"
                or pcm.get("channels") != 2 or pcm.get("written") is not True
                or pcm.get("frames") != frame or pcm.get("activationFrames") != frame
                or len(channels) != frame * 8 or frame < end or any(channels[:start * 8]) or any(channels[end * 8:])):
            raise ValueError(f"{role}: callback PCM is incomplete or has audio outside the reviewed range.")
        active = channels[start * 8:end * 8]
        errors = []
        for (left, right), reference in zip(struct.iter_unpack("<ff", active), expected, strict=True):
            if not isfinite(left) or not isfinite(right):
                raise ValueError(f"{role}: nonfinite callback output.")
            errors.append(max(abs(left - reference), abs(right - reference)))
        error = max(errors)
        rendered = render_pcm24(read(f"blocks/{role}/render.wav", LIMITS.max_expanded_bytes), end)
        if error > 1e-7 or rendered != reopened or (previous is not None and active != previous):
            raise ValueError(f"{role}: callback or render PCM disagrees with the reviewed gain.")
        previous = active
        observations.append({"blockSizes": sorted(sizes), "callbacks": len(blocks), "observedFrames": frame,
                             "activeFloat32Sha256": digest(active), "maximumAbsoluteError": error,
                             "renderPcmSha256": digest(rendered)})
    return observations


def verify(directory, retain=None):
    files = {}

    def read(name, limit):
        payload = read_bounded(directory / name, limit)
        files[name] = payload
        return payload

    receipt = read("receipt.json", 65536)
    mapping = RECEIVER.inventory_contract.load_json(read("automation-map.json", 4096))
    archive = read("source.ostfp", LIMITS.max_archive_bytes)
    preset = read("preset.bin", PRESET_LIMIT) if (directory / "preset.bin").exists() else None
    report, state = RECEIVER.prepare(archive, receipt, digest(receipt),
                                     read("scan.json", RECEIVER.inventory_contract.INVENTORY_LIMIT),
                                     external_preset=preset, expected_archive_sha256=digest(archive),
                                     select_native=True, automation_mapping=mapping)
    if state is None or report != json.loads(read("plan.json", 65536)):
        raise ValueError("The native automation plan differs from the reviewed inputs.")
    initial_state = None
    if preset is not None:
        restored = read("restored-state.bin", LIMITS.max_expanded_bytes)
        initial_project = read("restored.project", LIMITS.max_expanded_bytes)
        initial_state = json.loads(read("restored-observation.json", 65536))
        if restored != state or initial_state != {
            "projectSha256": digest(initial_project), "stateSha256": digest(state),
        }:
            raise ValueError("The initial host state differs from the approved native state.")
    dry = read("dry.wav", LIMITS.max_expanded_bytes)
    if {"sha256": digest(dry), "byteLength": len(dry)} != report["inputIdentity"]:
        raise ValueError("The dry WAV differs from the reviewed input.")
    _, pcm = mono_pcm16(dry)
    start, end = report["targetFrameRange"]
    left, right = report["inputAssetFrameRange"]
    program = pcm[2 * left:2 * right]
    if len(program) != (end - start) * 2:
        raise ValueError("The input crop and destination range have different lengths.")
    plan = report["automationPlan"]
    linear = "segments" in plan
    if linear:
        expected_points = [(frame, row["startGain"] + (row["endGain"] - row["startGain"])
                            * ((frame - row["startFrame"]) / (row["endFrame"] - row["startFrame"])), "step")
                           for row in plan["segments"] for frame in range(row["startFrame"], row["endFrame"])]
        if len(expected_points) != plan["eventCount"]:
            raise ValueError("The number of frame-held values does not match the reviewed plan.")
    else:
        expected_points = [(point["frame"], point["value"], "step") for point in plan["points"]]
    rendered = bytearray(start * 6)
    stops = [frame for frame, _, _ in expected_points[1:]] + [end]
    for (frame, gain, _), stop in zip(expected_points, stops, strict=True):
        head = 2 * (frame - start)
        tail = 2 * (stop - start)
        rendered.extend(b"".join(round(sample * 256 * gain).to_bytes(3, "little", signed=True) * 2
                                 for sample, in struct.iter_unpack("<h", program[head:tail])))
    rendered.extend(bytes(128 * 6))
    result = {}
    previous = None
    previous_state = None
    for phase in ("before", "after"):
        observed = json.loads(read(f"{phase}-observation.json", PCM_FRAME_LIMIT * 160 if linear else 65536))
        project = read(f"{phase}.project", PCM_FRAME_LIMIT * 64 + 131072 if linear else 131072)
        saved = [(point["frame"], point["value"], point["interpolation"]) for point in observed["points"]]
        if linear:
            same_points = len(saved) == len(expected_points) and all(
                abs(actual[0] - expected[0]) <= SERIALIZED_FRAME_TOLERANCE
                and abs(actual[1] - expected[1]) <= 1e-8 and actual[2] == expected[2]
                for actual, expected in zip(saved, expected_points, strict=True)
            )
        else:
            same_points = saved == expected_points
        if observed["projectSha256"] != digest(project) or not same_points:
            raise ValueError(f"{phase}: saved automation points or project identity differ.")
        actual = render_pcm24(read(f"{phase}.wav", LIMITS.max_expanded_bytes), end)
        if len(actual) != len(rendered) or any(actual[:start * 6]) or any(actual[end * 6:]):
            raise ValueError(f"{phase}: expected the complete render with silence outside coverage.")
        max_error = max(abs(int.from_bytes(actual[i:i + 3], "little", signed=True)
                            - int.from_bytes(rendered[i:i + 3], "little", signed=True))
                        for i in range(start * 6, end * 6, 3))
        if max_error > int(linear) or (previous is not None and actual != previous):
            raise ValueError(f"{phase}: native PCM exceeds its reference tolerance or changed after reopening.")
        previous = actual
        result[phase] = {"nativeProjectSha256": digest(project), "pcmSha256": digest(actual)}
        if preset is not None:
            saved_state = read(f"{phase}-state.bin", LIMITS.max_expanded_bytes)
            state_sha256 = digest(saved_state)
            if observed.get("stateSha256") != state_sha256 or (previous_state is not None and saved_state != previous_state):
                raise ValueError(f"{phase}: the observed post-automation state changed on reopen or does not match its receipt.")
            previous_state = saved_state
            result[phase]["stateSha256"] = state_sha256
        if linear:
            result[phase]["maximumPcm24Error"] = max_error
    mode = "linear" if linear else "step"
    proof = {"scope": f"offline-native-{mode}-gain-recall", "sdkVersion": SDK_VERSION,
             "archiveIdentity": report["archiveIdentity"],
             "automationPlan": plan, "phases": result}
    if preset is not None:
        proof["verifiedPreset"] = report["suppliedPreset"]
        proof["initialRestore"] = initial_state
    if (directory / "blocks").exists():
        if not linear:
            raise ValueError("This block partition capture requires the linear gain fixture.")
        proof["blockObservations"] = verify_blocks(read, start, end, program, expected_points, previous)
    if retain is not None:
        retain.mkdir()
        for name, payload in files.items():
            path = retain / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload)
    return proof


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.directory, args.retain), indent=2))
    except (EOFError, KeyError, OSError, TypeError, ValueError, wave.Error) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
