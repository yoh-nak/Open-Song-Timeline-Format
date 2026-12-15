# SPDX-License-Identifier: MIT
"""Retain and replay AUv3 timed gain evidence at a saved tempo boundary."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import platform
import struct

from au_mixer_project import read_au_gain_point
from check_au_parameter_tree import (
    BINDINGS, LEAD, PLUGIN, SOURCE_PCM, build_timed_project, check_timed_render, read_timed_points, running_instances,
)
from check_stacked_note_daw import read_bounded
from native_plugin_state_package import LIMITS
from ostf_sdk import SdkError, inspect_edition_ostfp


FRAMES = 1024
RATE = 48000
BLOCK = 512
POINTS = [(256, 25), (511, 50), (512, 87.5), (768, 12.5)]
PHASES = ("render", "reopen")
CATALOG = {
    "plugin": PLUGIN,
    "parameters": [{"id": LEAD, "type": "number", "unit": "percent", "minimum": 0, "maximum": 100,
                    "access": {"write": True}}],
}


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def read_plan(archive):
    project = inspect_edition_ostfp(archive, LIMITS)
    opening = read_au_gain_point(project, CATALOG, 0, binding=BINDINGS["mix"],
                                 lane_id="mix-timed-gain", plugin=PLUGIN)["value"]
    points = [(point["frameOffset"], point["value"]) for point in read_timed_points(CATALOG, archive=archive)]
    if opening != 75 or points != POINTS:
        raise ValueError("Expected the authorized boundary gain fixture at 48 kHz.")
    return opening, points


def expected_values(opening, points):
    positions = dict(points)
    value = opening
    for frame in range(FRAMES):
        value = positions.get(frame, value)
        yield SOURCE_PCM[frame % len(SOURCE_PCM)] * value / 100


class PcmMismatch(ValueError):
    def __init__(self, phase, instance, frame):
        super().__init__(f"{phase} {instance} PCM differs at frame {frame}.")
        self.diagnostic = {"code": "au-timed-pcm-mismatch", "phase": phase, "instance": instance,
                           "frame": frame}


def check_pcm(pcm, expected, phase, instance):
    if len(pcm) != FRAMES * 4:
        raise ValueError(f"Expected {FRAMES} complete mono Float32 frames for {phase} {instance}.")
    for frame, ((actual,), planned) in enumerate(zip(struct.iter_unpack("<f", pcm), expected, strict=True)):
        if actual != planned:
            raise PcmMismatch(phase, instance, frame)


def verify(directory, probe=None):
    archive = read_bounded(directory / "project.ostfp", 2_000_000)
    receipt = json.loads(read_bounded(directory / "capture.json", 16_384))
    if (receipt["format"] != "OSTF-AU-Timed-Gain-Capture-1" or
            receipt["captureHost"]["os"] != "Darwin" or receipt["archive"] != identity(archive)):
        raise ValueError("The saved project or AUv3 evidence declaration does not match the capture.")
    if probe is not None and identity(read_bounded(probe, 32_000_000)) != receipt["probe"]:
        raise ValueError("The AUv3 probe binary differs from the recorded identity.")
    opening, points = read_plan(archive)
    expected = tuple(expected_values(opening, points))
    untouched = tuple(expected_values(opening, ()))
    reports = {}
    for phase in PHASES:
        session = receipt["phases"][phase]
        if session["readback"] != [50, 12.5]:
            raise ValueError(f"The {phase} AUv3 readback differs from the final gain of each block.")
        mix = read_bounded(directory / phase / "mix.f32le", FRAMES * 4)
        copy = read_bounded(directory / phase / "copy.f32le", FRAMES * 4)
        check_pcm(mix, expected, phase, "mix")
        check_pcm(copy, untouched, phase, "copy")
        reports[phase] = {"mix": identity(mix), "copy": identity(copy), "readback": session["readback"]}
        if reports[phase] != session:
            raise ValueError(f"The {phase} PCM identities differ from the recorded capture.")
    # Alter the measured reopen by holding the preceding gain for one extra frame.
    delayed = bytearray(mix)
    struct.pack_into("<f", delayed, BLOCK * 4, SOURCE_PCM[BLOCK % len(SOURCE_PCM)] * points[1][1] / 100)
    try:
        check_pcm(delayed, expected, "fabricated-delay", "mix")
    except PcmMismatch as error:
        if error.diagnostic["frame"] != BLOCK:
            raise
        control = error.diagnostic
    else:
        raise ValueError("The injected one-frame delay was accepted.")
    return {"status": "verified", "sampleRateHz": RATE, "channels": 1, "framesPerInstance": FRAMES,
            "blockFrames": BLOCK, "points": [{"frame": frame, "gainPercent": value} for frame, value in points],
            "capabilities": {"timedOfflineGain": "verified", "freshProcessReplay": "verified",
                             "otherInstanceUnchanged": "verified"},
            "archive": receipt["archive"], "probe": receipt["probe"],
            "captureHost": receipt["captureHost"], "phases": reports, "delayedPcmControl": control}


def capture(directory, probe):
    if platform.system() != "Darwin":
        raise ValueError("Native AUv3 capture requires macOS.")
    directory.mkdir()
    probe_id = identity(read_bounded(probe, 32_000_000))
    path = directory / "project.ostfp"
    archive = build_timed_project(boundary=True).original.copy_bytes()
    path.write_bytes(archive)
    phases = {}
    for phase in PHASES:
        with running_instances(probe) as instances:
            measured = check_timed_render(instances, boundary=True, archive=path.read_bytes())
            copy = []
            for _ in range(2):
                rendered = instances["copy"]._send("render-block")
                if rendered["status"] != "rendered" or len(rendered["samples"]) != BLOCK:
                    raise ValueError("Could not capture a complete block from the untouched AUv3 instance.")
                copy.extend(rendered["samples"])
        output = directory / phase
        output.mkdir()
        pcm = {key: struct.pack(f"<{FRAMES}f", *samples) for key, samples in
               (("mix", measured["samples"]), ("copy", copy))}
        for key, data in pcm.items():
            (output / f"{key}.f32le").write_bytes(data)
        phases[phase] = {key: identity(data) for key, data in pcm.items()}
        phases[phase]["readback"] = measured["readback"]
    if path.read_bytes() != archive:
        raise ValueError("The AUv3 exercise changed the saved project bytes.")
    if identity(read_bounded(probe, 32_000_000)) != probe_id:
        raise ValueError("The AUv3 probe changed during capture.")
    receipt = {"format": "OSTF-AU-Timed-Gain-Capture-1", "archive": identity(archive),
               "probe": probe_id, "phases": phases,
               "captureHost": {"os": platform.system(), "architecture": platform.machine(), "release": platform.release()}}
    (directory / "capture.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--probe", type=Path, help="Optionally verify the captured probe's identity.")
    parser.add_argument("--capture", action="store_true", help="Run a trusted local AUv3 probe twice on macOS.")
    args = parser.parse_args()
    if args.capture and (args.probe is None or not __debug__):
        parser.error("Native capture requires --probe and Python assertions.")
    try:
        if args.capture:
            capture(args.directory, args.probe.resolve(strict=True))
        report = verify(args.directory, args.probe)
    except (OSError, ValueError, SdkError, KeyError, TypeError, RuntimeError) as error:
        details = error.diagnostic if isinstance(error, PcmMismatch) else {"code": "au-timed-evidence-invalid"}
        report = {"status": "refused", "diagnostics": [{**details, "cause": str(error)}]}
    print(json.dumps(report, indent=2))
    return int(report["status"] != "verified")


if __name__ == "__main__":
    raise SystemExit(main())
