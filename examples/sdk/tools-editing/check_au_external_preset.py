# SPDX-License-Identifier: MIT
"""Capture and replay an AUv3 reference preset over an externally placed WAV."""

import argparse
from importlib import import_module
import json
from pathlib import Path
import platform
import plistlib
import struct
import sys

from check_au_parameter_tree import LEAD, OTHER, running_instances
from check_au_timed_evidence import identity
from ostf_sdk import migrate_draft_ostfp_to_candidate, migrate_ostfp_to_native_draft

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ostfp_handoff_preview import LIMITS, PRESET_LIMIT, encode_mono_pcm16, mono_pcm16


REFERENCE = import_module("place-external-ostfp-audio")
GAIN_VALUES = {LEAD: 50, OTHER: 37.5}
PHASES = ("apply", "reopen")
FRAMES = 24_500
BLOCK = 512


def fixture(baseline, preset):
    stage = migrate_ostfp_to_native_draft(baseline, LIMITS)
    migrated = migrate_draft_ostfp_to_candidate(stage.output.copy_bytes(), LIMITS).inspection
    pcm = b"".join(struct.pack("<h", ((frame * 257) % 32749) - 16374) for frame in range(12032))
    audio = encode_mono_pcm16(pcm)
    handoff = import_module("check-ostfp-handoff")
    archive = handoff.make_project(migrated, required_audio=audio, require_preset=True,
                                   playback_preset=preset, playback_state=preset, effect_format="au")
    return archive, audio


def plan(archive, audio, preset):
    report = REFERENCE.placement(archive, {"required-audio": audio, "required-preset": preset},
                                 identity(archive)["sha256"], "required-audio", "external-region", effect_format="au")
    if report["targetFrameRange"] != [12000, 24000] or report["sourceFrameRange"] != [17, 12017]:
        raise ValueError("Unexpected AUv3 fixture placement.")
    start, end = report["targetFrameRange"]
    offset, stop = report["sourceFrameRange"]
    _, pcm = mono_pcm16(audio)
    crop = [sample / 32768 for sample, in struct.iter_unpack("<h", pcm[offset * 2:stop * 2])]
    return report, [0.] * start + crop + [0.] * (FRAMES - end)


def render(target, frames):
    result = []
    for start in range(0, len(frames), BLOCK):
        block = frames[start:start + BLOCK]
        arguments = " ".join([str(len(block)), *(repr(sample) for sample in block)])
        reply = target._send("render-program", arguments)
        if reply["status"] != "rendered" or len(reply["samples"]) != len(block):
            raise ValueError("The AUv3 probe did not render the complete external input block.")
        result.extend(reply["samples"])
    return struct.pack(f"<{len(result)}f", *result)


def state_values(target):
    return {row["id"]: row["value"] for row in target.snapshot()["parameters"]}


def load_inputs(directory):
    read = REFERENCE.read_bounded
    return (read(directory / "project.ostfp", LIMITS.max_archive_bytes),
            read(directory / "external.wav", LIMITS.max_expanded_bytes),
            read(directory / "external.aupreset", PRESET_LIMIT))


def capture(directory, probe, baseline):
    if platform.system() != "Darwin":
        raise ValueError("Native AUv3 capture requires macOS.")
    probe_id = identity(REFERENCE.read_bounded(probe, 32_000_000))
    with running_instances(probe) as instances:
        target = instances["mix"]
        opening = state_values(target)
        for parameter, value in GAIN_VALUES.items():
            if target.compare_and_set(1, parameter, opening[parameter], value) != {"status": "applied", "value": value}:
                raise ValueError("The AUv3 probe refused the chosen reference preset values.")
        preset = target.capture_state()
    archive, audio = fixture(baseline, preset)
    directory.mkdir()
    (directory / "project.ostfp").write_bytes(archive)
    (directory / "external.wav").write_bytes(audio)
    (directory / "external.aupreset").write_bytes(preset)
    phases = {}
    for phase in PHASES:
        saved_archive, saved_wave, saved_preset = load_inputs(directory)
        _, frames = plan(saved_archive, saved_wave, saved_preset)
        with running_instances(probe) as instances:
            target, peer = instances["mix"], instances["copy"]
            peer_before = state_values(peer)
            if not target.restore_state(saved_preset):
                raise ValueError("The probe refused the authorized AUv3 preset.")
            pcm = render(target, frames)
            state = target.capture_state()
            phases[phase] = {"state": identity(state), "pcm": identity(pcm), "readback": state_values(target),
                             "peerBefore": peer_before, "peerAfter": state_values(peer)}
        (directory / f"{phase}.bplist").write_bytes(state)
        (directory / f"{phase}.f32le").write_bytes(pcm)
    if load_inputs(directory) != (archive, audio, preset) or identity(REFERENCE.read_bounded(probe, 32_000_000)) != probe_id:
        raise ValueError("The archive, media, preset or probe changed during capture.")
    receipt = {
        "format": "OSTF-AU-External-Preset-Capture-1", "archive": identity(archive), "wave": identity(audio),
        "preset": identity(preset), "probe": probe_id, "phases": phases,
        "host": {"os": platform.system(), "architecture": platform.machine(), "release": platform.release()},
    }
    (directory / "capture.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


def verify(directory, probe=None):
    archive, audio, preset = load_inputs(directory)
    report, frames = plan(archive, audio, preset)
    read = REFERENCE.read_bounded
    receipt = json.loads(read(directory / "capture.json", 16_384))
    if (receipt["format"] != "OSTF-AU-External-Preset-Capture-1" or receipt["host"]["os"] != "Darwin"
            or [receipt[key] for key in ("archive", "wave", "preset")] != list(map(identity, (archive, audio, preset)))):
        raise ValueError("AUv3 capture input identities differ.")
    if probe is not None and identity(read(probe, 32_000_000)) != receipt["probe"]:
        raise ValueError("AUv3 probe identity differs.")
    original = plistlib.loads(preset, fmt=plistlib.FMT_BINARY)
    for phase in PHASES:
        state = read(directory / f"{phase}.bplist", PRESET_LIMIT)
        pcm = read(directory / f"{phase}.f32le", FRAMES * 4)
        measured = receipt["phases"][phase]
        if identity(state) != measured["state"] or plistlib.loads(state, fmt=plistlib.FMT_BINARY) != original:
            raise ValueError(f"AUv3 state differs after {phase}.")
        if measured["readback"] != GAIN_VALUES or measured["peerBefore"] != {LEAD: 75, OTHER: 50} or (
                measured["peerAfter"] != measured["peerBefore"]):
            raise ValueError(f"AUv3 parameter readback or peer isolation differs after {phase}.")
        if len(pcm) != FRAMES * 4 or identity(pcm) != measured["pcm"]:
            raise ValueError(f"AUv3 PCM identity differs after {phase}.")
        for frame, (sample, (observed,)) in enumerate(zip(frames, struct.iter_unpack("<f", pcm), strict=True)):
            if observed != sample * 0.5:
                raise ValueError(f"AUv3 {phase} PCM differs at absolute frame {frame}.")
    return {"status": "verified", "placement": report, "capture": receipt}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--probe", type=Path)
    parser.add_argument("--baseline", type=Path, help="Capture with the pinned 5.4 example 05-dsp-fallback.ostfp")
    args = parser.parse_args()
    if args.baseline and (args.probe is None or not __debug__):
        parser.error("Native capture requires --probe and Python assertions.")
    try:
        if args.baseline:
            capture(args.directory, args.probe.resolve(strict=True),
                    REFERENCE.read_bounded(args.baseline, LIMITS.max_archive_bytes))
        report = verify(args.directory, args.probe)
    except (ValueError, OSError, RuntimeError, KeyError, TypeError, plistlib.InvalidFileException) as error:
        report = {"status": "refused", "cause": str(error)}
    print(json.dumps(report, indent=2))
    return int(report["status"] != "verified")


if __name__ == "__main__":
    raise SystemExit(main())
